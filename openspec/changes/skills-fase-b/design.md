# Design

## Context

Ver `proposal.md` (Why). Estado del que se parte, después de `limpiar-pipeline-bi`:

- Quedan el kit compartido (`projectcfg.py`, `runs.py`, `validate_run.py`, `html_tpl.py`, `visuales.py`, `report.py`, `doc_html.py`, `redaccion.py`) y los estándares `common/citation-style`, `common/document-html` y `common/redaccion`.
- `report.py` lee hoy `common/structure/model1.md`, escribe en `project/12-report/` y conoce los anexos A a D con origen en 3.1 y 3.2.
- `pipeline.json` lo reescribe `skills-fase-a` e incluye ya 09, 10 y 11 con sus secciones (5.1–5.4, 6.1–6.3) y prerrequisitos. Este change no lo toca.
- Las plantillas de figura (`ciclo-monitoreo`, `escalado-auto`, `failover`, `relacion-integral`, `despliegue-carriles`) las crea `plantillas-diagramas-infra`; los tokens, `design-system-nube`.
- El sistema vive en `project/app/` (`backend/`, `frontend/`, `infra/`, `data/`) y las métricas por respuesta están en `chat.ejecuciones` (`db.md`).

## Goals / Non-Goals

**Goals:**
- Dejar listas las tres skills de la fase B, con el mismo patrón que las de la fase A (corrida versionada, `-update` por bifurcación, validación, registro, revisor de redacción).
- Que cada cifra de los capítulos 5 y 6 sea trazable a una evidencia guardada en la corrida.
- Adaptar el armado del informe a `indice.md` sin reescribir el motor de `report.py`.

**Non-Goals:**
- Construir o desplegar el sistema, o capturar la evidencia: eso es de los changes de `project/app` y del equipo.
- Crear plantillas HTML (incluidas las opcionales `costos` e `indicadores`).
- Editar `pipeline.json`, las skills 00 a 08 o sus playbooks.

## Decisions

### 1. Evidencia como archivos de la corrida
Cada corrida de 09 y 10 guarda su evidencia en `evidencia/` (capturas `.png`, exportaciones de CloudWatch en `.csv`/`.json`, la estimación de Pricing Calculator en `.pdf` o su enlace, y el resultado de las consultas a `chat.ejecuciones` en `.csv`). Las capturas que van al informe se marcan con `<!-- captura: <id> -->` y viven en `capturas/<id>.png`, como ya entiende `report.py`.
*Alternativa descartada:* consultar la base en vivo al armar el informe. La base solo existe mientras la app está levantada (`up.sh`/`down.sh`), así que el informe no puede depender de ella.

### 2. Consultas de indicadores versionadas en el playbook
Las consultas SQL que calculan los indicadores (consultas resueltas, búsquedas que llegan a una tela, comparaciones, derivaciones, costo de OpenAI) se definen una vez en `common/10-deployment-results/models/consultas.sql` y `common/09-operations/models/consultas.sql`. La skill indica ejecutarlas con el usuario `carga` mientras la app está levantada (o contra una restauración local del respaldo) y guarda la salida en `evidencia/`.
*Alternativa descartada:* que la skill calcule los indicadores a mano desde capturas: es propenso a errores y no reproducible.

### 3. Anexos según quién tiene el material
B, D y E los produce `10-make-deployment-results`, porque usa el código de `project/app`, las capturas de consola y los costos que ya revisa. A y C los arma `11-make-report` con datos que entrega el usuario (enlaces) y con `project/app/data` (ficha, CSV, créditos), porque no pertenecen a ninguna sección.
*Alternativa descartada:* una skill propia de anexos: suma un paso sin contenido nuevo.

### 4. `11-make-report` absorbe `13-make-annex-html`
La conversión de anexos a HTML pasa a ser el subcomando `report.py anexos` llamado desde el flujo de `11-make-report` (con opción de ejecutarlo solo). Se mantiene `doc_html.py` y la comprobación de que el HTML coincide con su Markdown.

### 5. Índice desde `indice.md`
`report.py` deja de leer `common/structure/model1.md` y parsea `indice.md` (`## CAP: N – título`, `**N.M Título**`, viñetas con «Diagrama:» y «Diagrama (opcional):»). Las marcas de diagrama obligatorio salen de la nota final de `indice.md`. La carpeta pasa a `11-report` y el paso a `11-make-report`.
*Alternativa descartada:* mantener un `model1.md` paralelo: duplicaría el índice y se desfasaría.

### 6. Preliminares generados del propio informe
El índice general y el de figuras y tablas se generan después de numerar, recorriendo los encabezados y marcadores ya finales. El resumen ejecutivo lo redacta la skill (no el script) desde el brief y las secciones disponibles, se pasa por `revisor-redactor` y se guarda como `preliminares/resumen.md` en la corrida; `report.py` solo lo inserta.

### 7. Conclusiones dentro de 6.3
Las conclusiones dejan de ser un capítulo aparte: van en 6.3 con una por objetivo específico del brief. El estado (cumplido, parcial, no comprobado) se apoya en un indicador de 6.2 o en una evidencia del capítulo 5; no hay metas de KPI como en BI.

## Risks / Trade-offs

- [La app se apaga y se pierde la evidencia] → Las skills piden guardarla en la corrida antes de `down.sh`; las consultas también corren contra un respaldo restaurado en local (`docker compose`).
- [Plantillas de figura no listas al ejecutar] → Las figuras opcionales se omiten con aviso; las obligatorias bloquean el registro de su sección hasta que exista la plantilla.
- [`chat.ejecuciones` con pocas filas] → 6.2 informa el tamaño de la muestra junto a cada indicador y 6.3 no generaliza más allá.
- [Credenciales en el anexo B] → El armado del anexo B revisa que ningún archivo copiado contenga claves (patrones de API key, contraseñas, ARNs de SSM con valor) y se detiene si encuentra una.
- [Cambio en `report.py` rompe pruebas existentes] → Las pruebas del armado se actualizan en el mismo grupo de tareas que el cambio.

## Migration Plan

1. Aplicar después de `limpiar-pipeline-bi` (que borra `12-make-report`, `13-make-annex-html` y `common/12-report`).
2. Los modelos de `common/12-report/models/` los borra `limpiar-pipeline-bi`; los de `common/11-report/models/` se escriben nuevos para `indice.md`, usando como referencia lo que `report.py` (que se conserva) espera de cada modelo.
3. Sin datos que migrar: `project/` está vacío.

## Open Questions

- Formato exacto de la carátula (logo de la universidad, orden de los campos): se resuelve con el usuario al ejecutar `11-make-report`, sin cambiar las specs.
