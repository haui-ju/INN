# Spec Delta

## Purpose

Define los diagramas de los capítulos 1 y 2 del informe del asistente RAG de ROMANTEX: qué muestra cada plantilla, el esquema de datos que recibe y cómo resalta lo importante con el sistema de diseño del proyecto.

## ADDED Requirements

### Requirement: Una plantilla por diagrama de los capítulos 1 y 2
El repositorio SHALL incluir en `common/html/` las plantillas `foda`, `ishikawa`, `grafo-agente`, `bd-relaciones`, `bd-caminos`, `bd-esquema` y `modelos-servicio`. Cada una SHALL tener `index.html` compilado, `mock.json` con datos de ejemplo de ROMANTEX y el esquema completo, y `README.md` con la sección del índice, el esquema de datos y cómo obtener la imagen.

#### Scenario: Plantilla abierta sin conexión
- **WHEN** se abre `common/html/grafo-agente/index.html` sin conexión
- **THEN** se ve el grafo con los datos del mock, en tema oscuro, con los botones de imagen y sin cargar ningún recurso externo

#### Scenario: Mock vacío
- **WHEN** se ejecuta `html_tpl.py limpiar --visual bd-esquema`
- **THEN** devuelve las mismas claves del mock sin contenido

### Requirement: FODA simple sin cruces
La plantilla `foda` SHALL mostrar solo los cuatro cuadros (fortalezas, oportunidades, debilidades y amenazas) con sus ítems y SHALL ignorar cualquier estrategia cruzada en los datos.

#### Scenario: Datos con estrategias
- **WHEN** los datos del FODA traen una lista de estrategias
- **THEN** el visual muestra solo los cuatro cuadros

#### Scenario: Cuadro vacío
- **WHEN** un cuadro no tiene ítems
- **THEN** el cuadro aparece con el texto «Sin ítems» y no se oculta

### Requirement: Ishikawa de 4 o 5 espinas
La plantilla `ishikawa` SHALL dibujar el efecto en la cabeza del pez y de 4 a 5 espinas con nombre libre, cada una con sus causas, y SHALL rechazar datos con menos de 4 o más de 5 espinas.

#### Scenario: Problema de ROMANTEX
- **WHEN** los datos traen el efecto «Dificultad del cliente para elegir la tela adecuada» y las espinas Información, Proceso, Tecnología, Cliente y Tiempo
- **THEN** el diagrama muestra el efecto resaltado en naranja y las cinco espinas con sus causas

#### Scenario: Seis espinas
- **WHEN** los datos traen seis espinas
- **THEN** el visual muestra un aviso de datos inválidos en lugar del diagrama

### Requirement: Grafo del agente
La plantilla `grafo-agente` SHALL dibujar el flujo Pregunta → Router → caminos (consulta de datos con sus pasos, recomendación por búsqueda híbrida, asesor por WhatsApp, fuera de tema) → Generar respuesta → Usuario, con los nodos y aristas definidos en los datos y el bucle de reintento del SQL.

#### Scenario: Reintento visible
- **WHEN** los datos incluyen la arista de «Validar SQL» a «Generar SQL» con la etiqueta «máx. 2 intentos»
- **THEN** el grafo la dibuja como un bucle con su chip de etiqueta

#### Scenario: Camino resaltado
- **WHEN** un camino está marcado como resaltado en los datos
- **THEN** sus aristas se dibujan en el color de acento y las demás en gris

### Requirement: Diagrama general de la base de datos
La plantilla `bd-relaciones` SHALL mostrar las tablas de los cuatro esquemas agrupadas por esquema (`negocio`, `rag`, `diccionario_datos`, `chat`), con nombre y llaves, y las relaciones con su cardinalidad. Las referencias sin llave foránea SHALL ir con línea punteada.

#### Scenario: Relación lógica
- **WHEN** los datos marcan `ejecuciones.telas_mostradas → telas` como referencia sin FK
- **THEN** la relación se dibuja punteada y con su etiqueta

#### Scenario: Agrupación por esquema
- **WHEN** se abre el mock
- **THEN** cada esquema aparece como un grupo punteado con su nombre y sus tablas dentro

### Requirement: Caminos del router por esquema
La plantilla `bd-caminos` SHALL mostrar, para cada intención del router (consulta, recomendación, contacto, fuera de tema), qué esquemas y objetos de la base usa y con qué usuario de base de datos.

#### Scenario: Consulta de datos
- **WHEN** se muestra el camino «consulta»
- **THEN** se ve `diccionario_datos` → SQL generado → `negocio.v_catalogo` con el chip «sql_lector»

### Requirement: Diagrama de un esquema
La plantilla `bd-esquema` SHALL mostrar las tablas de un solo esquema con todas sus columnas, tipo, marcas PK, FK y UK, y las relaciones internas con pata de gallo (1:1, 1:N, N:M mediante tabla intermedia). Las posiciones de las tablas SHALL venir en los datos.

#### Scenario: Mismo visual, cuatro esquemas
- **WHEN** se construye `bd-esquema` con los datos de `negocio`, `rag`, `diccionario_datos` y `chat`
- **THEN** se obtienen cuatro imágenes con el mismo estilo y el nombre del esquema en el título

#### Scenario: Tablas gestionadas por LangGraph
- **WHEN** una tabla del esquema `chat` está marcada como gestionada por una librería
- **THEN** la tarjeta aparece en gris con la etiqueta «gestionadas por LangGraph» y sin resaltar sus llaves

#### Scenario: Llave primaria
- **WHEN** una columna es PK
- **THEN** lleva la pastilla «PK» en el color de acento

### Requirement: Modelos de servicio
La plantilla `modelos-servicio` SHALL mostrar tres columnas (IaaS, PaaS y SaaS) con cada servicio del proyecto en la suya, con su icono oficial y una línea de qué gestiona el proveedor.

#### Scenario: Servicios de ROMANTEX
- **WHEN** se abre el mock
- **THEN** ECS Fargate, RDS, S3, CloudFront y OpenAI aparecen en su columna con su icono oficial

### Requirement: Registro con la numeración del índice
Cada plantilla de este capítulo SHALL estar registrada con su sección de `indice.md`, la skill que la construye y su título, según esta tabla: `foda` 1.3 y `ishikawa` 1.4 (skills 03 y 04), `grafo-agente` 2.1 y `modelos-servicio` 2.3 (skill 05), y `bd-relaciones`, `bd-caminos` y `bd-esquema` 2.2 (skill 06).

#### Scenario: Origen del Ishikawa
- **WHEN** se consulta `visuales.py origen --visual ishikawa`
- **THEN** responde la skill `04-make-problem-objectives`, la sección 1.4 y su `-update`
