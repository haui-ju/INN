# Spec Delta

## Purpose

Define cómo se redactan la problemática y los objetivos del informe (secciones 1.4 a 1.6): diagrama de Ishikawa, problemática central y objetivos con el alcance del prototipo, con la skill `04-make-problem-objectives` y su homóloga `-update`.

## ADDED Requirements

### Requirement: Playbook de la problemática
El repositorio SHALL incluir `common/04-problem-objectives/guia.md` y `common/04-problem-objectives/models/` con una plantilla por sección (1.4, 1.5 y 1.6) y un `README.md`, cada una con ficha, instrucciones, formato, ejemplo y checklist.

#### Scenario: Skill que va a escribir
- **WHEN** `04-make-problem-objectives` va a escribir una corrida
- **THEN** lee antes la guía y las tres plantillas

### Requirement: Corrida de la problemática
La skill `04-make-problem-objectives` SHALL crear cada corrida en `project/04-problem-objectives/<DD-MM-AAAA-HH-MM-SS>/` con `secciones/1.4.md`, `1.5.md` y `1.6.md`, `referencias.md`, `README.md` y `visuales/`, y SHALL escribir solo tras confirmar el plan.

#### Scenario: Plan confirmado
- **WHEN** el usuario confirma las causas, la problemática y el alcance
- **THEN** la corrida contiene las tres secciones con su encabezado exacto y queda registrada

### Requirement: Ishikawa del problema del cliente
La sección 1.4 SHALL tener como efecto el problema principal del brief copiado sin cambios y entre 4 y 5 categorías de causas (por defecto Información, Proceso, Tecnología, Cliente y Tiempo), cada causa con código `CAU-nn` y su evidencia o el ítem del FODA que la respalda.

#### Scenario: Efecto distinto del brief
- **WHEN** el efecto del Ishikawa no coincide con el problema principal del brief
- **THEN** la validación informa los dos textos e indica `01-make-project-brief-update`

#### Scenario: Categoría sin causas
- **WHEN** una categoría queda sin ninguna causa
- **THEN** la validación informa la categoría

### Requirement: Figura Ishikawa
La skill SHALL construir la figura de 1.4 con la plantilla `ishikawa` a partir de la tabla de causas, con su interpretación, y SHALL marcarla con `<!-- figura: ishikawa -->`.

#### Scenario: Causa agregada
- **WHEN** se agrega una causa después de construir la figura
- **THEN** la skill reconstruye la figura antes de validar

### Requirement: Problemática central en un párrafo
La sección 1.5 SHALL resumir en un solo párrafo el problema principal y citar por su código las causas principales del Ishikawa.

#### Scenario: Causa citada inexistente
- **WHEN** el párrafo cita un `CAU-nn` que no está en 1.4
- **THEN** la validación informa el código

### Requirement: Objetivos copiados del brief
La sección 1.6 SHALL copiar sin cambios el `OG-01` y los `OE-nn` del brief vigente, con su indicador y meta, y SHALL NOT proponer objetivos nuevos.

#### Scenario: Objetivo distinto del brief
- **WHEN** un `OE` de 1.6 difiere del brief
- **THEN** la validación informa el código e indica `01-make-project-brief-update` para cambiarlo

### Requirement: Alcance del prototipo
La sección 1.6 SHALL listar los límites del prototipo: catálogo de demostración de unas 20 telas con ficha técnica y unas 200 variantes por color que no son datos oficiales de la empresa, que el asistente no reemplaza al asesor y que muestra estados de avance desde el primer segundo.

#### Scenario: Catálogo sin aclaración
- **WHEN** el alcance menciona el catálogo sin decir que es de demostración
- **THEN** la validación informa que falta la aclaración

### Requirement: Skill 04-make-problem-objectives-update
La skill `04-make-problem-objectives-update` SHALL bifurcar la corrida vigente, editar solo lo pedido sin reutilizar códigos `CAU`, reconstruir la figura si cambió la tabla, validar, registrar e indicar qué skills `-update` siguen.

#### Scenario: Causa eliminada citada
- **WHEN** el usuario elimina una causa que 1.5 cita
- **THEN** el plan muestra la cita afectada y la corrige en el mismo fork
