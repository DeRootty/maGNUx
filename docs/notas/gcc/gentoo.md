# GCC y Gentoo — cuaderno del laboratorio I

> [Notas de maGNUx](../README.md) · [Documentación](../../README.md) · [Inicio](../../../README.md) · [Notas comunes GCC](README.md) · [Laboratorio I](../../laboratorios/gentoo/README.md)

**Estado:** activo, 28-11-2026. Manual de estudio GCC 16.1.0; objetivo Linux 6.18.65 LTS y amd64. La versión real de GCC, binutils, fuentes vanilla/gentoo-sources, parches y perfil de Portage se registrará en cada ejecución. El catálogo CONFIG_* existente corresponde a 6.18.25; no se ha regenerado.

[Catálogo de fichas](catalogo-fichas.md) · [Índice transversal inicial](indice-aplicabilidad.md).

## 1. Punto de partida y evidencia acreditada

El [G01](../../laboratorios/gentoo/01-traza-gcc.md) documenta una prueba equivalente realizada el 27-11-2026 en **Debian, GCC 14.2.0-19, x86-64**, no en Gentoo ni con GCC 16.1.0. Al variar FEATURE de 0 a 1 se observó la inclusión de feature.h, cambio de dependencia y transformación del código resultante; se generaron volcados GIMPLE y optimized, ensamblador y objeto. No se auditó cada pasada; no se conservan aquí los artefactos brutos de aquella ejecución, ni se ha probado que el script publicado sea idéntico a lo ejecutado.

[G02 — Kconfig/Kbuild](../../laboratorios/gentoo/02-traza-kbuild.md), [G03 — Portage](../../laboratorios/gentoo/03-traza-portage.md) y el [aula general](../../laboratorios/gentoo/aula-general/README.md) siguen pendientes de ejecución real. Ninguna de las notas siguientes es un resultado nuevo de laboratorio.

## 2. Notas y propuestas contrastables

### G-N01 — Identidad efectiva de la cadena de herramientas (GCC-N01/N03/N04/N06)

**D:** GCC es una colección; la orden del driver puede invocar distintos componentes, seleccionar lenguaje por sufijo o -x y añadir opciones implícitas.
**H:** registrar antes de cada variante `gcc -v`, `gcc -dumpmachine`, versión, ejecutable efectivo y directorio de trabajo, variables de construcción pertinentes, binutils y fuente/revisión. Guardar la orden real con sus límites de argumentos, expansión de archivos de respuesta y orden de búsqueda. `-###` permite observar una invocación prevista sin ejecutarla; `-v` permite observar una ejecución. Contrastarla con Make/Ninja/Kbuild/Portage verbosos cuando proceda.
**P:** repetir G01 en Gentoo y contrastar el driver real con las etapas ejecutadas. No se presupone que una flag visible en CFLAGS llegue al comando final.

### G-N02 — Fuente preprocesada como testigo intermedio (GCC-N03/N05/N07)

**D:** -E detiene después del preprocesador, -S antes del ensamblado, -c antes del enlace. Las opciones de salida y volcados admiten nombres y directorios diferenciados.
**H:** en G01 conservar .i ordinario, árbol de inclusiones, macros, dependencias, volcados y objetos por separado. Evitar confundir -dM o -M con .i. Compilar el .i con las opciones semánticas y de objetivo pertinentes; al cambiar de etapa conservar la receta real antes de instrumentarla. Dos directorios aislados y nombres mediante -dumpdir/-dumpbase o equivalentes comprobados.
**P:** ampliar G01 con comparación de -O0/-O2 manteniendo FEATURE fijo. Registrar diferencias de .i e IR/s/objeto; no asumir que cambiar -O deja siempre idénticas las macros. Una traza reproducida puede diferir de la construcción normal por opciones de instrumentación, PCH, LTO o archivos generados; registrar esa limitación.

### G-N03 — El contrato de lenguaje no es el contrato de autoridad (GCC-N02/N07)

**D:** -ffreestanding implica -fno-builtin y cambia __STDC_HOSTED__; el manual exige ciertas funciones de soporte (memcpy, memmove, memset, memcmp) para el entorno independiente. La ausencia de main o de una biblioteca alojada no implica ausencia de dependencias.
**H:** ensayar en una unidad mínima -std=gnu11 (control didáctico, no imposición a Linux) con y sin -ffreestanding y comparar macros y símbolos. Después examinar el dialecto y flags realmente usados por Kbuild, y las implementaciones de soporte del árbol seleccionado. Distinguir el código de una herramienta de usuario y el código destinado al kernel.
**P:** comprobar con nm/objdump en objetos aislados y con artefactos reales; no sustituir la configuración del kernel por una recreación manual de macros.

### G-N04 — Semántica, layout y ABI (GCC-N07/N08)

**D:** semántica inline, builtins, signo de char/bitfields, -fstrict-flex-arrays y -fsso-struct regulan distintos aspectos de interpretación y disposición. C++ añade sus propios mecanismos ABI, RTTI, excepciones, TLS, módulos y visibilidad.
**H:** estudiar primero C con pequeños objetos y una sola diferencia por comparación; medir `sizeof`, offsets cuando sean válidos, símbolos, secciones, instrucciones y diagnósticos según el caso. Comparar únicamente interfaces entre unidades construidas bajo contratos compatibles. No emplear opciones incompatibles en un kernel activo; no interpretar la ausencia de advertencia como seguridad.
**P:** un ensayo sobre arrays flexibles legítimos y de longitud 0/1 con niveles documentados y una compilación aislada, sin ejecutar accesos indefinidos. Una prueba C++ de ABI se reserva a herramientas y aplicaciones que usen C++ realmente. No confundir contratos C++26 con legitimidad contractual de maGNUx.

### G-N05 — De Kconfig a unidades y cabeceras (GCC-N05/N07)

**D:** las opciones de GCC no son símbolos Kconfig. El manual documenta la interfaz del compilador, no la interpretación de Kconfig. -fdeps-file/-fdeps-format/-fdeps-target se refieren a dependencias estructuradas; P1689R5 no es un mapa general de Kconfig.
**H:** seguir G02 con CONFIG_SECCOMP como candidato, confirmando antes la definición y dependencias en el árbol efectivo. Comparar .config tras olddefconfig, cabeceras generadas, lista de objetos, archivos .cmd, orden real y artefacto vmlinux. Si una unidad no se selecciona, clasificarla como omitida, no como .i vacío. Un objetivo explícito de preprocesado no demuestra que esa unidad participara en la construcción ordinaria.
**P:** compilación aislada de las dos variantes, sin instalación ni modificación del arranque; registrar dependencias inducidas. No se ha verificado CONFIG_SECCOMP en Linux 6.18.65 durante esta revisión.

### G-N06 — Portage como intérprete, no como compilador (GCC-N03/N04/N05)

**D:** el manual define la sintaxis de argumentos de GCC y cómo se transmiten entre etapas. La guía G03 exige inspeccionar IUSE, ebuild, eclasses, perfil y dependencias.
**H:** escoger un paquete y versión reales, registrar USE solicitada y efectiva, argumentos de configure y archivos generados, después la orden efectiva de cada unidad seleccionada. Un cambio de dependencia o empaquetado sin cambio en GCC es resultado válido. Capturar logs antes de su limpieza; no publicar secretos ni rutas personales sin revisar.
**P:** elegir el paquete tras inspección real; no dar por hecho USE → CONFIG_* ni USE → -D. La conexión eventual a una API del kernel requiere evidencia adicional.

### G-N07 — El ensamblador como intérprete distinto (GCC-N12)

**D:** -Wa divide por comas; -Xassembler permite pasar opción y argumento por separado.
**H:** correlacionar argumento transmitido con orden del ensamblador; comparar .s y .o, símbolos/secciones/relocaciones. Registrar si se usa una vía de ensamblado diferente y la versión de la herramienta. El kernel incluye unidades ensambladoras y C; no inferir que sus sufijos implican siempre el mismo preprocesamiento.
**P:** prueba aislada con una opción inocua que el ensamblador efectivo admita, antes de introducirla en G02. No hay prueba de enlace nuevo; §3.16 está pendiente.

### G-N08 — Diagnóstico como evidencia semiótica candidata (GCC-N11)

