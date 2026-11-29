# Spec Delta

## Purpose

Define cómo se redacta el capítulo 3 del informe (centro de datos e infraestructura física, secciones 3.1 a 3.5), con datos externos de regiones, latencia y servicios verificados con fuente, con la skill `07-make-datacenter` y su homóloga `-update`.

## ADDED Requirements

### Requirement: Playbook del centro de datos
El repositorio SHALL incluir `common/07-datacenter/guia.md` y `common/07-datacenter/models/` con una plantilla por sección (3.1 a 3.5) y un `README.md`, cada una con ficha, instrucciones, formato, ejemplo y checklist; la guía SHALL incluir cómo medir la latencia desde Lima y cómo citar documentación de AWS.

#### Scenario: Skill que va a escribir
- **WHEN** `07-make-datacenter` va a escribir una corrida
- **THEN** lee antes la guía y las cinco plantillas

### Requirement: Corrida del centro de datos
La skill `07-make-datacenter` SHALL crear cada corrida en `project/07-datacenter/<DD-MM-AAAA-HH-MM-SS>/` con `secciones/3.1.md` a `3.5.md`, `referencias.md`, `README.md` y `visuales/`, y SHALL escribir solo tras confirmar el plan.

#### Scenario: Plan confirmado
- **WHEN** el usuario confirma el plan con los datos verificados
- **THEN** la corrida contiene las cinco secciones con su encabezado exacto y queda registrada

### Requirement: Datos externos verificados
Toda cifra o afirmación externa (latencia, precios, disponibilidad de una región o servicio, características de Nitro, Graviton o los centros de datos de AWS) SHALL tener una fuente con fecha en `referencias.md`; lo que no se verifique SHALL reformularse sin cifra o quedar «Pendiente».

#### Scenario: Cifra sin fuente
- **WHEN** una sección da un porcentaje o precio sin cita
- **THEN** la validación informa la sección y la cifra

#### Scenario: Latencia aún no medida
- **WHEN** el equipo no midió la latencia a una región
- **THEN** la celda queda «Pendiente» y la skill indica cómo medirla según la guía

### Requirement: Región elegida y comparación
La sección 3.1 SHALL justificar la región `us-east-2` con una tabla comparativa frente a `us-east-1`, `sa-east-1` y la región de Chile (latencia desde Lima, costo, servicios disponibles y disponibilidad general) que explique por qué no se eligió cada una, e incluir la figura `region-zonas`.

#### Scenario: Región comparada sin motivo
- **WHEN** una región de la tabla no tiene motivo de descarte
- **THEN** la validación informa la región

### Requirement: Recursos asignados coherentes con solucion.md
La sección 3.2 SHALL presentar la tarea Fargate, la instancia RDS y la virtualización con los valores de `solucion.md` (vCPU, memoria, arquitectura, clase de instancia) y su justificación; la figura `capas-virtualizacion` SHALL ser opcional.

#### Scenario: Valor distinto de solucion.md
- **WHEN** 3.2 indica 1 vCPU y `solucion.md` dice 0.5
- **THEN** la validación informa el recurso y los dos valores

### Requirement: Almacenamiento con equivalencia de clase
La sección 3.3 SHALL indicar dónde se guarda cada cosa (RDS con los cuatro esquemas `negocio`, `rag`, `diccionario_datos` y `chat`, S3 y ECR), remitir a la sección 2.2 para el diseño de las tablas e incluir la equivalencia con HDD, SSD, NAS, SAN y RAID.

#### Scenario: Nombres de esquema antiguos
- **WHEN** 3.3 menciona `business` o `data_dictionary`
- **THEN** la validación informa los nombres a corregir

### Requirement: Red, energía y responsabilidad compartida
La sección 3.4 SHALL explicar redundancia de red, UPS, generadores y climatización con fuente, con la figura opcional `respaldo-energia`; la sección 3.5 SHALL separar lo que cuida AWS de lo que cuida Romantex, los riesgos de la región (latencia, transferencia, Ley 29733) e incluir la figura `responsabilidad-compartida`.

#### Scenario: Figura obligatoria ausente
- **WHEN** 3.5 no tiene el marcador `<!-- figura: responsabilidad-compartida -->`
- **THEN** la validación informa la figura que falta

### Requirement: Skill 07-make-datacenter-update
La skill `07-make-datacenter-update` SHALL bifurcar la corrida vigente, editar solo lo pedido (por ejemplo, completar una latencia medida), verificar toda fuente nueva, reconstruir las figuras afectadas, validar, registrar e indicar qué skills `-update` siguen.

#### Scenario: Latencia medida
- **WHEN** el usuario trae la latencia medida a `sa-east-1`
- **THEN** el fork reemplaza el «Pendiente» por el valor con su fecha de medición y reconstruye `region-zonas` si muestra ese dato
