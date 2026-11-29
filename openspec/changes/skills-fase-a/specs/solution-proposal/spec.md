# Spec Delta

## Purpose

Define cómo se redacta la propuesta de solución del informe (secciones 2.1 y 2.3 a 2.6): el asistente con RAG y su grafo, los modelos de servicio, los servicios y herramientas, la planificación con indicadores y los cambios respecto al planteamiento inicial, con la skill `05-make-solution` y su homóloga `-update`.

## ADDED Requirements

### Requirement: Playbook de la solución
El repositorio SHALL incluir `common/05-solution/guia.md` y `common/05-solution/models/` con una plantilla por sección (2.1, 2.3, 2.4, 2.5 y 2.6) y un `README.md`, cada una con ficha, instrucciones, formato, ejemplo y checklist.

#### Scenario: Skill que va a escribir
- **WHEN** `05-make-solution` va a escribir una corrida
- **THEN** lee antes la guía y las cinco plantillas

### Requirement: Corrida de la solución
La skill `05-make-solution` SHALL crear cada corrida en `project/05-solution/<DD-MM-AAAA-HH-MM-SS>/` con `secciones/2.1.md`, `2.3.md`, `2.4.md`, `2.5.md` y `2.6.md`, `referencias.md`, `README.md` y `visuales/`, y SHALL escribir solo tras confirmar el plan.

#### Scenario: Plan confirmado
- **WHEN** el usuario confirma el plan
- **THEN** la corrida contiene las cinco secciones con su encabezado exacto y queda registrada

### Requirement: Solución tomada de solucion.md
Las secciones de esta skill SHALL tomar sus datos técnicos de `solucion.md` (componentes, intenciones del router, protocolo SSE, servicios, planificación y tabla «Antes | Ahora | Motivo») y SHALL NOT contradecirlo; si el usuario pide algo distinto, la skill SHALL indicar que primero se actualice `solucion.md`.

#### Scenario: Servicio que no está en solucion.md
- **WHEN** el plan menciona un servicio que `solucion.md` no incluye
- **THEN** la skill lo señala y pide confirmar si se agrega a `solucion.md` antes de escribir

### Requirement: Asistente con RAG y su grafo
La sección 2.1 SHALL describir qué hace el asistente, las intenciones del router (consulta, recomendación, contacto y fuera de tema) con el camino de cada una, y la respuesta en streaming como lista ordenada de partes, y SHALL incluir la figura `grafo-agente` marcada con `<!-- figura: grafo-agente -->`.

#### Scenario: Intención sin camino
- **WHEN** la tabla de intenciones tiene una intención sin camino
- **THEN** la validación la informa

### Requirement: Modelos de servicio clasificados
La sección 2.3 SHALL clasificar cada servicio usado como IaaS, PaaS o SaaS en una tabla con su justificación, y SHALL incluir al menos ECS Fargate, RDS, S3, CloudFront y OpenAI; la figura `modelos-servicio` SHALL ser opcional.

#### Scenario: Servicio sin clasificar
- **WHEN** un servicio de la tabla no tiene modelo
- **THEN** la validación informa el servicio

### Requirement: Servicios y herramientas con alternativa
La sección 2.4 SHALL presentar cada servicio o herramienta con para qué se usa y la alternativa descartada con su motivo, incluida la elección de SSE frente a WebSocket y la estrategia de modelos de OpenAI.

#### Scenario: Herramienta sin alternativa
- **WHEN** una fila no indica alternativa descartada
- **THEN** la validación informa la herramienta

### Requirement: Planificación con indicadores medibles
La sección 2.5 SHALL listar los pasos de la planificación de `solucion.md` con su entregable y los indicadores del asistente (consultas resueltas, búsquedas que llegan a una tela, comparaciones y derivaciones a WhatsApp), indicando que se miden con la tabla `chat.ejecuciones`.

#### Scenario: Indicador sin forma de medirlo
- **WHEN** un indicador no dice de dónde sale su valor
- **THEN** la validación lo informa

### Requirement: Cambios respecto al planteamiento inicial
La sección 2.6 SHALL presentar la tabla «Antes | Ahora | Motivo» con cada cambio de `solucion.md`, y cada motivo SHALL ser concreto (costo, disponibilidad del servicio o diseño).

#### Scenario: Cambio sin motivo
- **WHEN** una fila tiene el motivo vacío
- **THEN** la validación informa la fila

### Requirement: Skill 05-make-solution-update
La skill `05-make-solution-update` SHALL bifurcar la corrida vigente, editar solo lo pedido, reconstruir las figuras afectadas, validar, registrar e indicar qué skills `-update` siguen (por ejemplo `08-make-architecture-update` si cambia un servicio).

#### Scenario: Cambio de servicio
- **WHEN** el usuario reemplaza un servicio en 2.4
- **THEN** el fork actualiza 2.3 y 2.4 si corresponde y avisa que hay que revisar los capítulos 3 y 4
