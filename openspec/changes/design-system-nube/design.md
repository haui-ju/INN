# Design

## Context

- El sistema de diseño ya funciona como fuente única: `tokens-base.json` → `tokens.json` de la corrida → bloque `/*tokens:inicio*/ … /*tokens:fin*/` de cada plantilla (`html_tpl.py`) → variables `--c-<clave>` → tema de Tailwind en `_build/src/styles.css` (`@theme inline`). Esa cadena se conserva; cambian los valores, algunos roles y las reglas.
- El tema actual es «noche viva» (fondo azul violeta, acento amarillo `#F2C811`, ocho series saturadas, resplandores radiales en `.lienzo`), y la skill aún se describe como «estilo Claude» terracota. La referencia nueva (`desing/1795981756444700781.png`) es oscura, gris, plana y con un solo naranja.
- Las plantillas no incrustan fuentes: usan la pila del sistema, lo que hace que la misma figura cambie entre Windows y Linux.
- `limpiar-pipeline-bi` se aplica antes y retira las plantillas de BI; aquí solo se tocan `vista-previa`, el `_build` común y la documentación.
- El frontend (`project/app/frontend`, Next.js con Tailwind v4 y componentes estilo shadcn/ui) debe leer los mismos tokens sin copiar colores a mano.

## Goals / Non-Goals

**Goals:**
- Tema base oscuro de nube con variante clara, AA verificado por el validador existente.
- Roles de diagrama (`superficie-elevada`, `linea`, `grupo`) listos para `plantillas-diagramas-base`.
- Una exportación estable (`export/tokens.css`, `export/tema-tailwind.css`) que el frontend importe tal cual.
- Fuente incrustada para que las capturas sean idénticas en cualquier equipo.

**Non-Goals:**
- Registro de iconos de AWS y logos, componentes de diagrama y plantillas nuevas: son de `plantillas-diagramas-base` y `plantillas-diagramas-infra`.
- Cambiar el contrato de `common/html` (dos bloques sustituibles, botones de imagen): se mantiene.
- Integrar los tokens en el frontend: lo hace `chat-streaming`.

## Decisions

### 1. Paleta base (verificada con `rules/design_system.py:contraste`)

| Rol | Oscuro | Claro | Contraste clave |
|---|---|---|---|
| `fondo` | `#0E0E0F` | `#FAFAFA` | — |
| `superficie` | `#1A1A1C` | `#FFFFFF` | — |
| `superficie-elevada` | `#232326` | `#F4F4F5` | — |
| `borde` | `#2A2A2D` | `#E4E4E7` | decorativo |
| `grupo` | `#3A3A3F` | `#D4D4D8` | decorativo (punteado) |
| `linea` | `#717178` | `#85858C` | 3,59 / 3,66 sobre superficie |
| `texto` | `#F2F2F2` | `#18181B` | 15,5 / 17,7 |
| `texto-secundario` | `#8A8A8F` | `#5C5C63` | 5,06 / 6,63 |
| `acento` | `#F59E0B` | `#D97706` | 8,1 / 3,19 (interfaz) |
| `acento-texto` | `#0E0E0F` | `#18181B` | 9,0 / 5,56 sobre acento |
| `acento-fuerte` | `#FBBF24` | `#B45309` | 10,4 / 5,02 sobre superficie |
| `exito` | `#4ADE80` | `#15803D` | 9,97 / 5,02 |
| `alerta` | `#FBBF24` | `#A16207` | 10,4 / 4,92 |
| `error` | `#F87171` | `#B91C1C` | 6,28 / 6,47 |

- **Por qué `#D97706` en claro y no `#F59E0B`:** el naranja de la referencia tiene 2,15 : 1 sobre blanco y no cumple 3 : 1 como elemento de interfaz. Se usa el tono siguiente de la misma familia; el relleno sigue leyéndose como «el mismo naranja». Alternativa descartada: excepción al contraste en claro (rompe la regla AA del spec).
- **Series:** se conservan las claves `serie-1` a `serie-8` (las plantillas las esperan), con una paleta sobria que convive con el naranja y con los colores de los iconos de AWS: naranja, arena, gris claro, acero, verde, lima, coral y lila, en ese orden. Cada una se valida a 3 : 1 sobre `superficie`. El valor exacto se fija en la tarea de tokens con el validador.
- **Sin resplandores:** `.lienzo` pasa a fondo plano `fondo` con, a lo sumo, un degradado muy sutil de `superficie`. La profundidad la dan los escalones de superficie y los bordes finos, como en la referencia.

### 2. Forma
- Radios: `sm` 8 px (chips internos, marcas), `md` 12 px (campos, nodos pequeños), `lg` 16 px (tarjetas), `xl` 20 px (paneles grandes). Se agrega `radio.xl` y `radio.pastilla` (`999px`) para chips tipo pastilla.
- Sombras casi nulas en oscuro (`sombra.sm` 0 1px 2px negro 40 %); `sombra.md` solo en lo que flota.

