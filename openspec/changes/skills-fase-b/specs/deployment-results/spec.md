# Spec Delta

## Purpose

Define cómo la skill `10-make-deployment-results` (y su `-update`) redacta las secciones 6.1 a 6.3 del informe: el proceso de despliegue con los scripts del sistema, las pruebas y resultados medidos y las conclusiones ligadas a los objetivos del brief.

## ADDED Requirements

### Requirement: Secciones del capítulo 6
La skill SHALL escribir en su corrida `secciones/6.1.md` a `secciones/6.3.md`, cada uno con el encabezado `## <punto>. <título de indice.md>`, y SHALL registrarlas como disponibles en el config.

#### Scenario: Corrida completa
- **WHEN** el usuario confirma el plan del capítulo 6
- **THEN** la corrida tiene `secciones/6.1.md` a `secciones/6.3.md` y el config marca 6.1 a 6.3 como disponibles

### Requirement: Proceso de despliegue desde los scripts reales
La sección 6.1 SHALL describir el despliegue según los scripts que existen en `project/app/infra` (`up.sh`, `down.sh`, `backup.sh`, `restore.sh`, `check.sh`) y sus plantillas de CloudFormation, separando la parte base (permanente) de la app (temporal), con capturas de cada etapa y la figura `despliegue-carriles`.

#### Scenario: Script ausente
- **WHEN** `project/app/infra` no tiene `check.sh`
- **THEN** 6.1 no describe ese script y la skill avisa la diferencia con `solucion.md`

#### Scenario: Carriles
- **WHEN** se construye la figura `despliegue-carriles`
- **THEN** el carril base y el carril app muestran los recursos que crean las plantillas reales

### Requirement: Pruebas por intención con datos medidos
La sección 6.2 SHALL incluir una tabla de pruebas con pregunta, camino esperado, respuesta esperada y resultado, con al menos una prueba por intención (`consulta`, `recomendacion`, `contacto`, `fuera_de_tema`), y los indicadores calculados desde `chat.ejecuciones`. Ningún resultado SHALL escribirse sin su registro.

#### Scenario: Resultado desde la base
- **WHEN** una prueba de `consulta` tiene su fila en `chat.ejecuciones` con `sql_ok = false`
- **THEN** la tabla marca esa prueba como fallida y no como superada

#### Scenario: Sin registros
- **WHEN** `chat.ejecuciones` no tiene filas
- **THEN** la skill se detiene en 6.2 y pide ejecutar las pruebas en el sistema desplegado

### Requirement: Indicadores
La sección 6.2 SHALL informar los indicadores de 2.5 (consultas resueltas, búsquedas que llegan a una tela, comparaciones terminadas y derivaciones a WhatsApp) con su valor, el periodo medido y la consulta que los produce.

#### Scenario: Indicador calculado
- **WHEN** 18 de 20 consultas tienen `sql_ok = true`
- **THEN** 6.2 informa 90 % de consultas resueltas con el periodo y el total de consultas

### Requirement: Conclusiones por objetivo
La sección 6.3 SHALL tener una conclusión por cada objetivo específico del brief, apoyada en un resultado de 6.2 o del capítulo 5, más lecciones aprendidas y mejoras a futuro. Un objetivo sin evidencia SHALL declararse como no comprobado.

#### Scenario: Objetivo sin evidencia
- **WHEN** un objetivo específico no tiene ningún resultado que lo mida
- **THEN** su conclusión dice que no se pudo comprobar y la mejora propone cómo medirlo

### Requirement: Figura del capítulo 6
La figura `despliegue-carriles` SHALL generarse con su plantilla de `common/html/` y el sistema de diseño vigente, con `visuales/despliegue-carriles.html` y `leer-imagen/despliegue-carriles.md`.

#### Scenario: Figura generada
- **WHEN** la corrida de 6.1 termina
- **THEN** existen el HTML y su explicación, y 6.1 tiene la línea `<!-- figura: despliegue-carriles -->`

### Requirement: Anexos que produce
La skill SHALL dejar en su corrida `anexos/B.md` (Dockerfile, `next.config.js`, plantillas de CloudFormation y scripts copiados de `project/app`), `anexos/D.md` (capturas de la consola AWS con su pie) y `anexos/E.md` (detalle de costos y consumo de créditos con su fuente).

#### Scenario: Código del anexo B
- **WHEN** se arma el anexo B
- **THEN** cada archivo se copia tal cual desde `project/app` con su ruta, y ninguno contiene una credencial o una API key

### Requirement: Actualización del capítulo 6
`10-make-deployment-results-update` SHALL bifurcar la corrida vigente, cambiar solo lo pedido y lo que depende de ello (por ejemplo, nuevas pruebas cambian la tabla, los indicadores y las conclusiones afectadas), validar y registrar.

#### Scenario: Nueva ronda de pruebas
- **WHEN** el equipo repite las pruebas con otro modelo
- **THEN** la nueva corrida actualiza 6.2 y las conclusiones de 6.3 que citan esos resultados, y 6.1 queda idéntica a la base
