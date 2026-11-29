# Spec Delta

## MODIFIED Requirements

### Requirement: Anexos de la corrida vigente del informe
`11-make-report` SHALL convertir, como paso de su flujo y a pedido del usuario, los Markdown de `anexos/` de su corrida en `anexos/html/` de esa misma corrida, un HTML por cada `.md` más `index.html`, sin crear una corrida propia ni modificar ningún `.md`. No SHALL existir una skill aparte para este paso.

#### Scenario: Informe con anexos
- **WHEN** la corrida del informe tiene `anexos/anexo-a.md` y `anexos/anexo-b.md` y el usuario pide los anexos en HTML
- **THEN** quedan `anexos/html/anexo-a.html`, `anexos/html/anexo-b.html` e `anexos/html/index.html` en esa corrida

#### Scenario: Informe sin anexos
- **WHEN** la corrida no tiene la carpeta `anexos/`
- **THEN** el paso no escribe nada e indica qué skill de origen falta para tener anexos

#### Scenario: Sin informe
- **WHEN** `11-make-report` no tiene corrida vigente y el usuario pide solo los anexos en HTML
- **THEN** la skill indica que primero hay que armar el informe

#### Scenario: Regenerar sin rearmar
- **WHEN** el usuario pide solo regenerar o comprobar los HTML de los anexos de la corrida vigente
- **THEN** `11-make-report` ejecuta solo ese paso sobre la corrida vigente, sin crear otra corrida
