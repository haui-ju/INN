# Spec Delta

## Purpose

Define cómo la skill `09-make-operations` (y su `-update`) redacta las secciones 5.1 a 5.4 del informe del asistente RAG a partir de evidencia real del sistema desplegado en AWS, con sus figuras y sin inventar resultados.

## ADDED Requirements

### Requirement: Secciones del capítulo 5
La skill SHALL escribir en su corrida `secciones/5.1.md` a `secciones/5.4.md`, cada uno con el encabezado `## <punto>. <título de indice.md>`, y SHALL registrar las cuatro secciones como disponibles en el config.

#### Scenario: Corrida completa
- **WHEN** el usuario confirma el plan del capítulo 5 con toda la evidencia
- **THEN** la corrida tiene `secciones/5.1.md` a `secciones/5.4.md` y el config marca 5.1 a 5.4 como disponibles

### Requirement: Evidencia real obligatoria
Toda métrica, captura, costo o resultado del capítulo 5 SHALL salir de una evidencia del sistema desplegado: captura o exportación de CloudWatch, configuración de ECS, estimación guardada de AWS Pricing Calculator o consulta a `chat.ejecuciones`. Si una evidencia falta, la skill SHALL pedirla y SHALL NOT escribir un valor supuesto.

#### Scenario: Falta la captura del panel
- **WHEN** el usuario no entrega la captura del panel de CloudWatch
- **THEN** la skill la pide y no registra 5.1 hasta tenerla, o deja la marca de captura con aviso si el usuario decide continuar

#### Scenario: Costo sin fuente
- **WHEN** no hay estimación de AWS Pricing Calculator ni consumo medido
- **THEN** la sección 5.2 no muestra ningún monto y la skill indica qué evidencia falta

### Requirement: Monitoreo con CloudWatch
La sección 5.1 SHALL incluir una tabla con las métricas y logs revisados (CPU y memoria de la tarea, errores 5xx del ALB, conexiones a RDS, logs de la API) con su umbral o alarma, al menos una captura del panel marcada con `<!-- captura: <id> -->` y la figura `ciclo-monitoreo`.

#### Scenario: Tabla de métricas
- **WHEN** se redacta 5.1
- **THEN** cada métrica de la tabla nombra su servicio de origen y su alarma o el motivo de no tenerla

### Requirement: Escalabilidad y planificación de recursos
La sección 5.2 SHALL describir el auto scaling configurado (métrica, umbral, mínimo y máximo de tareas), el escalado vertical posible, la estimación de costo con su fuente y el consumo de OpenAI calculado desde `chat.ejecuciones`, con la figura `escalado-auto`.

#### Scenario: Valores de escalado
- **WHEN** la configuración desplegada usa CPU al 70 % con mínimo 1 y máximo 3 tareas
- **THEN** 5.2 y la figura `escalado-auto` muestran exactamente esos valores

#### Scenario: Consumo de OpenAI
- **WHEN** `chat.ejecuciones` tiene filas con `costo_usd`
- **THEN** 5.2 informa el total, el número de respuestas y el costo promedio por respuesta del periodo medido

### Requirement: Tolerancia a fallos
La sección 5.3 SHALL incluir una tabla componente, posible falla y mitigación que cubra al menos: tarea caída, OpenAI sin respuesta, SQL inválido, versión con errores y pérdida de la base; la figura `failover` SHALL ser opcional.

#### Scenario: Mitigación probada
- **WHEN** el equipo probó una mitigación (por ejemplo, detener una tarea y ver que ECS la reemplaza)
- **THEN** la fila lo indica y cita la captura o el registro que lo demuestra

### Requirement: Relación integral
La sección 5.4 SHALL explicar cómo se conectan contenedores, nube AWS, orquestación, monitoreo, escalabilidad y planificación de recursos dentro del proyecto, con la figura `relacion-integral`.

#### Scenario: Cadena completa
- **WHEN** se construye la figura `relacion-integral`
- **THEN** muestra los seis temas en cadena y cada enlace tiene un ejemplo del proyecto

### Requirement: Figuras del capítulo 5
Cada figura SHALL generarse con su plantilla de `common/html/` y el sistema de diseño vigente, quedar como `visuales/<visual>.html` con su `leer-imagen/<visual>.md` y marcarse en la sección con `<!-- figura: <visual> -->`.

#### Scenario: Figura sin plantilla
- **WHEN** la plantilla `failover` no existe
- **THEN** la skill omite esa figura opcional y lo avisa, sin bloquear la corrida

### Requirement: Actualización del capítulo 5
`09-make-operations-update` SHALL bifurcar la corrida vigente, cambiar solo lo pedido y lo que depende de ello (por ejemplo, una métrica nueva cambia su fila, su figura y el texto que la cita), validar y registrar la nueva corrida.

#### Scenario: Nuevo máximo de tareas
- **WHEN** el máximo de tareas cambia de 3 a 4
- **THEN** la nueva corrida actualiza 5.2 y la figura `escalado-auto`, y 5.1, 5.3 y 5.4 quedan idénticas a la base
