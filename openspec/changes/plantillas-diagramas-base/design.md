# Design

## Context

- **Pipeline actual:** `common/html/_build/` compila cada visual (`src/visuales/<v>/` con `meta.json`, `modelo.js`, `Vista.jsx` e `index.jsx`) a un HTML autónomo, con esbuild y Tailwind, y las fuentes incrustadas en base64. `html_tpl.py` copia la plantilla sustituyendo los bloques de tokens y datos, y `visuales.py` registra cada visual con su extractor. Las pruebas viven en `_build/test/` (`modelo.mjs`, `montar.mjs` y `svg.mjs`).
- **Componentes actuales:** los de `src/ui/` (panel, tarjeta, lámina, tabla…) son del estilo editorial de BI y no tienen piezas de diagrama.
- **Requisitos:** ver `specs/report-visuals/spec.md` y `specs/diagramas-contexto-solucion/spec.md`.
- **Restricciones:**
  - Tokens de `design-system-nube`: oscuro por defecto, grises, acento `#F59E0B`.
  - Iconos oficiales sin alterar.
  - Sin recursos externos.
  - Este change no toca la capability `design-system`.

## Goals / Non-Goals

**Goals:**
- Una base de diagrama (iconos, primitivas SVG, lienzo con cuadrícula) que `plantillas-diagramas-infra` reutilice sin redefinir estilos.
- Las siete plantillas de los capítulos 1 y 2, cada una con sus pruebas.

**Non-Goals:**
- Plantillas de los capítulos 3 a 6, incluida `arquitectura-aws` (change `plantillas-diagramas-infra`).
- Definir tokens o el DESIGN.md (change `design-system-nube`).
- Borrar `bmc`, `pestel`, `arquitectura-bi` y `modelo-datos` (change `limpiar-pipeline-bi`).
- Gráficas con datos (`costos`, `indicadores`): se deciden en la fase B.
- Acomodo automático de grafos.

## Decisions

### D1. Iconos como SVG versionados con un manifiesto
`src/iconos/` guarda los SVG originales en `aws/`, `aws-grupo/` y `marca/`, junto con un `iconos.json`: id → archivo, título, fuente, versión y licencia. El build lee de `datos` los ids usados (recorriendo el mock) e incrusta solo esos como `<symbol>` en un sprite inline. Los componentes los referencian con `<use href="#icono-aws-s3">`.
- *Alternativa:* un paquete npm de iconos AWS. Se descarta porque no son siempre la versión oficial vigente ni traen los iconos de grupo.
- *Alternativa:* iconos externos por URL. Rompe la regla de un archivo autónomo.
- *Obtención:* descarga manual única del paquete oficial *AWS Architecture Icons* (SVG, tamaño 48) y de los kits de marca (OpenAI, Meta/WhatsApp, Docker, PostgreSQL, Python, FastAPI, Vercel/Next.js, LangChain). Un script `iconos/importar.mjs` copia desde una carpeta local a `src/iconos/`, normaliza solo los nombres de archivo y valida el SVG sin tocar sus colores ni su `viewBox`.

### D2. Variantes de logo por tema
`iconos.json` admite `claro` y `oscuro` para los logos monocromos oficiales (OpenAI, Next.js). El componente elige según `data-theme`. Nunca se aplica `fill` ni `filter` a un icono.

### D3. Primitivas SVG en `src/ui/diagrama/`
Exporta `Lienzo` (SVG con cuadrícula `col/fila` → px y `viewBox` calculado), `Nodo`, `Grupo`, `Flecha`, `Chip`, `TarjetaTabla` y `Cardinalidad`, más `rutas.js`, una función pura para trazar líneas ortogonales entre anclas.
- Todas leen color de las variables CSS de los tokens: `--c-borde`, `--c-superficie`, `--c-texto-2` y `--c-acento`.
- `resaltar` cambia el trazo a acento, `logica` lo cambia a punteado y `gestionada` apaga la tarjeta a gris.
- Este es el contrato público que usará `plantillas-diagramas-infra`. Se documenta en `src/ui/diagrama/README.md` con las props de cada primitiva.
- *Alternativa:* HTML con CSS grid y conectores en un SVG superpuesto. Se descarta porque el SVG único captura mejor a PNG y escala sin desalinear las flechas.

