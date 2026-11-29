# Design

## Context

Ver proposal.md (Why). Estado del que parte este change, una vez aplicado `limpiar-pipeline-bi`:

- Quedan `00-init`, `01-make-project-brief`, `02-design-system` (lo rehace `design-system-nube`) y el kit genérico de `_shared`: `projectcfg.py`, `runs.py`, `validate_run.py`, `brief.py`, `html_tpl.py`, `visuales.py`, `redaccion.py` y `report.py`. Ya no están `diagnostico.py` ni las reglas de BI de `rules/`.
- El índice del informe es `indice.md` (seis capítulos). `limpiar-pipeline-bi` decide si se mueve a `common/structure/`; las skills lo leen por la ruta que use `report.py`.
- Las plantillas HTML las crean `plantillas-diagramas-base` (capítulos 1 y 2) y `plantillas-diagramas-infra` (capítulos 3 a 6). Este change solo las nombra por id.
- El patrón de una skill, que se conserva:
  1. `projectcfg validate` y `check`.
  2. Leer las fuentes y preguntar solo lo que falta.
  3. Mostrar el plan y esperar la confirmación.
  4. `runs.py new` y escribir `secciones/<punto>.md`, `referencias.md` y `README.md`.
  5. Construir las figuras con `visuales.py`.
  6. Revisar con `revisor-redactor` y validar con `validate_run.py`.
  7. Registrar con `projectcfg register` y cerrar.

## Goals / Non-Goals

**Goals:**
- Que cada sección de los capítulos 1 a 4 tenga una sola skill dueña, con playbook, plantillas, reglas de validación y pruebas.
- Que el informe no contradiga `solucion.md` ni `db.md`: las skills los leen y la validación compara.
- Que la fase B solo tenga que crear sus skills, porque `pipeline.json` ya la declara.

**Non-Goals:**
- Crear o modificar plantillas HTML, `DESIGN.md` o tokens.
- Crear las skills de la fase B o el ensamblado del informe (`skills-fase-b`).
- Cambiar `solucion.md`, `db.md` o `indice.md`.

## Decisions

1. **Una skill por bloque coherente del índice, con 2.2 aparte.** `06-make-database` es dueña solo de 2.2 porque su fuente (`db.md`) y sus figuras (6 en total) son distintas al resto del capítulo 2.
   - *Alternativa descartada:* un solo `05-make-solution` para todo el capítulo 2. Haría una corrida enorme y un `-update` que toca la base cada vez que cambia una herramienta.

2. **`solucion.md` y `db.md` como fuente de verdad, el informe como reflejo.** Las reglas de validación comparan valores clave contra esos archivos:
   - recursos de 3.2;
   - componentes y comunicaciones de 4.1;
   - tablas de `modelo-bd.json`;
   - matriz de permisos de 4.2.

   Un cambio técnico se hace primero en esos archivos y después con el `-update`.
   - *Alternativa descartada:* que las corridas sean la fuente. Los documentos técnicos se desfasarían del sistema que se va a construir.

3. **JSON intermedio para las figuras complejas.**
   - `06-make-database` escribe `modelo-bd.json`: esquemas, tablas, columnas con PK, FK y UNIQUE, relaciones con cardinalidad y posiciones.
   - `08-make-architecture` escribe `arquitectura.json`: nodos con el id de su icono, grupos, aristas con protocolo y puerto, y posiciones fijas.

   Sus formatos van en los `models/` del playbook y deben coincidir con el `mock.json` de las plantillas `bd-*` y `arquitectura-aws`. Las demás figuras se extraen de las tablas Markdown de la sección, como hoy.
   - *Alternativa descartada:* extraer todo del Markdown. Las posiciones y los iconos no caben en una tabla legible del informe.

4. **Lector de capítulos nuevo en lugar de `diagnostico.py`.** Un módulo `_shared/capitulos.py` lee las secciones de las corridas por paso y punto, conoce los encabezados exactos de `indice.md` y da comprobaciones comunes (marcador de figura, citas, códigos). Cada paso tiene sus reglas en `rules/<carpeta_sin_numero>.py`: `company_context.py`, `problem_objectives.py`, `solution.py`, `database.py`, `datacenter.py` y `architecture.py`, más los ajustes a `project_brief.py`.