### 3. Tipografía incrustada
- **Inter** (variable, licencia OFL) incrustada en las plantillas como `@font-face` con datos en base64, subconjunto latino y latino extendido, cargada desde el paquete npm `@fontsource-variable/inter` en tiempo de compilación del `_build`. Pila de respaldo: `Inter, "Segoe UI", system-ui, -apple-system, Roboto, sans-serif`. Monoespaciada del sistema.
- Alternativas: pila del sistema (descartada: captura distinta por equipo), Manrope o Plus Jakarta Sans (más geométricas, pero la referencia usa una neogrotesca tipo Inter/SF).
- `tokens.json` declara la familia; la incrustación es responsabilidad del `_build`. El frontend usa el mismo paquete o `next/font`.
- Escala: `xs` 12, `sm` 14, `base` 16, `lg` 20, `xl` 28, `2xl` 36 px; titulares en 600–700 con interletrado −0,02 em.

### 4. Exportación al frontend
- Script nuevo `.claude/skills/02-design-system/scripts/exportar_tokens.py <tokens.json> <carpeta export>` (solo biblioteca estándar), invocado por la skill y por `-update` tras escribir `tokens.json`.
- `export/tokens.css`:
  ```css
  :root, [data-theme="oscuro"] { --c-fondo: #0E0E0F; … --radio-lg: 16px; --fuente: Inter, …; }
  [data-theme="claro"] { --c-fondo: #FAFAFA; … }
  ```
  Mismos nombres `--c-<clave>` que usan las plantillas, para que un componente se mueva entre plantillas y frontend sin traducir.
- `export/tema-tailwind.css`: bloque `@theme inline` de Tailwind v4 con los nombres de shadcn/ui (`--color-background`, `--color-foreground`, `--color-card`, `--color-primary`, `--color-primary-foreground`, `--color-muted-foreground`, `--color-border`, `--color-destructive`, `--radius-*`, `--font-sans`), más `--color-primary-strong`, `--color-line`, `--color-group`, `--color-elevated` y `--color-serie-N`. Es el mismo mapeo que ya usa `_build/src/styles.css`, que pasa a generarse desde la misma función para no duplicarlo.
- Alternativa descartada: preset JS de Tailwind v3 (`tailwind.config.js`); el frontend usará Tailwind v4, que se configura en CSS.

### 5. Skill y validador
- `02-design-system`: se quita la pregunta de referencias y tono; se pregunta solo nombre, ajuste de acento o tipografía, y variante clara. Flujo: propuesta → confirmación → `tokens.json` → `DESIGN.md` → `preview.html` → `export/` → validar → registrar.
- `rules/design_system.py`: `CLAVES_COLOR` agrega `acento-fuerte`, `superficie-elevada`, `linea`, `grupo`; se agregan los pares `linea/superficie` (interfaz) y se comprueba que `export/` exista y que cada `--c-<clave>` de `tokens.css` coincida con `tokens.json`.
- `references/dependencias.md` de `-update` agrega la columna `export/`.

### 6. `common/html/DESIGN.md`
Se reescribe con: principios (oscuro y plano, un solo acento, iconos sin recolorear, grupos punteados, flechas `linea` y flujo principal en `acento`, chips pastilla), tabla de roles, tipografía, espacio y forma, componentes existentes y la regla de proporción de diapositiva (se conserva la sección de láminas y proporción 1,6–2,0). Se eliminan las secciones de BI (modelo estrella, tabla de visuales de BI).

## Risks / Trade-offs

- [Fuente incrustada aumenta el peso de cada HTML (~100 KB)] → subconjunto latino y una sola fuente variable; sigue siendo un archivo autónomo.
- [El naranja claro `#D97706` se percibe distinto al de la referencia] → solo afecta a la variante clara; la presentación y el frontend usan el oscuro.
- [Series sobrias reducen la distinción entre categorías] → las plantillas acompañan cada serie con texto o icono (regla existente); los diagramas de AWS ya se distinguen por sus iconos.
- [Las plantillas restantes se ven distintas al recompilar] → se recompilan todas en este change y se revisan en oscuro, claro y 360 px; las de BI ya no existen tras `limpiar-pipeline-bi`.
- [El frontend se desalinea si copia tokens a mano] → el spec exige consumir `export/`; `chat-streaming` lo documentará.

## Migration Plan

1. Aplicar después de archivar `limpiar-pipeline-bi`.
2. Reescribir tokens base y referencias; recompilar `_build` (`npm run build`) para que `vista-previa` y las plantillas vigentes lleven los tokens nuevos; `html_tpl.py comprobar` debe pasar.
3. No hay corridas en `project/02-design-system/`: no se migran datos. Rollback: restaurar los archivos desde git (lo hace el usuario).

## Open Questions

- Valores finales de `serie-1` a `serie-8`: se ajustan con el validador durante la tarea de tokens sin cambiar specs ni tareas.
