# Informe Final: Asistente web conversacional con RAG desplegado en AWS para ROMANTEX S.A.C.

**Preliminares:** carátula, resumen ejecutivo, índice general, índice de figuras y tablas.

---

## CAP: 1 – Contexto de la empresa y problemática

**1.1 Datos generales de ROMANTEX S.A.C.**
- Tabla con razón social, rubro, tamaño y productos principales.

**1.2 Misión y visión**
- Texto breve de la empresa.

**1.3 Análisis FODA**
- Matriz FODA simple de la empresa, sin cruces.

**1.4 Diagrama de la problemática**
- Ishikawa con las causas de por qué al cliente le cuesta encontrar y comparar telas.
- **Diagrama:** espina de pescado con el problema en la cabeza ("Dificultad del cliente para elegir la tela adecuada") y 4 o 5 espinas: Información (fichas dispersas, términos técnicos), Proceso (depende del asesor), Tecnología (sin búsqueda inteligente), Cliente (no conoce los términos técnicos), Tiempo (respuesta lenta por WhatsApp).

**1.5 Problemática central**
- Un párrafo que resume el problema principal.

**1.6 Objetivos y alcance**
- Objetivo general, objetivos específicos y límites del prototipo (catálogo de demostración con unas 20 telas con su ficha técnica y unas 200 variantes por color, que no son datos oficiales de la empresa; no reemplaza al asesor; respuesta con estados de avance visibles desde el primer segundo).

---

## CAP: 2 – Propuesta de solución

**2.1 Descripción del asistente con RAG**
- Qué hace el asistente, cómo un router clasifica la intención del usuario para decidir si consulta datos exactos (SQL), busca por significado (vectorial) o deriva a un asesor, y cómo la respuesta llega al frontend en streaming (SSE) como una lista ordenada de partes: texto en Markdown, tarjetas, tablas y botones.
- **Diagrama:** grafo de LangGraph: Pregunta → Router → [Consulta de datos: recuperar diccionario → generar SQL → validar → ejecutar] / [Recomendación: búsqueda híbrida] / [Asesor: WhatsApp] → Generar respuesta → Usuario.

**2.2 Diseño de la base de datos**
- Párrafo y tabla de los cuatro esquemas de RDS PostgreSQL + pgvector (`negocio`, `rag`, `diccionario_datos` y `chat`): qué pregunta responde cada uno y por qué existe por separado.
- **Diagrama general (primero):** (a) relaciones entre las tablas de los cuatro esquemas; (b) qué esquema usa cada camino del router.
- **Diagramas por esquema (después):** `negocio`, `rag`, `diccionario_datos` y `chat` (las tablas del checkpointer en gris, gestionadas por LangGraph), cada uno con 2 o 3 líneas sobre sus tablas.
- Tabla de cardinalidades (1:1, 1:N y N:M) con cómo se implementa cada relación y por qué.

**2.3 Modelos de servicio utilizados**
- Tabla que clasifica cada servicio como IaaS, PaaS o SaaS: ECS Fargate, RDS, S3, CloudFront, OpenAI.
- **Diagrama (opcional):** tres columnas IaaS / PaaS / SaaS con el servicio del proyecto dentro de cada una.

**2.4 Servicios y herramientas**
- Tabla con cada servicio o herramienta, para qué se usa y la alternativa descartada: Next.js, AI SDK, Streamdown, FastAPI, LangChain, LangGraph, modelos de OpenAI, ECS Express Mode, RDS PostgreSQL + pgvector, S3 + CloudFront, SSM Parameter Store, CloudFormation. Incluye SSE (UI Message Stream Protocol del AI SDK) frente a WebSocket y la estrategia de modelos (económicos para pruebas, uno superior para la presentación).

**2.5 Planificación de la solución**
- Los 4 pasos con su entregable y los indicadores para medir si funciona (consultas resueltas, búsquedas que llegan a una tela, comparaciones, derivaciones a WhatsApp), medidos con la tabla `chat.ejecuciones`.

**2.6 Cambios respecto al planteamiento inicial**
- Tabla "Antes | Ahora | Motivo" que explica cada cambio frente a lo presentado en entregas anteriores: App Runner → ECS Express Mode, Nginx/Vercel → S3 + CloudFront, índice vectorial separado → RDS con pgvector, API en subred privada → subred pública protegida, Secrets Manager → Parameter Store, despliegue manual → scripts.

---

## CAP: 3 – Centro de datos e infraestructura física

