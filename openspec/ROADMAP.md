# Ruta de cambios – Informe y sistema ROMANTEX

Proyecto: asistente web conversacional con RAG desplegado en AWS para ROMANTEX S.A.C.

- **Estructura del informe:** [`indice.md`](../indice.md)
- **Solución técnica:** [`solucion.md`](../solucion.md)
- **Base de datos:** [`db.md`](../db.md)
- **Referencia visual:** [`desing/1795981756444700781.png`](../desing/1795981756444700781.png)

Cada fila es un change de OpenSpec. Se proponen con `/opsx:propose <nombre>` en el orden de la tabla: un change solo depende de los anteriores.

---

## Visión general

```
 FASE 0  Preparar el repositorio del informe
         1 limpiar-pipeline-bi -> 2 design-system-nube -> 3a/3b plantillas -> 4 skills-fase-a -> 5 skills-fase-b
                                                                                    |
 FASE A  Correr las skills 00 a 08: capítulos 1 a 4 (lo diseñado)                  |
                                                                                    v
 PAUSA   Construir el sistema en project/app (un repo, openspec por carpeta)
         data -> infra local -> backend BD -> frontend -> backend API -> infra AWS
                                                                                    |
 FASE B  Correr 07/08-update si algo cambió, luego 09 a 11: capítulos 5 y 6,        v
         referencias, anexos A a E y el informe final
```

---

## Fase 0: changes de este repositorio (`openspec/` de INN)

| # | Change | Qué hace |
|---|---|---|
| 1 | `limpiar-pipeline-bi` | Retira el pipeline de Inteligencia de Negocios: skills 03 a 13 de BI, playbooks `common/01` a `common/12`, `common/structure/model1.md` (lo reemplaza `indice.md`), plantillas `bmc`, `pestel`, `arquitectura-bi` y `modelo-datos`, scripts de `_shared` de BI (`etl_*`, `dashboard_*`, `datagen`, `diagnostico`, reglas por paso) y las specs de BI. Conserva `citation-style`, `document-html`, `redaccion`, `projectcfg`, `runs`, `validate_run`, `html_tpl`, `visuales`, `redaccion.py` y `report.py`. Ajusta `revisor-redactor` (ya no es «informe de BI»), agrega contexto en español a `openspec/config.yaml` y deja `pipeline.json` vacío para la fase A. `data/` y `scripts/` solo se tocan si el usuario lo confirma. |
| 2 | `design-system-nube` | Rehace `02-design-system` y `common/02-design-system/` con el sistema oscuro de la referencia: fondo `#0E0E0F`, tarjetas `#1A1A1C`, bordes `#2A2A2D`, texto `#F2F2F2` / `#8A8A8F`, acento naranja-ámbar `#F59E0B`, verde y rojo de estado, radios de 16 a 20 px, chips tipo pastilla, sans geométrica. Oscuro por defecto y variante clara con el mismo naranja para el documento Word. Exporta los tokens en un formato que también lea el frontend (CSS variables y tema de Tailwind). Actualiza `common/html/DESIGN.md` y la plantilla `vista-previa`. |
| 3a | `plantillas-diagramas-base` | Base común de las plantillas: registro de iconos en `common/html/_build/src/iconos/` (AWS Architecture Icons oficiales e iconos de grupo; logos oficiales a color de OpenAI, WhatsApp, Docker, PostgreSQL, Python, FastAPI, Next.js, LangChain/LangGraph; ninguno se recolorea), componentes de diagrama (nodo con icono, grupo punteado, flecha, chip de etiqueta, tarjeta de tabla) y las plantillas de los capítulos 1 y 2 (ver catálogo). |
| 3b | `plantillas-diagramas-infra` | Plantillas de los capítulos 3 a 6 (ver catálogo), incluida `arquitectura-aws`, la principal. |
| 4 | `skills-fase-a` | Skills de los capítulos 1 a 4, cada una con su `-update` y su playbook en `common/<carpeta>/` (`guia.md` + `models/`). Actualiza `pipeline.json` con el nuevo índice. |
| 5 | `skills-fase-b` | Skills de los capítulos 5 y 6 y del informe final, con su `-update`. Se definen ahora y se ejecutan después de construir el sistema. |

### Mapa de skills

