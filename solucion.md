# Solución propuesta – Asistente conversacional con RAG para ROMANTEX S.A.C.

_Estado de lo planificado hasta ahora. Sirve como base para redactar el informe._

---

## 1. ¿Qué es la solución?

Un **asistente web conversacional** para el cliente final de Romantex. El cliente escribe con sus propias palabras lo que necesita (por ejemplo, "tela para sofá resistente a mascotas" o "¿qué telas rojas tienen?") y el asistente responde con telas reales del catálogo.

Usa **RAG (Retrieval-Augmented Generation)**: antes de responder, recupera la información relevante de la base de datos de la empresa y de las fichas técnicas, y se la entrega al modelo de lenguaje como contexto. Así responde con datos reales y no inventa.

**Objetivos:**

- Que las personas encuentren telas con sus propias palabras.
- Comparar opciones sin abrir varias fichas.
- Dar orientación técnica inicial, sin reemplazar al asesor (derivación a WhatsApp).

**Alcance del prototipo:** catálogo de demostración con unas 20 telas, cada una con su ficha técnica, y unas 200 variantes por color. Se basa en el tipo de telas que vende Romantex, pero no son datos oficiales de la empresa.

---

## 2. Cambios respecto al planteamiento inicial

En entregas anteriores se presentó una primera versión de la arquitectura. Al detallar el diseño y revisar costos y disponibilidad de servicios, se hicieron los siguientes cambios:

| Antes                                                             | Ahora                                                                                                                            | Motivo                                                                                                                                                                                                                                                                                                                |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **AWS App Runner** para ejecutar la API                           | **Amazon ECS Express Mode** (Fargate + Application Load Balancer)                                                                | AWS cerró App Runner a clientes nuevos desde el 30 de abril de 2026 y recomienda ECS Express Mode como reemplazo. Nuestra cuenta es nueva, así que no podemos usar App Runner. Además, ECS Express calza mejor con el diagrama original: el balanceador (ALB) queda en la subred pública, como lo habíamos planteado. |
| Frontend en **contenedor con Nginx o en Vercel**                  | **Next.js exportado como sitio estático en S3 + CloudFront**                                                                     | El frontend solo muestra el chat y llama a la API, no necesita servidor. Un contenedor con Nginx consumiría cómputo sin necesidad, y Vercel nos obligaría a manejar un segundo proveedor fuera del análisis de centro de datos y del monitoreo. CloudFront ya estaba en el plan para las imágenes.                    |
| **Índice vectorial y fichas técnicas** como componentes separados | **Una sola base RDS PostgreSQL + pgvector** con esquemas separados: `negocio`, `rag` y `diccionario_datos` (y `chat` para el historial)                             | Con pgvector, los datos de la empresa y los embeddings viven en la misma base. Esto permite búsquedas híbridas (filtros exactos + similitud) en una sola consulta y evita mantener dos bases.                                                                                                                         |
| **API Python + RAG** sin detalle interno                          | **FastAPI + LangChain + LangGraph** con un router de intención                                                                   | Las preguntas de los clientes son de distintos tipos (datos exactos, recomendaciones, cotizaciones). Un router decide el camino correcto para cada una. Sigue siendo **un solo contenedor**.                                                                                                                          |
| API en la **subred privada**                                      | Tarea de la API en la **subred pública**, aceptando tráfico **solo del ALB**; la base de datos sí queda en la **subred privada** | Con la API en la subred privada, para llegar a OpenAI se necesita un NAT Gateway, que cobra por hora y consume los créditos rápido. El grupo de seguridad mantiene la API protegida. En producción se movería a la privada con NAT.                                                                                   |
| **Escalado con réplicas de App Runner**                           | **Auto scaling de tareas en ECS**                                                                                                | Consecuencia del cambio de servicio de ejecución. La estrategia es la misma: más copias del contenedor cuando sube la demanda.                                                                                                                                                                                        |
| Despliegue **manual**                                             | **Scripts `up.sh`, `down.sh`, `backup.sh`, `restore.sh` y `check.sh`** con CloudFormation y AWS CLI                              | El prototipo solo se enciende para pruebas y para la presentación. Los scripts crean y eliminan todo de forma repetible, respaldan la base antes de apagarla para no perder datos, embeddings ni historial, y comprueban que no quede nada encendido consumiendo créditos.                                            |

