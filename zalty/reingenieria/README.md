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

### Práctica: un servicio, un fallo, dos gestores

**Estado: propuesta aprobada, pendiente de ejecutar.**  
**Pregunta:** ¿puede un gestor recuperar un proceso sin contradecir la retención decidida por maGNUx?

En una VM se ensaya un servicio inocuo que solo escribe en un registro y un segundo servicio independiente. Un permiso simulado representa la decisión de COMM, sin implementar todavía xGNUpeD ni el resto de la semiosis. Se prueba primero con **SysVinit y los auxiliares que hagan falta**, y después con **systemd**, en arranques separados. Se mantienen iguales el kernel, los recursos de la VM, el servicio, su contrato y el fallo provocado. Se anota qué aporta el gestor y qué se añade fuera de él.

| Caso | Resultado esperado |
| --- | --- |
| Sin autorización inicial | El servicio no realiza su operación, aunque su proceso pueda existir. Estar vivo no significa estar habilitado. |
| Caída con autorización vigente | El gestor recupera el proceso según la política acordada. El servicio solo vuelve a operar si sigue autorizado. |
| Se retira la autorización mientras el servicio está caído, antes del siguiente intento de recuperación | Ningún reinicio devuelve el servicio a la operación mientras dure la retención. El servicio independiente sigue funcionando. |

Para cada caso se registra **quién decidió, quién ejecutó y qué ocurrió**. Hay duplicación si dos componentes deciden independientemente sobre la misma transición. No hay duplicación si uno autoriza la operación y el otro arranca, supervisa y notifica el estado del proceso sin invalidar esa decisión. Véase la [regla común de invocación y concesión](../../docs/arquitectura/08-anillos-anclajes-arranque.md#invocación-y-concesión-de-competencia).

**Entregable del aula:** una tabla por gestor y caso con la decisión, su responsable, la acción ejecutada, el resultado y la evidencia del registro. Solo si los montajes respetan el mismo contrato se compara cuánta configuración, código auxiliar y trabajo de recuperación exige cada uno. El resultado debe permitir distinguir qué reutilizar, qué sobra o se duplica y qué decisión debe seguir en maGNUx. No se presupone que una opción gane ni se declara una implementación de los demonios.

## 6. Criterio de conmutación y validación

El objetivo es una interfaz semiótica común con implementaciones o adaptaciones específicas, no ejecutar todos los init simultáneamente ni sustituir PID 1 en caliente sin pruebas. La presencia de cuatro nombres no basta: acreditar funciones, contratos, continuidad, aislamiento, autorización, fallos y recuperación en laboratorio. Distinguir compatibilidad de arranque de conmutación operativa entre identidades; esta última permanece inactiva en el Zalty inicial de identidad única.

## 7. Ruta de desarrollo: soporte técnico sin proveedor cautivo

**Estado: ruta de desarrollo aprobada; prueba de laboratorio pendiente.** maGNUx propone que los proveedores de sistemas operativos y otros equipos puedan ofrecer mantenimiento como socios elegidos por el usuario. El valor del servicio está en el diagnóstico, la intervención y su seguimiento, no en reservar el acceso al sistema a un único fabricante. Es compatible con ofrecer soporte remunerado sin abandonar el software libre ni exigir una llave exclusiva del proveedor. La sostenibilidad del modelo y su adopción industrial son hipótesis, no resultados del laboratorio.

### Evidencia, autoridad y modalidad de arranque

El diagnóstico describe lo que se ha comprobado; el privilegio delimita quién puede intervenir y con qué permiso. Cada proveedor opera en la autoridad correspondiente, con las [tres terminales de mantenimiento](../../docs/arquitectura/08-anillos-anclajes-arranque.md#terminales-de-mantenimiento-y-derivación-de-fallos). Al cambiar de autoridad o de proveedor se transfiere el diagnóstico necesario, no las credenciales ni los permisos del anterior.

- **Arranque de intención normal:** un fallo acreditado puede justificar una intervención excepcional y acotada. Si la evidencia deja de justificarla, se retira el permiso temporal. Un cambio de color y un texto en el prompt pueden advertirlo, pero no sustituyen la retirada efectiva del permiso.
- **Arranque elegido para mantenimiento:** el mandato autorizado puede ser preventivo, de inspección o de reparación; no exige demostrar un fallo previo. El contrato fija las tareas, el alcance y el fin del permiso. Resolver una incidencia no cancela otras tareas expresamente autorizadas.

### Primera prueba de laboratorio

1. Reproducir la misma incidencia en dos instancias equivalentes, con las mismas evidencias iniciales y con equipos de soporte independientes. Cada equipo debe poder diagnosticarla y resolverla por separado, sin una llave exclusiva del fabricante ni privilegios permanentes de proveedor.
2. Registrar la evidencia, la autoridad que autoriza, el alcance del permiso, la acción, el resultado y el fin de la autorización. Incluir una derivación a otra autoridad o un relevo de proveedor para comprobar que quien recibe el caso puede continuar con el registro autorizado, sin heredar permisos ni credenciales.
3. Verificar los dos modos de arranque: retirar la autorización excepcional cuando deja de estar justificada y, en mantenimiento deliberado, permitir solo las tareas que siga cubriendo el mandato. Comprobar que una nueva acción fuera de alcance no se puede ejecutar, aunque la terminal siga visible.

**Criterio de aceptación:** ambos equipos pueden resolver la incidencia y el relevo conserva la continuidad del diagnóstico sin convertir al proveedor en dueño del acceso. No se declaran socios incorporados, una interfaz estable ni una oferta comercial.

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

## Desarrollo 05-12-2026: Zalackware

El programa se concreta en [constitución LFS–Slackware](constitucion-userland/README.md), [prácticas y entregas de alumnos](constitucion-userland/practicas/README.md), [primer hito ROOT](constitucion-userland/01-hito-root.md) y [grados públicos Rn](../zalackware/README.md). Las numeraciones R1–R4 son grados de madurez, no renumeración de los anillos 0–3. [Ingeniería relacional](../../docs/relaciones/README.md).

## Iteración constitutiva — servicios 02

Después de los constitutivos 01 se estudian servicios especializados según competencias, comenzando con Zortage/xuped 02 como consumidor de la semiosis ROOT. [Corpus y jerarquía](../components/servicios-02/README.md) · [Criterios Rn ampliados](../zalackware/acreditacion.md). No se asigna todavía pid 02 ni se presupone que todo servicio 02 sea requisito indispensable de todas las funciones del estrato siguiente; se verifica la dependencia real.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../README.md)

<!-- magnux:navigation:end -->
