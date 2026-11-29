# Design

## Context

Ver `proposal.md` (Why). Estado actual que condiciona el enfoque:

- `.claude/skills/_shared/` mezcla scripts genéricos con scripts de BI, y hay dependencias cruzadas: `brief.py` importa `visuales.py` (usa sus utilidades `tabla` y `_col`); `visuales.py` lee las corridas de BI a través de `diagnostico.py`, incluso para `foda` e `ishikawa`; `report.py` lee `common/structure/model1.md`.
- Hay 38 archivos de prueba en `_shared/tests/`, y 23 dependen de módulos, reglas o fixtures de BI.
- `common/html/_build/` compila todas las plantillas y genera `manifiesto.json`. Una prueba falla si una fuente no coincide con su salida compilada.
- `project/` está vacío: no hay corridas que migrar.
- El usuario maneja git. Los borrados quedan en el árbol de trabajo y la historia anterior se recupera desde git si hiciera falta.

## Goals / Non-Goals

**Goals:**
- Dejar el repositorio sin rastros activos del pipeline de BI y con las pruebas que quedan en verde.
- Mantener intacto lo que reutilizan los changes siguientes: el kit genérico (`projectcfg`, `runs`, `validate_run`, `html_tpl`, `doc_html`, `brief`, `redaccion`, `yamlmini`), las skills 00 a 02 y las plantillas `foda`, `ishikawa` y `vista-previa`.
- Que `report.py` reconozca `indice.md` como índice maestro.

**Non-Goals:**
- Rehacer el sistema de diseño ni las plantillas: eso es de `design-system-nube`, `plantillas-diagramas-base` y `plantillas-diagramas-infra`.
- Crear las skills nuevas, agregarlas a `pipeline.json` o adaptar `00-init` y `01-make-project-brief`: eso es de `skills-fase-a`.
- Reescribir el ensamblado del informe (`construir`, anexos y HTML de `report.py`): eso es de `skills-fase-b`.
- Tocar las specs que pertenecen a otros changes.

## Decisions

1. **Borrar en vez de mover a una carpeta `legacy/`.** Una carpeta de restos seguiría apareciendo en las búsquedas de los agentes y en los listados de skills. Git conserva la historia. *Alternativa descartada:* `common/_legacy/`, porque mantiene el ruido que este change quiere quitar.

2. **`visuales.py` se queda con el mecanismo y pierde todos los extractores de BI, incluidos `foda` e `ishikawa`.** Esos extractores leían corridas de BI mediante `diagnostico.py`, que se borra. Las plantillas HTML `foda` e `ishikawa` se conservan, y sus nuevos extractores los agrega `skills-fase-a` con el formato de las corridas nuevas. Se conservan `construir`, el registro de visuales, `tabla`, `_col` y la generación de `leer-imagen/`. *Alternativa descartada:* dejar los extractores apuntando a un módulo borrado, porque fallarían en la importación.

3. **`report.py`: solo se cambia la carga del índice.** `INDICE` apunta a `indice.md` y `cargar_indice` interpreta `## CAP: n – título`, los puntos `**n.m Título**` y las viñetas `**Diagrama:**` y `**Diagrama (opcional):**`. Devuelve por punto `numero`, `titulo`, `imagen` (verdadero si lleva diagrama) y `opcional`, para mantener las claves que ya usa el resto del módulo. *Alternativa descartada:* reescribir todo `report.py` aquí, porque mezcla este change con `skills-fase-b`.

4. **Pruebas: se borra lo que prueba BI y se adapta lo genérico.**
   - Se borran las pruebas y fixtures de los módulos y reglas retirados, junto con `test_report.py`, `test_report_rules.py` y `test_informe_completo.py`, que dependen de corridas de BI. `skills-fase-b` crea las del ensamblado nuevo.
   - `test_pipeline.py` y `test_projectcfg.py` pasan a usar `00-init`, `01-make-project-brief` y `02-design-system`.
   - `test_visuales.py` prueba solo el mecanismo, con un visual de prueba registrado dentro de la propia prueba.
   - `test_indice.py` se reescribe contra `indice.md`.

5. **`rules/`: se conservan `project_brief.py` y `design_system.py`; se borra el resto, incluido `rules/report.py`.** Ese archivo era el validador de la carpeta `12-report`, que deja de existir. Lo recrea `skills-fase-b`.

6. **Plantillas: se recompila con `npm run build` en `common/html/_build/`.** Así `manifiesto.json` y la prueba de coincidencia de `html_tpl` quedan consistentes. Si no hay `node`, se editan a mano `manifiesto.json` y el README y se deja la nota en la tarea.

7. **`openspec/config.yaml`: solo `context`.** Incluye el proyecto, los artefactos en español, las fuentes de verdad (`indice.md`, `solucion.md`, `db.md`, `openspec/ROADMAP.md`), la estructura `project/app` con un `openspec/` por carpeta y la regla de no hacer operaciones de git. No se agregan `rules` por artefacto en este change.

8. **`data/` y `scripts/` solo con confirmación.** Son del proyecto anterior (CSV de la pollería, scripts de graphify y generadores). La tarea pregunta al usuario antes de borrarlos, porque no son de las skills y podrían tener valor para él.

9. **El `Purpose` de `report-index-structure` se edita en la spec principal durante el apply.** Una delta no puede cambiarlo, y hoy menciona `model1.md` y el informe de BI.

## Risks / Trade-offs

- [Queda una referencia viva a un archivo borrado (en una skill conservada, en `_shared/README.md` o en `projectcfg.py`)] → La última tarea hace una búsqueda de `model1.md`, `diagnostico`, `03-make-` … `13-make-`, `Inteligencia de Negocios` y `Power BI` sobre `.claude/` y `common/`, y corrige cada resultado.
- [Entre este change y `skills-fase-a`, el repositorio no tiene skills para escribir el informe] → Es aceptable porque `project/` está vacío y los changes siguen un orden. `ROADMAP.md` lo deja dicho.
- [`report.py` conserva funciones de ensamblado pensadas para BI que ninguna prueba cubre] → Las cubre y reescribe `skills-fase-b`. Mientras tanto, ninguna skill las invoca.
- [`openspec archive` deja specs vacías al aplicar los REMOVED] → Tras archivar, se comprueba `openspec/specs/` y se borran las carpetas que queden sin requisitos.

## Migration Plan

1. Antes de borrar, comprobar que `project/` sigue vacío.
2. Borrar las skills, los playbooks, las plantillas y los scripts en ese orden. Después, ajustar los módulos que quedan, las pruebas y la documentación.
3. Correr `python3 -m unittest discover -s .claude/skills/_shared/tests` y `html_tpl.py comprobar` hasta que pasen.
4. Preguntar por `data/` y `scripts/`.
5. Para volver atrás: el usuario restaura desde git, porque este change no hace commits.