---

## 3. Componentes de la solución

| Capa                         | Qué es                                                                     | Tecnología / Servicio                                |
| ---------------------------- | -------------------------------------------------------------------------- | ---------------------------------------------------- |
| Frontend                     | Interfaz de chat con tarjetas, tablas y botones                            | Next.js (exportación estática) + AI SDK + Streamdown |
| Comunicación front ↔ back    | Respuesta en streaming                                                     | SSE (Server-Sent Events) sobre HTTPS                 |
| Hosting del frontend         | Aloja y entrega el sitio y las imágenes                                    | Amazon S3 + Amazon CloudFront                        |
| Backend                      | API que recibe la pregunta, decide el camino y responde                    | FastAPI + LangChain + LangGraph (Python)             |
| Contenedor                   | Empaqueta la API con sus dependencias                                      | Docker                                               |
| Registro de imágenes         | Guarda la imagen Docker                                                    | Amazon ECR                                           |
| Orquestación                 | Ejecuta, escala y reemplaza el contenedor                                  | Amazon ECS Express Mode (Fargate)                    |
| Balanceador                  | Recibe el tráfico HTTPS y lo reparte entre tareas                          | Application Load Balancer (creado por ECS Express)   |
| Base de datos                | Datos de la empresa, embeddings, diccionario de datos e historial del chat | Amazon RDS PostgreSQL + pgvector                     |
| Modelo de lenguaje           | Clasifica, genera SQL y redacta respuestas                                 | OpenAI (API externa por HTTPS)                       |
| Configuración y credenciales | API key de OpenAI, clave de la base y nombre de los modelos                | AWS Systems Manager Parameter Store                  |
| Monitoreo                    | Métricas y logs                                                            | Amazon CloudWatch                                    |
| Infraestructura como Código  | Crear y eliminar la infraestructura                                        | AWS CloudFormation + AWS CLI                         |
| Derivación                   | Contacto con un asesor humano                                              | Enlace a WhatsApp                                    |

---

## 4. Base de datos

Una sola instancia de **RDS PostgreSQL 17 con la extensión pgvector**, en la subred privada, con la base `romantex` y cuatro esquemas. Todo en español. El detalle completo (diagramas, columnas, cardinalidades, usuarios y orden de creación) está en [db.md](db.md).

| Esquema             | Responde                                  | Tablas                                                                                         |
| ------------------- | ----------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `negocio`           | ¿Qué vende Romantex?                      | `tipos_tejido`, `telas`, `fibras`, `tela_fibras`, `usos`, `tela_usos`, `colores`, `variantes` y la vista `v_catalogo`. Se cargan desde un CSV. |
| `rag`               | ¿Qué tela sirve para esto?                | `documentos` (una ficha por tela) y `fragmentos` (texto con su embedding).                      |
| `diccionario_datos` | ¿Cómo se escribe el SQL?                  | `tablas`, `columnas` y `ejemplos` (preguntas con su SQL correcto), con embeddings.              |
| `chat`              | ¿Qué se habló y cómo le fue al asistente? | `conversaciones`, `mensajes`, `ejecuciones` (métricas de cada respuesta) y las tablas `checkpoint*` que crea LangGraph. |

**Tela y variante:** una tela es una ficha técnica (unas 20); una variante es esa tela en un color (unas 200) y es el producto que se muestra en las tarjetas.

**¿Por qué `negocio` va aparte?** El SQL lo escribe el modelo. El usuario `sql_lector` solo puede leer este esquema: aunque alguien engañe al modelo, la base no le deja ver las conversaciones ni nada más.

**¿Por qué `diccionario_datos`?** Si mañana crecen las tablas, no hace falta mandar todo el esquema en el prompt. Ante cada pregunta solo se recuperan las tablas, columnas y ejemplos relevantes. Así el costo y la precisión no empeoran a medida que la base crece.

**Usuarios de la base:**

