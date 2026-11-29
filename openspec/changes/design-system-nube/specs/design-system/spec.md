# Spec Delta

## MODIFIED Requirements

### Requirement: Recogida de preferencias de diseño
La skill `02-design-system` SHALL leer el config, partir del tema base oscuro de nube (la referencia visual del proyecto ya está decidida) y preguntar solo lo que no conste: el nombre del proyecto que se muestra, si el usuario quiere ajustar el acento o la tipografía y si necesita la variante clara para el documento. SHALL proponer los valores del tema base para que el usuario los acepte o cambie.

#### Scenario: Usuario sin preferencias
- **WHEN** el usuario no pide cambios sobre el tema base
- **THEN** la skill propone el tema base oscuro de nube completo (paleta oscura y clara, tipografía, radios y componentes) sin preguntar por referencias visuales

#### Scenario: Usuario con colores definidos
- **WHEN** el usuario aporta otro tono de naranja como acento
- **THEN** la skill lo usa como `acento`, deriva `acento-fuerte` y `acento-texto` y comprueba el contraste en ambos temas antes de proponerlo

### Requirement: Estructura de salida
La skill SHALL crear cada corrida en `project/02-design-system/<DD-MM-AAAA-HH-MM-SS>/` con `DESIGN.md`, `tokens.json`, `preview.html`, `README.md` y la carpeta `export/` (`tokens.css` y `tema-tailwind.css`), SHALL registrarla en el paso `02-design-system` del config y SHALL actualizar `diseno` para que apunte al `DESIGN.md` de esa corrida, salvo que el paso esté fijado.

#### Scenario: Corrida nueva
- **WHEN** el usuario confirma la propuesta
- **THEN** la corrida contiene los cuatro archivos, la carpeta `export/` con sus dos archivos, y el config apunta a su `DESIGN.md`

#### Scenario: Paso fijado
- **WHEN** el paso `02-design-system` está fijado y se crea otra corrida
- **THEN** la corrida se agrega al historial, `diseno` no cambia y la skill lo avisa

### Requirement: Tokens como fuente única
`tokens.json` SHALL contener los tokens de color (paleta clara y oscura con nombres semánticos, incluidos los roles de diagrama), tipografía, espacio, radio y sombra, y SHALL ser la única fuente de valores: `DESIGN.md`, `preview.html` y los archivos de `export/` SHALL coincidir con él, y las demás skills y el frontend SHALL leer los valores de `tokens.json` o de su exportación.

#### Scenario: Skill consumidora
- **WHEN** una skill de HTML necesita el color de acento
- **THEN** lo lee de `tokens.json` de la corrida a la que apunta `diseno`

#### Scenario: Archivos desalineados
- **WHEN** `preview.html` o `export/tokens.css` usa un valor distinto del de `tokens.json`
- **THEN** la validación lo informa con el archivo y el token

### Requirement: Validación del sistema de diseño
La validación SHALL comprobar que `tokens.json` es completo (claro y oscuro con las mismas claves, incluidos los roles de diagrama), que `DESIGN.md` y `preview.html` solo usan tokens existentes, que `export/` existe y coincide con `tokens.json`, el contraste AA, los enlaces y el texto limpio, y SHALL informar cada incidencia con archivo y causa.

#### Scenario: Token inexistente
- **WHEN** `DESIGN.md` cita `color.acento-fuerte` y no existe
- **THEN** la validación informa el archivo y el token

#### Scenario: Exportación ausente
- **WHEN** la corrida no tiene `export/tema-tailwind.css`
- **THEN** la validación informa el archivo que falta

### Requirement: Skill 02-design-system-update
La skill `02-design-system-update` SHALL tomar la corrida base del config (o la que indique el usuario), bifurcarla, pedir los cambios (color, tipografía, token o componente), editar solo los archivos afectados, regenerar `preview.html` y `export/` cuando cambie un token, volver a validar y registrar el resultado.

#### Scenario: Cambio de color de acento
- **WHEN** el usuario cambia el acento
- **THEN** la copia actualiza `tokens.json`, la tabla de `DESIGN.md`, las variables de `preview.html` y los archivos de `export/`, comprueba el contraste y deja el resto idéntico a la base

#### Scenario: Cambio que rompe el contraste
- **WHEN** el nuevo color no cumple AA
- **THEN** la skill lo informa, propone un ajuste y conserva el fork sin mover la corrida vigente mientras haya incidencias

### Requirement: Reglas visuales de la biblioteca HTML
El repositorio SHALL documentar en `common/html/DESIGN.md` las reglas visuales de las plantillas (color, uso del acento, tipografía, espacio, forma, grupos, flechas, iconos de marca, componentes, movimiento y accesibilidad) coherentes con los tokens base del tema oscuro de nube, y las plantillas SHALL cumplirlas.

#### Scenario: Plantilla nueva
- **WHEN** se agrega una plantilla a `common/html/`
- **THEN** reutiliza los componentes y respeta las reglas de `DESIGN.md`

#### Scenario: Reglas del estilo anterior
- **WHEN** se revisa `common/html/DESIGN.md`
- **THEN** no describe el estilo «noche viva» amarillo ni los visuales de BI, sino el tema oscuro de nube con acento naranja

## REMOVED Requirements

