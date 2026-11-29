# Proposal

## Why

Los capítulos 3 a 6 del informe (centro de datos, arquitectura, monitoreo y despliegue) llevan la mayoría de los diagramas obligatorios, incluido el 4.1, que es el principal. Hoy no hay ninguna plantilla para ellos: las de `common/html/` son del pipeline de BI. Sin plantillas, las skills de las fases A y B no pueden producir figuras con el sistema de diseño del proyecto, los iconos oficiales de AWS y los logos reales.

## What Changes

- Doce plantillas HTML nuevas en `common/html/`, una por diagrama de los capítulos 3 a 6, construidas sobre la base de `plantillas-diagramas-base` (registro de iconos y componentes de diagrama) y los tokens de `design-system-nube`:
  - `region-zonas` (3.1): región > zonas de disponibilidad > centros de datos, con la latencia desde Lima.
  - `capas-virtualizacion` (3.2, opcional): servidor físico → Nitro → MicroVM de Fargate → contenedor.
  - `respaldo-energia` (3.4, opcional): red eléctrica → UPS → generador → servidores.
  - `responsabilidad-compartida` (3.5): Romantex arriba, AWS abajo.
  - `arquitectura-aws` (4.1): diagrama principal con posiciones fijas y el flujo usuario → API en naranja.
  - `accesos-bd` (4.2): componentes → usuarios de la base → esquemas, con la matriz de permisos debajo.
  - `pipeline-contenedores` (4.3): código → Dockerfile → build → imagen → push → ECR → ECS → tareas.
  - `ciclo-monitoreo` (5.1): métricas → CloudWatch → alarma → notificación → equipo.
  - `escalado-auto` (5.2): antes/después, de 1 a 3 tareas detrás del ALB.
  - `failover` (5.3, opcional): dos tareas en zonas distintas, una caída, el ALB envía el tráfico a la otra.
  - `relacion-integral` (5.4): cadena de los temas del curso.
  - `despliegue-carriles` (6.1): carril base (permanente) y carril app (`up.sh`, `down.sh`, `backup.sh`, `restore.sh`, `check.sh`).
- Cada plantilla con `index.html` compilado, `mock.json` con los datos reales del proyecto ROMANTEX (de `solucion.md`, `db.md` e `indice.md`), `README.md` y pruebas del modelo y del montaje.
- Las gráficas con datos `costos` (anexo E) e `indicadores` (6.2) quedan fuera: se deciden en la fase B.

## Capabilities

### New Capabilities

- `diagramas-infraestructura`: las plantillas de los diagramas de los capítulos 3 a 6 (centro de datos, arquitectura y seguridad, contenedores, monitoreo, escalabilidad, resiliencia y despliegue): qué muestra cada una, su esquema de datos, los iconos que usa y las reglas visuales comunes.

### Modified Capabilities

(ninguna; el contrato general de las plantillas y el registro de iconos los define `plantillas-diagramas-base`, y los tokens `design-system-nube`)

## Impact

- **Código nuevo:** `common/html/_build/src/visuales/<plantilla>/` (`meta.json`, `modelo.js`, `Vista.jsx`, `index.jsx`) y `common/html/<plantilla>/` (`index.html`, `mock.json`, `README.md`) para las doce plantillas; `common/html/README.md` (tabla de plantillas); `common/html/_build/manifiesto.json` (lo regenera `npm run build`).
- **Pruebas:** `common/html/_build/test/` y `.claude/skills/_shared/tests/` (`html_tpl.py comprobar`).
- **Dependencias:** depende de `plantillas-diagramas-base` (iconos AWS y logos, componentes nodo, grupo, flecha, chip y tarjeta) y de `design-system-nube` (tokens). Su apply va después de ambos.
- **Consumidores:** `07-make-datacenter`, `08-make-architecture` (fase A), `09-make-operations` y `10-make-deployment-results` (fase B), que se definen en `skills-fase-a` y `skills-fase-b`.