| Usuario      | Lo usa                                  | Acceso                                                              |
| ------------ | --------------------------------------- | ------------------------------------------------------------------- |
| `admin`      | Inicialización (una vez)                | Usuario maestro de RDS: crea la base, los esquemas y los usuarios   |
| `carga`      | Tareas temporales (carga, backup, restore) | Dueño de los cuatro esquemas                                     |
| `app`        | La API                                  | Lee `negocio`, `rag` y `diccionario_datos`; lee y escribe `chat`    |
| `sql_lector` | El nodo Text-to-SQL                     | Solo `SELECT` en `negocio`, sesión de solo lectura y 3 s de tiempo máximo |

El frontend no tiene usuario: nunca se conecta a la base, todo lo pide a la API.

---

## 5. ¿Cómo funciona una consulta?

```mermaid
flowchart TD
    U["Usuario"] --> API["FastAPI · POST /chat"]
    API --> R{"Router<br/>clasifica la intención"}

    R -->|consulta de datos| E["Recuperar tablas y ejemplos<br/>(diccionario_datos)"]
    E --> G["Generar SQL"]
    G --> V{"Validar SQL"}
    V -->|inválido · máx. 2 intentos| G
    V -->|válido| X["Ejecutar en negocio<br/>usuario sql_lector"]

    R -->|recomendación| H["Búsqueda híbrida<br/>filtros + pgvector (rag)"]

    R -->|cotización o fuera de alcance| W["Derivar a WhatsApp"]

    X --> RES["Generar respuesta"]
    H --> RES
    RES --> API
    W --> API
```

| Intención         | Ejemplo                          | Camino                                                       |
| ----------------- | -------------------------------- | ------------------------------------------------------------ |
| Consulta de datos | "¿Qué telas rojas tienen?"       | Text-to-SQL sobre `negocio`, con apoyo de `diccionario_datos` |
| Recomendación     | "Algo para un sofá, tengo gatos" | Búsqueda híbrida: filtros + similitud en `rag`               |
| Asesor            | "Cotización por 200 metros"      | Enlace a WhatsApp                                            |

**Tiempo de respuesta:** desde el primer segundo el usuario ve el avance ("Entendiendo tu consulta…", "Buscando telas…") gracias al streaming de FastAPI y los eventos de LangGraph. Las consultas simples responden rápido; una compleja puede tardar más, pero el usuario ve que está trabajando. La calidad del router es clave, por eso se usa un modelo pequeño y rápido para clasificar y uno más capaz solo para generar SQL y redactar.

**Controles del Text-to-SQL:** usuario `sql_lector` (solo lectura y solo sobre `negocio`), validación para aceptar solo SELECT sobre `negocio`, LIMIT obligatorio, tiempo máximo por consulta y como máximo 2 reintentos.

---

## 6. Frontend, comunicación y componentes de la respuesta

**Comunicación:** el frontend envía la pregunta con `POST /chat` y la API responde con **SSE (Server-Sent Events)**: un flujo de eventos que llega mientras se genera la respuesta. Se eligió SSE en lugar de WebSocket porque cada respuesta empieza con una pregunta del usuario; no hace falta un canal abierto en ambos sentidos. SSE es HTTP normal y pasa por el ALB sin configuración extra.

**Protocolo:** el backend usa el **UI Message Stream Protocol del AI SDK** (SSE con la cabecera `x-vercel-ai-ui-message-stream: v1`). Así el frontend lee la respuesta con `useChat` sin código propio de parseo.

| Evento (`type`)                                                               | Para qué                                                                                     |
| ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `start` / `finish` / `[DONE]`                                                 | Inicio y fin del mensaje                                                                     |
| `text-start` → `text-delta` → `text-end`                                      | El texto en Markdown, llegando por partes                                                    |
| `data-status` (transitorio)                                                   | El avance desde el primer segundo ("Consultando el catálogo…"). Se muestra pero no se guarda |
| `data-product_cards`, `data-comparison_table`, `data-actions`, `data-contact` | Componentes propios: tarjetas, tablas y botones                                              |

**Ejemplo del flujo:**