### D4. Posiciones fijas por datos
Cada nodo o tabla trae `{col, fila}` (y `ancho` opcional) en una cuadrícula de 8 px × módulo. El modelo convierte a coordenadas y calcula anclas, y el trazado es ortogonal con esquinas redondeadas. A 360 px, el contenedor tiene `overflow-x: auto` y el SVG conserva su tamaño natural.
- *Alternativa:* elkjs o dagre. Generan cruces impredecibles y pesan más de 300 KB. Se descartan, como en el ROADMAP.

### D5. Esquemas de datos por plantilla
- `foda`: `{cuadrantes: {fortalezas[], oportunidades[], debilidades[], amenazas[]}}`.
- `ishikawa`: `{efecto, espinas: [{nombre, causas[]}]}`, de 4 a 5 espinas.
- `grafo-agente`: `{nodos: [{id, tipo: inicio|decision|paso|fin, etiqueta, icono?, col, fila}], aristas: [{de, a, etiqueta?, resaltar?, bucle?}]}`.
- `bd-relaciones`: `{esquemas: [{id, nombre, col, fila, ancho, alto}], tablas: [{id, esquema, llaves[], col, fila, gestionada?}], relaciones: [{de, a, card: "1:1"|"1:N"|"N:M", logica?, etiqueta?}]}`.
- `bd-caminos`: `{caminos: [{intencion, pasos: [{objeto, esquema, usuario?}]}]}`.
- `bd-esquema`: `{esquema, tablas: [{id, columnas: [{nombre, tipo, pk?, fk?, uk?}], col, fila, gestionada?, nota?}], relaciones: [...]}`.
- `modelos-servicio`: `{columnas: [{modelo: IaaS|PaaS|SaaS, gestiona, servicios: [{nombre, icono}]}]}`.

Los mocks salen de `db.md`, `solucion.md` e `indice.md`, con datos reales del proyecto.

### D6. Registro en `visuales.py`
Se agregan las entradas de los siete visuales con skill, carpeta, sección y título según la tabla de la spec: **solo metadatos**. Los extractores (corrida → datos de la plantilla) son de `skills-fase-a`, en `figuras_informe.py`. Para `bd-*` y `grafo-agente`, que necesitan posiciones, el extractor lee un JSON de la corrida (`modelo-bd.json`, `grafo.json`) con el formato de D5, que es el contrato: este change lo define y `skills-fase-a` lo produce.

### D7. Build
`build.mjs` agrega un paso: después de leer `mock.json`, junta los ids de icono y arma el sprite. `html_tpl.py copiar` recibe los iconos de los datos reales: el HTML compilado incluye el sprite completo de los iconos *permitidos* por la plantilla, declarados en `meta.json` como `iconos: [...]`, y los datos solo pueden usar esos. Así se cumple «solo los usados» sin recompilar por corrida.

## Risks / Trade-offs

- [Licencias de logos de marca] → Se usa solo el kit oficial de cada marca y se registra la licencia. Los logos sirven para identificar la tecnología, no para insinuar respaldo de la marca.
- [Peso del HTML con muchos SVG de AWS] → Sprite solo con los permitidos por plantilla. Además se comprueba con un límite en la prueba de 600 KB por HTML.
- [Colores AWS en conflicto con el acento naranja (Compute es naranja)] → El acento se usa solo en trazos y chips, nunca como relleno de nodo. La guía lo deja explícito en `src/ui/diagrama/README.md`.
- [Posiciones fijas laboriosas] → Los mocks traen un layout ya resuelto que las skills copian y ajustan. Se agrega una cuadrícula de ayuda visible con `?rejilla=1`.
- [El change 1 también puede tocar `report-visuals`] → Este change es el único que lo modifica. `limpiar-pipeline-bi` solo borra archivos y deja la spec a cargo de este change.

## Migration Plan

1. Se aplica después de `design-system-nube`, con `limpiar-pipeline-bi` ya archivado.
2. Se reescriben `foda` e `ishikawa` y los mocks antiguos se reemplazan.
3. `npm run build` y `html_tpl.py comprobar` deben pasar. Si algo falla, se restaura `common/html/` desde el control de versiones del usuario.

## Open Questions

- Versión exacta del paquete AWS Architecture Icons que se descargue (la vigente al aplicar): se anota en `iconos.json`.
