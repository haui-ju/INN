# Spec Delta

## Purpose

Define las plantillas HTML de los diagramas de los capítulos 3 a 6 del informe ROMANTEX (centro de datos, arquitectura y seguridad, contenedores, monitoreo, escalabilidad, resiliencia y despliegue), con el sistema de diseño del proyecto, los iconos oficiales de AWS y los logos reales de cada marca.

## ADDED Requirements

### Requirement: Catálogo de plantillas de infraestructura
El repositorio SHALL incluir en `common/html/` las plantillas `region-zonas`, `capas-virtualizacion`, `respaldo-energia`, `responsabilidad-compartida`, `arquitectura-aws`, `accesos-bd`, `pipeline-contenedores`, `ciclo-monitoreo`, `escalado-auto`, `failover`, `relacion-integral` y `despliegue-carriles`, cada una con `index.html` compilado, `mock.json` y `README.md`.

#### Scenario: Plantilla completa
- **WHEN** se lista la carpeta de cualquiera de las doce plantillas
- **THEN** contiene `index.html`, `mock.json` y `README.md`, y `common/html/README.md` la nombra con su sección del índice

#### Scenario: Plantilla compilada al día
- **WHEN** se ejecuta `html_tpl.py comprobar` después de compilar
- **THEN** las doce plantillas coinciden con sus fuentes y la comprobación no reporta diferencias

### Requirement: Contrato común de las plantillas
Cada plantilla SHALL cumplir el contrato de `common/html/README.md`: un solo archivo sin recursos externos, solo dos bloques sustituibles (tokens y datos), tema oscuro por defecto con variante clara, y botones «Copiar imagen» y «Descargar imagen» con escala ×2, ×3 y ×4 que no salen en la imagen.

#### Scenario: Sin recursos externos
- **WHEN** se abre `index.html` sin conexión a internet
- **THEN** el diagrama se ve completo, con iconos, logos y fuentes incrustados

#### Scenario: Descarga de la imagen
- **WHEN** el usuario pulsa «Descargar imagen» con escala ×3
- **THEN** se descarga `<plantilla>.png` al triple de resolución, sin los botones

#### Scenario: Cambio de tema
- **WHEN** el usuario activa el tema claro
- **THEN** el diagrama cambia a la variante clara, conserva el naranja de acento y recuerda la elección

### Requirement: Iconos oficiales sin alterar
Las plantillas SHALL mostrar cada servicio de AWS con su icono oficial de AWS Architecture Icons y cada marca externa (OpenAI, WhatsApp, Docker, PostgreSQL, Python, FastAPI, Next.js) con su logo oficial, referenciados por id del registro de iconos, sin recolorearlos ni deformarlos.

#### Scenario: Icono por id
- **WHEN** los datos de un nodo indican `"icono": "aws:rds"`
- **THEN** el nodo muestra el icono oficial de Amazon RDS con sus colores originales

#### Scenario: Id desconocido
- **WHEN** los datos indican un id de icono que no está en el registro
- **THEN** la compilación o las pruebas fallan con un mensaje que nombra el id faltante

#### Scenario: Solo los iconos usados
- **WHEN** se compila una plantilla
- **THEN** su `index.html` incrusta solo los iconos que nombran sus datos de ejemplo o su esquema

### Requirement: Reglas visuales comunes
Las plantillas SHALL usar colores solo por token, reservar el naranja de acento para lo que se resalta, dibujar los grupos (nube, región, VPC, subredes, zonas, esquemas) como recuadros punteados grises con nombre e icono, y mostrar las etiquetas de las flechas como chips tipo pastilla.

#### Scenario: Grupo al estilo AWS
- **WHEN** los datos declaran un grupo de tipo `vpc` con nodos dentro
- **THEN** se dibuja un recuadro punteado gris con el icono de grupo VPC y su nombre arriba, y los nodos quedan dentro

#### Scenario: Elemento resaltado
- **WHEN** una flecha o un nodo trae `"resaltado": true`
- **THEN** se dibuja con el color de acento y el resto mantiene los grises