```
data: {"type":"start","messageId":"msg_57"}
data: {"type":"data-status","data":{"label":"Consultando el catálogo…"},"transient":true}
data: {"type":"text-start","id":"t1"}
data: {"type":"text-delta","id":"t1","delta":"Encontré **3 telas rojas** ideales para tapicería:"}
data: {"type":"text-end","id":"t1"}
data: {"type":"data-product_cards","id":"c1","data":{"items":[{"id":4,"name":"Chenille Rubí","image_url":"https://…"}]}}
data: {"type":"data-actions","id":"a1","data":{"buttons":[{"label":"Comparar","prompt":"Compara las 3 telas"},{"label":"Hablar con un asesor","url":"https://wa.me/…"}]}}
data: {"type":"finish"}
data: [DONE]
```

**El mensaje como lista ordenada de partes:** `useChat` arma el arreglo `message.parts` en el orden en que llegan los eventos, y ese mismo formato se guarda en `chat.mensajes.partes` (JSONB):

```json
{
  "role": "assistant",
  "parts": [
    { "type": "text", "text": "Encontré **3 telas rojas** ideales para tapicería:" },
    {
      "type": "data-product_cards",
      "data": { "items": [{ "id": 4, "name": "Chenille Rubí", "image_url": "https://…" }] }
    },
    { "type": "data-actions", "data": { "buttons": [{ "label": "Comparar", "prompt": "Compara las 3 telas" }] } }
  ]
}
```

El frontend dibuja cada parte según su tipo: `text` con Streamdown, `data-product_cards` con `ProductCards`, `data-actions` con `ActionButtons`, etc. Para cargar el historial, `GET /conversations/1/messages` devuelve los mensajes en este mismo formato y se pasan a `useChat` como mensajes iniciales.

**¿Quién decide qué componente se muestra?**

- **El router no dibuja nada:** solo decide el camino (consulta de datos, recomendación, contacto).
- **Los datos vienen de los nodos:** el nodo SQL o el de búsqueda devuelven las telas encontradas. Así las tarjetas siempre muestran productos reales.
- **El modelo de respuesta elige cómo presentarlos** con herramientas de interfaz: `show_product_cards(ids)`, `show_comparison_table(ids)`, `show_actions(buttons)` y `show_contact_button(reason)`. Antes de enviarlas, la API verifica que los ids existan entre los resultados recuperados.
- **Contacto con un asesor o gerente:** si el usuario lo pide, el router lo clasifica como _contacto_ y ese nodo devuelve un botón de WhatsApp con un mensaje ya escrito que resume la consulta.
- **Botones:** si tienen `prompt`, envían un nuevo mensaje que vuelve a pasar por el router; si tienen `url`, abren el enlace.

**Librerías del frontend:**

| Para qué                                | Librería                                                                      |
| --------------------------------------- | ----------------------------------------------------------------------------- |
| Estado del chat y lectura del streaming | AI SDK v7 (`ai` + `@ai-sdk/react`, hook `useChat` con `DefaultChatTransport`) |
| Markdown mientras llega                 | Streamdown                                                                    |
| Componentes                             | Propios: `ProductCards`, `ComparisonTable`, `ActionButtons`, `ContactButton`  |

**CORS:** FastAPI solo acepta peticiones desde el dominio de CloudFront.

---

## 7. Historial y memoria

- **Un único historial por ahora:** como aún no hay usuarios, todo se guarda en la conversación `id = 1` con `usuario_id = 1`. Las columnas `usuario_id` y `conversacion_id` ya existen para separar chats y usuarios en el futuro sin cambiar el diseño.
- **El usuario solo envía su mensaje:** la API guarda el mensaje del usuario y la respuesta completa (con sus partes) en `chat.mensajes`. El rol se guarda como `usuario` o `asistente` y la API lo traduce a `user` o `assistant` para el AI SDK.
- **Métricas de cada respuesta:** por cada mensaje del asistente se guarda una fila en `chat.ejecuciones` (intención, SQL generado, telas mostradas, derivación a WhatsApp, latencia, tokens y costo). De ahí salen los indicadores, la tabla de pruebas y el consumo de OpenAI del informe.
- **Memoria del agente:** LangGraph guarda el estado de la conversación en PostgreSQL con su checkpointer (`langgraph-checkpoint-postgres`), cuyas tablas viven en el esquema `chat`, usando `thread_id = 1`. Así entiende referencias como "compáralas" o "¿y en azul?".
- **Control de costo:** como todo queda en un solo historial, al modelo solo se le envían los últimos mensajes (por ejemplo, los 10 más recientes), no el historial completo.
- **Endpoints:** `POST /chat` (mensaje → SSE) y `GET /conversations/1/messages` (cargar el historial al abrir la página).

