# Spec Delta

## MODIFIED Requirements

### Requirement: Contrato de las corridas de contenido
Cada skill que aporta secciones SHALL dejar en su corrida `secciones/<punto>.md` por sección (encabezado `## <punto>. <título>`), las figuras como `<!-- figura: <visual> -->` con `visuales/<visual>.html` y `leer-imagen/<visual>.md`, y opcionalmente `referencias.md` y `anexos/<letra>.md`. El informe SHALL NOT copiar nada del `README.md` de esas corridas.

#### Scenario: Sección leída de su corrida
- **WHEN** la sección 4.1 está disponible con la corrida vigente de `08-make-architecture`
- **THEN** el informe toma el texto de `secciones/4.1.md` de esa corrida y nada de su `README.md`

#### Scenario: Sección disponible sin archivo
- **WHEN** la sección 5.1 figura disponible pero su corrida no tiene `secciones/5.1.md`
- **THEN** el informe no la incluye y `faltantes.md` la lista con la skill que la produce y la causa

### Requirement: Solo secciones disponibles en el orden del índice
El informe SHALL incluir solo las secciones con estado `disponible` según el registro del config, en el orden de `indice.md`, con el número y el título del índice en su encabezado. Las secciones pendientes SHALL NOT aparecer en el informe y SHALL listarse en `faltantes.md` con la skill que las produce, sin preguntar al usuario si poner un marcador u omitirlas.

#### Scenario: Informe parcial
- **WHEN** solo se registraron las corridas de los capítulos 1 a 4
- **THEN** el informe contiene 1.1 a 4.4 en orden y `faltantes.md` lista 5.1 a 6.3 con `09-make-operations` y `10-make-deployment-results`

#### Scenario: Título del índice
- **WHEN** el encabezado de `secciones/2.2.md` usa otro texto después del número
- **THEN** el informe muestra `## 2.2.` con el título de `indice.md`

#### Scenario: Ninguna sección disponible
- **WHEN** no hay ninguna sección disponible
- **THEN** el informe trae los preliminares y las referencias, ningún capítulo, y `faltantes.md` lista todas las secciones de `indice.md`

### Requirement: Portada y control del documento
El informe SHALL abrir con una carátula armada desde el config (título, tema, equipo con su rol, fecha de entrega) y el brief vigente (empresa ROMANTEX S.A.C.), más el curso y el docente que informe el usuario. Lo que falte SHALL decir «Pendiente» y figurar en `faltantes.md`. SHALL NOT llevar historial de versiones ni marcas de avance.

#### Scenario: Datos completos
- **WHEN** el config tiene la fecha de entrega y el brief nombra la empresa
- **THEN** la carátula muestra esa fecha, la empresa y los integrantes del config

#### Scenario: Sin curso ni docente
- **WHEN** el usuario no informa el curso ni el docente
- **THEN** ambos campos dicen «Pendiente» y `faltantes.md` los lista como datos de portada

### Requirement: Anexos según su sección de origen
Cada anexo SHALL incluirse solo si su corrida de origen trae `anexos/<letra>.md`: A (enlace al proyecto desplegado y al repositorio) y C (ficha técnica, CSV, aclaración de que el catálogo es de demostración y créditos de las imágenes) los aporta `11-make-report` con datos del usuario y de `project/app/data`; B, D y E los aporta `10-make-deployment-results`. Un anexo sin origen SHALL omitirse y listarse en `faltantes.md` con la skill que lo produce. Cada anexo incluido SHALL quedar también en `anexos/anexo-<letra>.md` de la corrida.

#### Scenario: Anexo sin origen
- **WHEN** el capítulo 6 está pendiente
- **THEN** el informe no trae los anexos B, D ni E y `faltantes.md` los lista con `10-make-deployment-results`

#### Scenario: Anexo C sin créditos
- **WHEN** el catálogo de `project/app/data` no trae autor, fuente o licencia de una imagen
- **THEN** el anexo C no se incluye y `faltantes.md` indica la variante sin crédito

### Requirement: Validación de la corrida del informe
La validación de una corrida de `project/11-report/` SHALL comprobar: carátula sin versiones, preliminares presentes, capítulos y secciones de `indice.md` en orden y sin repetir, coherencia entre el informe y `faltantes.md`, marcadores de figura consecutivos con «Cómo copiarla» y su HTML, tablas consecutivas, índices de figuras y tablas coherentes con el cuerpo, sin imágenes incrustadas, marcas de figura sin reemplazar, referencias sin duplicados, anexos con su archivo y HTML coherente.

#### Scenario: Marca de figura sin reemplazar
- **WHEN** el informe conserva una línea `<!-- figura: arquitectura-aws -->`
- **THEN** la validación informa la incidencia

#### Scenario: Sección con imagen sin marcador
- **WHEN** la sección 4.1 está en el informe y no tiene ningún marcador de imagen
- **THEN** la validación informa que el punto lleva un diagrama obligatorio según `indice.md` y no tiene su marcador

## ADDED Requirements

### Requirement: Resumen ejecutivo
El informe SHALL incluir después de la carátula un resumen ejecutivo de una página como máximo, redactado desde el brief y las secciones disponibles (problema, solución, arquitectura, resultados principales), sin cifras que no estén en alguna sección del informe.

#### Scenario: Resumen con resultados
- **WHEN** 6.2 está disponible con sus indicadores
- **THEN** el resumen cita esos indicadores con los mismos valores

#### Scenario: Resumen sin resultados
- **WHEN** el capítulo 6 está pendiente
- **THEN** el resumen no menciona resultados y `faltantes.md` indica que el resumen se completará al tener 6.2

### Requirement: Índices del documento
El informe SHALL incluir un índice general con los capítulos y secciones presentes y un índice de figuras y tablas con el número y el pie final de cada una, generados del propio informe después de numerar.

#### Scenario: Índice de figuras
- **WHEN** el informe tiene 14 figuras numeradas
- **THEN** el índice de figuras lista las 14 en orden con su número y su pie, igual que en el cuerpo
