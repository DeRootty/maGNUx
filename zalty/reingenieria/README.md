# Reingeniería de la inicialización — de los init tradicionales a los cuatro demonios constitutivos

> [Zalty](../readme.md) · [Manifiesto](../MANIFESTO.md) · [Componentes](../components/README.md) · [Anillos lógicos](../../docs/arquitectura/08-anillos-anclajes-arranque.md)

**Fecha:** 02-12-2026. **Estado:** programa de investigación y rectificación de nomenclatura, sin implementación ni certificación.

## 1. Objeto

SysVinit y los scripts de Slackware son la primera semilla piloto, no la única. Se propone estudiar el patrimonio funcional de los sistemas de inicialización y supervisión existentes para abstraer su comportamiento en cuatro pasos semióticos especializados. La propiedad conmutativa exige que la operativa inicial de las identidades distributivas admitidas pueda integrarse en estos pasos sin imponer universalmente un init de origen. El objetivo se circunscribe a las comunidades que manifiesten interés voluntario en incorporarse al ecosistema maGNUx y acrediten su compatibilidad; sus variantes seguirán la [convención nominal Z](../ECOSISTEMA-Z.md). El catálogo es un horizonte de estudio y no un compromiso de adaptar unilateralmente todas las distribuciones.

No se afirma que toda función de esos proyectos sea pertinente ni que deba copiarse su código. Se estudiarán adaptadores, reutilización legítima, extensiones y sustituciones según la evidencia, respetando las licencias de origen. La exclusión de Ubuntu y sus derivadas del mapa conmutativo de Zalty se mantiene; estudiar una tecnología no admite automáticamente a ninguna distribución.

## 2. Invariante constitutivo actualizado por el autor

| Paso / anillo lógico | Interfaz | Demonio constitutivo | Naturaleza |
|---|---|---|---|
| 0 | xMETUpeD | xuped 01 | Material / ROOT |
| 1 | xGNUpeD | guped 01 | Distributiva / COMM |
| 2 | Dernel | duped 01 | Administrativa / ADMIN |
| 3 | Trilobytes | pid 01 | Usuario y representación |

En funcionamiento ordinario plenamente constituido, los cuatro servicios deberán permanecer vivos en RAM y ser observables y auditables. Se distingue el servicio propio de cada estrato del interlocutor que consume sus capacidades. Esta nomenclatura sustituye las asociaciones anteriores que adscribían xuped 01 a COMM o duped 01 al servicio propio de xGNUpeD. Los tres contratos de transparencia de Trilobytes conservan su independencia; no se presupone que nombres de demonios equivalgan a nombres de lobbies, sockets o identificadores numéricos de procesos.

SysVinit puede ser antecedente funcional de los cuatro servicios especializados: hipótesis de reingeniería del autor, no genealogía literal de procesos. En Linux seguirá existiendo un único PID 1 por espacio de nombres PID; sus obligaciones de inicialización, recogida de procesos terminados, señales y apagado deben tener responsable efectivo. pid 01 es nombre semiótico, no asignación obligatoria del PID numérico 1.

## 3. Alcance material y contractual

Se prioriza una interfaz xMETUpeD que reinterprete los resultados y capacidades del kernel convencional sin modificar inicialmente su código. /boot/metal/ declara las capacidades dinámicas que ROOT admite negociar y bajo qué términos, mediante ID–Action–Reaction: identidad operativa en RAM, declaración del servicio vivo y condiciones de invocación y reacción esperada. No es un inventario indiscriminado de datos estáticos. Los mecanismos concretos de autenticación, IPC y persistencia están por determinar. La licencia sistémica de Zalty acredita propiedades demostradas y no modifica las licencias del software.

## 4. Catálogo abierto de estudio

No es una lista exhaustiva ni una declaración de soporte. Cada entrada exige fijar versión, fuentes, licencias y alcance antes del estudio.