---

## 8. Arquitectura en AWS

```mermaid
flowchart LR
    U["Usuario<br/>web / celular"] -->|HTTPS| CF["CloudFront"]
    CF --> S3["S3<br/>frontend Next.js + imágenes"]

    subgraph VPC["VPC Romantex"]
        subgraph PUB["Subred pública"]
            ALB["Application Load Balancer"]
            ECS["Tarea Fargate<br/>FastAPI + LangGraph"]
        end
        subgraph PRIV["Subred privada"]
            RDS[("RDS PostgreSQL + pgvector<br/>negocio · rag · diccionario_datos · chat")]
        end
    end

    U -->|HTTPS · POST /chat · SSE| ALB
    ALB --> ECS
    ECS -->|5432| RDS
    ECS -->|HTTPS| OAI["OpenAI API"]

    ECR["ECR<br/>imagen Docker"] -.-> ECS
    SSM["SSM Parameter Store<br/>credenciales"] -.-> ECS
    ECS -.->|métricas y logs| CW["CloudWatch"]

    U -.->|enlace| WA["WhatsApp asesor"]
```

**Seguridad:**

| Elemento      | Regla                                                                           |
| ------------- | ------------------------------------------------------------------------------- |
| ALB           | Acepta HTTPS (443) desde internet; el puerto 80 redirige a 443                  |
| Tarea Fargate | Solo acepta tráfico del ALB                                                     |
| RDS           | Solo acepta conexiones de la tarea en el puerto 5432; sin acceso público        |
| Credenciales  | En SSM Parameter Store, leídas por la tarea con un rol IAM de mínimo privilegio |
| Usuarios de la base | Uno por función (`admin`, `carga`, `app`, `sql_lector`), cada uno con acceso solo a sus esquemas |

---

## 9. Región y recursos

**Región: US East (Ohio), `us-east-2`.**

| Región                         | ¿Por qué no se eligió?                                                                                                                     |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ |
| us-east-1 (N. Virginia)        | Mismo precio, pero es la región más usada del mundo y la que más incidentes ha tenido                                                      |
| sa-east-1 (São Paulo)          | Está en Sudamérica, pero suele ser más cara y desde Lima el tráfico no siempre va directo                                                  |
| Chile (Santiago)               | Es la más cercana, pero se abrió en noviembre de 2026 solo para clientes seleccionados; aún no está disponible para todos                  |
| **us-east-2 (Ohio) – elegida** | Precios bajos, tiene todos los servicios del proyecto y OpenAI también está en EE. UU., lo que reduce la latencia entre la API y el modelo |

**Recursos:**

| Recurso       | Configuración                                     | Justificación                                                                                |
| ------------- | ------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Tarea Fargate | 0.5 vCPU, 1 GB, ARM64 (Graviton)                  | La API pasa la mayor parte del tiempo esperando a OpenAI y a la base; Graviton es más barato |
| Escalado      | Mínimo 1, máximo 3 tareas; escala con CPU > 70 %  | Demuestra el auto scaling sin riesgo de consumir créditos                                    |
| RDS           | db.t4g.micro, PostgreSQL, 20 GB SSD gp3, una zona | Incluida en el plan gratuito; suficiente para el prototipo                                   |

**Modelos de OpenAI:**

| Tarea              | Pruebas                     | Presentación                                                            |
| ------------------ | --------------------------- | ----------------------------------------------------------------------- |
| Router             | `gpt-6-luna` o `gpt-5-nano` | `gpt-6-luna`                                                            |
| Generar SQL        | `gpt-6-luna`                | Un modelo superior (por ejemplo `gpt-6.1-terra`) si mejora la precisión |
| Redactar respuesta | `gpt-6-luna` o `gpt-5-nano` | Un modelo superior para mejor redacción                                 |
| Embeddings         | `text-embedding-3-small`    | `text-embedding-3-small` (no se cambia, para no regenerar los vectores) |

