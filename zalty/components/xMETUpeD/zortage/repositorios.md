# Repositorios por estratos y alcance contractual

> [Zortage](README.md) · [Servicios 02](../../servicios-02/README.md) · [Derivación contractual](../../../../docs/relaciones/derivacion-contractual.md)

**Postulado:** repositorios propios para cada estrato de mantenimiento. **Propuesta:** identidad lógica diferenciada aunque compartan infraestructura física; no confundir estos repositorios de software con los directorios Git del corpus.

| Ámbito | Patrimonio candidato | Contexto |
|---|---|---|
| ROOT | kernel, firmware, drivers, arranque, diagnóstico y recuperación material | /# y xDOWNpeD |
| COMM | comunicación, protocolos, servicios, criptografía relacional y patrimonio distributivo propio | /& |
| ADMIN | políticas, herramientas administrativas, framework y SDK | /> |
| Sesión | representación, herramientas y aplicaciones de usuario | /$ |

El reparto de paquetes concretos exige evidencia; una biblioteca compartida puede necesitar varios consumidores y un propietario de mantenimiento único. No duplicar automáticamente archivos críticos ni permitir escrituras concurrentes de gestores. Slackware/pkgtools y Portage son prioridad, APT/dpkg y pacman referencias de comparación; no se presupone compatibilidad de formatos.

## Condiciones contractuales

Identidad del patrimonio, fuentes y claves admitidas, operaciones autorizadas (consulta, sincronización, construcción, instalación, retirada), sujetos, límites de escritura, dependencias cruzadas, condiciones de integridad, continuidad y evidencia. Son condiciones del contrato, no nuevos campos obligatorios del token ID–Action–Reaction. La autoridad competente establece el alcance; Zortage lo reconoce y ejecuta dentro de él. Ante conflicto, no elegir silenciosamente un contrato ni un destino más privilegiado.

## Invocación contextual (sintaxis ilustrativa, no CLI existente)

| Ejemplo | Interpretación candidata |
|---|---|
| `/# ztg update` | sincronizar catálogo ROOT |
| `/& ztg update` | sincronizar catálogo COMM |
| `/> ztg update` | sincronizar catálogo ADMIN |
| `/$ ztg update` | sincronizar catálogo de sesión |
| `/$ ztg update --root` | solicitar intervención ROOT |
| `/$ ztg update --comm` | solicitar intervención COMM |
| `/$ ztg update --admin` | solicitar intervención ADMIN |
| `/$ ztg update --all` | solicitar coordinación; cada ámbito valida su parte |

El nombre del prompt y el argumento no son credenciales. Resolver contexto con identidad y autoridad efectiva verificadas, no texto de terminal o variables manipulables. `--all` no implica autorización global. Desde Trilobytes la intermediación conserva mandato y tres delegaciones válidas. Las operaciones de actualización de índices y transformación instalada deben mantenerse distinguibles. ztg es candidato breve, x3ztg queda abierto a futura decisión del autor.

## Casos negativos propuestos

Repositorio firmado pero fuera de ámbito; catálogo alterado o caducado; dependencia de aplicación que requiere modificar ROOT; revocación del contrato entre plan y ejecución; fallo de COMM durante mantenimiento R1; intento de sobrescribir archivos de otro ámbito. Cada caso debe comprobar ausencia de transformación no autorizada, conservar evidencia y ofrecer diagnóstico sin crear permisos.

**E:** pendiente. No se ha publicado ningún repositorio binario ni se ha reservado el nombre como marca.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
