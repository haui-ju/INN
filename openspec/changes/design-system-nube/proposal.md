# Proposal

## Why

El proyecto pasó del informe de Inteligencia de Negocios al informe de nube del asistente RAG de ROMANTEX. El sistema de diseño actual («noche viva» con acento amarillo de Power BI, aún descrito en la skill como «estilo Claude» terracota) no corresponde ni a la referencia visual elegida (`desing/1795981756444700781.png`: oscuro, grises, un acento naranja) ni a los nuevos usos: diagramas de AWS con iconos oficiales, figuras para un documento Word y el frontend del chat, que debe leer los mismos tokens. Es el segundo change de la ruta: los changes de plantillas (`plantillas-diagramas-base`, `plantillas-diagramas-infra`) y el frontend (`chat-streaming`) dependen de él.

## What Changes

- **BREAKING** Nuevo tema base oscuro de nube en `tokens-base.json`: fondo `#0E0E0F`, superficie `#1A1A1C`, superficie elevada `#232326`, borde `#2A2A2D`, texto `#F2F2F2`, texto secundario `#8A8A8F`, un solo acento naranja-ámbar `#F59E0B`, verde de estado `#4ADE80`, rojo suave; radios de 16 a 20 px en tarjetas y chips tipo pastilla; una sans geométrica incrustable. Reemplaza al tema amarillo/azul violeta y a la descripción «estilo Claude».
- Oscuro por defecto (`tema-defecto: "oscuro"`) y una variante clara con la misma familia de naranja, pensada para pegar las figuras en el documento Word.
- Tokens nuevos para diagramas: `superficie-elevada`, `linea` (flechas y conectores), `grupo` (borde punteado de grupos tipo VPC o esquema), y series de color sobrias que acompañan al naranja.
- Reglas de uso nuevas: el naranja solo resalta (flujo principal, PK, la restricción clave, lo activo); los iconos oficiales de AWS y los logos de marca nunca se recolorean ni se deforman: el sistema se aplica a lo que los rodea.
- **Exportación para el frontend**: cada corrida deja, además de `tokens.json`, `DESIGN.md`, `preview.html` y `README.md`, una carpeta `export/` con `tokens.css` (variables CSS por tema) y `tema-tailwind.css` (tema de Tailwind v4 con nombres compatibles con shadcn/ui), que el frontend Next.js copia sin transformar.
- Se reescriben la skill `02-design-system` y `02-design-system-update` (descripción, flujo, referencias `tokens-base.json` y `design-base.md`, `render_preview.py` y la exportación), el playbook `common/02-design-system/` (guía y modelos `ds-*`), `common/html/DESIGN.md` y la plantilla `vista-previa` con los tokens base del `_build`.

## Capabilities

### New Capabilities
<!-- Ninguna: la exportación al frontend es parte del sistema de diseño. -->

### Modified Capabilities
- `design-system`: cambia el tema base (de «estilo Claude»/amarillo a oscuro de nube con acento naranja), la estructura de salida (se agrega `export/` para el frontend), los tokens obligatorios (roles de diagrama), las preguntas de la skill (la referencia visual ya está decidida) y las reglas visuales de `common/html/DESIGN.md` (uso del naranja e iconos de marca sin recolorear).

## Impact

- **Skills:** `.claude/skills/02-design-system/` (SKILL.md, `references/tokens-base.json`, `references/design-base.md`, `scripts/render_preview.py`, script nuevo de exportación) y `.claude/skills/02-design-system-update/` (SKILL.md, `references/dependencias.md`).
- **Playbook:** `common/02-design-system/guia.md` y `models/ds-0-brief.md` a `ds-3-design-md.md`.
- **Biblioteca HTML:** `common/html/DESIGN.md`, `common/html/vista-previa/` (`index.html`, `mock.json`, `README.md`) y `common/html/_build/src/styles.css` (lienzo y tema); recompilar con `npm run build`. Las plantillas que sigan existiendo tras `limpiar-pipeline-bi` se recompilan con los nuevos tokens base.
- **Validación:** `.claude/skills/_shared/rules/design_system.py` (claves de color nuevas, pares de contraste, existencia de `export/`).
- **Consumidores:** `plantillas-diagramas-base`, `plantillas-diagramas-infra` y el frontend de `project/app/frontend` (change `chat-streaming`).
- **Orden:** se aplica después de `limpiar-pipeline-bi`.
