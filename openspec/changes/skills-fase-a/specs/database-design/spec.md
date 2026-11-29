# Spec Delta

## Purpose

Define cómo se redacta el diseño de la base de datos del informe (sección 2.2): los cuatro esquemas, el diagrama general, los diagramas por esquema y la tabla de cardinalidades, tomados de `db.md`, con la skill `06-make-database` y su homóloga `-update`.

## ADDED Requirements

### Requirement: Playbook del diseño de la base
El repositorio SHALL incluir `common/06-database/guia.md` y `common/06-database/models/` con la plantilla de la sección 2.2, el formato de `modelo-bd.json` y un `README.md`, cada plantilla con ficha, instrucciones, formato, ejemplo y checklist.

#### Scenario: Skill que va a escribir
- **WHEN** `06-make-database` va a escribir una corrida
- **THEN** lee antes la guía, la plantilla y el formato del JSON

### Requirement: Corrida del diseño de la base
La skill `06-make-database` SHALL crear cada corrida en `project/06-database/<DD-MM-AAAA-HH-MM-SS>/` con `secciones/2.2.md`, `modelo-bd.json`, `README.md` y `visuales/`, y SHALL escribir solo tras confirmar el plan.

#### Scenario: Plan confirmado
- **WHEN** el usuario confirma esquemas, tablas y relaciones
- **THEN** la corrida contiene la sección, el JSON y las figuras, y queda registrada

### Requirement: db.md como fuente única
La skill SHALL tomar esquemas, tablas, columnas, llaves y relaciones de `db.md` y SHALL NOT agregar ni quitar tablas por su cuenta; si el usuario pide un cambio de modelo, la skill SHALL indicar que primero se actualice `db.md`.

#### Scenario: Tabla que no está en db.md
- **WHEN** el plan incluye una tabla ausente de `db.md`
- **THEN** la skill la señala y no escribe hasta que `db.md` la incluya o el usuario la quite

#### Scenario: Diferencia con db.md
- **WHEN** `modelo-bd.json` difiere de `db.md` en una tabla o columna
- **THEN** la validación informa la tabla y la diferencia

### Requirement: Orden de la sección 2.2
La sección 2.2 SHALL seguir este orden: párrafo y tabla de los cuatro esquemas (qué responde cada uno y por qué existe por separado); diagrama general (primero las relaciones entre esquemas y luego qué esquema usa cada camino del router); diagramas por esquema en el orden `negocio`, `rag`, `diccionario_datos`, `chat`; tabla de cardinalidades al final.

#### Scenario: Orden alterado
- **WHEN** la tabla de cardinalidades aparece antes de los diagramas por esquema
- **THEN** la validación informa el orden esperado

### Requirement: Figuras de la base de datos
La skill SHALL construir desde `modelo-bd.json` las figuras `bd-relaciones`, `bd-caminos` y `bd-esquema` (una por esquema), cada una con su interpretación y su marcador `<!-- figura: ... -->`; en `chat`, las tablas del checkpointer SHALL mostrarse como gestionadas por LangGraph.

#### Scenario: Esquema sin figura
- **WHEN** falta la figura `bd-esquema` de un esquema
- **THEN** la validación informa el esquema

### Requirement: Cardinalidades explicadas
La tabla de cardinalidades SHALL listar cada relación con su tipo (1:1, 1:N o N:M), cómo se implementa (llave foránea, UNIQUE o tabla intermedia) y por qué, y SHALL incluir al menos un caso de cada tipo.

#### Scenario: Relación sin motivo
- **WHEN** una relación no explica por qué tiene ese tipo
- **THEN** la validación informa la relación

#### Scenario: Tipo ausente
- **WHEN** la tabla no tiene ninguna relación N:M
- **THEN** la validación informa el tipo que falta

### Requirement: Skill 06-make-database-update
La skill `06-make-database-update` SHALL bifurcar la corrida vigente, volver a leer `db.md`, aplicar solo las diferencias, reconstruir las figuras afectadas, validar, registrar e indicar qué skills `-update` siguen (por ejemplo `08-make-architecture-update` si cambian los usuarios de la base).

#### Scenario: db.md cambió
- **WHEN** `db.md` agrega una columna
- **THEN** el fork actualiza el JSON, la tabla del esquema y su figura, y no toca lo demás
