# Tasks

Requisito: `limpiar-pipeline-bi` archivado. No tocar `02-design-system`, `common/html/` (salvo leer los `mock.json`) ni `solucion.md`, `db.md` o `indice.md`.

## 1. Kit compartido

- [ ] 1.1 Confirmar la ruta del índice que dejó `limpiar-pipeline-bi` (`indice.md` en la raíz de INN, constante `INDICE` de `report.py`) y centralizarla en una constante del kit. Archivos: `.claude/skills/_shared/projectcfg.py`. Verificar: `python3 -c` imprime la ruta y el archivo existe.
- [ ] 1.2 Reescribir `pipeline.json` con `00` a `11`: carpeta, `requiere`, `update` (`false` solo en `11-make-report`) y `secciones` según «Secciones del índice de nube», incluida la fase B. Archivos: `.claude/skills/_shared/pipeline.json`. Verificar: `tests/test_pipeline.py` actualizado pasa (secuencia sin huecos y cada sección con una sola skill).
- [ ] 1.3 `projectcfg.py` a `schema: 4`. Hay que quitar `modo_datos`, agregar `proyecto.curso` y `proyecto.docente` con sus comentarios, y migrar un config `schema: 3` con aviso. Archivos: `.claude/skills/_shared/projectcfg.py`, `tests/test_projectcfg.py`. Verificar: las pruebas de config nuevo, migración, comentarios conservados y fecha de `00-init` reemplazada por la del brief pasan.
- [ ] 1.4 Crear `capitulos.py`, el lector de secciones por paso y punto, con los encabezados exactos de `indice.md` y comprobaciones de marcador de figura, citas y códigos. Archivos: `.claude/skills/_shared/capitulos.py`, `tests/test_capitulos.py`. Verificar: las pruebas pasan con fixtures de 1.3, 2.2 y 4.2.
- [ ] 1.5 Crear `figuras_informe.py` con un extractor por id de figura de la fase A y registrarlo en `visuales.py` con una sola línea, comprobando antes que no exista. Si falta la plantilla, devuelve un aviso. Archivos: `.claude/skills/_shared/figuras_informe.py`, `.claude/skills/_shared/visuales.py` (una línea), `tests/test_figuras_informe.py`. Verificar: las pruebas pasan, incluido el caso «plantilla ausente → aviso».
- [ ] 1.6 Actualizar `README.md` del kit: pipeline de nube, `capitulos.py`, `figuras_informe.py` y sin referencias a BI. Archivos: `.claude/skills/_shared/README.md`. Verificar: `grep -i "inteligencia de negocios\|power bi" README.md` no devuelve nada.

## 2. Config: 00-init y 00-init-update

- [ ] 2.1 Adaptar `00-init`: preguntas de nombre, rubro, empresa por RUC, equipo, curso, docente y fechas opcionales, sin `modo_datos` y con el esquema de ejemplo en `schema: 4`. Archivos: `.claude/skills/00-init/SKILL.md`. Verificar: el SKILL.md no menciona `modo_datos`, BI ni dashboard, y su flujo cumple «Skill 00-init».
- [ ] 2.2 Adaptar `00-init-update`: cambia curso y docente, migra `schema: 3` y regenera `informe.secciones`. Archivos: `.claude/skills/00-init-update/SKILL.md`. Verificar: los escenarios de «Cambios del config con 00-init-update» y «Config con modo_datos» están en el flujo.

## 3. Brief: 01-make-project-brief

- [ ] 3.1 Actualizar el playbook y la plantilla del brief:
  - secciones 5 «Usuarios y casos de uso del asistente» y 6 «Solución técnica de referencia»;
  - objetivos con indicadores del asistente;
  - alcance con catálogo de demostración;
  - `solucion.md` como fuente.

  Archivos: `common/01-project-brief/guia.md`, `common/01-project-brief/models/brief-1-nucleo.md`, `common/01-project-brief/models/README.md`. Verificar: el ejemplo de la plantilla tiene las ocho secciones nuevas.
- [ ] 3.2 Actualizar `01-make-project-brief` y su `-update`: leen `solucion.md`, señalan contradicciones y no usan `modo_datos`; la plantilla de dominio no cambia. Archivos: `.claude/skills/01-make-project-brief/SKILL.md`, `.claude/skills/01-make-project-brief-update/SKILL.md` y su `references/dependencias.md`. Verificar: sin menciones a dashboard, KPI de BI ni `modo_datos`.
- [ ] 3.3 Reglas del brief: secciones nuevas, aclaración de catálogo de demostración e indicador por `OE`; `brief.py` lee las secciones nuevas. Archivos: `.claude/skills/_shared/rules/project_brief.py`, `.claude/skills/_shared/brief.py`, `tests/test_project_brief.py`, `tests/brief_fixtures.py`. Verificar: las pruebas pasan, incluidos «alcance sin aclaración» y «OE sin indicador».

