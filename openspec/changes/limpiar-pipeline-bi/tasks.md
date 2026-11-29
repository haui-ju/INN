# Tasks

## 1. Comprobación previa

- [ ] 1.1 Confirmar que `project/` no tiene corridas (archivos: ninguno). Verificación: `find project -mindepth 1 | wc -l` da 0. Si no da 0, detenerse y avisar al usuario.

## 2. Skills de BI

- [ ] 2.1 Borrar las carpetas de `.claude/skills/` de `03-make-business-diagnosis`, `04-make-strategic-analysis`, `05-make-problem-objectives`, `06-make-bi-solution`, `07-make-data-model-kpi`, `08-make-etl`, `09-make-dashboard`, `10-make-storytelling` y `11-make-conclusions`, cada una con su `-update`, más `12-make-report` y `13-make-annex-html`. Verificación: `ls .claude/skills` muestra solo `00-init`, `00-init-update`, `01-make-project-brief`, `01-make-project-brief-update`, `02-design-system`, `02-design-system-update`, `openspec-*`, `redaccion-academica` y `_shared`.
- [ ] 2.2 Revisar las skills conservadas (`00-init*`, `01-make-project-brief*`, `02-design-system*`) y quitar las menciones a skills borradas, a «Inteligencia de Negocios» y a `model1.md`. No se rehace su contenido. Archivos: los `SKILL.md` y `references/` de esas carpetas. Verificación: `grep -rnE "0[3-9]-make-|1[0-3]-make-|model1|Inteligencia de Negocios" .claude/skills/0[0-2]*` no devuelve nada.

## 3. Playbooks de `common/`

- [ ] 3.1 Borrar `common/03-business-diagnosis` a `common/12-report` y `common/structure/` (con `model1.md`). Verificación: `ls common` muestra solo `01-project-brief`, `02-design-system`, `citation-style`, `document-html`, `html` y `redaccion`.
- [ ] 3.2 Quitar de `common/01-project-brief/` y `common/02-design-system/` las referencias a capítulos o skills de BI y a `model1.md`. Archivos: sus `guia.md` y `models/README.md`. Verificación: el mismo `grep` de 2.2 sobre `common/0[12]*` no devuelve nada.

## 4. Plantillas HTML

- [ ] 4.1 Borrar `common/html/bmc`, `pestel`, `arquitectura-bi` y `modelo-datos`, y sus fuentes en `common/html/_build/src/visuales/`. Verificación: `ls common/html` y `ls common/html/_build/src/visuales` muestran solo `foda`, `ishikawa` y `vista-previa` (más `_build`, `DESIGN.md` y `README.md` en la raíz).
- [ ] 4.2 Recompilar con `npm run build` en `common/html/_build/` para regenerar `manifiesto.json`. Si no hay `node`, editar `manifiesto.json` a mano y anotarlo. Verificación: `python3 .claude/skills/_shared/html_tpl.py comprobar` termina sin errores.
- [ ] 4.3 Actualizar `common/html/README.md`: la tabla queda solo con `vista-previa`, `foda` e `ishikawa`, se quitan las referencias al pipeline de BI y se dice que las nuevas plantillas las agregan `plantillas-diagramas-base` y `plantillas-diagramas-infra`. Verificación: el README no menciona `bmc`, `pestel`, `arquitectura-bi`, `modelo-datos` ni «BI».

## 5. Kit compartido `_shared`

