# Spec Delta

## ADDED Requirements

### Requirement: Contrato de plantilla autónoma
Toda plantilla de `common/html/` SHALL ser un solo archivo sin recursos externos, con un bloque de tokens y un bloque de datos sustituibles, los botones «Copiar imagen» y «Descargar imagen» con escala ×2, ×3 y ×4, tema oscuro por defecto y tema claro activable.

#### Scenario: Sin red
- **WHEN** se abre cualquier `common/html/<plantilla>/index.html` sin conexión
- **THEN** el diagrama se ve completo y el archivo no pide ningún recurso externo

#### Scenario: Cambio de tema
- **WHEN** el usuario activa el tema claro
- **THEN** el diagrama cambia a la variante clara, conserva el naranja de acento y recuerda la elección

### Requirement: Registro de iconos oficiales
El kit SHALL tener un registro de iconos con un id estable por icono (`aws:<servicio>`, `aws-grupo:<grupo>`, `marca:<marca>`). Debe incluir los AWS Architecture Icons oficiales de servicios y grupos y los logos oficiales a color de OpenAI, WhatsApp, Docker, PostgreSQL, Python, FastAPI, Next.js y LangChain/LangGraph, con la fuente, la versión y la licencia de cada uno.

#### Scenario: Id desconocido
- **WHEN** los datos de un visual piden el icono `aws:inexistente`
- **THEN** la compilación o la prueba falla indicando el id que no existe en el registro

#### Scenario: Procedencia documentada
- **WHEN** se agrega un icono al registro
- **THEN** su fuente oficial, versión y licencia quedan anotadas en el README del registro

### Requirement: Iconos y logos sin alterar
Los iconos y logos SHALL mostrarse con sus colores y proporciones originales. Los tokens del sistema de diseño SHALL aplicarse solo a lo que los rodea (grupos, flechas, chips, tarjetas y texto). Un logo oficial monocromo SHALL usar la variante clara u oscura que publica su marca según el tema.

#### Scenario: Icono de S3 en tema oscuro
- **WHEN** se muestra `aws:s3` en tema oscuro
- **THEN** conserva su color verde oficial y su proporción cuadrada

#### Scenario: Logo monocromo
- **WHEN** se muestra `marca:openai` en tema oscuro
- **THEN** se usa la versión clara oficial del logo, sin recolorearlo

### Requirement: Solo los iconos usados
Cada plantilla SHALL declarar los iconos que admite. Su `index.html` compilado SHALL incrustar solo esos iconos, y los datos de un visual SHALL poder usar únicamente los iconos declarados por su plantilla.

#### Scenario: Plantilla sin iconos
- **WHEN** se compila `ishikawa`, que no declara iconos
- **THEN** el HTML no contiene ningún SVG del registro de iconos

#### Scenario: Icono no declarado
- **WHEN** los datos de `modelos-servicio` piden un icono que la plantilla no declara
- **THEN** la construcción del visual falla indicando el icono y la plantilla

### Requirement: Componentes de diagrama compartidos
El kit SHALL ofrecer componentes de diagrama que todas las plantillas reutilizan: nodo con icono y etiqueta, grupo punteado al estilo AWS con su nombre e icono, flecha (normal en gris, resaltada en acento, punteada para referencias lógicas), chip de etiqueta, tarjeta de tabla con marcas PK, FK y UK, y conector de cardinalidad con pata de gallo.

#### Scenario: Reutilización por otro change
- **WHEN** una plantilla de los capítulos 3 a 6 necesita un grupo VPC con nodos dentro
- **THEN** usa el grupo y el nodo compartidos sin redefinir su estilo

#### Scenario: Cardinalidad
- **WHEN** una relación declara `1:N`
- **THEN** el conector muestra una marca simple en el lado 1 y la pata de gallo en el lado N

### Requirement: Color solo por token y acento para lo resaltado
Los componentes SHALL tomar todos los colores de los tokens del sistema de diseño. El color de acento SHALL reservarse para lo que los datos marcan como resaltado (flujo principal, llave primaria, restricción destacada) y el resto SHALL usar los grises del sistema.

#### Scenario: Flecha resaltada
- **WHEN** una arista tiene `resaltar: true` en los datos
- **THEN** se dibuja con el color de acento y las demás en gris

#### Scenario: Cambio de sistema de diseño
- **WHEN** se construye un visual con otros tokens
- **THEN** cambian los colores de grupos, flechas y tarjetas sin cambiar los iconos

### Requirement: Posiciones fijas por datos
Los diagramas con muchos elementos SHALL leer de los datos la posición de cada nodo, grupo o tabla en una cuadrícula, sin acomodo automático, y SHALL mantener el lienzo legible a 360 px con desplazamiento horizontal.

