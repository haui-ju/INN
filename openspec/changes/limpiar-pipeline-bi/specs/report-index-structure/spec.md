# Spec Delta

## MODIFIED Requirements

### Requirement: Títulos sin notas de trabajo
Los títulos de los puntos del índice (`indice.md`) SHALL ser limpios, sin erratas y sin decisiones de trabajo entre paréntesis. Lo que debe contener cada punto SHALL ir en las viñetas debajo del título, y las decisiones pendientes SHALL registrarse fuera del índice (`solucion.md`, sección «Pendiente por definir»).

#### Scenario: Decisión sobre una herramienta
- **WHEN** el equipo aún no ha medido la latencia desde Lima
- **THEN** la decisión pendiente figura en `solucion.md` y el título del punto 3.1 solo nombra el contenido

### Requirement: Marca de imagen
El índice SHALL marcar cada diagrama con una viñeta que empieza con «**Diagrama:**» o «**Diagrama (opcional):**» bajo el punto que lo lleva, y SHALL cerrar con una nota que liste los diagramas obligatorios. `report.py` SHALL exponer por punto si lleva diagrama y si es opcional.

#### Scenario: Punto con visual
- **WHEN** se lee el punto 4.1 del índice
- **THEN** tiene una viñeta «**Diagrama:**», el punto figura en la nota de diagramas obligatorios y la carga del índice lo devuelve con diagrama verdadero y opcional falso

#### Scenario: Punto con diagrama opcional
- **WHEN** se lee el punto 3.2 del índice
- **THEN** tiene una viñeta «**Diagrama (opcional):**» y la carga del índice lo devuelve con diagrama verdadero y opcional verdadero

#### Scenario: Punto sin imagen
- **WHEN** se lee un punto de solo texto, como 1.1
- **THEN** no tiene viñeta de diagrama y la carga del índice lo devuelve con diagrama falso

### Requirement: Anexos del informe
El índice SHALL incluir Referencias en formato APA 7 y los anexos A (enlace al proyecto desplegado y al repositorio), B (Dockerfile, configuración, plantillas de CloudFormation y scripts), C (ficha técnica, CSV de carga y créditos de las imágenes), D (capturas de la consola AWS) y E (estimación de costos y consumo de créditos). SHALL poder omitirlos del informe armado cuando su sección de origen está pendiente.

#### Scenario: Revisión de los anexos
- **WHEN** se revisan los títulos de los anexos
- **THEN** aparecen A a E una sola vez y en ese orden

#### Scenario: Anexo sin sección de origen
- **WHEN** la sección de origen de un anexo está pendiente
- **THEN** el informe armado omite el anexo y lo lista como faltante

### Requirement: Control del documento sin versiones
El índice SHALL abrir con los preliminares del informe (carátula, resumen ejecutivo, índice general e índice de figuras y tablas), sin historial de versiones ni marcas de avance.

#### Scenario: Control del documento
- **WHEN** se lee el inicio del índice
- **THEN** muestra la línea de preliminares y no contiene una tabla de versiones por avance

## REMOVED Requirements

### Requirement: Capítulos del informe de BI
**Reason**: El proyecto dejó de ser un informe de Inteligencia de Negocios; los cinco capítulos de BI ya no aplican.
**Migration**: La estructura vigente es la de `indice.md`, descrita en el requisito «Capítulos del informe de nube».

## ADDED Requirements

### Requirement: Capítulos del informe de nube
El índice maestro SHALL ser `indice.md` y SHALL tener seis capítulos con encabezado `## CAP: n – <título>`, numerados de forma consecutiva y sin saltos: 1 Contexto de la empresa y problemática (1.1 a 1.6), 2 Propuesta de solución (2.1 a 2.6), 3 Centro de datos e infraestructura física (3.1 a 3.5), 4 Arquitectura y contenedores (4.1 a 4.4), 5 Monitoreo, escalabilidad y disponibilidad (5.1 a 5.4) y 6 Despliegue y resultados (6.1 a 6.3), seguidos de Referencias y Anexos.

#### Scenario: Revisión de la numeración
- **WHEN** se revisan todos los puntos numerados de `indice.md`
- **THEN** cada número aparece una sola vez, en negrita al inicio de su línea, y la secuencia de cada capítulo no tiene huecos

#### Scenario: Punto del diseño de la base de datos
- **WHEN** se lee el capítulo 2
- **THEN** el punto 2.2 es «Diseño de la base de datos», con el diagrama general antes de los diagramas por esquema

#### Scenario: Índice anterior retirado
- **WHEN** se busca `common/structure/model1.md`
- **THEN** el archivo no existe y ninguna skill ni script lo referencia
