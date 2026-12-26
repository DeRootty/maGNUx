# Linux como fundamento general de maGNUx

> [Notas](README.md) · [Estratos](../arquitectura/03-estratos.md) · [/LoaD/](load-compatibilidad-xgnuped.md) · [Zalty](../../zalty/readme.md) · [Inicio](../../README.md)

**Fecha:** 28-11-2026. **Estado:** postulado del autor y contraste técnico asistido; requisitos y modificaciones aún por determinar.

**Nota de lectura (rectificación del 24-12-2026):** la atribución original de habilitación de Userland a Dernel se conserva abajo como antecedente. El kernel es el instrumento material; xMETUpeD constituye ROOT/Rootland, xGNUpeD COMM/Commland, Dernel ADMIN/Adminland y Trilobytes Alfa/Userland. Dernel conserva la licencia y prepara las condiciones del sucesor. [Constitución vigente](../manifesto/01-manifiesto.md#constitución-de-la-distribución-y-habilitación-de-dominios).

## 1. Postulado del autor

La formulación original siguiente expresa el horizonte de maGNUx, no una lista de capacidades presentes en Linux ni un encargo inmediato de modificarlo. Su contraste comienza por la semilla Linux vanilla + SysVinit hasta login, conforme a la [base axiomática](../manifesto/base-axiomatica-idoneidad-instrumental.md) y al [programa Zalackware](../../zalty/zalackware/README.md). Se probarán primero los mecanismos nativos aplicables; solo una insuficiencia delimitada por el contraste justificaría estudiar una intervención. Se conserva el postulado sin presuponer un fork.

El kernel Linux compilado para albergar maGNUx debe recoger las generalidades del sistema, no las particularidades de las distribuciones. Debe reconocer la existencia operativa de maGNUx, tener en cuenta /LoaD/ y disponer de las condiciones necesarias para dinamizar sus interacciones. El autor prevé intervenir sobre el código del kernel cuando estén claras las especificaciones y los requisitos de base de Zalty, ampliando su compatibilidad sin pretender rehacer su estructura original.

La intención se distingue de una simple personalización de la distribución. El kernel constituye el fundamento material y operativo de los estratos superiores; xGNUpeD concreta la compatibilidad distributiva y COMM la ejerce bajo contrato. Dernel conserva la competencia ADMIN y habilita Userland. El kernel no debe incorporar la lista de distribuciones ni sus políticas de paquetes ni la política monetaria.

### Rectificación del autor: fundamento común y aportación comunitaria

El autor precisa que la configuración de base de Linux será común a las distribuciones compatibles con maGNUx. No es el kernel el que ha de perseguir las peculiaridades de cada comunidad: son las comunidades las que aportarán el factor de compatibilidad a una identidad común de xGNUpeD. GentooZ es el ejemplo hipotético de una adaptación de Gentoo a esa base, no un proyecto existente ni una adhesión de la comunidad Gentoo.

La orientación distributiva que hoy se materialice mediante configuraciones o adaptaciones específicas del kernel deberá revisarse para desplazar a xGNUpeD, bajo COMM, aquellas decisiones y peculiaridades que puedan expresarse a través de los recursos y mecanismos generales de ROOT. Los recursos de compatibilidad se materializan en /LoaD/. No se traslada por ello a COMM toda la gestión de procesos, memoria, dispositivos, aislamiento o ejecución privilegiada; tampoco se le atribuyen competencias propias de Dernel/ADMIN. Se traslada la particularización distributiva, no necesariamente la implementación material de la capacidad.

La base global es un contrato común de capacidades y una configuración de referencia para un entorno de hardware y arquitectura determinados; no se ha demostrado que un único binario o un único archivo .config sirva para todas las máquinas. Tampoco equivale a habilitar indiscriminadamente todas las opciones de Linux.

### Principio de competencia por finalidad distributiva

**Postulado del autor (28-11-2026):** «toda parte del kernel de linux que solo tenga sentido para una comunidad, no es terreno del kernel, porque está violando la filosofia unix, es competencia de xGNUpeD».

Se formula como criterio constitutivo de maGNUx, no como una declaración de incumplimiento formal de POSIX ni como una conclusión ya demostrada acerca del código Linux. Su antecedente filosófico es la separación de mecanismo y política descrita por Eric S. Raymond en [The Art of Unix Programming, capítulo 1, Rule of Separation](https://cscie26.dce.harvard.edu/lectures/lect02/6_Extras/ch01s06.html).

**Precisión técnica asistida, pendiente de ratificación del autor:** «solo tenga sentido» se evalúa por la finalidad funcional, no por el número actual de usuarios ni por el origen de una contribución. Un controlador de un dispositivo singular, un mecanismo de aislamiento o una garantía que necesite ejecución privilegiada pueden corresponder a ROOT aun cuando los utilice una única comunidad. En cambio, la particularización estrictamente distributiva corresponde a xGNUpeD/COMM, respetando las competencias de Dernel/ADMIN. Una capacidad general puede haberse originado en una necesidad particular. En caso de mezcla, separar mecanismo general y política distributiva antes de proponer un traslado. Si no es posible demostrar la separación, registrar la limitación; no eliminar código ni debilitar garantías.

El criterio contrafactual propuesto es preguntar si, al desaparecer la comunidad o sustituirse su filosofía, el mecanismo conserva una función computacional propia. La respuesta debe contrastarse con el código, interfaces, dependencias, requisitos y evidencia de ejecución, no solo con su nombre ni con su presencia en una configuración.

### Legitimidad de pertenencia y especialización material

**Rectificación del autor (28-11-2026, posterior al [commit f14228f](https://github.com/DeRootty/maGNUx/commit/f14228f4d293543e95c90fd0868a282a531c3c18)):** no corresponde a maGNUx decidir qué código es legítimamente del kernel. La referencia es la filosofía Unix y el contexto histórico y técnico en que se ha defendido la pertenencia de los mecanismos al núcleo. La finalidad exclusivamente distributiva es un criterio de investigación, no una potestad arbitraria de maGNUx ni una norma formal única de Unix.

El autor plantea un ejemplo hipotético: si Linux contiene una capacidad legítima para aprovechar NVMe como extensión de la memoria y solo openSUSE la utiliza, esa capacidad conserva su legitimidad en el corpus general. Si la máquina no dispone del hardware pertinente, su kernel particular puede prescindir de la configuración específica necesaria para activarla, sin eliminar la capacidad del árbol común. No se afirma que openSUSE disponga en exclusiva de tal función: el intercambio sobre NVMe no es RAM física y el caso sirve para distinguir la legitimidad del mecanismo de su utilización efectiva.

**Síntesis asistida, acogida favorablemente por el autor:** distinguir dos operaciones:

| Operación | Pregunta | Consecuencia |
|---|---|---|
| Especialización material | ¿Es pertinente para el hardware, la arquitectura y el uso previsto? | Configurar el kernel particular; conservar el mecanismo legítimo en el corpus común. |
| Depuración de competencias | ¿Está justificada su ubicación en el núcleo? | Investigar el desacoplamiento de lo extrínseco hacia xGNUpeD, con respeto a ADMIN y garantías ROOT. |

Se propone llamar *código latente* al legítimo no utilizado, *redundante* al que duplica innecesariamente una función, y *bloatware arquitectónico* al que carece de justificación suficiente para residir en el núcleo. El tamaño, la popularidad, la procedencia y la ausencia de demanda no demuestran esa última categoría. La especialización debe considerar también dependencias, dispositivos futuros o extraíbles, recuperación y configuración de módulos; no equivale a eliminar todo lo que no detecte un inventario instantáneo.

### Economía de ingeniería y RAM semiótica

**Postulado del autor:** aligerar la carga de desarrollo del kernel a lo estrictamente necesario, concentrándola en mantener el paso con el mercado de hardware, incluidos los drivers y las capacidades de despertar el hardware. El kernel debe ofrecer el fundamento computacional sobre el que xGNUpeD construye su ámbito semiótico. Los demonios que negocian contratos son levantados por xGNUpeD/COMM y configurados desde Dernel/ADMIN.

**Precisión técnica asistida:** esta prioridad no exime al núcleo de mantener y mejorar planificación, memoria, aislamiento, seguridad, concurrencia, arbitraje, interfaces ni corrección de errores. Si una nueva funcionalidad puede constituirse con mecanismos existentes, no debe exigir por defecto una modificación de ROOT. Si falta un mecanismo general, se justifica y contrasta su incorporación conforme a la competencia del núcleo y a las reglas upstream. El kernel mantiene las garantías no delegables; la negociación semiótica no las sustituye.

El [direccionamiento semiótico de RAM](../arquitectura/03-estratos.md#direccionamiento-semiótico-de-ram) permite concebir este desacoplamiento: el kernel proporciona y protege los recursos materiales, xGNUpeD articula objetos, significados y contratos, y Dernel administra su configuración y licencia operativa. No implica una partición física obligatoria, un nuevo tipo de memoria ni una implementación acreditada. El levantamiento de demonios de negociación por COMM no transfiere a COMM la administración de todos los servicios. El contrato de arranque, la configuración inicial anterior a ADMIN, el orden de activación, la revocación y el comportamiento ante fallo están pendientes de especificación.

**Deriva asistida:** tres líneas de evolución acopladas por interfaces y contratos: ROOT (física y mecanismos fundamentales), COMM (funcional y semiótica) y ADMIN (administrativa). No son tres hélices formalmente demostradas ni una sustitución de la hélice de continuidad. La economía del esfuerzo humano se convierte en un objetivo verificable: reducir cambios del núcleo motivados exclusivamente por necesidades expresables en capas superiores. Alfa podrá aportar evidencia de suficiencia, coste y regresiones, sin resolver por sí mismo la legitimidad arquitectónica.

**P (propuesta de contraste):** ampliar el inventario CONFIG_* y el corpus de unidades preprocesadas hacia un atlas de competencias: finalidad y justificación histórica, fuente y revisión, configuración efectiva, dependencias materiales, garantías privilegiadas, interfaces disponibles, alternativa de desacoplamiento y evidencia de seguridad, latencia, atomicidad, estabilidad, compatibilidad y coste. Distinguir unidades obligatorias, compartidas y seleccionadas indirectamente; no inferir cobertura total por símbolos CONFIG_*. Mantener casos mixtos o indeterminados en estudio. No se identifica todavía ningún archivo real de Linux como bloatware ni se ordena un traslado de código.

### LinuxZ como materialización neta de Linux

**Rectificación del autor (28-11-2026):** no se presupone la necesidad de bifurcar Linux vanilla; se pretende disponer de los flags adecuados para que Kbuild construya el kernel neto requerido por maGNUx. LinuxZ designa provisionalmente ese resultado de construcción, no un árbol independiente ni un fork ya creado. La prioridad es utilizar los símbolos Kconfig existentes, resolver sus dependencias y observar qué unidades selecciona Kbuild; si faltan puntos de configuración, estudiar símbolos nuevos y los cambios mínimos necesarios en Kbuild y fuentes. Un símbolo por sí solo no añade ni separa funcionalidad. No se fija CONFIG_MAGNUX ni se confunden CONFIG_* con flags de GCC.

Conservar íntegro el corpus legítimo, especializar el resultado por hardware y capacidades comunes, y documentar cualquier parche frente a vanilla. Si se demuestra una carencia general, procurar una contribución upstream; un fork permanente es una contingencia, no un requisito ni un objetivo. La coexistencia de semiosis de xGNUpeD debe ensayarse sobre el mismo kernel y configuración efectivos, sin cambiar opciones estáticas en caliente. Véase [direccionamiento semiótico y coexistencia](../arquitectura/03-estratos.md#configuración-semiótica-como-condición-de-coexistencia).

### Metaconfiguración como extensión del estudio (01-12-2026)

El fundamento común debe poder atender las capacidades previstas con mecanismos legítimos, no solo el uso inmediato. Se estudia qué comportamientos pueden variar sin reconstruir el kernel y qué requisitos siguen siendo constitutivos o de arranque. No se amplía indiscriminadamente la configuración ni se cambia el criterio de legitimidad. Véase [metaconfiguración y potencial dinámico](metaconfiguracion-xgnuped.md).

## 2. Contraste técnico

Reconocer maGNUx significa poder representar y hacer respetar, cuando corresponda al kernel, estados, recursos, condiciones, relaciones y límites operativos definidos por requisitos verificables. No significa consciencia subjetiva ni una mera etiqueta de identificación.

Debe distinguirse la configuración de mecanismos existentes, la incorporación de una extensión o módulo cuando sea técnicamente viable, y la modificación del árbol fuente para introducir una capacidad que no pueda obtenerse de forma suficiente y segura mediante las interfaces existentes. Compilar Linux con una configuración particular no crea una funcionalidad ausente de sus fuentes. Una modificación nueva no tiene por qué consistir en reescribir los subsistemas originales, aunque ampliar interfaces o añadir puntos de integración podría requerir cambios acotados en ellos.

Linux puede montar y controlar el acceso a un directorio sin conocer la filosofía de los datos que contiene. Por ello, tener en cuenta /LoaD/ no exige necesariamente codificar su ruta literal en el kernel ni leer allí formatos de distribución o contratos de alto nivel. Una posible solución consiste en que xGNUpeD o el componente de arranque autorizado interprete y valide los recursos y registre mediante una interfaz definida las condiciones que el kernel deba aplicar. Si se requiere una garantía de control de acceso no eludible desde espacio de usuario, su cumplimiento deberá quedar respaldado por mecanismos efectivos del kernel.

Se estudiarán mecanismos disponibles como LSM, capacidades, namespaces, cgroups, auditoría e interfaces de comunicación kernel–usuario; su existencia no demuestra que basten para maGNUx. Las interfaces y su cobertura deben comprobarse en el árbol y configuración reales. Véanse [LSM](https://docs.kernel.org/userspace-api/lsm.html), [Netlink](https://docs.kernel.org/userspace-api/netlink/index.html), [alternativas a nuevas llamadas de sistema](https://docs.kernel.org/process/adding-syscalls.html) e [IPE](https://docs.kernel.org/admin-guide/LSM/ipe.html), como antecedentes y no como implementaciones equivalentes.

## 3. Requisitos antes de escribir un parche

Para cada requisito futuro de Zalty, identificar: autoridad competente; objeto y estado; evento o interacción; condiciones de autorización y revocación; mecanismo de Linux disponible; evidencia requerida; caso negativo; carencia demostrada; impacto de una modificación; modo ordinario sin maGNUx.

Clasificar cada resultado:
- Suficiente mediante configuración e interfaces existentes.
- Necesita una extensión compatible y acotada.
- Necesita una modificación de código fuente por una insuficiencia demostrada.
- Pendiente de investigación.

No se declara todavía imprescindible un parche concreto, un símbolo CONFIG_MAGNUX, un nuevo LSM ni una llamada al sistema. La necesidad de modificar Linux en la materialización completa sigue siendo una hipótesis de ingeniería; no se puede resolver antes de definir y contrastar los requisitos.

## 4. Continuidad y conmutación

La ampliación de las distribuciones admitidas por xGNUpeD requiere recompilarlo y adecuar /LoaD/, según la [precisión constitutiva anterior](load-compatibilidad-xgnuped.md). El objetivo corregido es hacerlo sin recompilar ni particularizar el kernel común por cada distribución. La comunidad deberá adaptar sus peculiaridades al contrato de base y acreditar la compatibilidad. Si una capacidad indispensable no puede materializarse sobre esa base, la integración queda pendiente o se rediseña; una ampliación de ROOT solo se estudiará como evolución general justificada del fundamento común, no como excepción automática a favor de esa distribución. Una transición COMM ordinaria no cambia por sí sola el código estático del kernel.

Esta rectificación sustituye la interpretación anterior de que añadir Gentoo podría motivar sin más un cambio del kernel para atender sus necesidades especiales. Las capacidades irreduciblemente internas al kernel no pueden trasladarse literalmente a espacio de usuario; las decisiones de política y su orquestación sí pueden separarse de los mecanismos que las ejecutan. La suficiencia de esa separación es una hipótesis que Zalty deberá contrastar.

## 5. Método y horizonte upstream

Mantener la referencia vanilla y la trazabilidad fuente → configuración → unidades seleccionadas → preprocesado → objeto → enlace. Después, cuando exista un requisito preciso, comparar la referencia sin cambio y una variante de prueba con la mínima ampliación necesaria; verificar los casos legítimos y denegados, compatibilidad ordinaria, costes y regresiones. No instalar un kernel experimental sobre el sistema activo sin un procedimiento de prueba y recuperación.

El objetivo eventual de contribuir a Linux upstream requiere mecanismos de utilidad general, evidencia y revisión por mantenedores, no la imposición de una filosofía o una marca. Véase [kernel particular y contribución upstream](continuidad-upstream-zalbyte.md).

No se inicia aquí un nuevo prototipo ni se fija una arquitectura de implementación. La prioridad sigue siendo [Gentoo](gcc/gentoo.md), G01/G02/G03 y el estudio GCC. LFS permanece como referencia del kernel vanilla. La cola de traducción sigue en 0020, antes de 0021.
