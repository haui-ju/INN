# Design

## Context

- El sistema de compilación de `common/html/_build/` ya existe: cada visual vive en `src/visuales/<nombre>/` (`meta.json`, `modelo.js` puro, `Vista.jsx`, `index.jsx`), `npm run build` genera el `index.html` autónomo y `html_tpl.py` copia, limpia y comprueba. Ver `common/html/README.md`.
- Este change se apoya en dos changes anteriores que aún no están aplicados:
  - `design-system-nube`: tokens oscuros, grises y naranja, con variante clara.
  - `plantillas-diagramas-base`: registro de iconos (`aws:*`, `aws-grupo:*`, `marca:*`) y componentes de diagrama (nodo con icono, grupo punteado, flecha, chip de etiqueta, tarjeta).
- Los datos de ejemplo salen de `solucion.md` (secciones 8 a 11), `db.md` (sección 5) e `indice.md` (capítulos 3 a 6).

## Goals / Non-Goals

**Goals:**
- Doce plantillas que solo componen piezas de la base: este change no crea componentes de diagrama nuevos salvo los propios de un diagrama (la pila de capas, el ciclo).
- Esquemas de datos simples y declarativos, para que las skills 07 a 10 los llenen desde las tablas de sus secciones.
- Un `arquitectura-aws` que se vea profesional, como el diagrama principal del informe.

**Non-Goals:**
- Extractores (corrida → datos de la plantilla): los hacen `skills-fase-a` (caps 3 y 4) y `skills-fase-b` (caps 5 y 6). Este change sí registra en `visuales.py` los metadatos de sus doce plantillas (sección, skill, título), igual que `plantillas-diagramas-base`. Los formatos de las familias lienzo, secuencia y bloques son el contrato que esas skills producen (por ejemplo `arquitectura.json`).
- Gráficas con datos (`costos`, `indicadores`): se deciden en la fase B.
- Acomodo automático de nodos (elkjs u otro).

## Decisions

### 1. Tres familias de esquema de datos
Las doce plantillas comparten tres formas de datos, aunque cada una tenga su propia vista:

| Familia | Esquema | Plantillas |
|---|---|---|
| **Lienzo** | `grupos[]` (id, tipo, nombre, icono, padre, col, fila, ancho, alto), `nodos[]` (id, icono, etiqueta, detalle, grupo, col, fila, resaltado), `conexiones[]` (de, a, etiqueta, tipo, resaltado) | `arquitectura-aws`, `region-zonas`, `accesos-bd`, `escalado-auto`, `failover` |
| **Secuencia** | `etapas[]` (id, icono, titulo, detalle, comando, resaltado), `cerrada` (bool) | `pipeline-contenedores`, `respaldo-energia`, `relacion-integral`, `ciclo-monitoreo` |
| **Bloques** | `bloques[]` (titulo, icono, elementos[], resaltado) y `orden` (`apilado` o `lado-a-lado`) | `responsabilidad-compartida`, `capas-virtualizacion`, `despliegue-carriles` |

Así las skills aprenden tres formatos en vez de doce. Una alternativa era un esquema propio por plantilla, pero eso multiplica extractores y pruebas sin ningún beneficio visual. Otra era una sola plantilla genérica por familia, pero el usuario pidió un diseño propio por diagrama: cada uno tiene su `Vista.jsx`, aunque compartan el esquema.

`accesos-bd` agrega a su esquema de lienzo una `matriz` (`usuarios[]`, `esquemas[]`, `permisos[usuario][esquema]`) y las banderas `sin_acceso` y `restringido`. `escalado-auto` agrega `antes`, `despues` y `regla`.

### 2. Posiciones fijas en una rejilla
Los nodos del lienzo se ubican por `col` y `fila` en una rejilla de 12 columnas. Las flechas se trazan de forma ortogonal entre los bordes de los nodos, con un punto de quiebre opcional (`via`) por conexión. La alternativa, elkjs, ordena solo, pero deja cruces y huecos raros en un diagrama de 15 nodos, y el 4.1 es el que más se mira.

### 3. Estado de error y estado resaltado por token
El rojo de estado (la X del failover) y el naranja de acento salen de los tokens de `design-system-nube`, no de valores fijos. Los iconos nunca cambian de color: lo que se resalta es el borde del nodo, la flecha o el chip.

### 4. Adaptación a 360 px
- **Secuencias:** pasan de fila a columna.
- **Bloques:** se apilan.
- **Lienzo:** se escala proporcionalmente dentro de un contenedor con desplazamiento horizontal. No se reacomoda, porque eso rompería las posiciones fijas. La imagen siempre se exporta al tamaño de diseño, no al de la pantalla.

### 5. Partición del change
Son unas 50 tareas. Si el apply se hace pesado, se parte en dos changes, sin cambiar los specs: cada mitad cubre sus requisitos.
- **4a (familias secuencia y bloques):** 7 plantillas más sencillas.
- **4b (familia lienzo):** 5 plantillas, incluida `arquitectura-aws`.

Por defecto se hace en un solo apply, en ese mismo orden, para que lo sencillo valide la base antes del 4.1.

## Risks / Trade-offs

- [El change base todavía no existe y puede cambiar nombres de componentes o ids de iconos] → El apply empieza con una tarea que verifica la API real de `plantillas-diagramas-base` y ajusta estos artefactos si algo difiere.
- [Faltan iconos en el registro (Nitro, UPS, generador, Graviton)] → Para lo que no tiene icono oficial se usa un pictograma lucide en gris dentro del nodo. Se documenta en el README y nunca se inventa un icono «estilo AWS».
- [`arquitectura-aws` con muchas conexiones se vuelve ilegible en el Word] → La plantilla se prueba exportada a ×2 y reducida al ancho de una página A4. Las etiquetas largas van al pie, no en el chip.
- [La latencia de 3.1 aún no se mide (pendiente en `solucion.md`)] → El esquema admite una latencia vacía y la plantilla muestra «latencia por medir».
- [Doce plantillas aumentan el tiempo de `npm run build` y de las pruebas] → Se acepta. Las pruebas del modelo son puras y rápidas, y solo el montaje usa jsdom.

## Migration Plan

No reemplaza nada existente: solo agrega carpetas. Para deshacerlo, se borran las doce carpetas y sus fuentes y se recompila.

## Open Questions

- Latencia real desde Lima a `us-east-2`: se completa en `mock.json` cuando se mida. Solo cambia datos.
