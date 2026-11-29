# Tasks

## 1. Registro de iconos

- [ ] 1.1 Descargar el paquete oficial AWS Architecture Icons (SVG) y los kits oficiales de OpenAI, WhatsApp, Docker, PostgreSQL, Python, FastAPI, Next.js y LangChain/LangGraph a una carpeta local fuera del repo (sin versionarla); verificar que cada kit trae su archivo de licencia o términos de uso
- [ ] 1.2 Crear `common/html/_build/src/iconos/importar.mjs` que copie desde esa carpeta a `src/iconos/{aws,aws-grupo,marca}/`, normalice solo nombres de archivo y rechace SVG con recursos externos; verificar con una prueba que el SVG copiado es byte a byte igual al original salvo el nombre — archivos: `src/iconos/importar.mjs`, `test/iconos.mjs`
- [ ] 1.3 Importar los iconos del proyecto con estos ids exactos, que también usa `plantillas-diagramas-infra`: `aws:s3`, `aws:cloudfront`, `aws:ecs`, `aws:fargate`, `aws:ecr`, `aws:alb`, `aws:rds`, `aws:ssm`, `aws:cloudwatch`, `aws:cloudformation`, `aws:sns`, `aws:iam`; grupos `aws-grupo:nube`, `aws-grupo:region`, `aws-grupo:vpc`, `aws-grupo:az`, `aws-grupo:subred-publica`, `aws-grupo:subred-privada`; marcas `marca:openai`, `marca:whatsapp`, `marca:docker`, `marca:postgresql`, `marca:python`, `marca:fastapi`, `marca:nextjs`, `marca:langchain`, `marca:langgraph`; verificar que existen en `src/iconos/` — archivos: `src/iconos/**`
- [ ] 1.4 Escribir `src/iconos/iconos.json` (id → archivo, título, fuente, versión, licencia, variantes `claro`/`oscuro` para logos monocromos) y `src/iconos/README.md` con procedencia y la regla de no alterar; verificar con una prueba que todo id del manifiesto apunta a un archivo existente y tiene licencia — archivos: `src/iconos/iconos.json`, `src/iconos/README.md`, `test/iconos.mjs`
- [ ] 1.5 Agregar a `build.mjs` el sprite inline con los iconos declarados en `meta.json` (`iconos: [...]`) y el error ante un id inexistente; verificar compilando una plantilla de prueba con y sin iconos (la sin iconos no contiene `<symbol`) — archivos: `common/html/_build/build.mjs`, `test/iconos.mjs`

## 2. Primitivas de diagrama

- [ ] 2.1 Crear `src/ui/diagrama/rutas.js` (cuadrícula col/fila → px, anclas y trazado ortogonal con esquinas redondeadas) como función pura; verificar con pruebas de coordenadas y rutas en `test/modelo.mjs`
- [ ] 2.2 Crear `Lienzo`, `Nodo`, `Grupo`, `Flecha`, `Chip`, `TarjetaTabla` y `Cardinalidad` en `src/ui/diagrama/`, con color solo por variables de tokens, props `resaltar`, `logica` y `gestionada`, e iconos por `<use>`; verificar con `test/svg.mjs` que ningún elemento usa colores literales y que los iconos no reciben `fill` ni `filter`
- [ ] 2.3 Implementar la pata de gallo (1:1, 1:N, N:M) en `Cardinalidad`; verificar con una prueba de SVG que `1:N` dibuja marca simple y pata de gallo en los extremos correctos
- [ ] 2.4 Implementar la selección de variante de logo por `data-theme` y el desplazamiento horizontal a 360 px en `Lienzo`; verificar con jsdom que cambia el `href` del logo al cambiar el tema
- [ ] 2.5 Documentar el contrato público de las primitivas (props, ejemplos y reglas de color) en `src/ui/diagrama/README.md` para `plantillas-diagramas-infra`; verificar que cada primitiva exportada aparece documentada

## 3. Plantillas del capítulo 1

- [ ] 3.1 Reescribir `foda` (matriz de cuatro cuadros, sin estrategias, «Sin ítems» si un cuadro está vacío) con `modelo.js`, `Vista.jsx`, `meta.json`, `common/html/foda/mock.json` de ROMANTEX y `README.md`; verificar con `test/modelo.mjs` y `test/montar.mjs` que datos con estrategias solo muestran los cuadros
- [ ] 3.2 Reescribir `ishikawa` (efecto en acento, 4 a 5 espinas libres, aviso si hay otra cantidad) con su mock (efecto «Dificultad del cliente para elegir la tela adecuada» y espinas Información, Proceso, Tecnología, Cliente y Tiempo) y su README; verificar con pruebas para 5 espinas válidas y 6 inválidas

## 4. Plantillas del capítulo 2

- [ ] 4.1 Crear `grafo-agente` (nodos inicio/decisión/paso/fin, bucle de reintento con chip, camino resaltado) con mock según el grafo de `solucion.md` §5 e `indice.md` 2.1, declarando iconos LangGraph, OpenAI y WhatsApp; verificar con pruebas de modelo y montaje (bucle presente, aristas resaltadas en acento)
- [ ] 4.2 Crear `bd-relaciones` (grupos por esquema, tablas con llaves, relaciones con cardinalidad, punteadas las lógicas) con mock según `db.md` §3.1 y posiciones fijas; verificar con pruebas que las cuatro agrupaciones y las relaciones lógicas punteadas aparecen
- [ ] 4.3 Crear `bd-caminos` (intención → objetos de la base → usuario de BD) con mock según `db.md` §3.2; verificar con una prueba que el camino «consulta» muestra el chip `sql_lector`
- [ ] 4.4 Crear `bd-esquema` (columnas con tipo y PK/FK/UK, pata de gallo, tablas gestionadas en gris con etiqueta) con un mock por esquema (`negocio` como `mock.json` y los otros tres en `ejemplos/` del README); verificar construyendo los cuatro y comprobando título y tablas `checkpoint*` en gris
- [ ] 4.5 Crear `modelos-servicio` (columnas IaaS/PaaS/SaaS con iconos oficiales) con mock de ECS Fargate, RDS, S3, CloudFront y OpenAI; verificar con una prueba de montaje que cada servicio cae en su columna con su icono

## 5. Registro en el kit

- [ ] 5.1 Registrar en `.claude/skills/_shared/visuales.py` los siete visuales (plantilla, skill, carpeta, sección, título, propósito y texto «leer la imagen») con la numeración de `indice.md` (solo metadatos; los extractores los crea `skills-fase-a` en `figuras_informe.py`); verificar con pruebas de `_shared/tests` que `visuales.py origen --visual ishikawa` responde `04-make-problem-objectives`, sección 1.4, y que falta de tabla da error claro
- [ ] 5.2 Actualizar `common/html/README.md` (tabla de plantillas, iconos, primitivas y cómo agregar un visual con iconos); verificar que los enlaces de la tabla apuntan a carpetas existentes

## 6. Integración

- [ ] 6.1 Ejecutar `npm run build` y `python3 .claude/skills/_shared/html_tpl.py comprobar`; verificar que todas las plantillas compilan, pesan menos de 600 KB y coinciden con sus fuentes
- [ ] 6.2 Revisar cada plantilla en tema oscuro, tema claro y 360 px (captura con Playwright) y que «Copiar imagen» / «Descargar imagen» generan el PNG sin los botones; verificar dejando las capturas en la carpeta de pruebas y sin incidencias abiertas

## Workflow follow-up

- Aplicar después de archivar `limpiar-pipeline-bi` y `design-system-nube`.
- Archivar este change antes de aplicar `plantillas-diagramas-infra`.
