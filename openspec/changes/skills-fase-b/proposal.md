# Proposal

## Why

El informe del asistente RAG de ROMANTEX (`indice.md`) cierra con dos capítulos que solo se pueden escribir con el sistema ya desplegado (5: monitoreo, escalabilidad y disponibilidad; 6: despliegue y resultados) y con un armado final que incluye preliminares y anexos A a E. Las skills que hacían esto en el pipeline de BI (`11-make-conclusions`, `12-make-report`, `13-make-annex-html`) responden a otro índice y las retira `limpiar-pipeline-bi`. Este change define ya las skills de la fase B para que, al terminar de construir el sistema, solo haya que ejecutarlas.

## What Changes

- **Nueva skill `09-make-operations`** (y `09-make-operations-update`) con su playbook `common/09-operations/`: redacta 5.1 a 5.4 a partir de evidencia real del sistema desplegado (capturas y métricas de CloudWatch, configuración de auto scaling, estimación con AWS Pricing Calculator y consumo de OpenAI desde `chat.ejecuciones`). Figuras `ciclo-monitoreo`, `escalado-auto`, `relacion-integral` y, opcional, `failover`. Si falta una evidencia, la pide y no la inventa.
- **Nueva skill `10-make-deployment-results`** (y `10-make-deployment-results-update`) con su playbook `common/10-deployment-results/`: redacta 6.1 a 6.3 (proceso de despliegue con los scripts de `project/app/infra`, tabla de pruebas por intención desde `chat.ejecuciones`, conclusiones ligadas a cada objetivo específico del brief, lecciones y mejoras). Figura `despliegue-carriles`.
- **Nueva skill `11-make-report`** (sin `-update`) con su playbook `common/11-report/`: arma el informe completo en el orden de `indice.md` con preliminares (carátula, resumen ejecutivo, índice general, índice de figuras y tablas), referencias APA 7 y anexos A a E; genera además los anexos en HTML. **BREAKING:** reemplaza a `12-make-report` y `13-make-annex-html`.
- Los anexos cambian de origen: A (enlace y repositorio), B (Dockerfile, `next.config.js`, CloudFormation y scripts tomados de `project/app`), C (ficha técnica, CSV, aclaración de catálogo de demostración y créditos de imágenes), D (capturas de la consola AWS) y E (costos y consumo de créditos).
- Gráficas con datos `costos` (anexo E) e `indicadores` (6.2) quedan como opcionales: estas skills las usan solo si `plantillas-diagramas-infra` o un change posterior las crea.

## Capabilities

### New Capabilities
- `cloud-operations`: redacción de las secciones 5.1 a 5.4 (monitoreo, escalabilidad, tolerancia a fallos y relación integral) a partir de evidencia del sistema desplegado, con sus figuras.
- `deployment-results`: redacción de las secciones 6.1 a 6.3 (despliegue, pruebas y resultados, conclusiones y recomendaciones) a partir de los scripts, de `chat.ejecuciones` y de los objetivos del brief.

### Modified Capabilities
- `report-assembly`: el armado sigue `indice.md` (6 capítulos), lo hace `11-make-report`, agrega preliminares (resumen ejecutivo e índices) y anexos A a E con su nuevo origen.
- `annex-html`: la conversión de anexos a HTML pasa a ser un paso de `11-make-report`, sin skill propia.

## Impact

- **Skills nuevas:** `.claude/skills/09-make-operations/`, `09-make-operations-update/`, `10-make-deployment-results/`, `10-make-deployment-results-update/`, `11-make-report/`.
- **Playbooks nuevos:** `common/09-operations/`, `common/10-deployment-results/`, `common/11-report/` (cada uno con `guia.md` y `models/`).
- **Scripts:** `.claude/skills/_shared/report.py` (índice desde `indice.md`, carpeta `11-report`, preliminares, anexos A a E) y reglas de validación en `.claude/skills/_shared/rules/` para las tres carpetas nuevas. `doc_html.py` se reutiliza sin cambios de comportamiento.
- **No toca** `.claude/skills/_shared/pipeline.json`: su único dueño es `skills-fase-a`, que registra 09 a 11 con sus secciones y prerrequisitos.
- **Dependencias:** se aplica después de `limpiar-pipeline-bi`; las skills se ejecutan después de construir y desplegar el sistema (`project/app`). Usa las plantillas de `plantillas-diagramas-infra` y los tokens de `design-system-nube`.