- Se usa el **esfuerzo de razonamiento más bajo** para reducir costo y latencia.
- El nombre de cada modelo está en **SSM Parameter Store** (`ROUTER_MODEL`, `SQL_MODEL`, `ANSWER_MODEL`): para la presentación se cambia el parámetro y se reinicia la tarea, sin reconstruir la imagen.

---

## 10. Contenedores y despliegue

**Backend:** código Python → Dockerfile → `docker build` → imagen → `docker push` a ECR → ECS Express Mode crea el servicio, el ALB y la URL de la API.

**Frontend:** Next.js con `output: 'export'` → `npm run build` → carpeta `/out` → se sube a S3 → se publica con CloudFront.

**Scripts de despliegue:**

| Parte             | Qué incluye                                                          | ¿Se elimina después de usar? |
| ----------------- | -------------------------------------------------------------------- | ---------------------------- |
| Base (permanente) | VPC, ECR, S3 + CloudFront, bucket S3 de respaldos, parámetros en SSM | No: casi no consume          |
| App (temporal)    | ECS Express (ALB + Fargate) y RDS                                    | Sí                           |

- **`up.sh`**: crea la app con CloudFormation y espera a RDS. Si existe un respaldo en S3, ejecuta `restore.sh`; si no, crea los esquemas y los usuarios, carga el CSV y las imágenes, genera los embeddings y ejecuta `setup()` del checkpointer con el usuario `carga`. Al final muestra la URL.
- **`backup.sh`**: lanza una tarea temporal de ECS dentro de la VPC que ejecuta `pg_dump` y sube el respaldo a S3 con dos nombres: `latest.dump` (el que se restaura) y `backup-AAAAMMDD-HHMM.dump` (historial). Luego descarga automáticamente una copia a la carpeta local `backups/`.
- **`restore.sh`**: lanza una tarea temporal que descarga el respaldo de S3 y lo carga con `pg_restore`.
- **`down.sh`**: ejecuta `backup.sh` y, solo si el respaldo terminó bien, elimina la app completa.
- **`check.sh`**: lista los recursos con la etiqueta `project=romantex` que sigan existiendo.

**¿Por qué el respaldo se hace desde una tarea de ECS y no desde la computadora local?** RDS está en la subred privada y no acepta conexiones desde internet. La tarea temporal corre dentro de la VPC, hace el respaldo, lo sube a S3 y se apaga sola. Desde S3 se puede descargar una copia local con `aws s3 cp`.

**¿Dónde queda el respaldo?** En los dos lugares. **S3 es la copia principal**: de ahí lee `restore.sh`. **La copia local es de seguridad adicional**, por si se borra el bucket o se quiere revisar la base en la computadora. En S3 se conservan solo los últimos 5 respaldos con historial (regla de ciclo de vida).

**Ventaja:** al volver a levantar todo se recupera el estado exacto (datos, embeddings e historial del chat), sin volver a pagar embeddings ni repetir la carga.

Además se configura una alerta en AWS Budgets por si algo queda encendido.

**Ventajas de los contenedores frente a una implementación tradicional:** entorno idéntico en desarrollo y producción, despliegue en minutos, menor consumo de recursos, escalado con copias de la misma imagen y posibilidad de volver a la versión anterior si algo falla.

---

## 11. Operación

**Monitoreo (CloudWatch):** CPU y memoria de la tarea, errores del ALB, conexiones a RDS y logs de la API.

**Escalabilidad:**

| Estrategia          | Cómo se aplica                                                                            |
| ------------------- | ----------------------------------------------------------------------------------------- |
| Escalado horizontal | ECS añade tareas cuando sube la demanda                                                   |
| Balanceo de carga   | El ALB reparte las consultas entre tareas                                                 |
| Caché               | Respuestas a preguntas frecuentes guardadas para no repetir búsqueda ni llamada al modelo |
| Historial acotado   | Solo los últimos mensajes se envían al modelo                                             |
| CDN                 | CloudFront entrega el frontend y las imágenes con menor latencia                          |
| Escalado vertical   | Más CPU o memoria para la tarea, o una clase mayor de RDS si la base crece                |
| Control de costos   | Máximo de tareas, scripts para apagar todo y alerta de presupuesto                        |

