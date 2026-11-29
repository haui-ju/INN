# Spec Delta

## MODIFIED Requirements

### Requirement: Skill 00-init
La skill `00-init` SHALL preguntar nombre, rubro, si el proyecto se aplica a una empresa (y, si sí, solo su RUC, no su nombre), integrantes, curso, docente y, si ya se conocen, las fechas de inicio y entrega; SHALL mostrar un resumen y pedir confirmación antes de escribir `project/config.yaml`; no SHALL preguntar el tema ni crear `domain.md`, y SHALL sugerir `01-make-project-brief`.

#### Scenario: Primera ejecución
- **WHEN** el usuario ejecuta `00-init` y no existe `project/config.yaml`
- **THEN** la skill pregunta cada dato técnico, presenta el resumen, escribe el config solo tras la confirmación y sugiere `01-make-project-brief`

#### Scenario: Config ya existente
- **WHEN** el usuario ejecuta `00-init` y ya existe el config
- **THEN** la skill propone usar `00-init-update`, muestra su contenido y no lo sobrescribe sin confirmación

#### Scenario: Fechas aún desconocidas
- **WHEN** el usuario no conoce la fecha de entrega
- **THEN** la skill deja el calendario vacío y avisa que se completa en `01-make-project-brief`

### Requirement: Calendario único de entrega
El config SHALL guardar `calendario` con una fecha de inicio y una fecha de entrega en `DD-MM-AAAA`, que pueden quedar vacías hasta que el usuario las indique en `00-init` o las confirme en `01-make-project-brief`, con entrega posterior o igual al inicio; el brief vigente SHALL mandar sobre el config.

#### Scenario: Fecha pendiente
- **WHEN** el usuario aún no conoce la fecha de entrega
- **THEN** el config la guarda vacía y las skills posteriores la tratan como pendiente

#### Scenario: Entrega anterior al inicio
- **WHEN** se escribe una entrega anterior al inicio
- **THEN** la escritura se rechaza e informa las dos fechas

#### Scenario: Fecha del config distinta del brief
- **WHEN** `00-init` guardó una entrega y el brief confirma otra
- **THEN** el config toma la fecha del brief

### Requirement: Cambios del config con 00-init-update
La skill `00-init-update` SHALL cambiar los datos técnicos de `project/config.yaml` (nombre, rubro, tipo, RUC, equipo, curso y docente): preguntar qué cambiar, mostrar los cambios, pedir confirmación antes de escribir, conservar los comentarios y validar; ante un cambio de tema o de fechas SHALL remitir a `01-make-project-brief-update`.

#### Scenario: Cambio de equipo
- **WHEN** el usuario agrega un integrante
- **THEN** la skill muestra el cambio, espera confirmación, actualiza solo el equipo y valida el config

#### Scenario: Cambio de la fecha de entrega
- **WHEN** el usuario pide cambiar la fecha de entrega
- **THEN** la skill indica que las fechas se definen en el brief y remite a `01-make-project-brief-update`

#### Scenario: Cambio de RUC o de tipo de proyecto
- **WHEN** el usuario cambia el RUC o pasa de `empresa` a `propio`
- **THEN** la skill actualiza el config y remite a `01-make-project-brief-update` para rehacer `domain.md`

## ADDED Requirements

### Requirement: Comentarios por campo del config del informe
Cada campo de `project/config.yaml` SHALL llevar a su derecha un comentario breve que diga qué significa, qué valor tiene y qué otras opciones existen, y toda escritura de las skills SHALL conservar esos comentarios.

#### Scenario: Campo tipo
- **WHEN** el usuario abre el config
- **THEN** junto a `tipo: empresa` ve que significa que el proyecto se aplica a una empresa con RUC y que `propio` indica una solución sin empresa

#### Scenario: Registro de una corrida
- **WHEN** una skill registra una corrida en `pasos`
- **THEN** el archivo conserva los comentarios de todos los campos

### Requirement: Campos del config del informe
El config SHALL contener `proyecto` (nombre, tema, tipo `empresa` o `propio`, `ruc` solo si es empresa, rubro, curso y docente), `equipo` (nombre y rol opcional), `calendario` (inicio y entrega), `diseno`, `dominio`, `informe` y `pasos`, con un `schema` mayor que el del config de BI; el tema SHALL ser copia del brief.

#### Scenario: Config recién creado
- **WHEN** `00-init` termina
- **THEN** el config contiene todos esos campos, con `informe.secciones` pendientes y `pasos` vacío

#### Scenario: Config con modo_datos
- **WHEN** una skill lee un config que aún tiene `modo_datos`
- **THEN** informa que el campo ya no se usa y remite a `00-init-update`, que lo retira al guardar

#### Scenario: Integrante sin rol
- **WHEN** se escribe un integrante sin rol
- **THEN** la escritura se acepta y el rol queda vacío

## REMOVED Requirements

### Requirement: Comentarios por campo del config
**Reason**: Su escenario de ejemplo describía `modo_datos`, que se retira del config.
**Migration**: Usar «Comentarios por campo del config del informe», con la misma regla.

### Requirement: Valor neutro de modo de datos
**Reason**: El proyecto de nube no distingue datos generados y reales en el config; el catálogo de demostración se declara en el alcance (1.6) y en el anexo C del informe.
**Migration**: `00-init-update` retira `modo_datos` al guardar; la regla de texto limpio sigue en `policy.json`.

### Requirement: Campos del config de BI
**Reason**: Reemplazado por «Campos del config del informe», que quita `modo_datos` y agrega curso y docente.
**Migration**: Usar los campos de «Campos del config del informe».
