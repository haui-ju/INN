# Spec Delta

## Purpose

Define cómo se redacta el capítulo 4 del informe (arquitectura y contenedores, secciones 4.1 a 4.4): el diagrama principal, la seguridad en capas con los usuarios de la base, los contenedores y los patrones, con la skill `08-make-architecture` y su homóloga `-update`.

## ADDED Requirements

### Requirement: Playbook de la arquitectura
El repositorio SHALL incluir `common/08-architecture/guia.md` y `common/08-architecture/models/` con una plantilla por sección (4.1 a 4.4), el formato de `arquitectura.json` y un `README.md`, cada plantilla con ficha, instrucciones, formato, ejemplo y checklist.

#### Scenario: Skill que va a escribir
- **WHEN** `08-make-architecture` va a escribir una corrida
- **THEN** lee antes la guía, las plantillas y el formato del JSON

### Requirement: Corrida de la arquitectura
La skill `08-make-architecture` SHALL crear cada corrida en `project/08-architecture/<DD-MM-AAAA-HH-MM-SS>/` con `secciones/4.1.md` a `4.4.md`, `arquitectura.json`, `referencias.md`, `README.md` y `visuales/`, y SHALL escribir solo tras confirmar el plan.

#### Scenario: Plan confirmado
- **WHEN** el usuario confirma componentes, comunicaciones y controles
- **THEN** la corrida contiene las cuatro secciones, el JSON y las figuras, y queda registrada

### Requirement: Diagrama principal coherente con solucion.md
La sección 4.1 SHALL incluir la figura `arquitectura-aws` construida desde `arquitectura.json` y la tabla de comunicación origen → destino (protocolo y puerto), y cada componente y comunicación SHALL coincidir con la arquitectura de `solucion.md`.

#### Scenario: Comunicación no documentada
- **WHEN** el JSON tiene una flecha que no figura en la tabla origen → destino
- **THEN** la validación informa la comunicación

#### Scenario: Componente ausente
- **WHEN** falta RDS, el ALB, CloudFront, S3, ECR, SSM, CloudWatch, OpenAI o WhatsApp
- **THEN** la validación informa el componente

### Requirement: Seguridad en capas con usuarios de la base
La sección 4.2 SHALL incluir la tabla de grupos de seguridad, IAM y credenciales en SSM, los usuarios `admin`, `carga`, `app` y `sql_lector` con el componente que usa cada uno y su matriz de permisos por esquema tomada de `db.md`, la aclaración de que el frontend no accede a la base, la figura `accesos-bd` y la tabla de defensa en capas.

#### Scenario: Permiso distinto de db.md
- **WHEN** la matriz da a `sql_lector` acceso a `chat`
- **THEN** la validación informa la celda y el permiso de `db.md`

#### Scenario: Capa ausente
- **WHEN** la defensa en capas no incluye la capa de sesión
- **THEN** la validación informa la capa que falta

### Requirement: Contenedores y orquestación
La sección 4.3 SHALL explicar el uso de un solo contenedor para la API, una tabla de ventajas frente a la implementación tradicional, el motivo de ECS Express Mode y la figura `pipeline-contenedores`.

#### Scenario: Figura de pipeline ausente
- **WHEN** 4.3 no marca `<!-- figura: pipeline-contenedores -->`
- **THEN** la validación la informa

### Requirement: Patrones con su lugar de aplicación
La sección 4.4 SHALL presentar cada patrón con dónde se aplica en el proyecto, incluidos al menos balanceador de carga, API sin estado, router de intención, recuperación de esquema, reintento controlado, herramientas de interfaz, streaming con SSE, memoria con checkpointer, caché, CDN, configuración externa e Infraestructura como Código.

#### Scenario: Patrón sin lugar
- **WHEN** un patrón no indica dónde se aplica
- **THEN** la validación informa el patrón

### Requirement: Skill 08-make-architecture-update
La skill `08-make-architecture-update` SHALL bifurcar la corrida vigente, editar solo lo pedido, reconstruir las figuras afectadas, validar, registrar e indicar qué skills `-update` siguen; SHALL poder ejecutarse después de construir el sistema para reflejar la arquitectura real.

#### Scenario: Arquitectura ajustada al construir
- **WHEN** al construir el sistema se cambió el puerto del ALB
- **THEN** el fork actualiza la tabla de comunicación, el JSON y la figura, y avisa revisar `solucion.md` si aún no lo refleja