**D:** -fdiagnostics-plain-output facilita salida estable; los metadatos de posición, opción, CWE/regla cuando existen y rutas de eventos son vistas del diagnóstico. SARIF 2.1 está documentado; -fdiagnostics-add-output=sarif y cfgs=yes permiten intentar capturar grafos de flujo de control. El HTML es experimental; SARIF 2.2-prerelease es un borrador. El ajuste cfgs no garantiza cobertura completa; los destinos de texto ignoran esos grafos.
**H:** proponer un ensayo nuevo, **G04 — Evidencia de diagnósticos y CFG**, después de repetir G01. Primero verificar capacidades del GCC instalado con --help y una compilación mínima. En un directorio aislado, generar un diagnóstico conocido mediante fuente didáctica que no se ejecutará, conservar texto original, stderr, código de retorno y un archivo SARIF por unidad/variante. Comparar con el fuente, orden, opción responsable, rango, unidades de columna y artefactos. Probar por separado cfgs=yes en una compilación exitosa: el grafo de flujo de control no es una trayectoria efectiva de ejecución, ni árbol de dependencias, ni mapa flag→línea completo. Medir presencia y ausencia de campos, estabilidad de ubicaciones, tamaño, tiempo y coste de la captura. Si falta soporte, marcar no disponible; no simular un resultado de GCC 16.1 con la versión instalada.
**P:** para un GCC que confirme soporte, candidato de invocación (no ejecutado):

~~~sh
gcc -c demo.c -o demo.o -Wall \
  -fdiagnostics-add-output=sarif:version=2.1,file=demo.sarif,cfgs=yes
~~~

La opción add-output añade un destino a los existentes; format/set-output pueden sustituirlos según el manual. Evitar colisiones de archivos y registrar rutas de origen antes de normalizarlas. Validar sintaxis SARIF, relaciones a fuentes y cobertura real de campos. La salida estructurada y los fix-it son evidencia/propuestas, no órdenes a aplicar automáticamente. Revisar parches antes de introducir cambios. No implementar Alfa ni una gramática semiótica con este ensayo.

### G-N09 — Objetivos y aceleradores (GCC-N10)

**D:** offload puede generar código para objetivos configurados o limitarse a fallback en host; -fopenmp/-fopenacc implican -pthread. Los tripletes configurados pueden observarse bajo OFFLOAD_TARGET_NAMES con -v.
**H:** inventariar objetivos de la herramienta real si se abre un ensayo de aplicaciones paralelas. Separar imagen host, artefactos de dispositivo, runtime y prueba de ejecución; no asumir que un cálculo correcto implica ejecución en el acelerador. No añadir estas flags al kernel ni atribuir NPU, IPU o seL4 a OpenMP.
**P:** laboratorio de usuario diferido hasta que exista un dispositivo/objetivo compatible y una pregunta experimental concreta.

### G-N10 — Lenguajes no C y alcance (GCC-N02/N06/N08/N09)

**D:** diferencias de runtime, ABI, selección de lenguaje y comprobaciones tardías (por ejemplo -Wselector). El manual también cubre lenguajes que no forman parte del kernel C.
**H:** si una herramienta del build está escrita en otro lenguaje, estudiar su cadena por separado, distinguiendo herramienta host del binario objetivo; en ausencia de esa dependencia, conservar la lectura para investigaciones posteriores. No atribuir a los mecanismos de ObjC ni a los módulos de C++ un efecto en Linux que no se haya observado.
**P:** inventario de lenguajes de las herramientas realmente utilizadas. No hay prueba C++/Objective-C ni offload en Gentoo en esta revisión.

### G-N11 — Corpus de unidades preprocesadas del kernel particular (GCC-N13)

**D:** la unidad .i conserva código C tras expandir macros e inclusiones y resolver directivas condicionales; no equivale al código máquina definitivo. Kbuild selecciona las unidades de construcción y conserva órdenes en archivos .cmd.
**H:** extender G02, después de su verificación, desde una unidad seleccionada hacia un inventario de las unidades C realmente compiladas para una configuración. Registrar la arquitectura, revisión, configuración efectiva, compilador, argumentos reales, origen, destino, pertenencia a kernel integrado/módulo/host, .i, hash y estado. Puede estudiarse -save-temps=obj en un build externo controlado para retener intermediarios; comprobar que no altera la selección ni produce colisiones o resultados no comparables. Un objetivo explícito de Kbuild como kernel/seccomp.i permite inspección puntual pero no acredita selección ordinaria; no se presupone que se pueda generar todo el corpus en una sola invocación.
**P:** definir denominador a partir de las unidades C objetivo observadas en una construcción completa; registrar unidades no capturadas y causas, distinguir otras lenguas, ensamblador y herramientas host. Conservar marcadores de línea; medir espacio de almacenamiento. Validar por muestreo que la reproducción de las órdenes preserva el resultado; la igualdad textual de .i no garantiza equivalencia binaria o funcional. No se ha ejecutado esta extensión. Véase [nota de continuidad upstream](../continuidad-upstream-zalbyte.md).

### G-N12 — Del Gentoo actual a una posible compatibilidad GentooZ (GCC-N16)

**H (autor):** la comunidad aportaría su factor compatible con maGNUx, trasladando a xGNUpeD las particularidades distributivas que puedan separarse de los mecanismos generales del kernel. La meta es mantener una base global común y conmutar en vivo, no recompilar Linux al seleccionar otra filosofía. GentooZ es un nombre hipotético; no hay participación acreditada de Gentoo.
**P:** tras G01/G02/G03, comparar fuentes y configuración vanilla con gentoo-sources y la configuración efectiva, si se obtienen y verifican. Clasificar diferencias por capacidad general de ROOT, política delegable a COMM, competencia ADMIN, requisito de hardware o incompatibilidad no resuelta. Para cada diferencia, registrar fuente, CONFIG efectivo, mecanismo, artefactos y pruebas; no dar por hecho que las diferencias se puedan mover a espacio de usuario. La futura prueba de compatibilidad deberá conservar el mismo kernel y configuración en la máquina de ensayo, y verificar continuidad y contratos. Una carencia común se evaluará como evolución general de ROOT, no como parche de GentooZ impuesto a la base. No se ha ejecutado esta comparación ni se abre un nuevo laboratorio.

### G-N13 — Criterio de competencia por finalidad (GCC-N17)

**H (autor):** la particularidad cuya razón de ser sea exclusivamente la filosofía Gentoo deberá recaer en xGNUpeD en una eventual GentooZ. **P:** después de G01/G02/G03, examinar diferencias concretas de configuración y fuentes verificadas; separar mecanismo general, política distributiva, competencia ADMIN, hardware/arquitectura y casos mixtos o indeterminados. Preguntar qué función permanece si se cambia de comunidad, qué interfaces permiten expresar la particularidad y qué garantías deben seguir en ROOT. Documentar la respuesta y contrastarla experimentalmente antes de recomendar cambios. No atribuir una función a Gentoo por su nombre o procedencia ni presuponer que gentoo-sources contenga código trasladable.

### G-N14 — Diagnósticos, ABI y cobertura (GCC-N18–N20)

**D:** [GCC 16.1.0, 3.9 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), bloques 0021–0024: precedencia de opciones, diferencias de severidad y dialecto, avisos ABI/psABI, límites de cobertura y comprobaciones de formato, punteros y recursión.
**H:** estudiar las opciones efectivas de GCC, Kbuild y Portage sin imponer las del manual a todo el kernel. Los avisos deben conservar su contexto de compilación y servir de evidencia candidata para el banco xGNUpeD.environment, no como prueba de legitimidad ni de estabilidad. La política de diagnósticos de herramientas de usuario puede diferir de la del kernel.
**P:** después de reproducir G01, comparar en fuentes pequeñas las opciones generales y específicas, la forma negativa de una advertencia, -O0/-O2 y una función anotada con atributo de formato en entorno alojado e independiente; conservar orden, versión, diagnóstico, retorno y artefactos cuando existan. Para ABI/psABI, comprobar interfaces y objetivos efectivos, símbolos y layout; para cobertura, verificar soporte y registrar los límites de instrumentación. No ejecutar código de ejemplo con desbordamientos ni punteros inválidos. Incorporar resultados reales al registro de evidencia, sin sustituir G02/G03 ni abrir otro laboratorio.

### G-N15 — Atributos, ciclo de vida y control de flujo (GCC-N21–N23)