| Sistema o familia | Objeto de contraste | Prioridad |
|---|---|---|
| SysVinit y scripts rc de Slackware | Inicialización tradicional, runlevels y delegación | Piloto |
| OpenRC (incluido openrc-init cuando proceda) | Dependencias, servicios y separación respecto al init | Comparación |
| runit | Etapas y supervisión | Comparación |
| systemd | Unidades, activación, dependencias, cgroups y servicios | Comparación |
| s6, s6-rc, s6-linux-init | Supervisión, dependencias y arranque | Comparación |
| Dinit | Dependencias y supervisión | Comparación |
| GNU Shepherd | Gestión programable de servicios | Comparación |
| Finit | Init ligero y supervisión | Comparación |
| 66 / 66-rc | Gestión basada en s6 | Comparación |
| BusyBox init | Entorno mínimo y embebido | Especializado |
| procd | Inicialización y servicios embebidos | Especializado |
| Epoch | Modelo alternativo | Exploratorio |
| nosh | Herramientas de arranque y supervisión | Exploratorio |
| Upstart | Activación por eventos | Histórico |
| anopa | Gestión basada en s6 | Exploratorio |
| daemontools, perp, Supervisor, Monit | Supervisión complementaria; no necesariamente init | Complementario |
| BSD rc.d, Solaris/illumos SMF, launchd | Precedentes Unix externos a Linux; no se admiten por ello como identidades conmutables | Referencia externa |

Se podrán incorporar nuevos proyectos, variantes y tecnologías cuando se identifiquen. No se presupone mantenimiento activo de todas las entradas ni se propone usar componentes obsoletos en producción.

## 5. Aula III — Reingeniería: de lo ya hecho hacia adaptaciones específicas

Área 01 — Inicialización del sistema. Cada familia del catálogo constituye un módulo o referencia complementaria. SysVinit será el módulo piloto; no es necesario estudiarlas todas antes de experimentar. Jerarquía común: fundamentos de procesos; PID 1; anatomía funcional; lectura comentada del código y configuración; particularización en la distribución; consolidación; adaptación específica.

Cada estudio atomizará operaciones, distinguirá el código del init de scripts y servicios externos, localizará sus entradas, dependencias, resultados y pruebas; clasificará su posible adscripción a ROOT, COMM, ADMIN o usuario, o su carácter transversal. No se impone el reparto antes de conocer las responsabilidades. El procedimiento conservará versiones y evidencias.

## 6. Criterio de conmutación y validación

El objetivo es una interfaz semiótica común con implementaciones o adaptaciones específicas, no ejecutar todos los init simultáneamente ni sustituir PID 1 en caliente sin pruebas. La presencia de cuatro nombres no basta: acreditar funciones, contratos, continuidad, aislamiento, autorización, fallos y recuperación en laboratorio. Distinguir compatibilidad de arranque de conmutación operativa entre identidades; esta última permanece inactiva en el Zalty inicial de identidad única.

## Referencias

- [Comparativa previa de sistemas init y dependencias del kernel](../../docs/init_pid1/README.md)
- [Catálogo de configuración del kernel](../../docs/kernel/README.md)
- [Capas de compatibilidad POSIX](../../docs/arquitectura/06-capas-posix.md)


- [Comparativa Gentoo](https://wiki.gentoo.org/wiki/Comparison_of_init_systems)
- [ArchWiki: init](https://wiki.archlinux.org/title/Init)
- [Debian: Init](https://wiki.debian.org/Init)
- [SysVinit](https://github.com/slicer69/sysvinit)
- [OpenRC](https://github.com/OpenRC/openrc/blob/master/user-guide.md)
- [runit](https://www.smarden.org/runit/)
- [systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.html)
- [s6](https://www.skarnet.org/software/s6/) y [s6-linux-init](https://www.skarnet.org/software/s6-linux-init/)
- [Dinit](https://davmac.org/projects/dinit/)
- [GNU Shepherd](https://www.gnu.org/software/shepherd/)
- [Finit](https://finit-project.github.io/5.x/)
- [66](https://docs.obarun.org/)

**Procedencia:** los cuatro demonios y su adscripción, la semilla SysVinit, el alcance contractual y la ampliación a otros modelos de inicialización para la conmutación proceden de las intervenciones del autor. El catálogo, la clasificación y la metodología de contraste son formalización asistida revisable.