| Skill | Secciones | Diagramas | Fase |
|---|---|---|---|
| `00-init` | config del proyecto (empresa, equipo, curso, fechas) | — | A |
| `01-make-project-brief` | núcleo del proyecto desde `solucion.md` | — | A |
| `02-design-system` | tokens y DESIGN.md | `vista-previa` | A |
| `03-make-company-context` | 1.1 a 1.3 | `foda` | A |
| `04-make-problem-objectives` | 1.4 a 1.6 | `ishikawa` | A |
| `05-make-solution` | 2.1, 2.3 a 2.6 | `grafo-agente`, `modelos-servicio` | A |
| `06-make-database` | 2.2 | `bd-relaciones`, `bd-caminos`, `bd-esquema` (×4) | A |
| `07-make-datacenter` | 3.1 a 3.5 | `region-zonas`, `capas-virtualizacion`, `respaldo-energia`, `responsabilidad-compartida` | A |
| `08-make-architecture` | 4.1 a 4.4 | `arquitectura-aws`, `accesos-bd`, `pipeline-contenedores` | A |
| — | **PAUSA: construir el sistema** | — | — |
| `09-make-operations` | 5.1 a 5.4 | `ciclo-monitoreo`, `escalado-auto`, `failover`, `relacion-integral` | B |
| `10-make-deployment-results` | 6.1 a 6.3 | `despliegue-carriles` | B |
| `11-make-report` | preliminares, referencias APA 7, anexos A a E, ensamblado | — | B |

Se conserva `redaccion-academica` y el agente `revisor-redactor`.

---

## Catálogo de diagramas (`common/html/`)

**Cada diagrama tiene su propia plantilla HTML** con el sistema de diseño de `design-system-nube`. Cuando un diagrama se repite con otros datos (los cuatro esquemas), se usa la misma plantilla.

| Sección | Plantilla | Qué muestra | Iconos | Obligatorio | Change |
|---|---|---|---|---|---|
| — | `vista-previa` | Muestra del sistema de diseño en oscuro y claro | — | sí | 2 |
| 1.3 | `foda` | Matriz FODA de cuatro cuadros, sin cruces | — | sí | 3a |
| 1.4 | `ishikawa` | Espina de pescado con 4 o 5 categorías | — | sí | 3a |
| 2.1 | `grafo-agente` | Grafo de LangGraph: router y sus caminos | LangGraph, OpenAI, WhatsApp | sí | 3a |
| 2.2 | `bd-relaciones` | Diagrama general: tablas de los cuatro esquemas y sus relaciones | PostgreSQL | sí | 3a |
| 2.2 | `bd-caminos` | Qué esquema usa cada camino del router | PostgreSQL | sí | 3a |
| 2.2 | `bd-esquema` | Un esquema con sus tablas, columnas, PK/FK y cardinalidades (se usa 4 veces) | PostgreSQL | sí | 3a |
| 2.3 | `modelos-servicio` | Tres columnas IaaS / PaaS / SaaS con cada servicio | AWS, OpenAI | opcional | 3a |
| 3.1 | `region-zonas` | Región > zonas de disponibilidad > centros de datos, con la latencia desde Lima | grupos AWS | sí | 3b |
| 3.2 | `capas-virtualizacion` | Servidor físico → Nitro → MicroVM de Fargate → contenedor | AWS, Docker | opcional | 3b |
| 3.4 | `respaldo-energia` | Red eléctrica → UPS → generador → servidores | — | opcional | 3b |
| 3.5 | `responsabilidad-compartida` | Romantex arriba, AWS abajo | AWS | sí | 3b |
| 4.1 | `arquitectura-aws` | Diagrama principal del sistema, con posiciones fijas | AWS, OpenAI, WhatsApp | sí | 3b |
| 4.2 | `accesos-bd` | Componentes → usuarios de la base → esquemas, con el permiso en cada línea | AWS, PostgreSQL | sí | 3b |
| 4.3 | `pipeline-contenedores` | Código → Dockerfile → build → imagen → push → ECR → ECS → tareas | Python, Docker, AWS | sí | 3b |
| 5.1 | `ciclo-monitoreo` | ECS/ALB/RDS → CloudWatch → alarma → notificación → equipo | AWS | sí | 3b |
| 5.2 | `escalado-auto` | Antes/después: 1 tarea a 3 tareas detrás del ALB | AWS | sí | 3b |
| 5.3 | `failover` | Dos tareas en zonas distintas, una caída, el ALB envía a la otra | AWS | opcional | 3b |
| 5.4 | `relacion-integral` | Cadena: contenedores, nube, orquestación, monitoreo, escalabilidad, recursos | AWS | sí | 3b |
| 6.1 | `despliegue-carriles` | Carril base (permanente) y carril app (up/down/backup/restore/check) | AWS | sí | 3b |