**D:** [GCC 16.1.0, 3.9 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), bloques 0025–0028: endurecimiento efectivo, atributos ignorados o ausentes, asignación/desasignación, niveles de uso después de liberar, inicialización, exhaustividad de estados enumerados, expansión de macros y trazabilidad de perfiles y cabeceras.
**H:** el banco xGNUpeD.environment puede aprovechar estas categorías para formular ensayos de acoplamiento y ciclo de vida de referencias. Las advertencias del compilador no acreditan contratos semióticos, aislamiento, autorización ni ausencia de código arquitectónicamente ajeno. Las opciones efectivas del kernel se determinan mediante Kbuild y su compilador, no por una lista global impuesta al sistema.
**P:** después de G01–G03, preparar unidades C aisladas con asignador/desasignador anotados, atributos relacionados, macro de varias sentencias, estado enumerado y niveles de variables no utilizadas. Registrar fuente original, preprocesada, compilador, dialecto, objetivo, orden efectivo, resultado y diagnóstico. Usar solo compilación para casos de comportamiento indefinido. En los ensayos de ejecución seguros, registrar la vigencia de referencias, revocación y reutilización del recurso; no afirmar que un puntero o un desplazamiento constituye por sí solo una identidad semiótica. No se abre un laboratorio nuevo ni se han ejecutado pruebas.

### G-N16 — Modelos de memoria, límites de objetos y contratos de tipos (GCC-N24–N26)

**D:** [GCC 16.1.0, 3.9 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), bloques 0029–0032: argumentos inválidos de orden de memoria, inicialización dependiente del flujo, aliasing estricto, desbordamiento con signo, Object Size Checking, arrays flexibles, asignaciones y conversiones, atributos de interfaces y controles bidireccionales.
**H:** relevancia alta para el diseño posterior de xGNUpeD.environment y la RAM semiótica. Separar semántica del lenguaje, mecanismo material del kernel y política semiótica. No deducir el LKMM de C11 ni aplicar flags del manual como receta global de Linux. Los diagnósticos de compilación son evidencia parcial, no prueba de ausencia de carreras, aislamiento ni legitimidad contractual.
**P:** tras G01–G03, preparar unidades C aisladas con órdenes de memoria, límites de arrays, tipos y atributos, y verificar flags efectivas, optimización, versión, código de retorno y artefactos. No ejecutar casos de acceso inválido ni de comportamiento indefinido. Posteriormente estudiar LKMM, primitivas del kernel y sincronización de userland con protocolos separados; contrastar validez de referencias, extensión de objetos, revocación y coexistencia bajo cargas. No se abre un laboratorio nuevo ni se han ejecutado pruebas.

### G-N17 — Presupuestos de pila, selección por macros y compatibilidad (GCC-N27–N29)

**D:** [GCC 16.1.0, 3.9 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), bloques 0033–0036: estimaciones de marcos y uso de pila, liberaciones impropias, trampolines, advertencias de preprocesador incluidas desde cppwarnopts.texi, dialectos y conversiones de tipos y alineación.
**H:** interés alto para xGNUpeD.environment y el atlas de CONFIG_*. Una estimación de pila por función no demuestra el consumo total de un dominio. Distinguir macro ausente, macro definida a cero, macro definida a uno y selección de unidad de traducción; las macros de una configuración no acreditan el comportamiento de otras. La ABI, los calificadores y las convenciones del lenguaje no sustituyen las garantías ROOT.
**P:** ampliar G01/G02 con una matriz de macros y procedencia, incluyendo cabecera, línea de órdenes y rama omitida; comparar órdenes reales, .i y diagnósticos. Estudiar .su y las diferencias entre -Wframe-larger-than y -Wstack-usage en fuentes aisladas, registrar arquitectura y versión, y verificar qué flags usa o admite el Kbuild efectivo. Comparar conversiones de punteros y dialectos sin ejecutar código indefinido. No se abre un laboratorio nuevo ni se han ejecutado pruebas.

### G-N18 — Reproducibilidad, interfaces y disposición de objetos (GCC-N30–N32)

**D:** [GCC 16.1.0, 3.9 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), bloques 0037–0040: macros temporales y reproducibilidad, referencias caducadas, conversiones, tamaño de arrays y punteros, declaraciones, prototipos y guards, normalización, alineación y relleno, aliasing.
**H:** interés muy alto para xGNUpeD.environment. Separar identidad de fuente, artefacto, interfaz material, objeto y autorización semiótica. La igualdad binaria es una evidencia de reproducibilidad bajo entradas controladas, no una certificación funcional. Los avisos de disposición y prototipos ayudan a investigar compatibilidad, pero no demuestran la autoridad ni la seguridad de la interfaz.
**P:** comparar construcciones de prueba reproducibles, fijar y registrar entradas, entorno, GCC y órdenes; registrar hashes y diferencias. Ampliar G01/G02 con trazas de declaraciones y definiciones, guardas de cabeceras, símbolos y enlace. Examinar sizeof, _Alignof, offsetof y disposición de estructuras, diferenciando ABI interna y UAPI. Compilar sin ejecutar ejemplos inválidos; conservar resultados efectivos antes de proponer criterios para LinuxZ. No se abre un laboratorio nuevo ni se han ejecutado pruebas.

### G-N19 — Interferencia de caché, ajuste al silicio y transformación efectiva (GCC-N33–N34)

**D:** [GCC 16.1.0, 3.9](../../laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md), bloques 0041–0042: tamaño de interferencia C++17 dependiente de -mtune/-mcpu, SIMD, límites y declaraciones de VLA, optimizaciones deshabilitadas, protección de pila y discordancias de tipos durante LTO.
**H:** el banco xGNUpeD.environment debe diferenciar independencia lógica de objetos, interferencia material y garantías de autoridad. Preservar la estabilidad de interfaces cuando se especialice LinuxZ; no trasladar automáticamente constantes C++17 ni opciones de userland a Kbuild. La compartición falsa puede degradar rendimiento sin que exista una carrera de datos, pero evitarla no certifica aislamiento ni estabilidad.
**P:** diseñar ensayo userland de contadores independientes contiguos y separados, afinidad y topología registradas, mediciones repetidas y control de ruido. Comparar ajuste, layout y ensamblador; registrar versión, arquitectura, flags y disponibilidad de contadores. Complementar G01/G02 con contraste entre optimización solicitada y efectiva, y pruebas de compatibilidad de tipos con LTO. No se abre otro laboratorio ni se han ejecutado pruebas.

### G-N20 — Analizador estático: cobertura, límites y vida de los recursos (GCC-N35)

**D:** [GCC 16.1.0, 3.10 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md), bloque 0043: -fanalyzer, límites de complejidad, efecto de optimización, errores de liberación, descriptores y fronteras de confianza.
**H:** xGNUpeD.environment puede aprovechar el análisis estático como instrumento parcial de contraste, nunca como prueba de ejecución o satisfacción de un contrato. Las rutas simbólicas y las trazas operativas reales son evidencias de distinta especie. Distinguir recurso material, ID, Token, vida útil y persistencia histórica. Registrar incertidumbre y proteger los datos de las trazas.
**P:** incorporar a la propuesta G04 una matriz C de ejemplos correctos y defectuosos, compilar con -fanalyzer y avisos explícitos de complejidad bajo -O0/-O2, registrar coste, cobertura observada y diagnósticos; no ejecutar casos inválidos. Verificar soporte del analizador en GCC efectivo de Gentoo. Los ensayos y la evaluación de integración en Kbuild quedan pendientes.

### G-N21 — Ciclo de vida y representación de trazas (GCC-N36–N37)

**D:** [GCC 16.1.0, 3.10 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md), bloques 0044–0047: descriptores, memoria, terminación, entradas no fiables, resúmenes de llamadas, fusión/purga de estados, verbosidad y volcados.
**H:** para el banco ROOT–COMM, distinguir identidad persistente de referencia vigente, progreso de actividad, conclusión prevista de liberación efectiva y traza observada de representación simplificada. Estas son hipótesis de contraste, no garantías del kernel ni decisiones constitutivas de RAM semiótica.
**P:** extender la propuesta G04 con pequeños programas C de control y casos defectuosos compilados sin ejecutar las rutas inválidas. Comparar opciones de análisis y volcados, registrar tiempo, memoria, diagnósticos, visibilidad y versión. No convertir estas opciones en flags globales ni inferir un mecanismo de asignación de tokens.

