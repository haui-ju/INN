# Tasks

> Requisito: `design-system-nube` y `plantillas-diagramas-base` aplicados. Rutas relativas a la raíz de INN. `B` = `common/html/_build/`, `V` = `B/src/visuales/`.

## 1. Verificar la base

- [ ] 1.1 Confirmar la API real de `plantillas-diagramas-base` (componentes nodo, grupo, flecha, chip, tarjeta y registro de iconos) y los tokens de `design-system-nube`; si algún nombre difiere de `design.md`, ajustarlo en `design.md` y en este archivo. Verifica: lista de componentes e ids anotada en `design.md`.
- [ ] 1.2 Comprobar que el registro tiene los ids que usan las doce plantillas (`aws:cloudfront`, `aws:s3`, `aws:alb`, `aws:fargate`, `aws:ecs`, `aws:rds`, `aws:ecr`, `aws:ssm`, `aws:cloudwatch`, `aws:cloudformation`, `aws:sns`, `aws-grupo:nube`, `aws-grupo:region`, `aws-grupo:az`, `aws-grupo:vpc`, `aws-grupo:subred-publica`, `aws-grupo:subred-privada`, `marca:openai`, `marca:whatsapp`, `marca:docker`, `marca:python`, `marca:postgresql`); registrar los faltantes en la base o documentar el pictograma de reemplazo. Verifica: script de prueba que resuelve cada id sin error.

## 2. Esquemas comunes de las familias

- [ ] 2.1 Definir los validadores puros de las familias lienzo, secuencia y bloques (claves obligatorias, ids únicos, conexiones que apuntan a nodos existentes, iconos registrados) en `B/src/lib/familias.js`. Verifica: pruebas en `B/test/familias.mjs` con un caso válido y uno inválido por familia.
- [ ] 2.2 Rejilla de 12 columnas y trazado ortogonal con `via` opcional para la familia lienzo en `B/src/lib/rejilla.js`. Verifica: prueba de `B/test/rejilla.mjs` que calcula coordenadas y una ruta con quiebre.

## 3. Familia secuencia

- [ ] 3.1 `pipeline-contenedores` (4.3): `V/pipeline-contenedores/*`, `common/html/pipeline-contenedores/{mock.json,README.md}` con las etapas de `solucion.md` §10 (Python, Dockerfile, `docker build`, imagen ARM64, `docker push`, ECR, ECS Express Mode, tareas Fargate + ALB). Verifica: `npm run build`, prueba de modelo y montaje, revisión oscuro/claro/360 px.
- [ ] 3.2 `respaldo-energia` (3.4, opcional): `V/respaldo-energia/*`, `common/html/respaldo-energia/*` con red eléctrica → UPS → generador → servidores. Verifica: build, pruebas, revisión en los tres modos.
- [ ] 3.3 `relacion-integral` (5.4): `V/relacion-integral/*`, `common/html/relacion-integral/*` con los seis temas y su aplicación en el proyecto. Verifica: build, pruebas, revisión en los tres modos.
- [ ] 3.4 `ciclo-monitoreo` (5.1): `V/ciclo-monitoreo/*`, `common/html/ciclo-monitoreo/*` con fuentes ECS, ALB y RDS → CloudWatch → alarma → notificación (SNS o correo) → el equipo revisa; `cerrada: true`. Verifica: build, pruebas (el ciclo vuelve al inicio), revisión en los tres modos.

## 4. Familia bloques

- [ ] 4.1 `responsabilidad-compartida` (3.5): `V/responsabilidad-compartida/*`, `common/html/responsabilidad-compartida/*` con los elementos de Romantex y de AWS de `indice.md` 3.5. Verifica: build, pruebas, revisión en los tres modos.
- [ ] 4.2 `capas-virtualizacion` (3.2, opcional): `V/capas-virtualizacion/*`, `common/html/capas-virtualizacion/*` con servidor físico (Graviton) → Nitro → MicroVM de Fargate (0.5 vCPU, 1 GB) → contenedor de la API resaltado. Verifica: build, pruebas, revisión en los tres modos.
- [ ] 4.3 `despliegue-carriles` (6.1): `V/despliegue-carriles/*`, `common/html/despliegue-carriles/*` con el carril base y el carril app de `solucion.md` §10. Verifica: build, pruebas de los dos carriles, revisión en los tres modos.