**Tolerancia a fallos:** si una tarea falla, ECS la reemplaza; si OpenAI no responde, se reintenta y se ofrece WhatsApp; si el SQL generado falla, se corrige con un reintento controlado; si una nueva versión falla, se vuelve a la imagen anterior; si se pierde la base, se restaura desde el último respaldo en S3 (en producción se usaría además RDS Multi-AZ y respaldos automáticos de RDS).

**Costos:** la cuenta está en el plan gratuito de AWS (créditos por 6 meses). Mientras no se cambie a un plan pago, el uso se descuenta de los créditos y no se cobra a la tarjeta. OpenAI se paga aparte con saldo prepagado.

---

## 12. Planificación

| Paso | Actividad                   | Entregable                                                                                                                   |
| ---- | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| 0    | Entorno local               | `docker compose` con la API y PostgreSQL + pgvector (imagen `pgvector/pgvector`) para desarrollar sin gastar créditos de AWS |
| 1    | Base de datos               | Esquemas `negocio`, `rag`, `diccionario_datos` y `chat`, usuarios, catálogo de demostración con imágenes y embeddings      |
| 2    | Frontend                    | Chat con streaming (SSE), Markdown con Streamdown, tarjetas, tablas, botones y estados de avance                             |
| 3    | API con FastAPI + LangGraph | Router, Text-to-SQL, búsqueda híbrida, herramientas de interfaz, memoria y respuesta en streaming                            |
| 4    | Despliegue en AWS           | Scripts de despliegue, respaldo y restauración, y prototipo listo para validar                                               |

**Indicadores:** consultas resueltas, búsquedas que llegan a una tela, comparaciones terminadas y derivaciones a WhatsApp.

---

## 13. Requisitos técnicos a cumplir

Detalles que deben respetarse al implementar para que todo funcione y no genere costos inesperados:

**Base de datos y respaldos**

- [ ] Fijar la **versión mayor de PostgreSQL** de RDS en la plantilla de CloudFormation (por ejemplo, 17) para que no cambie entre despliegues.
- [ ] Instalar en la imagen de respaldo el **cliente de PostgreSQL de la misma versión mayor que RDS o superior**; `pg_dump` falla si es más antiguo que el servidor.
- [ ] Usar formato personalizado (`pg_dump -Fc`) para que `pg_restore` pueda restaurar todo, incluida la extensión `vector`.
- [ ] `down.sh` **solo elimina la infraestructura si el respaldo terminó bien** y el archivo existe en S3.
- [ ] Agregar `backups/` al `.gitignore`: contiene datos e historial y no debe subirse al repositorio.
- [ ] Usuario **`sql_lector`** para el Text-to-SQL: solo `SELECT` en `negocio`, `default_transaction_read_only = on` y `statement_timeout = 3s`.
- [ ] Una contraseña por usuario en SSM (`/romantex/db/admin`, `/carga`, `/app`, `/sql_lector`); cada tarea solo lee las suyas.
- [ ] `setup()` del checkpointer lo ejecuta `carga` en la inicialización; el usuario `app` no puede crear tablas.
- [ ] Quitar los permisos del esquema `public` a `PUBLIC`.

**Infraestructura y costos**

- [ ] Construir la imagen para **ARM64** desde Linux con Intel: activar la emulación una vez (`docker run --privileged --rm tonistiigi/binfmt --install arm64`) y construir con `docker buildx build --platform linux/arm64`. Si la compilación es muy lenta, cambiar la tarea a x86_64 con un parámetro de la plantilla.
- [ ] **URL de la API dinámica:** `up.sh` escribe la URL del nuevo ALB en `config.json` dentro del bucket del frontend e invalida la caché de CloudFront; el frontend lee ese archivo al cargar. No se usan IP estáticas (cobran por hora y el ALB no las admite).
- [ ] **Bucket de S3 privado:** solo CloudFront lo lee mediante Origin Access Control (OAC).
- [ ] **Retención de logs de CloudWatch en 7 días.**
- [ ] Verificar el **tipo de cuenta** (AWS Settings → Project). Si es la modalidad nueva, confirmar que CloudWatch Logs funcione en Ohio para los logs de ECS.
- [ ] Verificar que la presentación sea **antes del vencimiento del plan gratuito** (6 meses desde la creación de la cuenta).
- [ ] Etiquetar todos los recursos con `project=romantex` para que `check.sh` los encuentre.
- [ ] **No crear NAT Gateway.** La tarea va en la subred pública con IP pública y grupo de seguridad que solo acepta tráfico del ALB.
- [ ] Configurar una **alerta en AWS Budgets** (por ejemplo, al consumir $10 de créditos).
- [ ] No cambiar la cuenta a **plan pago**.