### G-N22 — Formatos internos y conservación de evidencias (GCC-N38)

**D:** [GCC 16.1.0, 3.10](../../laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md), bloque 0048: JSON comprimido, supergrafo, purga de estados y avisos internos; los formatos y conjuntos de volcados pueden cambiar.
**H:** para xGNUpeD.environment conviene distinguir formatos de diagnóstico dependientes de versión de interfaces y evidencias persistentes. No equiparar grafos simbólicos y feed operativo.
**P:** añadir a G04 el inventario de archivos JSON/DOT y sus metadatos de procedencia, así como una comparación de la información preservada o descartada. No se ha ejecutado el ensayo ni se ha fijado un esquema de datos para RAM semiótica.

### G-N23 — Depuración, ubicación y procedencia (GCC-N39–N40)

**D:** [GCC 16.1.0, 3.11](../../laboratorios/gentoo/aula-gcc/manual/03-11-depuracion.md), bloques 0049–0051: información de depuración, optimización, seguimiento de variables, formatos y niveles, reducción, compresión y separación de metadatos.
**H:** distinguir el objeto declarado, el objeto compilado, su ubicación observable y la evidencia del estado realmente ejecutado. Para el banco ROOT–COMM, las vistas de diagnóstico pueden facilitar la investigación, pero no son contratos ni garantizan trazabilidad completa.
**P:** extender G04 con una matriz de -g/-Og/-O0/-O2, inspección de ELF/DWARF y depuración de programas de control; registrar disponibilidad y coste, metadatos eliminados y artefactos separados. Comprobar soporte efectivo antes de probar BTF, CTF o compresión. Ensayos pendientes.

### G-N24 — Optimización efectiva, identidad y presión material (GCC-N41–N43)

**D:** [GCC 16.1.0, 3.12 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), bloques 0052–0055: niveles, dependencias de pasadas, fusión de constantes, inlining, vida útil, CRC, asignación de registros y planificación.
**H:** separar la selección de opciones de la transformación efectiva; distinguir identidad contractual, valor, ubicación y vida útil. La presión de registros, tamaño de código y coste de compilación no constituyen por sí mismos evidencia de insuficiencia material del sistema. No deducir una política general de flags LinuxZ de estas entradas.
**P:** ampliar G01/G02 con -Q --help=optimizers, volcados, órdenes efectivas, símbolos, ensamblador y comparación repetida de coste/rendimiento de unidades de control. Registrar arquitectura, versión y configuración. No ejecutar casos de comportamiento indefinido ni aplicar opciones globales a Kbuild sin contraste. Ensayos pendientes.

### G-N25 — Dependencias, parcheo y observación bajo optimización (GCC-N44–N46)

**D:** [GCC 16.1.0, 3.12 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), bloques 0056–0059: planificación, IPA, interposición, niveles de parcheo en vivo, transformaciones de bucles, vectorización e inicialización de representaciones.
**H:** distinguir las dependencias generadas por el compilador de las operativas y contractuales; la posibilidad de cambiar código no demuestra continuidad ni rollback seguro. La observabilidad de resultados intermedios requiere mecanismos válidos y el paralelismo admisible no equivale a rendimiento efectivo. No deducir políticas de flags globales para LinuxZ.
**P:** ampliar G01/G02 con variantes aisladas de IPA y planificación, inspeccionar dependencias, símbolos y volcados; documentar incompatibilidad de -flive-patching con -flto. Comparar bucles y patrones de inicialización en userland, con medición y controles de validez. Investigar aparte las garantías de livepatch del kernel antes de plantear ensayos. No se han ejecutado pruebas.

### G-N26 — Modelos de coste, concurrencia y composición LTO (GCC-N47–N48)

**D:** [GCC 16.1.0, 3.12 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), bloques 0060–0063: modelos de vectorización, perfiles y heurísticas, aliasing, alineación, carreras de datos, LTO, reglas de opciones, particionado y caché incremental.
**H:** distinguir estimaciones del compilador de capacidad observada, y composición material de integración semiótica; una identidad fuente no determina por sí sola el alcance de la optimización o de una actualización. La continuidad del bytecode LTO exige compatibilidad de herramientas y no se confunde con Reaction.
**P:** ampliar G01/G02 con variantes de modelo de coste y LTO en unidades pequeñas, registrar órdenes, símbolos, secciones, versiones, costes y corrección de resultados. Comprobar soporte de plugin y archivo fat/no fat, distinguir presupuesto de trabajos de compilación de recursos efectivos en ejecución. No ejecutar carreras ni comportamiento indefinido; no aplicar cambios de flags globales. Ensayos pendientes.

### G-N27 — Perfiles, semántica aritmética y materialización (GCC-N49–N51)

**D:** [GCC 16.1.0, 3.12](../../laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md), bloques 0064–0066: PGO/AutoFDO, entrenamiento parcial, corrección de perfiles, opciones de coma flotante, eliminación de asignaciones, secciones y saneamiento de registros.
**H:** distinguir evidencia original de inferencia, ruta no observada de ruta inexistente, resultado aritmético de cumplimiento bajo reglas aplicables, y concesión material de petición declarada. La liberación no acredita saneamiento. Estas propuestas no fijan el contrato de RAM semiótica ni una política global de compilación de LinuxZ.
**P:** ampliar G01/G04 con pruebas aisladas de PGO y perfiles parciales, comparar resultados y coste de variantes matemáticas y estudiar símbolos, secciones, asignaciones y registros. Registrar procedencia, cobertura, versiones, condiciones y límites. No ejecutar casos de comportamiento indefinido; verificar soporte de perf y herramientas antes de AutoFDO. Ensayos pendientes.

### G-N28 — Instrumentación, persistencia y respuesta ante fallos (GCC-N52–N54)

**D:** [GCC 16.1.0, 3.13 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-13-instrumentacion.md), bloques 0067–0070: cobertura de arcos, condiciones y rutas; perfiles, persistencia freestanding, métodos de actualización, reproducibilidad y sanitizadores.
**H:** distinguir recuentos agregados de traza temporal, falta de observación de inexistencia, atomicidad de contador de coherencia del registro, y continuidad de ejecución de restauración efectiva. Son propuestas de contraste para el demonio de coherencia e integridad, Reaction y el mapa del Dernel, no una arquitectura aprobada.
**P:** ampliar G04 con cobertura y perfiles de unidades de control, comparar coste, alcance, métodos de actualización y datos persistidos; comprobar soporte de sanitizadores y sus modos de salida en entornos aislados. Investigar KASAN y freestanding por separado, sin alterar el kernel activo. No se han ejecutado ensayos.

### G-N29 — Trayectoria, límites y anclajes de instrumentación (GCC-N55–N57)

**D:** [GCC 16.1.0, 3.13](../../laboratorios/gentoo/aula-gcc/manual/03-13-instrumentacion.md), bloques 0071–0073: protección de flujo de control, redundancia, endurecimiento, límites y saneamiento de pila, verificación de vtable, instrumentación de funciones y puntos reservados para parcheo.
**H:** distinguir validez de trayectoria compilada de cumplimiento contractual, límites declarados de límites efectivos, saneamiento de liberación, entrada observada de conclusión acreditada. Los anclajes de instrumentación pueden orientar el estudio del acoplamiento ROOT–COMM; no son Tokens ni otorgan autoridad.
**P:** ampliar G04 con unidades de control, inspección de ELF y ensamblador, registros de entrada/salida, exclusiones y mediciones de coste; comprobar soporte de GCC y hardware. Investigar separadamente Kbuild, ABI y permisos de memoria; no aplicar cambios al kernel activo ni realizar parcheos en ejecución. Ensayos pendientes.

### G-N30 — Dependencias, tokenización y etapas de preprocesamiento (GCC-N58–N60)

**D:** [GCC 16.1.0, 3.14](../../laboratorios/gentoo/aula-gcc/manual/03-14-preprocesador.md), bloques 0074–0078: macros, dependencias, modos de preprocesamiento, seguimiento de tokens, mapas de ubicación, PCH, volcados e interfaces del preprocesador.
**H:** separar declaración, existencia, selección y materialización; distinguir token léxico de Token semiótico, identidad de ubicación y mediación de mera transmisión. Las dependencias de compilación no constituyen contratos operativos.
**P:** ampliar G01/G02 con matrices de opciones de macros y dependencias, .i/.d/.o y diagnósticos; registrar niveles de seguimiento y coste. Contrastar órdenes reales de Kbuild y el soporte de la versión Gentoo. No aplicar cambios globales. Ensayos pendientes.

