# Spec Delta

## Purpose

Define cómo se redacta el contexto de la empresa del informe (secciones 1.1 a 1.3): datos generales, misión y visión y FODA simple, con la skill `03-make-company-context` y su homóloga `-update`.

## ADDED Requirements

### Requirement: Playbook del contexto de la empresa
El repositorio SHALL incluir `common/03-company-context/guia.md` y `common/03-company-context/models/` con una plantilla por sección (1.1, 1.2 y 1.3) y un `README.md`; cada plantilla SHALL tener ficha, instrucciones, formato, ejemplo y checklist.

#### Scenario: Skill que va a escribir
- **WHEN** `03-make-company-context` va a escribir una corrida
- **THEN** lee antes la guía y las tres plantillas y respeta su formato

### Requirement: Corrida del contexto de la empresa
La skill `03-make-company-context` SHALL crear cada corrida en `project/03-company-context/<DD-MM-AAAA-HH-MM-SS>/` con `secciones/1.1.md`, `1.2.md` y `1.3.md`, `referencias.md`, `README.md` y `visuales/`, y SHALL escribir solo después de que el usuario confirme el plan.

#### Scenario: Plan confirmado
- **WHEN** el usuario confirma el plan de las tres secciones
- **THEN** la corrida contiene los tres archivos de sección con su encabezado exacto del índice y la skill la registra en el config

#### Scenario: Plan sin confirmar
- **WHEN** el usuario pide cambios al plan
- **THEN** la skill no escribe nada y vuelve a presentar el plan ajustado

### Requirement: Datos generales con fuente
La sección 1.1 SHALL presentar una tabla con razón social, RUC, rubro, tamaño y productos principales tomados de `project/domain.md`; todo dato sin fuente verificable SHALL marcarse «(modelado por el agente, por no contar con X)».

#### Scenario: Dato encontrado
- **WHEN** `domain.md` trae la razón social con su fuente
- **THEN** la tabla la muestra y la fuente va a `referencias.md`

#### Scenario: Tamaño sin fuente
- **WHEN** no hay fuente para el tamaño de la empresa
- **THEN** la celda lleva el marcador de dato modelado

### Requirement: Misión y visión breves
La sección 1.2 SHALL contener la misión y la visión de la empresa tomadas de `domain.md`, con su fuente o con el marcador de dato modelado, sin agregar valores ni objetivos que el índice no pide.

#### Scenario: Misión publicada
- **WHEN** `domain.md` tiene la misión con fuente
- **THEN** la sección la copia y cita la fuente

### Requirement: FODA simple sin cruces
La sección 1.3 SHALL presentar una matriz FODA de cuatro cuadros con códigos `FOR`, `DEB`, `OPO` y `AME` numerados, cada ítem con su evidencia, y SHALL NOT incluir estrategias cruzadas.

#### Scenario: Ítem sin evidencia
- **WHEN** una debilidad no indica su evidencia
- **THEN** la validación informa el código y la causa

#### Scenario: Estrategia cruzada presente
- **WHEN** la sección incluye una estrategia FO, FA, DO o DA
- **THEN** la validación la informa como fuera del alcance de 1.3

### Requirement: Figura FODA
La skill SHALL construir la figura de 1.3 con la plantilla `foda` de `common/html/` a partir de la tabla de la sección, con su interpretación de 3 a 6 frases, y SHALL marcarla en la sección con la línea `<!-- figura: foda -->`.

#### Scenario: Tabla cambiada
- **WHEN** la tabla FODA cambia después de construir la figura
- **THEN** la skill vuelve a construirla antes de validar

### Requirement: Skill 03-make-company-context-update
La skill `03-make-company-context-update` SHALL bifurcar la corrida vigente, editar solo lo pedido sin reutilizar códigos, reconstruir la figura si cambió la tabla, validar, registrar e indicar qué skills `-update` hay que ejecutar después.

#### Scenario: Nueva amenaza
- **WHEN** el usuario agrega una amenaza
- **THEN** el fork recibe el siguiente código `AME` libre, la figura se reconstruye y la skill avisa si `04-make-problem-objectives` cita ítems del FODA
