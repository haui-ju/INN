# Tasks

> Aplicar después de `limpiar-pipeline-bi`. No tocar `.claude/skills/_shared/pipeline.json` (dueño: `skills-fase-a`).

## 1. Armado del informe sobre `indice.md`

- [ ] 1.1 Cambiar `report.py` para leer el índice de `indice.md` (capítulos, secciones, diagramas obligatorios y opcionales), usar el paso `11-make-report` y la carpeta `project/11-report/`; verificar con una prueba que el plan lista las secciones 1.1 a 6.3 en orden. Archivos: `.claude/skills/_shared/report.py`, `.claude/skills/_shared/tests/test_report.py`
- [ ] 1.2 Agregar a `report.py` los preliminares: carátula, inserción de `preliminares/resumen.md`, índice general e índice de figuras y tablas generados tras numerar; verificar con una prueba que el índice de figuras coincide con los marcadores del cuerpo. Archivos: `.claude/skills/_shared/report.py`, `.claude/skills/_shared/tests/test_report.py`
- [ ] 1.3 Cambiar el origen de los anexos a A–E (A y C desde la propia corrida del informe; B, D y E desde la corrida vigente de `10-make-deployment-results`) y mantener `report.py anexos` con `--comprobar`; verificar con pruebas de anexo presente, sin origen y HTML desfasado. Archivos: `.claude/skills/_shared/report.py`, `.claude/skills/_shared/tests/test_report.py`
- [ ] 1.4 Reglas de validación de la corrida del informe (preliminares, diagramas obligatorios con marcador, índices coherentes, anexos A–E); verificar con `validate_run.py` sobre una corrida de prueba con y sin incidencias. Archivos: `.claude/skills/_shared/rules/report.py`, `.claude/skills/_shared/tests/test_report.py`

## 2. Playbook y skill `11-make-report`

- [ ] 2.1 Crear `common/11-report/guia.md` (reglas, contrato con las corridas, preliminares, figuras y capturas, anexos A–E, faltantes, formatos) y `models/` (`README.md`, `rep-0-caratula.md`, `rep-1-introducciones.md` con una introducción por capítulo de `indice.md`, `rep-2-resumen.md`, `rep-9-referencias.md`, `anexo-a.md`, `anexo-c.md`); verificar que cada modelo que nombra la guía existe. Archivos: `common/11-report/**`
- [ ] 2.2 Crear `.claude/skills/11-make-report/SKILL.md` (sin `-update`): fuentes, herramientas, reglas, flujo con plan, preguntas (curso, docente, enlaces del anexo A, HTML), resumen ejecutivo con `revisor-redactor`, construcción, anexos en HTML, validación y registro; verificar que el frontmatter tiene `name` y `description` y que todos los comandos citados existen en `report.py`. Archivos: `.claude/skills/11-make-report/SKILL.md`

## 3. Playbook y skills `09-make-operations`

- [ ] 3.1 Crear `common/09-operations/guia.md` (evidencia obligatoria por sección, tabla de métricas, escalado, costos, fallas y mitigaciones, relación integral, figuras, errores y checklist) y `models/` (`README.md`, `op-1-monitoreo.md`, `op-2-escalabilidad.md`, `op-3-fallos.md`, `op-4-relacion.md`, `consultas.sql` con el costo de OpenAI desde `chat.ejecuciones`); verificar que `consultas.sql` corre sin error contra el esquema de `db.md` en el entorno local. Archivos: `common/09-operations/**`
- [ ] 3.2 Crear `.claude/skills/09-make-operations/SKILL.md` con el flujo: prerrequisitos, inventario de evidencia (pide lo que falta), plan y confirmación, escritura de 5.1–5.4, figuras con `visuales.py construir`, revisor de redacción, validación y registro; verificar frontmatter y comandos citados. Archivos: `.claude/skills/09-make-operations/SKILL.md`
- [ ] 3.3 Crear `.claude/skills/09-make-operations-update/SKILL.md` (bifurcar con `runs.py fork`, cambiar solo lo afectado, reconstruir figuras afectadas, validar y registrar) y su `references/dependencias.md`; verificar frontmatter y que la tabla de dependencias cubre 5.1–5.4 y sus figuras. Archivos: `.claude/skills/09-make-operations-update/**`
- [ ] 3.4 Reglas de validación de la corrida de 09 (cuatro secciones con encabezado, figuras obligatorias con HTML y `leer-imagen`, capturas marcadas con su archivo, ninguna cifra sin archivo en `evidencia/`); verificar con `validate_run.py` sobre una corrida de prueba. Archivos: `.claude/skills/_shared/rules/operations.py`, `.claude/skills/_shared/tests/test_operations.py`

## 4. Playbook y skills `10-make-deployment-results`

- [ ] 4.1 Crear `common/10-deployment-results/guia.md` (despliegue desde los scripts reales, carriles base/app, tabla de pruebas por intención, indicadores, conclusiones por objetivo, lecciones y mejoras, anexos B, D y E, revisión de credenciales) y `models/` (`README.md`, `dr-1-despliegue.md`, `dr-2-pruebas.md`, `dr-3-conclusiones.md`, `anexo-b.md`, `anexo-d.md`, `anexo-e.md`, `consultas.sql` con los indicadores); verificar que `consultas.sql` corre sin error contra el esquema de `db.md` en el entorno local. Archivos: `common/10-deployment-results/**`
- [ ] 4.2 Crear `.claude/skills/10-make-deployment-results/SKILL.md` con el flujo: prerrequisitos (brief, 09, `project/app/infra`), lectura de scripts y plantillas, consultas de indicadores, plan y confirmación, escritura de 6.1–6.3 y anexos B, D, E, figura `despliegue-carriles`, revisor de redacción, validación y registro; verificar frontmatter y comandos citados. Archivos: `.claude/skills/10-make-deployment-results/SKILL.md`
- [ ] 4.3 Crear `.claude/skills/10-make-deployment-results-update/SKILL.md` y su `references/dependencias.md` (nuevas pruebas → 6.2, indicadores y conclusiones afectadas; nuevo script → 6.1, figura y anexo B); verificar frontmatter y la tabla de dependencias. Archivos: `.claude/skills/10-make-deployment-results-update/**`
- [ ] 4.4 Reglas de validación de la corrida de 10 (tres secciones, una prueba por intención, cada indicador con su archivo en `evidencia/`, una conclusión por objetivo específico del brief, anexo B sin credenciales); verificar con `validate_run.py` sobre corridas de prueba con y sin incidencias. Archivos: `.claude/skills/_shared/rules/deployment_results.py`, `.claude/skills/_shared/tests/test_deployment_results.py`

## 5. Integración

- [ ] 5.1 Ejecutar todas las pruebas de `_shared` y verificar que pasan. Archivos: `.claude/skills/_shared/tests/`
- [ ] 5.2 Recorrido en seco: con corridas de prueba mínimas de 09 y 10, ejecutar `report.py plan` y `report.py construir` en una carpeta temporal y verificar que el informe trae preliminares, capítulos 5 y 6, anexos B, D y E, y que `validate_run.py` no reporta incidencias. Borrar la carpeta temporal al terminar.
- [ ] 5.3 Verificar que ninguna skill nueva menciona `12-make-report`, `13-make-annex-html`, `common/structure/model1.md` ni conceptos de BI (`grep` sobre las carpetas creadas).

## Workflow follow-up

- Archivar el change cuando el usuario revise el resultado.
- Las skills 09 a 11 se ejecutan después de construir y desplegar el sistema en `project/app`.