### G-N31 — Enlace, autonomía y continuidad de artefactos (GCC-N61–N63)

**D:** [GCC 16.1.0, 3.16](../../laboratorios/gentoo/aula-gcc/manual/03-16-enlace.md), bloques 0079–0081: modos de salida LTO, enlace parcial, bibliotecas y archivos de arranque, PIE, enlace estático/compartido, símbolos y scripts.
**H:** distinguir exclusión de dependencias de sustitución de sus funciones, composición de autorización, y continuidad del binario de conservación de su representación transformable. Los mapas de enlace no son tablas del Dernel. No se propone prescindir de libc o libgcc por principio ni imponer enlace estático global.
**P:** ampliar G01/G02 con unidades C aisladas, inspeccionar órdenes reales, objetos, símbolos, mapas y dependencias; comparar variantes soportadas y registrar versión de GCC, Binutils y enlazador. Investigar freestanding por separado antes de plantear pruebas de arranque. Ensayos pendientes.

### G-N32 — Procedencia y resolución de recursos de construcción (GCC-N64–N65)

**D:** [GCC 16.1.0, 3.17](../../laboratorios/gentoo/aula-gcc/manual/03-17-directorios.md), bloques 0082–0084: prioridad de cabeceras, clasificación de directorios, búsqueda de archivos para #embed, prefijos de herramientas, sysroot y canonicalización.
**H:** para LinuxZ y /LoaD/ distinguir el recurso solicitado del proveedor efectivamente seleccionado; una raíz lógica de construcción no implica aislamiento de ejecución. Las reglas de búsqueda no constituyen autoridad contractual ni fijan la organización de /LoaD/.
**P:** ampliar G01/G02 con árboles de prueba aislados del sistema de producción, cabeceras homónimas y comparación de órdenes, dependencias, rutas de herramientas y bibliotecas. Registrar versión, configuración, destinos efectivos y rutas de reserva; verificar las capacidades de GCC/Binutils instalados. No modificar la configuración global de Portage ni Kbuild. Ensayos pendientes.

### G-N33 — Vida útil, ABI y granularidad material (GCC-N66–N68)

**D:** [GCC 16.1.0, 3.18](../../laboratorios/gentoo/aula-gcc/manual/03-18-generacion-codigo.md), bloques 0085–0088: reutilización de pila, excepciones, desenrollado, convenciones de retorno y representación, PIC/PIE, registros, TLS, trampolines, visibilidad, campos de bits volatile y garantías de inicialización de relleno.
**H:** distinguir conclusión contractual de liberación efectiva, identidad de ubicación, interfaz fuente de ABI y visibilidad de autorización. La granularidad del acceso material no coincide necesariamente con la unidad de Action. Estos contrastes orientan el inventario ROOT–COMM, sin establecer un convenio ABI propio ni una política general de flags.
**P:** ampliar G01/G02/G04 con pruebas aisladas de vida útil válida, inspección de ELF/ensamblador, tamaños y alineaciones, visibilidad y resolución de símbolos, y comparación de accesos y representaciones de agregados. Registrar versiones, objetivo, órdenes y soporte efectivo; no ejecutar ejemplos inválidos, combinaciones ABI incompatibles ni accesos a MMIO real. No modificar Kbuild ni el sistema activo. Ensayos pendientes.

### G-N34 — Volcados, procedencia y comprobaciones del compilador (GCC-N69–N71)

**D:** [GCC 16.1.0, 3.19 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-19-desarrolladores.md), bloques 0089–0092: grafo de llamadas, RTL, IPA, clones, árboles, estadísticas, informes, identificación de pasadas, semilla, intermedios, tiempo CPU y comparación de RTL final.
**H:** distinguir numeración de registro y ejecución, identidad local y persistente, evidencia medida y estimada, contadores y eventos, normalización e historia original, y coste propio de observación. No identificar el proceso de compilación con la vida operativa semiótica ni establecer políticas globales de flags.
**P:** extender G01/G04 con unidades controladas, -fdump-passes, volcados seleccionados, -fopt-info, registro JSON si está soportado, -save-temps, -fcompare-debug y -time. Guardar versiones, opciones, evidencia original, normalizaciones y resultados separados; medir coste de instrumentación y contrastar el alcance de cada informe. No modificar Kbuild ni ejecutar pruebas sobre el kernel activo. Ensayos pendientes.

### G-N35 — Presupuestos, perfil de construcción y límites heurísticos (GCC-N72–N74)

**D:** [GCC 16.1.0, 3.19](../../laboratorios/gentoo/aula-gcc/manual/03-19-desarrolladores.md), bloques 0093–0094: informes de tiempo, infraestructura y memoria, uso de pila con calificadores, multilib, consultas de configuración y parámetros internos.
**H:** distinguir cifra parcial, cota y consumo no acotado; perfil de bibliotecas y especialización de aplicación; consulta de resolución y evidencia de uso; heurística de ajuste y obligación contractual. El uso de pila por función no representa el presupuesto de toda la operativa. No se fija una política de asignación del Dernel ni una configuración de LinuxZ.
**P:** ampliar G01/G04 con informes de compilación, medidas independientes, inventario de toolchain y pruebas de parámetros aisladas; registrar versiones, objetivo, calificadores y límites de observación. No modificar la toolchain de producción, Portage ni Kbuild. Ensayos pendientes.

### G-N36 — Especialización de ISA, modos de dispositivo y ABI (GCC-N75–N77)

**D:** [GCC 16.1.0, 3.20 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), bloques 0095–0102: AArch64, Epiphany, AMD GCN, ARC y ARM parcial; selección de arquitectura y ajuste, modificadores, auxiliares atómicos, modos GPU, bancos de registros, contexto de interrupción y ABI.
**H:** distinguir reconocimiento de hardware, capacidad de emisión, selección en ejecución, modo del dispositivo, compatibilidad binaria y autoridad contractual. Los recursos de aceleradores no constituyen por sí mismos RAM semiótica o dominio Alfa. La especialización de LinuxZ no implica eliminar código legítimo del corpus fuente.
**P:** ampliar G01/G02 con inventario de objetivo y capacidades de toolchain; diseñar contrastes cruzados aislados si se dispone de compiladores y entornos apropiados. Registrar dependencias, fase de aplicación, macros, instrucciones, ABI y condiciones reales de ejecución. Mantener el host x86 como base de pruebas propia, sin aplicar flags de otras arquitecturas ni alterar Kbuild o hardware activo. Ensayos pendientes.

### G-N37 — Soporte integral, invariantes y especialización de dispositivos (GCC-N78–N80)

**D:** [GCC 16.1.0, 3.20 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), bloques 0103–0110: extensiones ARM, ABI y protección de saltos; catálogo AVR, soporte de arranque y bibliotecas, optimización, EIND/RAMP y macros.
**H:** separar identidad del dispositivo, soporte integral, condiciones de activación, resolución material de referencias y garantía operativa. Reducir código puede transferir responsabilidades o suprimir garantías; la compatibilidad técnica no equivale a legitimidad contractual. No se propone ejecutar maGNUx en AVR ni identificar registros con RAM semiótica.
**P:** ampliar G01/G02 con inventario de herramientas cruzadas, procedencia de componentes, condiciones de hardware/ABI, macros y artefactos ELF; estudiar invariantes de arranque y enlace en pruebas aisladas. Sin cambios de Kbuild, firmware ni sistema activo. Ensayos pendientes.

### G-N38 — Identidad material, diagnóstico y anclajes eBPF (GCC-N81–N83)