Gráficas con datos, opcionales (se deciden en la fase B): `costos` (anexo E) e `indicadores` (6.2, desde `chat.ejecuciones`).

### Reglas de todas las plantillas

- **Contrato actual de `common/html`:** un solo archivo sin recursos externos, bloque de tokens y bloque de datos sustituibles, botones «Copiar imagen» y «Descargar imagen» (×2, ×3, ×4), tema oscuro por defecto y claro opcional.
- **Colores solo por token.** El naranja se reserva para lo que se resalta: flujo principal, PK, la restricción de `sql_lector`, la tarea que escala.
- **Iconos y logos oficiales, sin recolorear ni deformar.** El sistema de diseño se aplica a lo que los rodea: grupos, flechas, chips, tarjetas y texto.
- **Grupos al estilo AWS** (nube, región, VPC, subredes, zonas, esquemas): recuadro punteado en gris con su nombre e icono arriba.
- **Diagramas complejos con posiciones fijas** en los datos (`arquitectura-aws`, `bd-relaciones`, `accesos-bd`), sin acomodo automático, para que nada se cruce.
- Cada plantilla tiene `index.html`, `mock.json` y `README.md`, y se revisa en oscuro, claro y 360 px.

---

## Pausa: changes del sistema (`project/app/`, un repositorio)

Cada carpeta tiene su propio `openspec/`. Orden según la planificación de `solucion.md`:

| # | Carpeta | Change | Qué hace |
|---|---|---|---|
| A1 | `data/` | `catalogo-demostracion` | Genera unas 20 telas y 200 variantes coherentes, descarga una foto base por tela de Pexels (con autor, URL y licencia), hace el recolor por `hex`, exporta WebP en 400 × 400 y 1200 px, arma las fichas en PDF con el sistema de diseño, `catalogo.csv` y `manifiesto.json`. |
| A2 | `infra/` | `entorno-local` | `docker compose` con la API y PostgreSQL + pgvector. |
| A3 | `backend/` | `base-de-datos` | Esquemas, usuarios, permisos y carga según `db.md`, embeddings de fichas y diccionario. |
| A4 | `backend/` | `contrato-partes` | Spec de las partes del mensaje (`data-product_cards`, `data-comparison_table`, `data-actions`, `data-contact`, `data-status`). El frontend lo cita. |
| A5 | `frontend/` | `chat-streaming` | Chat con `useChat`, Streamdown, tarjetas, tablas, botones y estados de avance, con los tokens del sistema de diseño. |
| A6 | `backend/` | `api-agente` | FastAPI + LangGraph: router, Text-to-SQL, búsqueda híbrida, herramientas de interfaz, memoria, caché, `chat.ejecuciones` y SSE. |
| A7 | `infra/` | `despliegue-aws` | CloudFormation (base y app), `up.sh`, `down.sh`, `backup.sh`, `restore.sh`, `check.sh`, alarmas y presupuesto. |

Al terminar quedan las evidencias para la fase B: capturas de la consola, métricas de CloudWatch, tabla de pruebas, costos reales y el enlace del repositorio.

---

## Decisiones tomadas

- El informe sigue `indice.md`; no hay rúbrica aparte.
- Base de datos en español con cuatro esquemas; detalle en `db.md`.
- Un solo repositorio para la app en `project/app/`, con `openspec/` por carpeta; `backend/` es dueño del contrato de partes. INN debe ignorar `project/app/` en git (lo hace el usuario).
- Catálogo de demostración declarado como tal en el informe (1.6 y anexo C).
- El frontend consume los tokens del sistema de diseño del proyecto.

## Pendientes

- Datos del config (integrantes, curso, docente, fecha de entrega): los pregunta `00-init`.
- API key de Pexels para el change A1.
- Medir la latencia desde Lima a las regiones comparadas (3.1).
- Modelo final de OpenAI para la presentación.