## 4. 03-make-company-context (1.1 a 1.3)

- [ ] 4.1 Crear el playbook `common/03-company-context/`: `guia.md`, `models/README.md`, `cc-1-datos.md`, `cc-2-mision-vision.md` y `cc-3-foda.md`, con ficha, instrucciones, formato, ejemplo y checklist. Verificar: los cinco archivos existen y el ejemplo del FODA no tiene estrategias cruzadas.
- [ ] 4.2 Crear `03-make-company-context` y su `-update` con `references/dependencias.md`, siguiendo el patrón de 04 del pipeline anterior. Archivos: `.claude/skills/03-make-company-context/SKILL.md`, `.claude/skills/03-make-company-context-update/SKILL.md`, `.claude/skills/03-make-company-context-update/references/dependencias.md`. Verificar: el frontmatter `name` coincide con la carpeta y la `description` dice qué hace y cuándo usarla.
- [ ] 4.3 Crear las reglas del paso: encabezados, tabla 1.1 con fuente o marcador, ítems FODA con código y evidencia, sin estrategias cruzadas y figura `foda`. Archivos: `.claude/skills/_shared/rules/company_context.py`, `tests/test_company_context.py`. Verificar: las pruebas de cada escenario de la spec `company-context` pasan.

## 5. 04-make-problem-objectives (1.4 a 1.6)

- [ ] 5.1 Crear el playbook `common/04-problem-objectives/`: `guia.md`, `models/README.md`, `po-1-ishikawa.md`, `po-2-problematica.md` y `po-3-objetivos-alcance.md`. Verificar: las categorías por defecto son Información, Proceso, Tecnología, Cliente y Tiempo, y el alcance de ejemplo trae la aclaración de demostración.
- [ ] 5.2 Crear `04-make-problem-objectives` y su `-update` con `references/dependencias.md`. Archivos: `.claude/skills/04-make-problem-objectives/SKILL.md`, `.claude/skills/04-make-problem-objectives-update/SKILL.md`, `.../references/dependencias.md`. Verificar: el SKILL cita el brief y la corrida de 03 entre sus fuentes.
- [ ] 5.3 Crear las reglas del paso:
  - efecto igual al brief, 4 o 5 categorías con causas y `CAU` citados existentes;
  - objetivos idénticos al brief y alcance con aclaración;
  - figura `ishikawa`.

  Archivos: `.claude/skills/_shared/rules/problem_objectives.py`, `tests/test_problem_objectives.py`. Verificar: las pruebas pasan.

## 6. 05-make-solution (2.1 y 2.3 a 2.6)

- [ ] 6.1 Crear el playbook `common/05-solution/`: `guia.md`, `models/README.md`, `so-1-asistente.md`, `so-3-modelos-servicio.md`, `so-4-herramientas.md`, `so-5-planificacion.md` y `so-6-cambios.md`. Verificar: los ejemplos usan los datos de `solucion.md` (intenciones, servicios y tabla «Antes | Ahora | Motivo»).
- [ ] 6.2 Crear `05-make-solution` y su `-update` con `references/dependencias.md`; el `-update` avisa revisar los capítulos 3 y 4 cuando cambia un servicio. Archivos: `.claude/skills/05-make-solution/SKILL.md`, `.claude/skills/05-make-solution-update/SKILL.md`, `.../references/dependencias.md`. Verificar: `solucion.md` figura como fuente obligatoria.
- [ ] 6.3 Crear las reglas del paso:
  - intenciones con camino;
  - servicios clasificados, con al menos los cinco obligatorios;
  - herramientas con alternativa;
  - indicadores con origen en `chat.ejecuciones`;
  - cambios con motivo;
  - figura `grafo-agente`.

  Archivos: `.claude/skills/_shared/rules/solution.py`, `tests/test_solution.py`. Verificar: las pruebas pasan.

## 7. 06-make-database (2.2)