### Requirement: Datos de ejemplo reales y versión vacía
El `mock.json` de cada plantilla SHALL traer los datos reales del proyecto ROMANTEX tomados de `solucion.md`, `db.md` e `indice.md`, con el esquema completo, y la versión vacía SHALL conservar las claves sin contenido y mostrar «Sin datos».

#### Scenario: Mock del proyecto
- **WHEN** se abre `index.html` tal cual
- **THEN** se ve el diagrama de ROMANTEX (por ejemplo, us-east-2, ECS Express, RDS db.t4g.micro), no un caso genérico

#### Scenario: Versión vacía
- **WHEN** se ejecuta `html_tpl.py limpiar --visual <plantilla>` y se abre el resultado
- **THEN** la plantilla muestra «Sin datos» sin errores

### Requirement: Diagrama de región y zonas
La plantilla `region-zonas` SHALL mostrar una región AWS que contiene dos o tres zonas de disponibilidad, cada una con uno o dos centros de datos, y una flecha desde «Usuario en Lima» hacia la región con la latencia aproximada.

#### Scenario: Región elegida
- **WHEN** los datos indican la región `us-east-2` con tres zonas y una latencia de 110 ms
- **THEN** se ve el grupo «US East (Ohio)» con tres zonas anidadas y la flecha desde Lima con el chip «~110 ms»

#### Scenario: Latencia pendiente
- **WHEN** la latencia no está en los datos
- **THEN** el chip muestra «latencia por medir» en lugar de un número

### Requirement: Capas de virtualización
La plantilla `capas-virtualizacion` SHALL mostrar capas apiladas de abajo hacia arriba (servidor físico, hypervisor Nitro, MicroVM de Fargate, contenedor de la API), cada una con su nombre, su icono si existe y una línea de detalle.

#### Scenario: Pila de cuatro capas
- **WHEN** los datos traen las cuatro capas con su detalle
- **THEN** se dibujan apiladas en ese orden con la capa del contenedor resaltada en naranja

### Requirement: Cadena de respaldo eléctrico
La plantilla `respaldo-energia` SHALL mostrar una cadena horizontal de etapas (red eléctrica, UPS, generador, servidores) con una línea de detalle por etapa.

#### Scenario: Cadena eléctrica
- **WHEN** los datos traen cuatro etapas
- **THEN** se dibujan de izquierda a derecha unidas por flechas, en 360 px pasan a vertical

### Requirement: Responsabilidad compartida
La plantilla `responsabilidad-compartida` SHALL mostrar dos bloques apilados: arriba lo que cuida Romantex y abajo lo que cuida AWS, cada uno con su lista de elementos.

#### Scenario: Dos bloques
- **WHEN** los datos traen los elementos de Romantex (código, datos, IAM, credenciales, configuración) y de AWS (centro de datos, hardware, red física, energía, virtualización)
- **THEN** se ven dos bloques con su título, el de Romantex arriba con borde de acento y el de AWS abajo con el logo de AWS

### Requirement: Diagrama de arquitectura principal
La plantilla `arquitectura-aws` SHALL dibujar el sistema con posiciones fijas declaradas en los datos: grupos nube, VPC, subred pública y privada; nodos con icono; conexiones con protocolo o puerto en chip; flujo usuario → API resaltado en naranja.

#### Scenario: Arquitectura de ROMANTEX
- **WHEN** se abre con el mock del proyecto
- **THEN** se ven Usuario, CloudFront, S3, ALB y la tarea Fargate en la subred pública, RDS en la subred privada, OpenAI fuera de AWS, ECR, SSM y CloudWatch al costado, y WhatsApp con enlace punteado

#### Scenario: Posiciones fijas
- **WHEN** los datos asignan columna y fila a cada nodo
- **THEN** cada nodo aparece en esa celda y ninguna flecha se acomoda automáticamente

#### Scenario: Conexión punteada
- **WHEN** una conexión trae `"tipo": "punteada"`
- **THEN** se dibuja con línea punteada gris

### Requirement: Accesos a la base de datos
La plantilla `accesos-bd` SHALL mostrar tres columnas (componentes, usuarios de la base, esquemas), con líneas que llevan el permiso en un chip, y debajo la matriz de permisos usuario × esquema.