**D:** [GCC 16.1.0, 3.20 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), bloques 0111–0118: macros AVR, revisión Blackfin, ID de bibliotecas, C6X, CRIS, C-SKY, Cygwin/MinGW, Darwin, DEC Alpha, eBPF, FR30/FRV, FT32, GNU/Linux, H8/300 y HPPA parcial.
**H:** distinguir identidad de silicio de revisión y soporte efectivo; resolución por ID de legitimidad contractual; diagnóstico localizado de recuperación; perfil de biblioteca de entorno operativo constituido; compatibilidad ISA BPF de autorización y soporte real del kernel. No se fija un mecanismo de RAM semiótica ni una política de LinuxZ.
**P:** ampliar G01/G02/G04 con inventario de toolchains, ABI y bibliotecas, y comprobaciones no modificadoras de configuración BPF/BTF; diseñar inspección de artefactos y pruebas aisladas de diagnóstico y verificación con permisos legítimos. No cambiar firmware, Kbuild ni el sistema activo. Ensayos pendientes.

### G-N39 — Configuración efectiva, evidencias de enlace y compatibilidad por fase (GCC-N84–N86)

**D:** [GCC 16.1.0, 3.20 parcial](../../laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md), bloques 0119–0126: HPPA, IA-64, LM32, LoongArch, LynxOS, M32C, M32R/D, M680x0, MCore, MicroBlaze y MIPS parcial.
**H:** separar opciones solicitadas y normalizadas, herramienta seleccionada, preferencia y restricción, evidencia estática y ejecución observada, compatibilidad del objeto y del ejecutable. Las anotaciones LoongArch para objtool son un candidato específico de investigación de anclajes compilador–kernel; no constituyen semiosis ni una implementación de Reaction.
**P:** extender G01/G02/G04 con inspección de órdenes y artefactos cruzados, anotaciones de flujo y requisitos de enlace/arranque; comprobar disponibilidad de herramientas y alcance del análisis sin modificar Kbuild, firmware ni el kernel activo. Ensayos pendientes.

**Recuperación 30-11-2026:** lectura experimental de 0127–0150, sin nuevos postulados de maGNUx. Se reutilizan las unidades G01–G04; no se abre otra unidad experimental ni se modifica el objetivo amd64. G01 tiene únicamente antecedente Debian; G02/G03 no ejecutados y G04 propuesto. Los casos cruzados son condicionales a la disponibilidad de toolchain y entorno.

### G-N40 — Normalización de opciones y procedencia de la configuración (GCC-N88/N91/N92)

**D:** MSP430 -mmcu y devices.csv; RISC-V -march/-mcpu/-mtune, dependencias de extensiones y atributos ELF; PowerPC opciones dependientes de versión. Véanse las [notas comunes](README.md) y sus fuentes originales GCC 16.1.0.

**H/P:** G01: en amd64 repetir primero la traza base. Conservar orden solicitada, -###, -v, macros, .i, objeto y atributos; si se dispone de un GCC RISC-V, comparar separadamente -march, -mcpu y -mtune manteniendo ABI compatible. G03: examinar flags efectivas de Portage sin confundir USE con ISA. No ejecutar objetos cruzados. Evidencia pendiente; pregunta: qué cambia por decisión del compilador, qué por el sistema de construcción.

### G-N41 — Responsabilidad de las operaciones y del acceso a memoria (GCC-N87/N94/N95)

**D:** MIPS R10000/SMP, RX instrucciones de cadena y E/S, SH modelos atómicos y privilegio. Véanse las [notas comunes](README.md) y sus fuentes originales GCC 16.1.0.

**H/P:** G02: identificar primero en el árbol Linux efectivo las fuentes/condiciones de arquitectura y las órdenes reales; clasificar si una garantía depende de instrucción, configuración o soporte de excepciones. En G01 cruzado, si disponible, inspección estática aislada de secuencias; no ensayar erratas ni MMIO ni alterar interrupciones. El objetivo amd64 actual no admite esas opciones. No se deduce LKMM de estas opciones. Evidencia pendiente.

### G-N42 — Entorno de ejecución y aceleradores (GCC-N89/N90)

**D:** Nvidia PTX -mgomp/-msoft-stack/-muniform-simt y variantes multilib; Picolibc --crt0/--oslib; PRU -minrt y ABI. Véanse las [notas comunes](README.md) y sus fuentes originales GCC 16.1.0.

**H/P:** G01: conservar lista de bibliotecas y símbolos de una unidad independiente, distinguir entorno de aplicación y arranque del kernel. Reutilizar G-N09 si existe dispositivo y runtime compatibles: registrar artefactos host/objetivo por separado; una compilación correcta no demuestra descarga efectiva. No introducir flags offload al kernel. Evidencia pendiente.

### G-N43 — ABI, alineación y evidencia de enlace (GCC-N87/N90/N92/N93)

**D:** MIPS datos pequeños; RISC-V alineación y modelos de código; PowerPC EABI/TOC, .fixup, PLT, TLS y registros; SPARC bibliotecas y ABI. Véanse las [notas comunes](README.md) y sus fuentes originales GCC 16.1.0.

**H/P:** G01: una sola variable, comparar sizeof/offsets válidos cuando aplique, atributos, símbolos, secciones y relocaciones con toolchain apropiada. G02/G03: revisar flags y bibliotecas efectivamente elegidas, sin imponer combinaciones incompatibles. Registrar versión, objetivo y dependencia del ensamblador/enlazador. No alterar pila ni permisos del kernel activo. Evidencia pendiente.

### G-N44 — Anotaciones generadas para observación de artefactos (GCC-N91/N94)

**D:** RISC-V atributos ELF; PowerPC -mprofile-kernel/-msplit-patch-nops; S/390 __stack_protector_loc, __mcount_loc y tablas de bifurcación. Véanse las [notas comunes](README.md) y sus fuentes originales GCC 16.1.0.

**H/P:** G02/G04: a partir de una opción documentada que acepte la toolchain real, guardar .s/.o, readelf, objdump, offset y símbolo; comprobar el consumidor de cada anotación en la fuente Linux de la arquitectura pertinente. La prueba estática no acredita ejecución ni seguridad. No instrumentar el kernel activo ni aplicar parches. G04 sigue propuesto, no ejecutado.

### G-N45 — Matriz de decisión y control de aplicabilidad (GCC-N87–N95)

**D:** Las opciones del objetivo dependen de la ISA, ABI, versión, capacidades de herramientas y entorno de ejecución. Véanse las [notas comunes](README.md) y sus fuentes originales GCC 16.1.0.

**H/P:** Para G01–G04 añadir a cada ficha: objetivo real, versión de GCC/binutils, opción solicitada, opción/efecto observado, fase, requisito externo, resultado y evidencia. Clasificar disponible/ausente/no aplicable/no comprobado. No sustituir la traza base ni cambiar las pruebas prioritarias: reproducir G01 en Gentoo, luego G02 y G03; G04 después. Las preguntas de otros objetivos se conservan en reserva hasta disponer de herramientas. Sin nuevos ensayos.

### G-N46 — ISA y ajuste en el objetivo nativo amd64 (GCC-N97)

**D:** -march, -mtune, niveles psABI, native y selección dependiente de versión. Véanse las [notas comunes](README.md) y sus fuentes GCC 16.1.0.

**H/P:** Extensión de G01, después de repetir el ensayo base. Preparar directorios separados con una misma unidad C y -O2: A: -march=x86-64 -mtune=generic; B: -march=x86-64 -mtune=native; C (comparar con A): -march=native -mtune=generic. Verificar primero que las opciones existen; registrar versiones, órdenes efectivas, macros, -Q --help=target con las opciones aplicadas, .i, IR, .s/.o y desensamblado. A/B aísla ajuste; A/C, ISA seleccionada, no necesariamente todas las transformaciones internas. No exigir que .i cambie ni que una función use todas las instrucciones habilitadas. Las variantes no verificadas en la CPU/VM se inspeccionan, no se ejecutan. G03: observar CFLAGS efectivas en una receta real; no aplicar como flags globales.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N47 — Extensiones x86 y frontera de selección de código (GCC-N98)

**D:** Opciones de extensiones, -mno-, unidades separadas para detección en ejecución, XSAVE/AVX/AMX y soporte del compilador. Véanse las [notas comunes](README.md) y sus fuentes GCC 16.1.0.

**H/P:** G01: compilar detector y variante base sin extensiones adicionales; variante especializada en unidad independiente, con una extensión admitida (p. ej., AVX2 si procede). Comparar macros, objetos y desensamblado. Evitar LTO en este control para conservar la separación de unidades. No ejecutar variante sin verificar capacidades CPU/SO; no probar extensiones privilegiadas. G02: leer reglas reales de Kbuild x86 y fuentes de gestión de estado extendido sin asumir nombres de CONFIG_*; no alterar el kernel ni incorporar instrucciones SIMD a código del kernel indiscriminadamente.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N48 — Precisión, almacenamiento y compatibilidad ABI (GCC-N96/N99)