- [ ] 7.1 Crear el playbook `common/06-database/`: `guia.md`, `models/README.md`, `db-1-seccion.md` (orden de la sección 2.2) y `db-2-modelo-json.md` (formato de `modelo-bd.json`). Si existe `common/html/bd-relaciones/mock.json`, alinear claves con él. Verificar: el ejemplo del JSON cubre los cuatro esquemas de `db.md`.
- [ ] 7.2 Crear `06-make-database` y su `-update` con `references/dependencias.md`; el `-update` relee `db.md` y aplica solo diferencias. Archivos: `.claude/skills/06-make-database/SKILL.md`, `.claude/skills/06-make-database-update/SKILL.md`, `.../references/dependencias.md`. Verificar: `db.md` figura como fuente obligatoria y única.
- [ ] 7.3 Crear las reglas del paso:
  - JSON igual a `db.md` en tablas y columnas;
  - orden de la sección;
  - una figura `bd-esquema` por esquema más `bd-relaciones` y `bd-caminos`;
  - cardinalidades con los tres tipos y su motivo.

  Archivos: `.claude/skills/_shared/rules/database.py`, `tests/test_database.py`. Verificar: las pruebas pasan, incluidos «tabla ausente de db.md» y «falta N:M».

## 8. 07-make-datacenter (3.1 a 3.5)

- [ ] 8.1 Crear el playbook `common/07-datacenter/`: `guia.md` (con cómo medir la latencia desde Lima y citar a AWS), `models/README.md` y `dc-1-region.md` a `dc-5-responsabilidad.md`. Verificar: cada plantilla indica qué datos necesitan fuente con fecha.
- [ ] 8.2 Crear `07-make-datacenter` y su `-update` con `references/dependencias.md`; usan WebSearch y WebFetch solo para datos externos. Archivos: `.claude/skills/07-make-datacenter/SKILL.md`, `.claude/skills/07-make-datacenter-update/SKILL.md`, `.../references/dependencias.md`. Verificar: el SKILL exige fuente con fecha o «Pendiente».
- [ ] 8.3 Crear las reglas del paso:
  - cifras con cita y regiones comparadas con motivo;
  - recursos de 3.2 iguales a `solucion.md`;
  - sin nombres de esquema antiguos en 3.3;
  - figuras `region-zonas` y `responsabilidad-compartida`.

  Archivos: `.claude/skills/_shared/rules/datacenter.py`, `tests/test_datacenter.py`. Verificar: las pruebas pasan.

## 9. 08-make-architecture (4.1 a 4.4)

- [ ] 9.1 Crear el playbook `common/08-architecture/`: `guia.md`, `models/README.md`, `ar-1-diagrama.md`, `ar-2-seguridad.md`, `ar-3-contenedores.md`, `ar-4-patrones.md` y `ar-5-arquitectura-json.md` (nodos con id de icono, grupos, aristas con protocolo y puerto, posiciones). Si existe `common/html/arquitectura-aws/mock.json`, alinear claves. Verificar: el ejemplo del JSON incluye todos los componentes de `solucion.md`.
- [ ] 9.2 Crear `08-make-architecture` y su `-update` con `references/dependencias.md`; el `-update` documenta su uso tras construir el sistema. Archivos: `.claude/skills/08-make-architecture/SKILL.md`, `.claude/skills/08-make-architecture-update/SKILL.md`, `.../references/dependencias.md`. Verificar: `solucion.md` y `db.md` son fuentes obligatorias.
- [ ] 9.3 Crear las reglas del paso:
  - componentes obligatorios y aristas documentadas en la tabla origen → destino;
  - matriz de permisos igual a `db.md` y cinco capas de defensa;
  - figuras `arquitectura-aws`, `accesos-bd` y `pipeline-contenedores`;
  - patrones con su lugar.

  Archivos: `.claude/skills/_shared/rules/architecture.py`, `tests/test_architecture.py`. Verificar: las pruebas pasan.

## 10. Integración

- [ ] 10.1 Correr toda la suite: `python3 -m unittest discover -s .claude/skills/_shared/tests`. Verificar: sin fallos.
- [ ] 10.2 Probar el flujo en una carpeta temporal: `00-init` con datos de ejemplo, `projectcfg.py secciones` y una corrida mínima de 03 validada y registrada. Verificar: 1.1 a 1.3 quedan `disponible` y el resto `pendiente`, y no queda nada en `project/` del repo.
- [ ] 10.3 Revisar los `SKILL.md` nuevos y modificados. Verificar: `grep -ril "power bi\|dashboard\|modo_datos\|business-diagnosis" .claude/skills/0[0-8]*` no devuelve nada.

## Workflow follow-up

- Archivar el change cuando el usuario revise el resultado (`/opsx:archive skills-fase-a`).
- Las skills de la fase B (`09` a `11`) las crea `skills-fase-b`, que no edita `pipeline.json`.