## 5. Familia lienzo

- [ ] 5.1 `region-zonas` (3.1): `V/region-zonas/*`, `common/html/region-zonas/*` con `us-east-2`, tres zonas, centros de datos y la flecha desde Lima (latencia vacía → «latencia por medir»). Verifica: build, prueba del caso sin latencia, revisión en los tres modos.
- [ ] 5.2 `escalado-auto` (5.2): `V/escalado-auto/*`, `common/html/escalado-auto/*` con mínimo 1, máximo 3 y «CPU > 70 %». Verifica: build, prueba de conteo de tareas por panel, revisión en los tres modos.
- [ ] 5.3 `failover` (5.3, opcional): `V/failover/*`, `common/html/failover/*` con dos tareas en zonas A y B, la A caída. Verifica: build, prueba de la flecha resaltada hacia B, revisión en los tres modos.
- [ ] 5.4 `accesos-bd` (4.2): `V/accesos-bd/*`, `common/html/accesos-bd/*` con componentes, usuarios `admin`, `carga`, `app`, `sql_lector`, esquemas y matriz tomados de `db.md` §5; frontend con `sin_acceso`, `sql_lector` con `restringido`. Verifica: build, prueba de que la matriz coincide con `db.md`, revisión en los tres modos.
- [ ] 5.5 `arquitectura-aws` (4.1): `V/arquitectura-aws/*`, `common/html/arquitectura-aws/*` con el diagrama de `solucion.md` §8 en posiciones fijas (grupos nube, VPC, subred pública y privada; flujo usuario → CloudFront/ALB → Fargate en naranja; RDS 5432; OpenAI HTTPS; ECR, SSM, CloudWatch al costado; WhatsApp punteado). Verifica: build, prueba de que todas las conexiones apuntan a nodos existentes, revisión en los tres modos y exportación ×2 legible al ancho de A4.

## 6. Documentación e integración

- [ ] 6.1 Agregar las doce plantillas a la tabla de `common/html/README.md` con su sección del índice y su familia, y explicar las tres familias de esquema. Verifica: el README nombra las doce plantillas.
- [ ] 6.2 Ejecutar `cd common/html/_build && npm run build` y `python3 .claude/skills/_shared/html_tpl.py comprobar`; confirmar que `B/manifiesto.json` incluye las doce plantillas. Verifica: ambos comandos terminan sin errores.
- [ ] 6.3 Prueba Python en `.claude/skills/_shared/tests/test_html_tpl.py` (o archivo nuevo `test_diagramas_infra.py`) que, para cada plantilla, copia con su mock, limpia y comprueba que la versión vacía muestra «Sin datos» y que el HTML no pide recursos externos. Verifica: `python3 -m pytest .claude/skills/_shared/tests -q` pasa.
- [ ] 6.4 Revisión visual final de las doce plantillas en oscuro, claro y 360 px con captura de cada una (Playwright), comparadas con la referencia `desing/1795981756444700781.png`. Verifica: capturas revisadas sin texto cortado ni iconos recoloreados.

## Workflow follow-up

- Archivar con `/opsx:archive plantillas-diagramas-infra` cuando todas las tareas estén marcadas.
- Si el apply se parte (ver `design.md` §5): grupos 3 y 4 como 4a; grupo 5 como 4b; grupos 1, 2 y 6 en ambos.

## 7. Registro en el kit

- [ ] 7.1 Registrar en `.claude/skills/_shared/visuales.py` los metadatos de las doce plantillas (plantilla, skill, carpeta, sección, título) con la numeración de `indice.md`, sin extractores (son de `skills-fase-a` y `skills-fase-b`). Archivos: `.claude/skills/_shared/visuales.py`, `_shared/tests`. Verificar: `visuales.py origen --visual arquitectura-aws` responde `08-make-architecture`, sección 4.1.