**D:** SPARC/V850: alineación y convenciones; x86: -mfpmath, long double, -malign-double y retornos de coma flotante. Véanse las [notas comunes](README.md) y sus fuentes GCC 16.1.0.

**H/P:** G01: construir unidades aisladas con datos simples, inspeccionar macros de precisión, sizeof, alineación y layout; comparar SSE/387 únicamente si el compilador lo admite, manteniendo opciones matemáticas y optimización fijas. No enlazar ABI discrepantes; para x86-32 comprobar multilib o limitarse a compilación sin cabeceras de sistema. G02/G03: distinguir flags del kernel de las bibliotecas y aplicaciones. No confundir 128 bits de almacenamiento con 128 bits de precisión.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N49 — Inventario de condiciones externas del compilador (GCC-N96/N98)

**D:** Modos SPARC, Visium y VxWorks; modelo de memoria y requisitos de ejecución; las extensiones x86 habilitadas no prueban capacidad efectiva del hardware. Véanse las [notas comunes](README.md) y sus fuentes GCC 16.1.0.

**H/P:** G02/G04: incorporar a las fichas ya propuestas el objetivo, ISA efectiva, soporte documentado de CPU y SO, ABI, ensamblador/enlazador, consumidor del artefacto y limitaciones. Solo inspección de fuentes y objetos no instalados; no ejecutar código privilegiado ni emular erratas. Los otros objetivos quedan como controles comparativos sujetos a toolchain; no se abre otro ensayo ni se modifica el objetivo amd64.

**E:** pendiente; no se ha ejecutado esta prueba.


### Recuperación temática de 0159–0328 — 04-12-2026

Se amplían los protocolos existentes G01–G04, sin ejecutar ensayos, sin modificar prioridades ni abrir laboratorios. Véanse [GCC-N100–N117](README.md) y el [registro de bloques](../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md).

### G-N50 — Control del entorno y ABI (GCC-N100/N101)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01: crear dos directorios de trabajo; fijar versión de GCC/binutils y entorno. Variar una única opción de ABI (solo objetos separados) o una variable CPATH/SOURCE_DATE_EPOCH, con control sin cambio; capturar -###, .i, dependencias, símbolos y hashes.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N51 — Cachés de cabeceras y módulos (GCC-N102/N103)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01: probar .gch válida e invalidada con una macro y -H; si la herramienta admite módulos, construir una CMI simple y su importador. Registrar hashes y grafo; no modificar la caché del sistema.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N52 — Representaciones y atributos (GCC-N104–N106)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01/G02: comparar sizeof/_Alignof, macros y objetos de casos definidos, con atributos y dialectos seleccionados. Registrar ABI y avisos, no trasladar a kernel las flags de un paquete.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N53 — Fronteras de código y memoria (GCC-N107–N109)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01/G02: observar TLS, inline, volatile y asm no privilegiado con restricciones explícitas. Revisar .s y .o, separar barrera de compilador de sincronización y de permiso; no ejecutar código de modo privilegiado.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N54 — Builtins y generación de código (GCC-N110/N111/N113)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01: comparar casos definidos de builtins y biblioteca, -fno-builtin cuando proceda, optimización, símbolos y relocaciones; clasificar precondiciones de pila y ABI sin ensayar saltos arbitrarios.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N55 — Atomicidad y protección (GCC-N112)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01: proponer control de concurrencia con atomics C y órdenes válidos, comparar código y llamadas de soporte; inspeccionar tamaños de objeto y avisos sin provocar accesos inválidos. Repetir solo con protocolo reproducible.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N56 — Aplicabilidad por objetivo (GCC-N114–N117)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G02/G04: tabla de capacidad documental, flags efectivas, herramienta cruzada, objeto y requisito material. Conservar arquitecturas ajenas como contraste, sin ejecutar instrucciones no compatibles. G03: registrar receta/flags del gestor separadamente del Kbuild.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N57 — Trazabilidad y límites de la inferencia (GCC-N100–N117)

**D:** referencias del [cuaderno común](README.md), GCC 16.1.0; verificar la versión instalada antes de reproducir.

**H/P:** G01–G04: añadir a cada ficha los hashes de entrada y salida, versión, decisión solicitada/efectiva, intérprete, condiciones y evidencia. Conservar controles negativos. Ningún resultado de GCC concede autoridad ni acredita contrato semiótico.

**E:** pendiente; no se ha ejecutado esta prueba.

### G-N58 — Capacidad documentada, selección de objetivo y ejecución (GCC-N118/N119)

**D:** [Capítulo 7](../../laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md), cierre de funciones específicas por objetivo.

**H/P:** G02/G04: separar flags del ebuild, objeto emitido y capacidad efectiva. Para x86 registrar detección de CPU y precondiciones de ejecución; para otros objetivos usar compilación cruzada sin ejecución. Conservar código de retorno y controles negativos. No ejecutar operaciones de control de registros ni asumir soporte HTM.

**E:** pendiente.

### G-N59 — Enlace y selección de versiones en C++ (GCC-N120)

**D:** [Capítulo 8](../../laboratorios/gentoo/aula-gcc/manual/08-extensiones-cpp.md).

**H/P:** G01/G03: compilar dos unidades mínimas y observar símbolos, relocalizaciones y versión seleccionada con nm/readelf/objdump; registrar compilador, argumentos efectivos y orden de enlace. Separar comportamiento observado de garantías del lenguaje.

**E:** pendiente.

### G-N60 — Inicialización temprana y dependencias (GCC-N121)

**D:** [Capítulo 9, 0343](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0343).

**H/P:** Proponer, si el runtime GNU Objective-C está disponible, un programa aislado que registre +load, +initialize y main. Contrastar relaciones de precedencia documentadas sin suponer orden entre clases hermanas. Registrar dependencias de compilación y runtime. La analogía con las fases de arranque no constituye prueba de una arquitectura de init.

**E:** pendiente.

### G-N61 — Representación y ABI del runtime (GCC-N122)

**D:** [9.3](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0344).

**H/P:** G01/G03: si existe soporte GNU Objective-C, contrastar @encode, símbolos y cadenas del objeto con el tamaño de puntero y el runtime efectivo. Registrar dependencias y flags; no asumir que coinciden con i386.

**E:** pendiente.

### G-N62 — Ciclo de vida, mutación y mediación (GCC-N123/N124)