### Requirement: Tema base estilo Claude
**Reason**: El proyecto cambió de curso y de referencia visual; el tema base pasa a ser oscuro de nube con acento naranja (ver «Tema base oscuro de nube»).
**Migration**: `tokens-base.json`, `design-base.md`, la guía, la plantilla `ds-1-tokens` y la vista previa se reescriben con el tema nuevo; las corridas antiguas no se migran (en `project/` no hay corridas).

## ADDED Requirements

### Requirement: Tema base oscuro de nube
El sistema de diseño base SHALL ser oscuro por defecto (`tema-defecto: "oscuro"`), con fondo casi negro, superficies grises escalonadas, texto claro, un solo acento naranja-ámbar para rellenos con texto oscuro encima, un rol `acento-fuerte` para texto y líneas de acento, verde y rojo solo para estados, y una sans geométrica. Todos los pares de texto SHALL cumplir AA en ambos temas.

#### Scenario: Valores del tema oscuro
- **WHEN** se lee `tokens-base.json`
- **THEN** `color.oscuro` declara `fondo` `#0E0E0F`, `superficie` `#1A1A1C`, `borde` `#2A2A2D`, `texto` `#F2F2F2`, `texto-secundario` `#8A8A8F` y `acento` `#F59E0B`

#### Scenario: Relleno de acento
- **WHEN** se valida `acento-texto` sobre `acento` en ambos temas
- **THEN** cumple el mínimo de 4,5 : 1

#### Scenario: Texto de acento sobre fondo
- **WHEN** se valida `acento-fuerte` sobre `fondo` y `superficie` en claro y oscuro
- **THEN** cumple el mínimo de 4,5 : 1

### Requirement: Variante clara para el documento
El sistema SHALL definir un tema claro con las mismas claves que el oscuro, fondo y superficies claras, la misma familia de naranja como acento (ajustada en luminosidad si hace falta para cumplir 3 : 1 como elemento de interfaz) y AA en todos los pares de texto, para que las figuras puedan pegarse en un documento de fondo blanco.

#### Scenario: Figura para el Word
- **WHEN** el usuario cambia una plantilla al tema claro
- **THEN** la figura usa los tokens claros, conserva el naranja como resalte y cumple el contraste exigido

#### Scenario: Acento claro sin contraste
- **WHEN** el naranja del tema oscuro tiene menos de 3 : 1 sobre la superficie clara
- **THEN** `color.claro.acento` usa un tono más oscuro de la misma familia que sí cumple

### Requirement: Roles de color para diagramas
`tokens.json` SHALL incluir, en ambos temas, los roles `superficie-elevada` (paneles sobre tarjetas), `linea` (flechas y conectores, al menos 3 : 1 sobre `superficie`) y `grupo` (borde punteado de grupos como nube, región, VPC, subred o esquema), además de las series de color de identidad.

#### Scenario: Flecha secundaria
- **WHEN** una plantilla dibuja una conexión que no es el flujo principal
- **THEN** usa `linea`, y el par `linea` sobre `superficie` cumple 3 : 1

#### Scenario: Rol de diagrama ausente
- **WHEN** a `tokens.json` le falta `grupo` en uno de los temas
- **THEN** la validación lo informa

### Requirement: Uso del acento
El acento naranja SHALL reservarse para lo que se quiere resaltar: el flujo principal, el elemento activo, la llave primaria, la restricción clave o el botón primario. Ningún otro elemento SHALL usar el color de acento como decoración, y el acento nunca SHALL ser el único medio para comunicar un significado.

#### Scenario: Diagrama con varios flujos
- **WHEN** un diagrama tiene un flujo principal y conexiones secundarias
- **THEN** solo el flujo principal lleva `acento`; las demás conexiones usan `linea`

### Requirement: Iconos y logos sin recolorear
Las reglas del sistema SHALL establecer que los iconos oficiales de AWS y los logos de marca se usan con sus colores y proporciones originales; el sistema de diseño se aplica solo a lo que los rodea (grupos, flechas, chips, tarjetas y texto). Un logo monocromo SHALL usar su versión oficial clara u oscura según el tema.

#### Scenario: Icono sobre tarjeta oscura
- **WHEN** una plantilla muestra el icono de S3 sobre `superficie`
- **THEN** el icono conserva sus colores oficiales y no se le aplica `acento` ni filtros

#### Scenario: Logo monocromo en tema oscuro
- **WHEN** el logo de una marca es negro y el tema es oscuro
- **THEN** se usa su versión oficial clara, no un recoloreado

### Requirement: Exportación para el frontend
Cada corrida SHALL incluir `export/tokens.css`, con las variables CSS de ambos temas (oscuro por defecto y claro bajo un selector de tema), y `export/tema-tailwind.css`, que mapea esas variables al tema de Tailwind v4 con nombres compatibles con shadcn/ui, de modo que el frontend los copie sin transformar.

#### Scenario: Frontend consume los tokens
- **WHEN** el frontend importa `tokens.css` y `tema-tailwind.css`
- **THEN** las clases de color, radio y tipografía del frontend usan los valores de `tokens.json` sin definir colores propios

#### Scenario: Cambio de tema en el frontend
- **WHEN** el frontend aplica el selector del tema claro
- **THEN** las variables toman los valores de `color.claro` sin cambiar ningún nombre de variable
