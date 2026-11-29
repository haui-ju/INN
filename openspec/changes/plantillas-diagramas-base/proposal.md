# Proposal

## Why

El informe del asistente RAG de ROMANTEX pide diagramas de nube con aspecto profesional: iconos oficiales de AWS, logos reales de cada marca y el sistema de diseño oscuro, gris y naranja del proyecto. Las plantillas actuales de `common/html/` son del informe de BI (Canvas, PESTEL, FODA con cruces, Ishikawa 6M) y no tienen iconos, grupos al estilo AWS, flechas ni tarjetas de tabla. Este change crea esa base común y las plantillas de los capítulos 1 y 2, para que `plantillas-diagramas-infra` la reutilice en los capítulos 3 a 6.

## What Changes

- **Registro de iconos** en `common/html/_build/src/iconos/`, con id por icono (`aws:s3`, `aws:fargate`, `aws-grupo:vpc`, `marca:openai`…):
  - AWS Architecture Icons oficiales (servicios y grupos).
  - Logos oficiales a color de OpenAI, WhatsApp, Docker, PostgreSQL, Python, FastAPI, Next.js y LangChain/LangGraph.
  - Ningún icono se recolorea ni se deforma.
  - Cada HTML incrusta solo los iconos que usa.
  - `iconos/README.md` registra la fuente, la versión y la licencia de cada uno.
- **Componentes de diagrama** en `common/html/_build/src/ui/diagrama/`:
  - Nodo con icono, grupo punteado al estilo AWS y flecha (gris normal, naranja resaltada).
  - Chip de etiqueta y tarjeta de tabla con PK/FK.
  - Conector de cardinalidad con pata de gallo y lienzo con posiciones fijas por datos.
- **Plantillas nuevas, una por diagrama**, con `index.html`, `mock.json` (datos de ejemplo de ROMANTEX) y `README.md`:
  - `grafo-agente` (2.1).
  - `bd-relaciones`, `bd-caminos` y `bd-esquema` (2.2). `bd-esquema` se usa 4 veces y muestra las tablas `checkpoint*` en gris como «gestionadas por LangGraph».
  - `modelos-servicio` (2.3, opcional).
- **BREAKING** `foda` se rehace como matriz simple de cuatro cuadros, sin estrategias cruzadas (1.3).
- **BREAKING** `ishikawa` se rehace con 4 o 5 espinas libres en lugar de las categorías 6M (1.4).
- Registro de los nuevos visuales en `visuales.py` (plantilla, skill, sección de origen, título y propósito), con la numeración de `indice.md`.
- Pruebas de cada plantilla (modelo, montaje en jsdom, SVG) y revisión en oscuro, claro y 360 px.

## Capabilities

### New Capabilities
- `diagramas-contexto-solucion`: diagramas de los capítulos 1 y 2 del informe: FODA simple, Ishikawa, grafo del agente, diagramas de la base de datos (relaciones, caminos y por esquema) y modelos de servicio. Cubre su esquema de datos, qué muestra cada uno y cómo se resalta.

### Modified Capabilities
- `report-visuals`: se agregan el registro de iconos oficiales, los componentes de diagrama que reutilizan todas las plantillas, las reglas de color (solo por token, naranja para lo resaltado, iconos intactos) y las posiciones fijas. Cambia la lista de plantillas de los capítulos 1 y 2, el FODA deja de llevar estrategias cruzadas y el registro de visuales pasa a la numeración del índice nuevo.

## Impact

- **Código:** `common/html/_build/src/iconos/` (nuevo), `common/html/_build/src/ui/diagrama/` (nuevo), `common/html/_build/src/visuales/{foda,ishikawa,grafo-agente,bd-relaciones,bd-caminos,bd-esquema,modelos-servicio}/`, `common/html/<plantilla>/`, `common/html/README.md`, `common/html/_build/build.mjs` (incrustar iconos usados), `common/html/_build/test/`, `.claude/skills/_shared/visuales.py`.
- **Dependencias:**
  - Se aplica después de `design-system-nube` (tokens) y de `limpiar-pipeline-bi` (retira `bmc`, `pestel`, `arquitectura-bi` y `modelo-datos`).
  - `plantillas-diagramas-infra` depende de este change.
- **Recursos externos:** descarga única del paquete oficial AWS Architecture Icons y de los kits de marca. Los SVG se versionan en el repositorio y las plantillas siguen sin recursos externos.
- **Consumidores:** skills `03-make-company-context`, `04-make-problem-objectives`, `05-make-solution` y `06-make-database` (change `skills-fase-a`).