#### Scenario: Usuarios del proyecto
- **WHEN** se abre con el mock del proyecto
- **THEN** se ven los usuarios `admin`, `carga`, `app` y `sql_lector`, los esquemas `negocio`, `rag`, `diccionario_datos` y `chat`, y la matriz con los permisos de `db.md`

#### Scenario: Frontend sin acceso
- **WHEN** un componente trae `"sin_acceso": true`
- **THEN** se dibuja con una línea cortada y la etiqueta «sin acceso a la base»

#### Scenario: Usuario restringido
- **WHEN** un usuario trae `"restringido": true`
- **THEN** su pastilla lleva un candado en naranja y su línea se resalta

### Requirement: Pipeline de contenedores
La plantilla `pipeline-contenedores` SHALL mostrar las etapas en línea horizontal (código, Dockerfile, build, imagen, push, ECR, ECS Express Mode, tareas Fargate detrás del ALB), con el comando en chip cuando lo haya.

#### Scenario: Pipeline del backend
- **WHEN** se abre con el mock del proyecto
- **THEN** se ven las etapas con los logos de Python y Docker y los iconos de ECR, ECS y ALB, y los chips `docker build` y `docker push`

#### Scenario: Pantalla angosta
- **WHEN** el ancho es 360 px
- **THEN** las etapas pasan a una columna sin cortar texto

### Requirement: Ciclo de monitoreo
La plantilla `ciclo-monitoreo` SHALL mostrar un ciclo cerrado de etapas (fuentes de métricas, CloudWatch, alarma, notificación, el equipo revisa) con flechas que vuelven al inicio.

#### Scenario: Ciclo de CloudWatch
- **WHEN** los datos traen cinco etapas y las fuentes ECS, ALB y RDS
- **THEN** se dibuja el ciclo con el icono de CloudWatch en el centro de la etapa de recolección y la alarma resaltada

### Requirement: Escalado automático antes y después
La plantilla `escalado-auto` SHALL mostrar dos paneles lado a lado («Carga normal» con N tareas y «Carga alta» con M tareas detrás del ALB) unidos por una flecha con la regla de escalado.

#### Scenario: De 1 a 3 tareas
- **WHEN** los datos indican mínimo 1, máximo 3 y la regla «CPU > 70 %»
- **THEN** el panel izquierdo muestra una tarea, el derecho tres, y la flecha central lleva el chip «auto scaling · CPU > 70 %»

### Requirement: Tolerancia a fallos
La plantilla `failover` SHALL mostrar dos tareas en zonas distintas detrás del ALB, una marcada como caída y el tráfico dirigido a la otra.

#### Scenario: Tarea caída
- **WHEN** los datos marcan la tarea de la zona A como caída
- **THEN** esa tarea lleva una X roja de estado y la flecha del ALB va resaltada hacia la tarea de la zona B

### Requirement: Relación integral de los temas
La plantilla `relacion-integral` SHALL mostrar una cadena de temas (contenedores, nube AWS, orquestación, monitoreo, escalabilidad, planificación de recursos), cada uno con su icono y una línea de cómo se aplica en el proyecto.

#### Scenario: Cadena de seis temas
- **WHEN** los datos traen seis temas con su aplicación
- **THEN** se dibujan en cadena con flechas y cada uno muestra su línea de aplicación

### Requirement: Despliegue en dos carriles
La plantilla `despliegue-carriles` SHALL mostrar dos carriles: «Base (permanente)» con sus recursos y «App (se levanta y se tumba)» con los pasos de `up.sh`, `down.sh` y `check.sh`.

#### Scenario: Carriles del proyecto
- **WHEN** se abre con el mock del proyecto
- **THEN** el carril base muestra VPC, ECR, S3 + CloudFront, bucket de respaldos y SSM, y el carril app muestra `up.sh` → RDS + ECS Express → restaura el respaldo → URL de la API, `down.sh` → `backup.sh` → elimina todo, y `check.sh`

#### Scenario: Script resaltado
- **WHEN** un paso trae `"resaltado": true`
- **THEN** su chip se dibuja con el color de acento
