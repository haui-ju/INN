# Spec Delta

## MODIFIED Requirements

### Requirement: Registro de secciones al terminar una skill
Al registrar una corrida con `register`, el kit SHALL marcar como `disponible` todas las secciones de esa skill y apuntar su `run` a la corrida vigente del paso, y un `-update` SHALL actualizar ese `run` cuando su fork pasa a ser la corrida vigente.

#### Scenario: Skill terminada
- **WHEN** `07-make-datacenter` registra su corrida
- **THEN** las secciones 3.1 a 3.5 pasan a `disponible` con el `run` de esa corrida

#### Scenario: Update con validación fallida
- **WHEN** el fork de un update no pasa la validación
- **THEN** las secciones conservan el `run` anterior

#### Scenario: Paso fijado
- **WHEN** el paso está fijado y se registra una corrida nueva
- **THEN** las secciones siguen apuntando a la corrida fijada

### Requirement: Consulta de secciones disponibles
El kit SHALL ofrecer una consulta que liste las secciones disponibles y las pendientes con la skill que produce cada pendiente, para que el ensamblado del informe use solo las disponibles.

#### Scenario: Informe parcial
- **WHEN** solo se ejecutaron las skills hasta `08-make-architecture`
- **THEN** la consulta devuelve disponibles 1.1 a 4.4 y pendientes 5.1 en adelante, cada una con su skill

#### Scenario: Ninguna sección disponible
- **WHEN** no se ejecutó ninguna skill de contenido
- **THEN** la consulta devuelve todas las secciones como pendientes

### Requirement: Corrida inexistente en una sección
Si la carpeta del `run` de una sección disponible no existe, el kit SHALL tratar la sección como pendiente y avisar la causa, sin borrar el registro.

#### Scenario: Carpeta borrada
- **WHEN** la corrida de la sección 2.2 fue eliminada del disco
- **THEN** la consulta la lista como pendiente e indica que falta la carpeta

## ADDED Requirements

### Requirement: Secciones del índice de nube
`pipeline.json` SHALL asignar las secciones así: `03-make-company-context` 1.1 a 1.3; `04-make-problem-objectives` 1.4 a 1.6; `05-make-solution` 2.1 y 2.3 a 2.6; `06-make-database` 2.2; `07-make-datacenter` 3.1 a 3.5; `08-make-architecture` 4.1 a 4.4; `09-make-operations` 5.1 a 5.4; `10-make-deployment-results` 6.1 a 6.3.

#### Scenario: Config de BI anterior
- **WHEN** el config tiene secciones del índice de BI que el pipeline nuevo no declara
- **THEN** la validación las informa y `00-init-update` regenera `informe.secciones` con las del índice nuevo, todas pendientes