- [ ] 5.1 Borrar de `.claude/skills/_shared/` los archivos `etl_guia.py`, `etl_limpio.py`, `etl_referencia.py`, `etl_verificacion.py`, `dashboard_dax.py`, `dashboard_ref.py`, `datagen.py`, `diagnostico.py` y `__pycache__/`. Verificación: `ls .claude/skills/_shared` ya no los lista.
- [ ] 5.2 Borrar de `_shared/rules/` los archivos `bi_solution.py`, `business_diagnosis.py`, `conclusions.py`, `dashboard.py`, `data_model_kpi.py`, `etl.py`, `problem_objectives.py`, `storytelling.py`, `strategic_analysis.py` y `report.py`. Se conservan `__init__.py`, `project_brief.py` y `design_system.py`. Verificación: `ls .claude/skills/_shared/rules` lista solo esos tres.
- [ ] 5.3 Dejar `pipeline.json` solo con `00-init`, `01-make-project-brief` y `02-design-system`, y actualizar su `descripcion` para que apunte a `indice.md`. Ajustar `test_pipeline.py` a esa lista. Verificación: `python3 -m unittest .claude/skills/_shared/tests/test_pipeline.py` pasa.
- [ ] 5.4 En `visuales.py`, quitar los extractores, títulos y textos de `bmc`, `pestel`, `foda`, `ishikawa`, `arquitectura-bi` y `modelo-datos`, y su uso de `diagnostico`. Se conservan el registro, `construir`, `tabla`, `_col` y `leer-imagen`. Reescribir `test_visuales.py` para que pruebe el mecanismo con un visual registrado en la propia prueba. Verificación: `python3 -m unittest .claude/skills/_shared/tests/test_visuales.py` y `test_project_brief.py` pasan, porque `brief.py` sigue importando `visuales`.
- [ ] 5.5 En `report.py`, apuntar `INDICE` a `indice.md` y reescribir `cargar_indice` para leer `## CAP: n – título`, `**n.m Título**` y las viñetas `**Diagrama:**` y `**Diagrama (opcional):**`. Devuelve `numero`, `titulo`, `imagen` y `opcional` por punto. Actualizar su docstring. Reescribir `test_indice.py` con estos casos: 2.2 es «Diseño de la base de datos», 4.1 tiene diagrama obligatorio, 3.2 opcional, 1.1 sin diagrama, numeración sin huecos. Verificación: `python3 -m unittest .claude/skills/_shared/tests/test_indice.py` pasa.
- [ ] 5.6 Borrar las pruebas y fixtures que dependen de lo retirado: `test_bi_solution.py`, `test_business_diagnosis.py`, `test_capitulo3.py`, `test_conclusions.py`, `test_dashboard.py`, `test_dashboard_ref.py`, `test_data_model_kpi.py`, `test_datagen.py`, `test_diagnostico.py`, `test_etl.py`, `test_etl_guia.py`, `test_etl_referencia.py`, `test_problem_objectives.py`, `test_storytelling.py`, `test_strategic_analysis.py`, `test_report.py`, `test_report_rules.py`, `test_informe_completo.py`, `dashboard_fixtures.py`, `etl_fixtures.py`, `storytelling_fixtures.py`, `conclusions_fixtures.py`, `diagnostico_fixtures.py`, `report_fixtures.py` y `__pycache__/`. Verificación: `grep -lE "diagnostico|etl_|dashboard_|datagen" .claude/skills/_shared/tests/*.py` no devuelve nada.
- [ ] 5.7 Ajustar `test_projectcfg.py` (y `projectcfg.py` solo en sus ejemplos de uso y en el texto de `informe.secciones`) para usar `00-init`, `01-make-project-brief` y `02-design-system` en lugar de las skills de BI. Verificación: `python3 -m unittest .claude/skills/_shared/tests/test_projectcfg.py` pasa.
- [ ] 5.8 Reescribir `_shared/README.md`: kit del informe de nube, tabla solo con los archivos que quedan, `report.py` descrito como carga del índice desde `indice.md` (ensamblado pendiente de `skills-fase-b`) y la sección «Cómo crear una skill nueva» apuntando a `indice.md` en lugar de `model1.md`. Verificación: el README no menciona archivos borrados.
- [ ] 5.9 Correr toda la batería. Verificación: `python3 -m unittest discover -s .claude/skills/_shared/tests` termina en OK.

## 6. Agente, OpenSpec y specs

- [ ] 6.1 Ajustar `.claude/agents/revisor-redactor.md`: la descripción y el cuerpo hablan del informe de nube e infraestructura (asistente RAG en AWS para ROMANTEX) y nombran las skills que lo invocan de forma genérica («las skills que escriben secciones y la que arma el informe»), sin números de BI. Verificación: `grep -n "BI\|Inteligencia de Negocios\|0[3-9]-make\|12-make" .claude/agents/revisor-redactor.md` no devuelve nada.
- [ ] 6.2 Agregar `context` en español a `openspec/config.yaml`: proyecto, idioma de los artefactos, fuentes de verdad (`indice.md`, `solucion.md`, `db.md`, `openspec/ROADMAP.md`), estructura `project/app` con un `openspec/` por carpeta, y regla de no hacer operaciones de git. Verificación: `openspec validate limpiar-pipeline-bi` sigue pasando y `openspec status --change limpiar-pipeline-bi --json` no reporta errores de configuración.
- [ ] 6.3 Editar el `## Purpose` de `openspec/specs/report-index-structure/spec.md` para que describa el índice `indice.md` del informe de nube (seis capítulos, diagramas, anexos A a E). Verificación: el Purpose no menciona `model1.md` ni BI.

## 7. Restos del proyecto anterior (requiere confirmación)

- [ ] 7.1 Preguntar al usuario con AskUserQuestion si se borran `data/` (CSV de la pollería y `limpio/`), `scripts/` (graphify y generadores) y los `package.json`/`package-lock.json` de la raíz si solo los usaba `scripts/`. Solo se borra lo que confirme y se anota la respuesta en esta tarea. Verificación: lo confirmado ya no existe y lo rechazado sigue igual.

## 8. Verificación final

- [ ] 8.1 Buscar referencias vivas: `grep -rnE "model1\.md|diagnostico\.py|0[3-9]-make-|1[0-3]-make-|Inteligencia de Negocios|Power BI" .claude common openspec/config.yaml` (excluye `openspec/changes/` y `openspec/specs/`). Corregir cada resultado. Verificación: la búsqueda no devuelve nada.
- [ ] 8.2 `openspec validate limpiar-pipeline-bi` pasa y la batería de 5.9 sigue en OK.

## Workflow follow-up

- Archivar con `/opsx:archive limpiar-pipeline-bi`.
- Después de archivar, revisar `openspec/specs/` y borrar las carpetas de las 10 capacidades retiradas si quedaron sin requisitos.
- Siguiente en la ruta: aplicar `design-system-nube`, `skills-fase-a` y `skills-fase-b` en paralelo (ver `openspec/ROADMAP.md`).