**D:** [9.4–9.10](../../laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md#bloque-0345).

**H/P:** Proponer un programa aislado con trazas de sincronización, mutación y resolución de métodos; documentar fallos y dependencias. El GC histórico queda sujeto a verificación de disponibilidad. No se atribuye autoridad sistémica al runtime.

**E:** pendiente.

### G-N63 — ABI y enlace entre toolchains (GCC-N125)

**D:** [Capítulo 10](../../laboratorios/gentoo/aula-gcc/manual/10-compatibilidad-binaria.md).

**H/P:** G01/G03: construir en un directorio aislado dos unidades con ABI concordante; registrar versiones, cabeceras, flags, símbolos y dependencias de biblioteca; contrastar un caso de incompatibilidad controlada sin alterar el host. La ABI compartida no demuestra conmutatividad sistémica.

**E:** pendiente.

### G-N64 — Evidencia de cobertura (GCC-N126)

**D:** [gcov](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md), opciones de cobertura y JSON.

**H/P:** G01/G04: contrastar una unidad con --coverage y versiones con -fcondition-coverage o -fpath-coverage si están disponibles. Registrar versión de gcov y GCC, hashes, pruebas y formato de salida. No interpretar cobertura como certificación funcional ni como autoridad sobre contratos.

**E:** pendiente.

### G-N65 — Cobertura y artefactos de optimización (GCC-N127)

**D:** [gcov, 0351–0353](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0351).

**H/P:** G01/G04: preparar variantes -O0/-O2 instrumentadas en directorios distintos, repetir pruebas con y sin reinicio de perfiles y comparar la cobertura con el objeto y el grafo. Conservar entradas, recuentos, opciones y versión; no fusionar perfiles incompatibles.

**E:** pendiente.

### G-N66 — Perfilado cruzado y separación de evidencias (GCC-N128)

**D:** [gcov, 0354](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0354).

**H/P:** G01/G04: preparar un directorio de construcción y otro de ejecución, identificar hashes de .gcno, objeto y ejecutable, usar reubicación de .gcda y reconstruir JSON. Registrar el origen y condiciones del perfil antes de combinarlo.

**E:** pendiente.

### G-N67 — Observabilidad temprana y precondiciones (GCC-N129)

**D:** [gcov, 0354–0355](../../laboratorios/gentoo/aula-gcc/manual/11-gcov.md#bloque-0354).

**H/P:** G01/G04: reproducir primero el tutorial freestanding en entorno alojado aislado, sin alterar el host. Comparar constructores/destructores con .gcov_info mediante nm/readelf y mapa de enlace, transportar un flujo y reconstruir .gcda. Mantener explícitas las precondiciones de inicialización de memoria; no provocar comportamiento indefinido para probarlas. Cualquier ensayo en arranque temprano o kernel requiere un diseño específico y validación separada.

**E:** pendiente.

## 3. Matriz de decisiones y evidencias

| Decisión o cambio | Evidencia mínima | Qué no permite concluir |
|---|---|---|
| macro / cabecera | orden, inclusiones, macros, .i y comparación | equivalencia con USE/Kconfig |
| selección Kbuild | .config efectiva, Makefile, lista y .cmd de objetos, resultado | ejecución funcional de una capacidad |
| dialecto / builtins / ABI | orden, macros cuando apliquen, objeto y símbolos | que el fuente preprocesado siempre cambia |
| optimización | IR, .s y .o, misma configuración y versión | que dos objetos distintos implican funcionalidad distinta |
| diagnóstico / CFG | SARIF/texto, ruta, opciones, estado, versión, archivo de origen | trayectoria efectiva o prueba de ausencia de defectos |
| Portage | USE efectiva, ebuild, dependencias, configuración y órdenes | relación directa universal con CONFIG_* |
| offload | objetivo real, artefactos y prueba de ejecución | ejecución en NPU/IPU o autorización Alfa |
| selección ISA/CPU/ajuste | orden, versión, macros, atributos ELF y código generado | capacidades del silicio no observadas |
| anotación de instrumentación | sección, símbolo, desplazamiento y consumidor real si existe | ejecución del punto anotado |
| requisito de ejecución | documentación específica y evidencia independiente de hardware/kernel/runtime | garantía de atomicidad o seguridad por una flag |

## 4. Ficha extensible para las siguientes notas

~~~yaml
id: G-NXX
fuente_manual: seccion_y_opcion
revision: commit_y_version
estado: D_H_P
decision_solicitada: identificar
decision_efectiva: identificar
interprete: identificar
etapa: identificar
hipotesis: identificar
control: variante_A_y_B
evidencia: referencias_a_archivos_y_logs
resultado: pendiente
limite: identificar
siguiente: identificar
~~~

Integrar evidencia real con el [registro del laboratorio](../../laboratorios/gentoo/04-registro-evidencia.md), no mantener dos resultados independientes. D/H/E/P se documentarán por afirmación. Las próximas notas se añadirán al llegar las traducciones nuevas y podrán corregir las anteriores.

## 5. Incidencias editoriales a revisar

El archivo [integracion-gentoo.md](../../laboratorios/gentoo/aula-gcc/integracion-gentoo.md) muestra delimitadores Markdown anómalos (backticks y signos §) en su tabla A02–A08; no se ha corregido aquí porque la revisión actual abre un cuaderno de notas, no modifica la guía de estudio. Las notas editoriales de las secciones traducidas registran discrepancias del original; comprobarlas contra el HTML oficial antes de usar ejemplos como evidencia.

**Siguiente trabajo:** reproducir G01 en Gentoo y preparar G02/G03. G04 queda propuesto, no ejecutado. Continuar la traducción desde 0365, capítulo 16. Evaluación 0362–0364: G-N71; sin ensayos nuevos. Evaluación 0359–0361: G-N70; sin ensayos nuevos. Evaluación 0356–0358: G-N68–G-N69; sin ensayos nuevos. Evaluación 0354–0355: G-N66–G-N67; sin ensayos nuevos. Evaluación 0351–0353: G-N65; sin ensayos nuevos. Evaluación 0349–0350: G-N64; sin ensayos nuevos. Evaluación 0348: G-N63; sin ensayos nuevos. Evaluación 0344–0347: G-N61–G-N62; sin ensayos nuevos. Recuperación temática 0329–0343: G-N58–G-N60; sin ensayos nuevos. Recuperación temática 0159–0328: G-N50–G-N57; sin ensayos nuevos. Incorporadas G-N46–G-N49 para 0151–0158; se mantiene la prioridad G01, luego G02/G03 y G04 propuesto. Los bloques 0127–0150 se publicaron sin añadir notas conceptuales; la evaluación experimental se recupera mediante G-N40–G-N45, sin modificar el corte de traducción. La sección 3.19 (0089–0094) queda completa según la cola, pendiente de revisión. La sección 3.18 (0085–0088) queda completa según la cola, pendiente de revisión. La sección 3.17 (0082–0084, incluida cppdiropts.texi) queda completa según la cola, pendiente de revisión. La sección 3.16 (0079–0081) queda completa según la cola, pendiente de revisión. La sección 3.14 (0074–0078, incluida cppopts.texi) queda completa según la cola, pendiente de revisión; 3.15 ya estaba traducida. La sección 3.13 (0067–0073) queda completa según la cola, pendiente de revisión. La sección 3.12 (0052–0066) queda completa según la cola, pendiente de revisión. Las secciones 3.9 (0021–0042), 3.10 (0043–0048) y 3.11 (0049–0051) quedan completas según la cola, pendientes de revisión. G-N14–G-N49 son propuestas de contraste, no ensayos ejecutados.

### G-N68 — Comparación de perfiles (GCC-N130)

**P:** mismo binario instrumentado, dos entradas y perfiles separados; combinar pesos, comparar overlap y volcado estable, conservar originales y registrar herramienta. No interpretar CRC32 como autenticación ni la cobertura como conformidad. **E:** pendiente.

### G-N69 — Inspección LTO (GCC-N131)

**P:** comparar objetos de una unidad mínima construida con y sin LTO según versiones fijadas; registrar símbolos y cuerpos observables, distinguir ABI, representación interna y ejecución. **E:** pendiente.

### G-N70 — Cabeceras, biblioteca y ABI (GCC-N132)

**P:** registrar versiones y rutas efectivas de GCC, cabeceras del sistema/corregidas y libc; comparar una reconstrucción aislada con dependencias fijadas, verificando símbolos y ABI. No modificar cabeceras de producción a partir de ejemplos históricos. **E:** pendiente.

### G-N71 — Diagnósticos reproducibles y semántica del dialecto (GCC-N133)

**P:** usar variantes mínimas con versión de estándar explícita, registrar flags, diagnósticos y código de salida; contrastar búsqueda de nombres y duración de temporales contra la norma aplicable. No tomar ejemplos históricos de comportamiento indefinido como prueba de una garantía. Separar compilación, ejecución y evidencia. **E:** pendiente.


### G-N72 — Reproducción y escalado de incidencias (GCC-N134)

**P:** definir ficha mínima con versión GCC/binutils, revisión de fuentes, dialecto, flags efectivas, preprocesado cuando proceda, diagnóstico y código de retorno; aislar un caso y separar fallos de herramienta, configuración, código y semiosis. Consultar upstream sin enviar datos privados ni atribuir fallos antes de contrastar. **E:** pendiente.


**Continuidad editorial 05-12-2026 — 0381:** [GCC-N136](README.md) aporta criterios de procedencia, documentación y atribución para preservar fuentes, revisión, configuración y resultados del laboratorio. No se abre una ficha experimental G-N nueva por esta entrega de licencias y colaboradores; G-N72 sigue siendo la última ficha específica. Sin ensayos. Siguiente 0382.


**Continuidad editorial — 0383 (05-12-2026):** cola original agotada. Se publica la introducción y el apéndice con índices provisionales; siguen pendientes cierre editorial y refundición transversal. G-N72 permanece como última ficha específica. No se abre ensayo ni se traslada evidencia. Los enlaces de consulta se encuentran en [cuaderno común](README.md).