#### Scenario: Diagrama general de la base
- **WHEN** los datos de `bd-relaciones` dan la columna y fila de cada tabla
- **THEN** cada tabla aparece en esa posición y las relaciones se trazan entre ellas

#### Scenario: Pantalla angosta
- **WHEN** se abre un diagrama de posiciones fijas a 360 px
- **THEN** el lienzo se puede desplazar y no se superponen elementos

### Requirement: Revisión en ambos temas y en móvil
Cada plantilla SHALL tener pruebas automáticas del modelo y del montaje, y SHALL revisarse en tema oscuro, tema claro y a 360 px de ancho antes de darse por terminada.

#### Scenario: Prueba de montaje
- **WHEN** se ejecutan las pruebas de `common/html/_build/test/`
- **THEN** cada plantilla monta en jsdom con su mock, muestra los botones de imagen y no supera ningún límite de texto

### Requirement: Construcción del diagrama dentro de la corrida
`visuales.py construir` SHALL escribir `<visual>.json` y `<visual>.html` en la carpeta `visuales/` de la corrida y `leer-imagen/<visual>.md` junto a ella, con los tokens del sistema de diseño indicado o los tokens base.

#### Scenario: Visual del grafo del agente
- **WHEN** se construye `grafo-agente` en una corrida de `05-make-solution`
- **THEN** quedan `visuales/grafo-agente.html`, `visuales/grafo-agente.json` y `leer-imagen/grafo-agente.md` en esa corrida

### Requirement: Texto «leer la imagen» de cada diagrama
El texto de `leer-imagen/<visual>.md` SHALL tener para qué sirve la imagen, qué dice (derivado de los datos) y el pie de foto sugerido, en tres frases como máximo y setenta palabras como máximo, y SHALL pasar la validación de explicaciones.

#### Scenario: Explicación del Ishikawa
- **WHEN** se construye el visual `ishikawa`
- **THEN** su explicación nombra el efecto, dice cuántas espinas y causas tiene y cumple los límites

## MODIFIED Requirements

### Requirement: Registro de cada visual
Cada visual del informe SHALL estar registrado con su plantilla, la skill y la carpeta de origen, el extractor de datos, el título, una frase de propósito, la función que deriva qué dice la imagen y el archivo de origen; `visuales.py origen` SHALL informar la skill y el `-update` que lo cambian.

#### Scenario: Origen del Ishikawa
- **WHEN** se consulta el origen del visual `ishikawa`
- **THEN** responde `04-make-problem-objectives`, `secciones/1.4.md` y `04-make-problem-objectives-update`

### Requirement: Extracción desde las secciones de una corrida
El extractor de cada visual SHALL leer la tabla de su sección (`secciones/<punto>.md`) de la corrida indicada con `--run` o, si no se indica, de la vigente, y SHALL fallar con un motivo claro si falta la corrida, la sección o su tabla.

#### Scenario: Corrida aún sin registrar
- **WHEN** la skill construye el visual de una corrida nueva pasando `--run <corrida>`
- **THEN** los datos salen de esa corrida aunque el config aún apunte a otra

#### Scenario: Sección sin tabla
- **WHEN** `secciones/1.3.md` no tiene la tabla FODA
- **THEN** la extracción falla indicando la sección y la tabla que faltan

## REMOVED Requirements

### Requirement: Plantillas de los visuales del capítulo 1
**Reason**: Las plantillas `bmc` y `pestel` eran del informe de BI y ya no forman parte del índice. La lista de plantillas de los capítulos 1 y 2 pasa a la capability `diagramas-contexto-solucion`.
**Migration**: Ver «Una plantilla por diagrama de los capítulos 1 y 2» en `diagramas-contexto-solucion` y «Contrato de plantilla autónoma» en esta spec.

### Requirement: FODA con estrategias cruzadas en el visual
**Reason**: El índice nuevo pide en el 1.3 una matriz FODA simple, sin cruces.
**Migration**: Ver «FODA simple sin cruces» en `diagramas-contexto-solucion`.

### Requirement: Construcción dentro de la corrida
**Reason**: Su escenario de ejemplo era el Canvas de BI, que se retira; el comportamiento sigue igual con un ejemplo del informe nuevo.
**Migration**: Ver «Construcción del diagrama dentro de la corrida» en esta spec.

### Requirement: Texto «leer la imagen» derivado de los datos
**Reason**: Su escenario de ejemplo era el PESTEL de BI, que se retira; el comportamiento sigue igual con un ejemplo del informe nuevo.
**Migration**: Ver «Texto «leer la imagen» de cada diagrama» en esta spec.