5. **Extractores de figura en un módulo propio.** `_shared/figuras_informe.py` define un extractor por id (`foda`, `ishikawa`, `grafo-agente`, `modelos-servicio`, `bd-relaciones`, `bd-caminos`, `bd-esquema`, `region-zonas`, `capas-virtualizacion`, `respaldo-energia`, `responsabilidad-compartida`, `arquitectura-aws`, `accesos-bd`, `pipeline-contenedores`). `visuales.py` solo agrega una línea que registra ese módulo.
   - Si la plantilla del id no existe, `construir` devuelve un aviso y no un error, y la validación lo trata como aviso. Así este change se aplica en paralelo con las plantillas sin depender de ellas.
   - *Alternativa descartada:* meter los extractores en `visuales.py`. Chocaría con los changes de plantillas, que también lo editan.

6. **Se retira `modo_datos` y sube el `schema` del config a 4.**
   - `projectcfg.validate` acepta un config `schema: 3` solo para informar y remitir a `00-init-update`, que lo migra: quita `modo_datos`, agrega `proyecto.curso` y `proyecto.docente` vacíos y regenera `informe.secciones` con el índice nuevo.
   - *Alternativa descartada:* mantener `modo_datos`. En este proyecto no decide nada y el catálogo de demostración ya se declara en el texto.

7. **`pipeline.json` completo desde este change.** Declara `00` a `11` con `requiere`, `update` y `secciones`, incluida la fase B. Para que la comprobación de prerrequisitos no avise por una skill de fase B que aún no existe, se reutiliza el comportamiento actual que omite prerrequisitos sin carpeta.

   | Skill | Requiere |
   |---|---|
   | 03 | 00 y 01 |
   | 04 | 01 y 03 |
   | 05 | 01 y 04 |
   | 06 | 05 |
   | 07 | 01 y 05 |
   | 08 | 05, 06 y 07 |
   | 09 | 08 |
   | 10 | 08 y 09 |
   | 11 | 01 |

8. **Verificación externa solo donde hay datos externos.** `07-make-datacenter` usa WebSearch y WebFetch, y la documentación oficial de AWS es la fuente preferida. Toda cifra lleva su fecha y la latencia medida por el equipo se registra con su fecha de medición. Las demás skills no buscan en la web: sus datos salen del brief, `domain.md`, `solucion.md` y `db.md`.

## Risks / Trade-offs

- **[Riesgo]** Las plantillas aún no existen cuando se ejecute una skill → **Mitigación:** marcador de figura y aviso no bloqueante. El `-update` de cada skill reconstruye las figuras cuando la plantilla llegue.
- **[Riesgo]** El formato de `modelo-bd.json` o `arquitectura.json` no coincide con el `mock.json` de la plantilla → **Mitigación:** una tarea de este change compara las claves con el mock si existe. Los formatos los definen los changes de plantillas: D5 de `plantillas-diagramas-base` (`modelo-bd.json`, `grafo.json`) y las familias lienzo, secuencia y bloques de `plantillas-diagramas-infra` (`arquitectura.json`, `accesos-bd` y el resto). Si un change de plantillas aún no se aplicó, se usa el formato de su design.
- **[Riesgo]** Edición simultánea de `visuales.py` con los changes de plantillas → **Mitigación:** aquí solo se agrega una línea de registro, y la tarea comprueba antes que nadie la haya hecho.
- **[Riesgo]** `limpiar-pipeline-bi` no deja el índice donde `report.py` lo busca → **Mitigación:** `capitulos.py` lee la ruta del índice desde un solo lugar del kit, y la primera tarea la verifica.
- **[Trade-off]** Las secciones copian datos de `solucion.md`, lo que duplica texto. Se acepta porque el informe debe leerse solo y la validación detecta las diferencias.

## Migration Plan

1. Aplicar después de archivar `limpiar-pipeline-bi`.
2. No hay corridas en `project/`, así que no se migran datos. Un config `schema: 3`, si apareciera, se migra con `00-init-update`.
3. Rollback: las skills nuevas viven en carpetas nuevas. Revertir es borrar esas carpetas y restaurar `pipeline.json`, `projectcfg.py` y las skills 00 y 01 desde git, que maneja el usuario.

## Open Questions

- Si `indice.md` se mueve a `common/structure/` o queda en la raíz lo decide `limpiar-pipeline-bi`. Este change se adapta leyendo la ruta del kit.
