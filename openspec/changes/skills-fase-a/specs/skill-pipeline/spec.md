# Spec Delta

## MODIFIED Requirements

### Requirement: Ampliación del índice del informe
Cuando una skill requiera puntos o anexos que el índice (`indice.md`) no contempla, el cambio que crea la skill SHALL ampliar el índice sin alterar la numeración de los capítulos 1 a 6 y SHALL declarar las secciones nuevas en `pipeline.json`.

#### Scenario: Skill que necesita un anexo nuevo
- **WHEN** una skill produce evidencias que no caben en los anexos actuales
- **THEN** su cambio agrega el anexo al índice y a la skill en `pipeline.json`

### Requirement: El brief como fuente común
Todas las skills numeradas a partir de `03-make-company-context` SHALL listar el brief vigente en sus fuentes obligatorias y tomar de él el tema, la problemática, los objetivos, el alcance, los usuarios y el calendario que necesiten, sin volver a preguntarlos.

#### Scenario: Revisión de las fuentes
- **WHEN** se revisa el `SKILL.md` de cualquier skill de `03` a `10`
- **THEN** cita el brief de `01-make-project-brief` entre sus fuentes

### Requirement: Esquema de nombres numerados
Las skills del proyecto SHALL llamarse `[orden de dos dígitos]-[verbo]-[nombre]`, con los verbos `init`, `make` y `design`, sin letras intercaladas, y con el sufijo `-update` si son la homóloga de actualización de otra skill; la carpeta que produce una skill en `project/` y en `common/` SHALL llevar su mismo número y su nombre sin el verbo `make` (con `design` se conserva el nombre completo).

#### Scenario: Nombre de una skill de actualización
- **WHEN** se nombra la homóloga de actualización de `07-make-datacenter`
- **THEN** se llama `07-make-datacenter-update` y conserva el número de su skill

#### Scenario: Carpeta de salida
- **WHEN** `03-make-company-context` produce una corrida
- **THEN** su resultado queda en `project/03-company-context/` y su playbook en `common/03-company-context/`

#### Scenario: Skill de diseño
- **WHEN** se nombra la carpeta de `02-design-system`
- **THEN** es `project/02-design-system/` y `common/02-design-system/`

### Requirement: Skills de ensamblado sin homóloga de actualización
`11-make-report` SHALL NOT tener homóloga `-update`, porque se ejecuta de nuevo cada vez; `00-init` SHALL tener `00-init-update` para cambiar el config sin repetir todas las preguntas.

#### Scenario: Corrección del informe armado
- **WHEN** el usuario necesita rehacer el documento
- **THEN** ejecuta de nuevo `11-make-report` en lugar de una skill de actualización

#### Scenario: Cambio de un dato del proyecto
- **WHEN** el usuario necesita cambiar el equipo o el docente
- **THEN** ejecuta `00-init-update` en lugar de repetir `00-init`

## ADDED Requirements

### Requirement: Secuencia de las skills del informe
El orden de ejecución SHALL ser una secuencia fija y consecutiva en `pipeline.json` con `orden` igual al número de la skill: `00-init`, `01-make-project-brief`, `02-design-system`, `03-make-company-context`, `04-make-problem-objectives`, `05-make-solution`, `06-make-database`, `07-make-datacenter`, `08-make-architecture`, `09-make-operations`, `10-make-deployment-results` y `11-make-report`.

#### Scenario: Secuencia completa
- **WHEN** se consulta `pipeline.json`
- **THEN** lista las skills de `00` a `11` en ese orden, sin números repetidos ni huecos

#### Scenario: Skill de BI retirada
- **WHEN** se revisa `.claude/skills/`
- **THEN** no existen skills de diagnóstico de negocio, análisis estratégico, solución de BI, modelo de KPI, ETL, dashboard, storytelling ni conclusiones de BI

#### Scenario: Skill de fase B aún no creada
- **WHEN** `pipeline.json` declara `09-make-operations` y su carpeta aún no existe
- **THEN** la comprobación de prerrequisitos la omite sin avisar

### Requirement: Fuentes técnicas comunes
Las skills de los capítulos 2 a 4 SHALL listar entre sus fuentes obligatorias `solucion.md` y, cuando traten la base de datos, `db.md`, y SHALL NOT contradecirlos; un cambio técnico SHALL hacerse primero en esos archivos y luego en el informe con la skill `-update`.

#### Scenario: Cambio técnico pedido en el informe
- **WHEN** el usuario pide en `08-make-architecture` cambiar la región
- **THEN** la skill indica actualizar `solucion.md` primero y después ejecutar `07-make-datacenter-update` y `08-make-architecture-update`

### Requirement: Figuras por id de plantilla
Cada figura del informe SHALL nombrarse por el id de su plantilla en `common/html/` (por ejemplo `arquitectura-aws`), marcarse en la sección con `<!-- figura: <id> -->` y construirse con el kit desde los datos de la corrida, con su interpretación; si la plantilla aún no existe, la skill SHALL avisar y dejar el marcador sin construir la figura.

#### Scenario: Plantilla disponible
- **WHEN** existe `common/html/ishikawa/`
- **THEN** la skill construye `visuales/ishikawa.html` y su guía de lectura

#### Scenario: Plantilla aún no creada
- **WHEN** la plantilla `region-zonas` todavía no existe
- **THEN** la skill escribe la sección con el marcador, avisa qué change la crea y la validación lo informa como aviso, no como error

## REMOVED Requirements

### Requirement: Secuencia de las skills de BI
**Reason**: El informe dejó de ser de Inteligencia de Negocios; la secuencia nueva es la del informe de nube.
**Migration**: Usar «Secuencia de las skills del informe».
