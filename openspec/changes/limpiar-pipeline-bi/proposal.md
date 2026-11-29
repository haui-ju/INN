# Proposal

## Why

El repositorio cambió de proyecto. Antes armaba el informe de Inteligencia de Negocios (pollería, Power BI); ahora arma el informe «Asistente web conversacional con RAG desplegado en AWS para ROMANTEX S.A.C.» definido en `indice.md`, `solucion.md` y `db.md`. Las skills, playbooks, plantillas, scripts y specs de BI ya no se usan. Además, confunden a los agentes, que las leen como si estuvieran vigentes. Hay que retirarlas antes de construir el nuevo pipeline (changes 2 a 6 de `openspec/ROADMAP.md`) para que cada change siguiente parta de una base limpia.

## What Changes

- **BREAKING:** se borran las skills de BI de `.claude/skills/`: `03-make-business-diagnosis` a `11-make-conclusions` con sus `-update`, más `12-make-report` y `13-make-annex-html`. Se conservan `00-init`, `01-make-project-brief`, `02-design-system` (con sus `-update`), `openspec-*` y `redaccion-academica`.
- **BREAKING:** se borran los playbooks `common/03-business-diagnosis` a `common/12-report` y `common/structure/model1.md`. El índice maestro pasa a ser `indice.md`. Se conservan `common/01-project-brief`, `common/02-design-system`, `citation-style`, `document-html` y `redaccion`.
- Se borran las plantillas HTML de BI `bmc`, `pestel`, `arquitectura-bi` y `modelo-datos`, con sus fuentes en `common/html/_build/src/visuales/`. Se conservan `foda`, `ishikawa` y `vista-previa`, y se actualizan `common/html/README.md` y `_build/manifiesto.json`.
- Se borran de `.claude/skills/_shared/` los scripts de BI (`etl_*`, `dashboard_*`, `datagen.py`, `diagnostico.py`), las reglas por paso de BI y sus pruebas y fixtures. `visuales.py` se queda solo con su mecanismo de registro, sin extractores de BI.
- `pipeline.json` queda solo con `00-init`, `01-make-project-brief` y `02-design-system`. El change `skills-fase-a` agrega las nuevas.
- `report.py` lee el índice desde `indice.md` (formato `## CAP: n`, puntos en negrita, líneas «**Diagrama:**»). El ensamblado completo lo rehace `skills-fase-b`.
- `.claude/agents/revisor-redactor.md` deja de referirse a un «informe de BI».
- `openspec/config.yaml` recibe un `context` en español con el proyecto, el idioma y las fuentes, y la regla de no hacer operaciones de git.
- `data/` y `scripts/` son restos del proyecto anterior: solo se borran si el usuario lo confirma en la tarea correspondiente.
- **BREAKING:** se retiran 10 specs de BI y se modifica `report-index-structure`.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `report-index-structure`: el índice maestro deja de ser `common/structure/model1.md` (cinco capítulos de BI) y pasa a ser `indice.md` (seis capítulos de nube e infraestructura, preliminares, referencias y anexos A a E). Las marcas de imagen pasan a ser las líneas «**Diagrama:**», cada una con indicación de si es obligatorio u opcional.
- `bi-solution-design`: se retira (REMOVED).
- `business-diagnosis`: se retira (REMOVED).
- `dashboard-construction`: se retira (REMOVED).
- `data-model-kpi`: se retira (REMOVED).
- `data-storytelling`: se retira (REMOVED).
- `etl-construction`: se retira (REMOVED).
- `problem-objectives`: se retira (REMOVED). El change `skills-fase-a` define la nueva capacidad para el capítulo 1 con otro nombre.
- `report-conclusions`: se retira (REMOVED). Las conclusiones (6.3) las define `skills-fase-b`.
- `strategic-analysis`: se retira (REMOVED).
- `synthetic-data-generation`: se retira (REMOVED). El catálogo de demostración vive en `project/app/data/` con su propio OpenSpec.

## Impact

- **Borrados:** 22 carpetas de skills, 10 playbooks de `common/`, 4 plantillas HTML con sus fuentes, unos 15 scripts y reglas de `_shared` y sus pruebas.
- **Ajustados:** `pipeline.json`, `visuales.py`, `report.py` (solo la carga del índice), `_shared/README.md`, `common/html/README.md`, `revisor-redactor.md`, `openspec/config.yaml` y las pruebas que usaban nombres de skills de BI (`test_pipeline.py`, `test_projectcfg.py`, `test_visuales.py`, `test_indice.py`).
- **Sin cambios:** `projectcfg.py`, `runs.py`, `validate_run.py`, `html_tpl.py`, `doc_html.py`, `brief.py`, `redaccion.py`, `yamlmini.py`, `policy.json`, las specs `design-system`, `report-visuals`, `project-config`, `project-brief`, `skill-pipeline`, `report-section-registry`, `report-assembly`, `annex-html` y `run-versioning`, que otros changes ajustan después.
- **Riesgo:** el repositorio queda sin las skills 03 en adelante hasta que se aplique `skills-fase-a`. `project/` está vacío, así que no se pierde ninguna corrida.
- **No se usa git:** los borrados se hacen en el árbol de trabajo y el usuario los versiona.