**3.1 Región y centro de datos elegido**
- Región elegida: **US East (Ohio), us-east-2**. Tabla comparativa con us-east-1 (N. Virginia), sa-east-1 (São Paulo) y la nueva región de Chile (latencia medida desde Lima, costo, servicios disponibles, disponibilidad general) explicando por qué no se eligió cada una.
- **Diagrama:** cajas anidadas. Por fuera "Región AWS (la elegida)", dentro 2 o 3 cajas "Zona de Disponibilidad A/B/C" y dentro de cada una 1 o 2 cuadritos "Centro de datos". Una flecha desde "Usuario en Lima" hacia la región con la latencia aproximada.

**3.2 Servidores y procesadores**
- Tabla con los recursos asignados: tarea Fargate de 0.5 vCPU y 1 GB en ARM64 (Graviton), RDS db.t4g.micro (Graviton), y la virtualización de AWS (Nitro). Justificación del tamaño: la API espera más de lo que procesa.
- **Diagrama (opcional):** capas apiladas: Servidor físico → Hypervisor Nitro → MicroVM de Fargate → Contenedor de la API.

**3.3 Almacenamiento**
- Tabla con dónde se guarda cada cosa: RDS en disco SSD gp3 de 20 GB con los esquemas `negocio`, `rag`, `diccionario_datos` y `chat` (su diseño está en el 2.2); S3 con el frontend, las imágenes y los PDF; ECR con la imagen Docker. Incluye la equivalencia con HDD/SSD/NAS/SAN/RAID vistos en clase.

**3.4 Red, energía y climatización**
- Puntos sobre redundancia de red, UPS, generadores, refrigeración con pasillo frío/caliente y cómo AWS los gestiona.
- **Diagrama (opcional):** cadena de respaldo eléctrico: Red eléctrica → UPS → Generador → Servidores.

**3.5 Responsabilidad compartida y precauciones**
- Qué cuida AWS y qué cuida Romantex, y los riesgos al elegir la región (latencia, costos de transferencia, Ley 29733).
- **Diagrama:** dos bloques apilados. Arriba "Romantex: código, datos, IAM, credenciales, configuración" y abajo "AWS: centro de datos, hardware, red física, energía, virtualización".

---

## CAP: 4 – Arquitectura y contenedores

**4.1 Diagrama de arquitectura**
- Diagrama completo del sistema y la tabla de comunicación origen → destino.
- **Diagrama (el principal del informe):**
  - Usuario → HTTPS → **CloudFront** → **S3** (frontend Next.js e imágenes).
  - Usuario → HTTPS → **ALB** (subred pública) → **Tarea Fargate** con FastAPI + LangGraph (subred pública, solo acepta tráfico del ALB).
  - Tarea Fargate → puerto 5432 → **RDS PostgreSQL + pgvector** (subred privada).
  - Tarea Fargate → HTTPS → **OpenAI**.
  - **ECR**, **SSM Parameter Store** y **CloudWatch** al costado, conectados a la tarea.
  - Usuario → enlace punteado → **WhatsApp asesor**.

**4.2 Seguridad**
- Tabla con grupos de seguridad (ALB ← internet en 443; tarea ← solo ALB; RDS ← solo la tarea en 5432), IAM con mínimo privilegio, credenciales en SSM Parameter Store (una por usuario de la base) y controles del Text-to-SQL (solo SELECT, solo `negocio`, LIMIT, timeout).
- Usuarios de la base de datos (`admin`, `carga`, `app` y `sql_lector`): qué componente usa cada uno, que el frontend no tiene acceso a la base, y matriz de permisos por esquema.
- **Diagrama:** accesos a la base: componentes → usuarios de la base → esquemas, con el permiso en cada línea.
- Tabla de defensa en capas: red, credencial, usuario, sesión y código.

**4.3 Contenedores y orquestación**
- Uso de un solo contenedor para la API, tabla de ventajas frente a la implementación tradicional y por qué ECS Express Mode.
- **Diagrama:** pipeline horizontal: Código Python → Dockerfile → `docker build` → Imagen → `docker push` → ECR → ECS Express Mode → tareas Fargate detrás del ALB.

**4.4 Patrones y buenas prácticas**
- Tabla con cada patrón y dónde se aplica: balanceador de carga, API sin estado, router de intención, recuperación de esquema (diccionario de datos), reintento controlado, herramientas de interfaz del agente (tarjetas, tablas, botones), respuesta en streaming con SSE, memoria de conversación con checkpointer en PostgreSQL, caché de preguntas frecuentes, CDN, configuración externa en SSM e Infraestructura como Código.

