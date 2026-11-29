# Spec Delta

## MODIFIED Requirements

### Requirement: Estructura del brief
La skill SHALL crear cada corrida en `project/01-project-brief/<DD-MM-AAAA-HH-MM-SS>/` con `brief.md` y `README.md`, y SHALL registrarla en el paso `01-make-project-brief` del config; `brief.md` SHALL tener las secciones 1 Tema y empresa, 2 Problemática, 3 Objetivos, 4 Justificación y alcance, 5 Usuarios y casos de uso del asistente, 6 Solución técnica de referencia, 7 Calendario y 8 Supuestos y riesgos iniciales.

#### Scenario: Corrida nueva
- **WHEN** el usuario confirma el resumen
- **THEN** la corrida contiene `brief.md` con las ocho secciones y el `README.md`, y el config la registra

### Requirement: Todas las skills leen el brief
Cada skill numerada a partir de `03-make-company-context` SHALL listar el brief vigente entre sus fuentes y tomar de él los datos del núcleo en lugar de preguntarlos, y el kit SHALL avisar, sin bloquear, cuando no hay corrida vigente del brief.

#### Scenario: Skill sin brief
- **WHEN** el usuario ejecuta `03-make-company-context` sin corrida de `01-make-project-brief`
- **THEN** la skill avisa que falta el brief, indica ejecutarla y pregunta si continúa

#### Scenario: Objetivos ya definidos
- **WHEN** existe el brief
- **THEN** `04-make-problem-objectives` copia `OG-01` y los `OE-nn` y no los vuelve a proponer

## ADDED Requirements

### Requirement: Preguntas y pulido del brief desde solucion.md
La skill `01-make-project-brief` SHALL recorrer las secciones del brief una por una, proponer la redacción de cada una a partir de `solucion.md` y de lo que el usuario cuenta, ajustarla con él hasta su confirmación y escribir solo tras confirmar el resumen completo; lo que el usuario no sabe SHALL quedar como «Pendiente» y no redactarse como hecho.

#### Scenario: Respuesta incompleta
- **WHEN** el usuario no sabe la meta de un objetivo
- **THEN** la skill propone una meta, la presenta como propuesta y, si el usuario no la acepta, deja «Pendiente»

#### Scenario: Dato presente en solucion.md
- **WHEN** el alcance ya está en `solucion.md`
- **THEN** la skill lo propone desde ahí en lugar de preguntarlo de cero

### Requirement: solucion.md como fuente del brief
La skill SHALL leer `solucion.md` antes de preguntar y SHALL resumir en la sección 6 la solución técnica (asistente con RAG, servicios de AWS, base de datos de `db.md`) con enlace a esos archivos; si el usuario plantea algo que contradice `solucion.md`, la skill SHALL señalarlo y pedir que se decida cuál se actualiza.

#### Scenario: Contradicción con solucion.md
- **WHEN** el usuario indica que el frontend irá en Vercel
- **THEN** la skill señala que `solucion.md` dice S3 + CloudFront y pregunta cuál se mantiene antes de escribir

### Requirement: Alcance con catálogo de demostración
La sección 4 del brief SHALL indicar que el prototipo usa un catálogo de demostración (unas 20 telas con ficha técnica y unas 200 variantes por color) basado en el tipo de telas que vende la empresa y que no son datos oficiales.

#### Scenario: Alcance sin la aclaración
- **WHEN** la sección 4 menciona el catálogo sin decir que es de demostración
- **THEN** la validación informa la aclaración que falta

### Requirement: Objetivos del brief del asistente
La sección 3 SHALL definir un objetivo general `OG-01` y al menos dos objetivos específicos `OE-nn`, cada uno con verbo, métrica, meta y plazo `Entrega (DD-MM-AAAA)` igual a la entrega del calendario, y cada `OE` SHALL indicar a qué `OG` aporta y con qué indicador del asistente se medirá (por ejemplo, consultas resueltas o derivaciones a WhatsApp).

#### Scenario: Objetivo sin métrica
- **WHEN** un `OE` no tiene métrica ni meta
- **THEN** la validación informa el código y la causa

#### Scenario: Plazo fuera del calendario
- **WHEN** el plazo de `OE-02` cita una fecha distinta de la entrega del calendario
- **THEN** la validación informa el código y las dos fechas

#### Scenario: Objetivo sin indicador
- **WHEN** un `OE` no indica con qué indicador se medirá
- **THEN** la validación informa el código

## REMOVED Requirements

### Requirement: Preguntas y pulido del brief
**Reason**: El brief ahora parte de `solucion.md` y ya no depende de `modo_datos`, que se retira del config.
**Migration**: Usar «Preguntas y pulido del brief desde solucion.md».

### Requirement: Objetivos del brief de BI
**Reason**: El proyecto ya no tiene dashboard ni KPI de BI; los objetivos se miden con indicadores del asistente.
**Migration**: Usar «Objetivos del brief del asistente».
