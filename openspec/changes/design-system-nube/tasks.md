# Tasks

> Requisito: `limpiar-pipeline-bi` aplicado y archivado. Cada tarea indica sus archivos entre corchetes. No se usa git.

## 1. Tokens base

- [ ] 1.1 Reescribir los tokens base con la paleta de `design.md` §1 (oscuro y claro, roles `superficie-elevada`, `linea`, `grupo`, series sobrias), `radio.xl`, `radio.pastilla`, escala tipográfica nueva y familia Inter con respaldo; `tema-defecto: "oscuro"`; agregar los pares `linea/superficie` (interfaz). [`.claude/skills/02-design-system/references/tokens-base.json`] Verificar: cada par de `pares` cumple su mínimo calculado con `rules/design_system.py:contraste` en ambos temas.
- [ ] 1.2 Ajustar `serie-1` a `serie-8` hasta que cada una cumpla 3 : 1 sobre `superficie` en ambos temas y anotar los valores finales en la tabla de `design.md`. [`tokens-base.json`, `openspec/changes/design-system-nube/design.md`] Verificar: el validador no informa pares de serie.

## 2. Validador

- [ ] 2.1 Actualizar las reglas: `CLAVES_COLOR` con `acento-fuerte`, `superficie-elevada`, `linea`, `grupo`; comprobar que `export/tokens.css` y `export/tema-tailwind.css` existen y que cada `--c-<clave>` de `tokens.css` coincide con `tokens.json`. [`.claude/skills/_shared/rules/design_system.py`] Verificar: pruebas de 2.2.
- [ ] 2.2 Actualizar las pruebas: tokens base válidos, rol de diagrama ausente informado, exportación ausente informada, valor desalineado en `tokens.css` informado. [`.claude/skills/_shared/tests/test_design_system.py`, `test_validate_run.py` si usa tokens] Verificar: `python3 -m pytest .claude/skills/_shared/tests/test_design_system.py -q` pasa.

## 3. Exportación al frontend

- [ ] 3.1 Crear el script que genera `export/tokens.css` (`:root, [data-theme="oscuro"]` y `[data-theme="claro"]` con `--c-*`, `--radio-*`, `--t-*`, `--fuente*`, `--sombra-*`) y `export/tema-tailwind.css` (`@theme inline` con nombres shadcn/ui más `primary-strong`, `line`, `group`, `elevated`, `serie-N`), solo con biblioteca estándar. [`.claude/skills/02-design-system/scripts/exportar_tokens.py`] Verificar: ejecutarlo sobre `tokens-base.json` en el scratchpad y comprobar que el validador de 2.1 no informa desalineación.
- [ ] 3.2 Reutilizar el mismo mapeo en `_build/src/styles.css` (bloque `@theme inline` con los roles nuevos `--color-line`, `--color-group`, `--color-elevated`, `--radius-xl`, `--radius-full`), para que plantillas y frontend compartan nombres. [`common/html/_build/src/styles.css`] Verificar: `grep` de cada `--color-*` de `tema-tailwind.css` en `styles.css`.

## 4. Biblioteca HTML

- [ ] 4.1 Reemplazar el lienzo de «noche viva» (resplandores radiales) por fondo plano oscuro y ajustar sombras y bordes al estilo de la referencia. [`common/html/_build/src/styles.css`, `common/html/_build/src/ui/*.jsx` solo si usan resplandores] Verificar: revisión visual en el paso 4.4.
- [ ] 4.2 Incrustar Inter variable (subconjunto latino) desde `@fontsource-variable/inter` como `@font-face` en base64 en la compilación. [`common/html/_build/package.json`, `common/html/_build/build.mjs` o `styles.css`] Verificar: `index.html` compilado no tiene URLs externas (`grep -c "https://" ` en recursos = 0) y la fuente se ve igual sin conexión.
- [ ] 4.3 Reescribir las reglas visuales: principios del tema oscuro de nube, uso del acento, iconos y logos sin recolorear, grupos punteados, flechas `linea` y flujo principal en `acento`, chips pastilla, tipografía, espacio y forma, componentes y la sección de proporción de diapositiva; quitar lo de BI. [`common/html/DESIGN.md`] Verificar: `grep -niE "power bi|noche viva|terracota|modelo estrella"` no devuelve nada.
- [ ] 4.4 Recompilar y dejar la vista previa con los tokens base y su mock. [`common/html/vista-previa/index.html`, `mock.json`, `README.md`, `common/html/_build/manifiesto.json`] Verificar: `cd common/html/_build && npm install && npm run build` y `python3 .claude/skills/_shared/html_tpl.py comprobar` sin incidencias; revisión en oscuro, claro y 360 px sin desplazamiento horizontal.

## 5. Skills

- [ ] 5.1 Reescribir `02-design-system`: descripción (tema oscuro de nube con acento naranja), preguntas mínimas, flujo con el paso de exportación (`exportar_tokens.py`) y estructura de salida con `export/`. [`.claude/skills/02-design-system/SKILL.md`] Verificar: `grep -niE "claude|terracota|serif|power bi"` sin resultados en la skill.
- [ ] 5.2 Reescribir `references/design-base.md` como `DESIGN.md` modelo coherente con los tokens base (roles de diagrama, componentes, uso del acento, iconos sin recolorear). [`.claude/skills/02-design-system/references/design-base.md`] Verificar: el validador de la corrida de 6.1 no informa tokens inexistentes.
- [ ] 5.3 Ajustar `render_preview.py` si cambian las claves o la tipografía de la vista previa. [`.claude/skills/02-design-system/scripts/render_preview.py`] Verificar: genera `preview.html` en el scratchpad sin errores.
- [ ] 5.4 Actualizar `02-design-system-update`: regenerar `preview.html` y `export/` cuando cambie un token; tabla de dependencias con la columna `export/`. [`.claude/skills/02-design-system-update/SKILL.md`, `references/dependencias.md`] Verificar: lectura de la skill; la cadena «cambiar el acento» incluye `export/`.

## 6. Playbook

- [ ] 6.1 Reescribir la guía: principios (oscuro, plano, un acento), roles de color con los de diagrama, variante clara para el documento, tipografía Inter, forma, exportación al frontend, iconos de marca, errores frecuentes y checklist. [`common/02-design-system/guia.md`] Verificar: `grep -niE "terracota|claude|power bi|noche viva"` sin resultados.
- [ ] 6.2 Actualizar los modelos `ds-0-brief` (preguntas mínimas), `ds-1-tokens` (claves nuevas y ejemplo con el tema base), `ds-2-componentes` (chips pastilla, nodo de diagrama) y `ds-3-design-md` (sección de exportación). [`common/02-design-system/models/*.md`] Verificar: cada plantilla conserva ficha, instrucciones, formato, ejemplo y checklist.

## 7. Verificación integral

- [ ] 7.1 Simular una corrida completa en el scratchpad (tokens base → `DESIGN.md` desde `design-base.md` → `preview.html` → `export/`) y validarla. Verificar: `python3 .claude/skills/_shared/validate_run.py <corrida>` sin incidencias; abrir `preview.html` en oscuro y claro.

## Workflow follow-up

- Archivar con `/opsx:archive design-system-nube` después de verificar.
- Desbloquea `plantillas-diagramas-base` y el change `chat-streaming` del frontend (que consumirá `export/`).