---

## CAP: 5 – Monitoreo, escalabilidad y disponibilidad

**5.1 Monitoreo con CloudWatch**
- Tabla con las métricas y logs que se revisan (CPU y memoria de la tarea, errores 5xx del ALB, conexiones a RDS, logs de la API), más una captura del panel.
- **Diagrama:** ciclo: ECS/ALB/RDS generan métricas → CloudWatch las recolecta → alarma por errores o CPU alta → notificación → el equipo revisa.

**5.2 Escalabilidad y planificación de recursos**
- Estrategias de escalado (auto scaling de tareas en ECS por CPU al 70 %, mínimo 1 y máximo 3 tareas; aumento de la clase de RDS), estimación de costo con AWS Pricing Calculator, uso de créditos del plan gratuito y consumo estimado de OpenAI.
- **Diagrama:** antes/después. Izquierda: "Carga normal" con 1 tarea. Derecha: "Carga alta" con 3 tareas detrás del ALB, y una flecha de "auto scaling" entre ambos lados.

**5.3 Tolerancia a fallos y resiliencia**
- Tabla con componente, posible falla y mitigación (tarea caída → ECS la reemplaza; OpenAI no responde → reintento y derivación a WhatsApp; SQL inválido → reintento controlado; error en la nueva versión → volver a la imagen anterior; pérdida de la base → se restaura desde el último respaldo en S3 con `restore.sh`).
- **Diagrama (opcional):** dos tareas en zonas distintas, una con una X roja y el ALB enviando el tráfico a la otra.

**5.4 Relación integral**
- Cómo se conectan los temas del curso dentro del proyecto.
- **Diagrama:** cadena entre Contenedores, Nube AWS, Orquestación, Monitoreo, Escalabilidad y Planificación de recursos.

---

## CAP: 6 – Despliegue y resultados

**6.1 Proceso de despliegue**
- Despliegue automatizado con CloudFormation y AWS CLI mediante los scripts `up.sh`, `down.sh`, `backup.sh`, `restore.sh` y `check.sh`, con capturas de cada etapa.
- **Diagrama:** dos carriles.
  - Base (permanente): VPC, ECR, S3 + CloudFront, bucket S3 de respaldos, parámetros en SSM.
  - App (se levanta y se tumba): `up.sh` → RDS + ECS Express → restaura el respaldo de S3 (o carga inicial si no hay) → URL de la API; `down.sh` → `backup.sh` (pg_dump → S3) → elimina todo; `check.sh` → confirma que no quedó nada.

**6.2 Pruebas y resultados**
- Tabla de pruebas por intención (pregunta, camino esperado, respuesta esperada, resultado) y capturas del asistente funcionando.

**6.3 Conclusiones y recomendaciones**
- Conclusiones ligadas a cada objetivo específico, lecciones aprendidas y mejoras a futuro (ampliar el catálogo de fichas, usuarios y conversaciones separadas, integración directa con WhatsApp, RDS Multi-AZ y API en subred privada con NAT para producción).

---

## Referencias
- En formato APA 7.

## Anexos
- **A:** enlace al proyecto desplegado y al repositorio, o archivo comprimido.
- **B:** Dockerfile, `next.config.js`, plantillas de CloudFormation y scripts `up.sh`, `down.sh`, `backup.sh`, `restore.sh` y `check.sh`.
- **C:** ejemplo de ficha técnica y del CSV de carga, aclaración de que el catálogo es de demostración, y créditos de las imágenes (autor, fuente y licencia).
- **D:** capturas de la consola AWS (ECR, ECS, RDS, S3, CloudFront, CloudWatch).
- **E:** detalle de la estimación de costos y consumo de créditos.

---

> **Diagramas obligatorios:** 1.4, 2.1, 2.2 (general y por esquema), 3.1, 3.5, 4.1, 4.2, 4.3, 5.1, 5.2, 5.4 y 6.1. El 4.1 es el principal: los demás capítulos se apoyan en él. Los marcados como opcionales se agregan si un punto queda muy largo en texto.
>
> **Cómo se hacen:** cada diagrama tiene su propia plantilla HTML en `common/html/`, con el sistema de diseño del proyecto (oscuro, grises y naranja para lo que se resalta), los iconos oficiales de AWS y los logos reales de cada marca.