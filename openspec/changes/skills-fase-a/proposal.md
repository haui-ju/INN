# Proposal

## Why

El repositorio cambió de proyecto: el informe ya no es de Inteligencia de Negocios, sino del asistente web con RAG desplegado en AWS para ROMANTEX S.A.C. (estructura en `indice.md`, solución en `solucion.md`, base de datos en `db.md`). Tras `limpiar-pipeline-bi` no quedan skills que redacten los capítulos 1 a 4, que se pueden escribir ya porque describen un diseño decidido; los capítulos 5 y 6 esperan a que el sistema esté construido.

## What Changes

- **Adaptar `00-init` y `00-init-update`** al nuevo proyecto: empresa ROMANTEX por RUC, rubro, equipo, curso, docente y fechas opcionales. **BREAKING:** se retira `modo_datos` del config (el catálogo de demostración se declara en el informe, no en el config) y sube el `schema` del config.
- **Adaptar `01-make-project-brief` y su `-update`:** el brief toma como fuente `solucion.md` (problema, objetivos, alcance con catálogo de demostración, usuarios del asistente), cambia sus secciones 5 y 6 (usuarios y casos de uso del asistente; solución técnica de referencia) y sus objetivos se miden con indicadores del asistente, no con KPI de un dashboard.
- **Crear seis skills nuevas, cada una con su `-update` y su playbook** `common/<NN-nombre>/` (`guia.md` + `models/`):
  - `03-make-company-context`: 1.1 a 1.3 (datos generales, misión y visión, FODA simple), figura `foda`.
  - `04-make-problem-objectives`: 1.4 a 1.6 (Ishikawa, problemática central, objetivos y alcance), figura `ishikawa`.
  - `05-make-solution`: 2.1 y 2.3 a 2.6 (asistente con RAG, modelos de servicio, servicios y herramientas, planificación, cambios respecto al planteamiento inicial), figuras `grafo-agente` y `modelos-servicio`.
  - `06-make-database`: 2.2 (cuatro esquemas, diagrama general, diagramas por esquema y cardinalidades desde `db.md`), figuras `bd-relaciones`, `bd-caminos` y `bd-esquema` (×4).
  - `07-make-datacenter`: 3.1 a 3.5 (región, servidores, almacenamiento, red y energía, responsabilidad compartida), con datos de regiones y latencia verificados con fuente; figuras `region-zonas`, `capas-virtualizacion`, `respaldo-energia` y `responsabilidad-compartida`.
  - `08-make-architecture`: 4.1 a 4.4 (diagrama de arquitectura, seguridad con usuarios de la base, contenedores, patrones), figuras `arquitectura-aws`, `accesos-bd` y `pipeline-contenedores`.
- **Reescribir `pipeline.json`** con la secuencia nueva `00` a `11` y las secciones de cada skill, incluidas las de la fase B (`09-make-operations` 5.1 a 5.4, `10-make-deployment-results` 6.1 a 6.3, `11-make-report`), que crea `skills-fase-b` sin tocar este archivo.
- **Kit compartido:** lector de secciones de las corridas de los capítulos 1 a 4 (reemplaza a `diagnostico.py`), reglas de validación por paso, extractores de datos de figura por id de plantilla y sus pruebas.
- Las skills **nombran las figuras por el id de la plantilla** de `common/html/`; no necesitan que las plantillas existan para crearse, solo para ejecutarse.

## Capabilities

### New Capabilities
- `company-context`: contexto de la empresa del informe (1.1 a 1.3): datos generales, misión y visión y FODA simple, con la skill `03-make-company-context` y su `-update`.
- `problem-statement`: problemática y objetivos del informe (1.4 a 1.6): Ishikawa, problemática central, objetivos copiados del brief y alcance del prototipo, con `04-make-problem-objectives` y su `-update`.
- `solution-proposal`: propuesta de solución (2.1 y 2.3 a 2.6): asistente con RAG y su grafo, modelos de servicio, servicios y herramientas, planificación con indicadores y cambios respecto al planteamiento inicial, con `05-make-solution` y su `-update`.
- `database-design`: diseño de la base de datos del informe (2.2): esquemas, diagramas general y por esquema y cardinalidades tomados de `db.md`, con `06-make-database` y su `-update`.
- `datacenter-infrastructure`: centro de datos e infraestructura física (capítulo 3) con datos externos verificados, con `07-make-datacenter` y su `-update`.
- `cloud-architecture`: arquitectura y contenedores (capítulo 4): diagrama principal, seguridad en capas con usuarios de la base, contenedores y patrones, con `08-make-architecture` y su `-update`.

### Modified Capabilities
- `project-config`: el config deja `modo_datos`, agrega curso y docente, admite fechas desde `00-init` y cambia los campos y comentarios para el proyecto de nube.
- `project-brief`: el brief toma `solucion.md` como fuente, cambia las secciones 5 y 6 y mide los objetivos con indicadores del asistente.
- `skill-pipeline`: nueva secuencia `00` a `11`, índice en `indice.md` con seis capítulos, fuentes técnicas comunes y figuras por id de plantilla.
- `report-section-registry`: las secciones registradas pasan a las del nuevo índice (1.1 a 6.3).

## Impact

- **Skills:** `.claude/skills/00-init`, `00-init-update`, `01-make-project-brief`, `01-make-project-brief-update` (modificadas); `03-make-company-context`, `04-make-problem-objectives`, `05-make-solution`, `06-make-database`, `07-make-datacenter`, `08-make-architecture` y sus `-update` (nuevas).
- **Playbooks:** `common/01-project-brief/` (modificado) y `common/03-company-context/` a `common/08-architecture/` (nuevos).
- **Kit:** `.claude/skills/_shared/pipeline.json` (único dueño), `projectcfg.py`, `brief.py`, `rules/`, un lector de capítulos que reemplaza a `diagnostico.py`, extractores de figuras y `tests/`.
- **Dependencias:** se aplica después de `limpiar-pipeline-bi`; puede ir en paralelo con `design-system-nube`, `plantillas-diagramas-base` y `plantillas-diagramas-infra`. No toca `02-design-system` ni las plantillas HTML.
- **Fuentes que leen las skills:** `indice.md`, `solucion.md`, `db.md`, el brief vigente y `project/domain.md`.