**API y agente**

- [ ] **CORS** en FastAPI solo para el dominio de CloudFront.
- [ ] **Límite de gasto mensual** en el proyecto de OpenAI.
- [ ] Respuesta de `POST /chat` con la cabecera `x-vercel-ai-ui-message-stream: v1` y el formato del UI Message Stream Protocol.
- [ ] En `useChat`, configurar `prepareSendMessagesRequest` para enviar **solo el último mensaje** (el historial ya lo tiene el backend).
- [ ] **Fijar la versión del AI SDK (v7)** en `package.json`; el formato del protocolo cambia entre versiones mayores.
- [ ] La URL de la API para `DefaultChatTransport` se toma de `config.json`.
- [ ] Intención **fuera de tema / no permitido** en el router: responde amablemente sin llamar a los demás nodos. Es la primera barrera contra prompt injection; las otras son el rol de solo lectura y la validación del SQL.
- [ ] **Caché de preguntas frecuentes en memoria** dentro de la tarea, con expiración de 1 hora.
- [ ] Nombres de los modelos en **SSM Parameter Store**, no en el código.
- [ ] **Esfuerzo de razonamiento mínimo** en los modelos para reducir costo y latencia.
- [ ] **No cambiar el modelo de embeddings** (`text-embedding-3-small`) después de la carga inicial; si se cambia, hay que regenerar todos los vectores.
- [ ] Enviar al modelo solo los **últimos mensajes** del historial (por ejemplo, 10).
- [ ] Validar el SQL generado: solo SELECT, solo el esquema `negocio`, `LIMIT` obligatorio y `statement_timeout`.
- [ ] Validar que los ids de las herramientas de interfaz existan en los resultados recuperados antes de enviarlos al frontend.

---

## 14. Repositorio y catálogo de demostración

**Repositorio:** el sistema vive en `project/app/`, un solo repositorio con una carpeta por parte. Cada carpeta tiene su propio `openspec/`, así los cambios de cada parte no se mezclan.

| Carpeta     | Qué contiene                                                                                   |
| ----------- | ---------------------------------------------------------------------------------------------- |
| `backend/`  | FastAPI + LangGraph, Dockerfile y la carga de la base. Es el dueño del contrato de las partes del mensaje (`data-product_cards`, etc.). |
| `frontend/` | Next.js con exportación estática, AI SDK y Streamdown. Usa los tokens del sistema de diseño del proyecto. |
| `infra/`    | Plantillas de CloudFormation, scripts `up.sh`, `down.sh`, `backup.sh`, `restore.sh`, `check.sh` y el `docker compose` local. |
| `data/`     | El script que genera el catálogo de demostración: CSV, fichas en PDF e imágenes.               |

**Catálogo de demostración:**

- Unas 20 telas con propiedades técnicas coherentes (composición, gramaje, ancho, Martindale, solidez a la luz, usos, cuidado) y unas 200 variantes por color.
- **Imágenes:** una foto base por tela, descargada de Pexels con su autor, URL y licencia. El color de cada variante se genera por código a partir de su `hex`, para que la imagen coincida siempre con el dato. Cada variante hereda el crédito de su foto base, con la nota «color modificado».
- **Dos tamaños en WebP**, sin metadatos: miniatura cuadrada de 400 × 400 (calidad 75, para las tarjetas del chat) y normal de 1200 px en el lado mayor (calidad 80, para el detalle). Se sirven desde S3 + CloudFront.
- La API key de Pexels se lee de una variable de entorno y no se sube al repositorio.
- El informe aclara que el catálogo es de demostración y no son datos oficiales de Romantex.

---

## 15. Pendiente por definir

- **Medir la latencia desde Lima** a las regiones comparadas, para la tabla del informe.
- **Modelo final para la presentación** en SQL y respuesta, según los resultados de las pruebas.
