# 3.12. Opciones que controlan la optimización

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción de la sección completa según la cola Texinfo, bloques 0052–0066; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 13307–16818](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L13307-L16818) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!--
@node Optimize Options
@cindex optimize options
@cindex options, optimization
-->

Estas opciones controlan diversas clases de optimizaciones.

Sin ninguna opción de optimización, el objetivo del compilador es reducir el coste de compilación y hacer que la depuración produzca los resultados esperados. Las sentencias son independientes: si detiene el programa con un punto de interrupción entre sentencias, puede asignar un nuevo valor a cualquier variable o cambiar el contador de programa a cualquier otra sentencia de la función y obtener exactamente los resultados que espera del código fuente.

Activar indicadores de optimización hace que el compilador intente mejorar el rendimiento y/o el tamaño del código a costa del tiempo de compilación y, posiblemente, de la capacidad de depurar el programa.

El compilador realiza optimizaciones basándose en el conocimiento que tiene del programa. Compilar varios archivos a la vez en modo de salida a un único archivo permite al compilador utilizar la información obtenida de todos los archivos al compilar cada uno de ellos.

No todas las optimizaciones están controladas directamente por un indicador. En esta sección solo se enumeran las que tienen un indicador.

La mayoría de las optimizaciones están completamente deshabilitadas con `-O0` o si no se establece un nivel `-O` en la línea de órdenes, aunque se especifiquen indicadores individuales de optimización. De manera similar, `-Og` suprime muchas pasadas de optimización.

Según el objetivo y cómo se haya configurado GCC, en cada nivel `-O` puede habilitarse un conjunto de optimizaciones ligeramente distinto del que se enumera aquí. Se puede invocar GCC con `-Q --help=optimizers` para conocer el conjunto exacto de optimizaciones habilitadas en cada nivel. Véase la sección 3.2, «Opciones que controlan el tipo de salida», para consultar ejemplos.

<!--
@table @gcctabopt
@opindex O
@opindex O1
@opindex optimize
-->

### -O / -O1 / --optimize

<!--
@c Note that in addition to the default_options_table list in opts.cc,
@c several optimization flags default to true but control optimization
@c passes that are explicitly disabled at -O0.
@c Please keep the following list alphabetized.
-->

Optimiza. La compilación con optimización tarda algo más y consume mucha más memoria en el caso de una función grande.

Con `-O`, el compilador intenta reducir el tamaño del código y el tiempo de ejecución, sin realizar optimizaciones que consuman mucho tiempo de compilación.

`-O` es el nivel de optimización recomendado para código grande generado por máquina, como equilibrio razonable entre tiempo de compilación y consumo de memoria: los niveles superiores realizan optimizaciones de mayor complejidad algorítmica que `-O`.

`-O` activa los siguientes indicadores de optimización:

~~~text
-fauto-inc-dec
-fbranch-count-reg
-fcombine-stack-adjustments
-fcompare-elim
-fcprop-registers
-fdce
-fdefer-pop
-fdelayed-branch
-fdse
-fforward-propagate
-fguess-branch-probability
-fif-conversion
-fif-conversion2
-finline-functions-called-once
-fipa-modref
-fipa-profile
-fipa-pure-const
-fipa-reference
-fipa-reference-addressable
-fivopts
-fmerge-constants
-fmove-loop-invariants
-fmove-loop-stores
-fomit-frame-pointer
-freorder-blocks
-fshrink-wrap
-fshrink-wrap-separate
-fsplit-wide-types
-fssa-backprop
-fssa-phiopt
-ftree-bit-ccp
-ftree-ccp
-ftree-ch
-ftree-coalesce-vars
-ftree-copy-prop
-ftree-dce
-ftree-dominator-opts
-ftree-dse
-ftree-forwprop
-ftree-fre
-ftree-phiprop
-ftree-pta
-ftree-scev-cprop
-ftree-sink
-ftree-slsr
-ftree-sra
-ftree-ter
-funit-at-a-time
~~~

<!--
@opindex O2
-->

### -O2

<!--
@c Please keep the following list alphabetized!
-->

Optimiza aún más. GCC realiza casi todas las optimizaciones admitidas que no implican un compromiso entre espacio y velocidad. En comparación con `-O`, esta opción aumenta tanto el tiempo de compilación como el rendimiento del código generado.

`-O2` activa todos los indicadores de optimización especificados por `-O1`. También activa los siguientes:

~~~text
-falign-functions  -falign-jumps
-falign-labels  -falign-loops
-fcaller-saves
-fcode-hoisting
-fcrossjumping
-fcse-follow-jumps  -fcse-skip-blocks
-fdelete-null-pointer-checks -fdep-fusion
-fdevirtualize  -fdevirtualize-speculatively
-fexpensive-optimizations
-ffinite-loops
-fgcse  -fgcse-lm
-fhoist-adjacent-loads
-finline-functions
-finline-small-functions
-findirect-inlining
-fipa-bit-cp  -fipa-cp  -fipa-icf
-fipa-ra  -fipa-sra  -fipa-vrp
-fisolate-erroneous-paths-dereference
-flra-remat
-foptimize-crc
-foptimize-sibling-calls
-foptimize-strlen
-fpartial-inlining
-fpeephole2
-freorder-blocks-algorithm=stc
-freorder-blocks-and-partition  -freorder-functions
-frerun-cse-after-loop
-fschedule-insns  -fschedule-insns2
-fsched-interblock  -fsched-spec
-fspeculatively-call-stored-functions
-fstore-merging
-fstrict-aliasing
-fthread-jumps
-ftree-builtin-call-dce
-ftree-loop-vectorize
-ftree-pre
-ftree-slp-vectorize
-ftree-switch-conversion  -ftree-tail-merge
-ftree-vrp
-fvect-cost-model=very-cheap
~~~

Téngase en cuenta la advertencia de `-fgcse` acerca de invocar `-O2` en programas que utilizan saltos goto calculados.

<!--
@opindex O3
-->

### -O3

<!--
@c Please keep the following list alphabetized!
-->

Optimiza todavía más. `-O3` activa todas las optimizaciones especificadas por `-O2` y también los siguientes indicadores:

~~~text
-fgcse-after-reload
-fipa-cp-clone
-floop-interchange
-floop-unroll-and-jam
-fpeel-loops
-fpredictive-commoning
-fsplit-loops
-fsplit-paths
-ftree-loop-distribution
-ftree-partial-pre
-funswitch-loops
-fvect-cost-model=dynamic
-fversion-loops-for-strides
~~~

<!--
@opindex O0
-->

### -O0

Reduce el tiempo de compilación y hace que la depuración produzca los resultados esperados. Es el valor predeterminado.

Con `-O0`, GCC deshabilita completamente la mayoría de las pasadas de optimización; no se ejecutan aunque se habiliten explícitamente en la línea de órdenes o aunque `-Q --help=optimizers` las enumere como habilitadas de manera predeterminada. Muchas optimizaciones de GCC dependen de pasadas de análisis o canonicalización de código habilitadas por `-O`, y no sería útil ejecutar pasadas individuales de optimización de forma aislada.

<!--
@opindex Os
-->

### -Os

Optimiza para reducir el tamaño. `-Os` habilita todas las optimizaciones de `-O2` excepto aquellas que suelen aumentar el tamaño del código:

~~~text
-falign-functions  -falign-jumps
-falign-labels  -falign-loops
-fprefetch-loop-arrays  -freorder-blocks-algorithm=stc
~~~

También habilita `-finline-functions`, hace que el compilador se ajuste al tamaño del código en lugar de a la velocidad de ejecución y realiza otras optimizaciones destinadas a reducir dicho tamaño.

<!--
@opindex Ofast
-->

### -Ofast

Prescinde del cumplimiento estricto de los estándares. `-Ofast` habilita todas las optimizaciones de `-O3`. También habilita optimizaciones que no son válidas para todos los programas conformes a los estándares. Activa `-ffast-math`, `-fallow-store-data-races` y la opción específica de Fortran `-fstack-arrays`, salvo que se especifique `-fmax-stack-var-size`, y `-fno-protect-parens`. Desactiva `-fsemantic-interposition`.

<!--
@opindex Og
-->

### -Og

Optimiza teniendo en cuenta la experiencia de depuración. `-Og` debería ser el nivel de optimización elegido para el ciclo habitual de edición, compilación y depuración, pues ofrece una combinación razonable de optimización, compilación rápida y experiencia de depuración, especialmente para código con un elevado coste de abstracción. A diferencia de `-O0`, habilita `-fvar-tracking-assignments` y `-fvar-tracking`, que gestionan mejor que `-O0` la información de depuración en el prólogo y epílogo de las funciones.

Al igual que `-O0`, `-Og` omite por completo varias pasadas de optimización, de modo que las opciones individuales que las controlan no tienen efecto. Por lo demás, `-Og` habilita todos los indicadores de optimización de `-O1` salvo aquellos que interfieren considerablemente en la depuración:

~~~text
-fbranch-count-reg  -fdelayed-branch
-fdse  -fif-conversion  -fif-conversion2
-finline-functions-called-once
-fmove-loop-invariants  -fmove-loop-stores  -fssa-phiopt
-ftree-bit-ccp  -ftree-dse  -ftree-pta  -ftree-sra
~~~

<!--
@opindex Oz
-->

### -Oz

Optimiza agresivamente para el tamaño en lugar de la velocidad. Esto puede aumentar el número de instrucciones ejecutadas si dichas instrucciones requieren menos bytes para codificarse. `-Oz` se comporta de manera similar a `-Os`, incluso al habilitar la mayoría de las optimizaciones de `-O2`.

<!-- @end table -->

Si se utilizan varias opciones `-O`, con o sin números de nivel, la última de ellas es la efectiva.

Las opciones de la forma `-fflag` especifican indicadores independientes de la máquina. La mayoría tienen formas positiva y negativa; la forma negativa de `-ffoo` es `-fno-foo`. En la tabla siguiente solo se enumera una de las formas, la que se utiliza habitualmente. Puede deducirse la otra forma eliminando o añadiendo `no-`.

Las opciones siguientes controlan optimizaciones específicas. Las activan las opciones `-O` o están relacionadas con otras activadas por ellas. Pueden utilizarse los siguientes indicadores en los raros casos en los que se desea un «ajuste fino» de las optimizaciones que se realizarán.

<!--
@table @gcctabopt
@opindex fno-defer-pop
@opindex fdefer-pop
-->

### -fno-defer-pop

En las máquinas que deben retirar de la pila los argumentos tras una llamada a función, retira siempre los argumentos en cuanto retorna cada función. En los niveles `-O1` y superiores, `-fdefer-pop` es el valor predeterminado; permite al compilador acumular argumentos en la pila de varias llamadas a funciones y retirarlos todos a la vez.

<!--
@opindex fforward-propagate
@opindex fno-forward-propagate
-->

### -fforward-propagate

Realiza una pasada de propagación hacia delante en RTL. La pasada intenta combinar dos instrucciones y comprueba si el resultado puede simplificarse. Si está activo el desenrollado de bucles, se realizan dos pasadas y la segunda se programa después del desenrollado.

Esta opción está habilitada de manera predeterminada en los niveles de optimización `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex favoid-store-forwarding
@opindex fno-avoid-store-forwarding
-->

### -favoid-store-forwarding / -fno-avoid-store-forwarding

Muchas CPU se detienen durante numerosos ciclos cuando una carga depende parcialmente de escrituras anteriores de menor tamaño. Esta pasada intenta detectar dichos casos y evitar la penalización cambiando el orden de la carga y la escritura y corrigiendo después el valor cargado.

Deshabilitada de manera predeterminada.

<!--
@opindex ffp-contract
-->

### -ffp-contract=style

`-ffp-contract=off` deshabilita la contracción de expresiones de coma flotante. `-ffp-contract=fast` habilita la contracción de expresiones de coma flotante, como la formación de operaciones fusionadas de multiplicación y suma, si el objetivo las admite de forma nativa. `-ffp-contract=on` habilita la contracción de expresiones de coma flotante si el estándar del lenguaje lo permite. Esto está implementado para C y C++, donde permite la contracción dentro de una expresión, pero no entre sentencias distintas.

El valor predeterminado es `-ffp-contract=off` para C en un modo conforme a estándares (`-std=c11` o similar), y `-ffp-contract=fast` en los demás casos.

<!--
@opindex ffp-int-builtin-inexact
@opindex fno-fp-int-builtin-inexact
-->

### -ffp-int-builtin-inexact

Permite que las funciones incorporadas `ceil`, `floor`, `round` y `trunc`, y sus variantes `float` y `long double`, generen código que produzca la excepción de coma flotante «inexacta» para argumentos no enteros. ISO C99 y C11 permiten que estas funciones produzcan la excepción «inexacta», pero ISO/IEC TS 18661-1:2014, las vinculaciones de C con IEEE 754-2008, tal como se integraron en ISO C23, no permiten que estas funciones lo hagan.

El valor predeterminado es `-fno-fp-int-builtin-inexact`, que impide producir la excepción, salvo que se seleccione C17 o un estándar C anterior. Esta opción no hace nada a menos que esté en vigor `-ftrapping-math`.

Aunque se utilice `-fno-fp-int-builtin-inexact`, si las funciones generan una llamada a una función de biblioteca, puede producirse la excepción «inexacta» si la implementación de la biblioteca no sigue TS 18661.

<!--
@opindex fomit-frame-pointer
@opindex fno-omit-frame-pointer
-->

### -fomit-frame-pointer

Omite el puntero de marco en las funciones que no lo necesitan. Esto evita las instrucciones para guardar, establecer y restaurar el puntero de marco; en muchos objetivos también deja disponible un registro adicional.

En algunos objetivos este indicador no tiene efecto porque la secuencia de llamada estándar utiliza siempre un puntero de marco, por lo que no puede omitirse.

Téngase en cuenta que `-fno-omit-frame-pointer` no garantiza que se utilice el puntero de marco en todas las funciones. Varios objetivos omiten siempre el puntero de marco en funciones hoja.

Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex foptimize-crc
@opindex fno-optimize-crc
-->

### -foptimize-crc

Detecta bucles que calculan CRC (realizando división larga polinómica) y los sustituye por una implementación más rápida. Detecta CRC de 8, 16, 32 y 64 bits, con un polinomio constante sin el bit 1 inicial, tanto para casos con orden de bits directo como invertido. Si el objetivo admite una instrucción CRC y el polinomio utilizado en el código fuente coincide con el de la instrucción CRC, genera dicha instrucción. En caso contrario, si el objetivo admite una instrucción de multiplicación sin acarreo, genera CRC utilizándola; de lo contrario, genera CRC basado en tablas.

Habilitada de manera predeterminada en `-O2` y superiores.

<!--
@opindex foptimize-sibling-calls
@opindex fno-optimize-sibling-calls
-->

### -foptimize-sibling-calls

Optimiza las llamadas a funciones hermanas y las llamadas recursivas de cola.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex foptimize-strlen
@opindex fno-optimize-strlen
-->

### -foptimize-strlen

Optimiza diversas funciones estándar de cadenas de C (por ejemplo, `strlen`, `strchr` o `strcpy`) y sus equivalentes de `_FORTIFY_SOURCE` convirtiéndolas en alternativas más rápidas.

Habilitada en los niveles `-O2` y `-O3`.

<!--
@opindex finline-atomics
@opindex fno-inline-atomics
-->

### -finline-atomics / -fno-inline-atomics

Expande en línea las operaciones `__atomic` cuando se dispone de una secuencia de instrucciones libre de bloqueos. Esta optimización está habilitada de manera predeterminada.

<!--
@opindex finline-stringops
@opindex fno-inline-stringops
-->

### -finline-stringops[=fn]

Expande en línea operaciones de memoria y cadenas (por ahora, solo `memset`), aunque la longitud sea variable o suficientemente grande como para requerir bucles. Es especialmente útil junto con `-ffreestanding` y `-fno-builtin`.

En algunas circunstancias permite al compilador generar código que aprovecha la alineación conocida y los múltiplos de longitud, pero incluso entonces puede ser menos eficiente que implementaciones optimizadas en tiempo de ejecución y aumentar tanto el tamaño del código que una implementación compartida, aunque menos eficaz, se ejecute más rápidamente gracias a un mejor aprovechamiento de las cachés de código. Esta opción está deshabilitada de manera predeterminada.

<!--
@opindex fno-inline
@opindex finline
-->

### -fno-inline

No expande ninguna función en línea salvo las marcadas con el atributo `always_inline`. Es el valor predeterminado cuando no se optimiza.

Se puede eximir a funciones individuales de la expansión en línea marcándolas con el atributo `noinline`.

<!--
@opindex finline-small-functions
@opindex fno-inline-small-functions
-->

### -finline-small-functions

Integra las funciones en sus llamadores cuando su cuerpo es menor que el código de llamada esperado (de modo que se reduce el tamaño total del programa). El compilador decide heurísticamente qué funciones son suficientemente sencillas para que merezca la pena integrarlas de este modo. Esta expansión en línea se aplica a todas las funciones, incluso a las no declaradas inline.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex findirect-inlining
@opindex fno-indirect-inlining
-->

### -findirect-inlining

Expande en línea también las llamadas indirectas que, gracias a expansiones anteriores, se descubre que son conocidas en tiempo de compilación. Esta opción solo tiene efecto cuando la propia expansión en línea está habilitada por `-finline-functions` o `-finline-small-functions`.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex finline-functions
@opindex fno-inline-functions
-->

### -finline-functions

Considera todas las funciones para la expansión en línea, aunque no estén declaradas inline. El compilador decide heurísticamente qué funciones merece la pena integrar de este modo.

Si se integran todas las llamadas a una función y esta se declara `static`, normalmente no se emite la función como código ensamblador por derecho propio.

Habilitada en los niveles `-O2`, `-O3` y `-Os`. También la habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex finline-functions-called-once
@opindex fno-inline-functions-called-once
-->

### -finline-functions-called-once

Considera todas las funciones `static` llamadas una sola vez para expandirlas en línea en su llamador, aunque no estén marcadas como `inline`. Si se integra una llamada a una función, no se emite la función como código ensamblador por derecho propio.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`, pero no en `-Og`.

<!--
@opindex fearly-inlining
@opindex fno-early-inlining
-->

### -fearly-inlining

Expande en línea anticipadamente las funciones marcadas con `always_inline` y aquellas cuyo cuerpo parece menor que el coste de la llamada, antes de realizar la instrumentación de `-fprofile-generate` y la pasada de expansión en línea propiamente dicha. Esto abarata considerablemente la generación de perfiles y suele acelerar la expansión en línea de programas que tienen largas cadenas de funciones envolventes anidadas.

Habilitada de manera predeterminada.

<!--
@opindex fipa-sra
@opindex fno-ipa-sra
-->

### -fipa-sra

Realiza sustitución escalar interprocedimental de agregados, eliminación de parámetros no utilizados y sustitución de parámetros pasados por referencia por parámetros pasados por valor.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex finline-limit
-->

### -finline-limit=n

De manera predeterminada, GCC limita el tamaño de las funciones que pueden expandirse en línea. Este indicador permite un control aproximado de dicho límite. *n* es el tamaño de las funciones que pueden expandirse en línea, expresado en número de pseudoinstrucciones.

La expansión en línea está controlada en realidad por varios parámetros internos, documentados en el manual GCC Internals, que normalmente no deben establecerse directamente.

**Nota:** puede que no exista ningún valor de `-finline-limit` que produzca el comportamiento predeterminado.

**Nota:** una pseudoinstrucción representa, en este contexto particular, una medida abstracta del tamaño de una función. En modo alguno representa un recuento de instrucciones ensamblador y, como tal, su significado exacto puede cambiar de una versión a otra.

<!--
@opindex fno-keep-inline-dllexport
@opindex fkeep-inline-dllexport
-->

### -fno-keep-inline-dllexport

Es una versión más detallada de `-fkeep-inline-functions` que solo se aplica a las funciones declaradas mediante el atributo o declspec `dllexport`. Véase «Atributos comunes».

<!--
@opindex fkeep-inline-functions
@opindex fno-keep-inline-functions
-->

### -fkeep-inline-functions

En C, emite en el archivo objeto las funciones `static` declaradas `inline`, aunque se hayan expandido en línea en todos sus llamadores. Esta opción no afecta a las funciones que utilizan la extensión `extern inline` de GNU C90. En C++, emite todas y cada una de las funciones inline en el archivo objeto.

<!--
@opindex fkeep-static-functions
@opindex fno-keep-static-functions
-->

### -fkeep-static-functions

Emite las funciones `static` en el archivo objeto, aunque nunca se utilicen.

<!--
@opindex fkeep-static-consts
@opindex fno-keep-static-consts
-->

### -fkeep-static-consts

Emite las variables declaradas `static const` cuando no está activada la optimización, aunque no se haga referencia a ellas.

GCC habilita esta opción de manera predeterminada. Si se desea obligar al compilador a comprobar si se hace referencia a una variable, independientemente de que esté activada la optimización, utilícese `-fno-keep-static-consts`.

<!--
@opindex fmerge-constants
@opindex fno-merge-constants
-->

### -fmerge-constants

Intenta fusionar constantes idénticas (constantes de cadena y de coma flotante) entre unidades de compilación.

Esta opción es el valor predeterminado para la compilación optimizada si el ensamblador y el enlazador la admiten. Utilícese `-fno-merge-constants` para inhibir este comportamiento.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex fmerge-all-constants
@opindex fno-merge-all-constants
-->

### -fmerge-all-constants

Intenta fusionar constantes idénticas y variables idénticas.

Esta opción implica `-fmerge-constants`. Además de lo contemplado por `-fmerge-constants`, considera, por ejemplo, incluso arrays inicializados constantes o variables constantes inicializadas de tipos enteros o de coma flotante. Lenguajes como C o C++ requieren que cada variable, incluidas las múltiples instancias de una misma variable en llamadas recursivas, tenga ubicaciones distintas, por lo que utilizar esta opción produce un comportamiento no conforme.

<!--
@opindex fmodulo-sched
@opindex fno-modulo-sched
-->

### -fmodulo-sched

Realiza planificación modular oscilante (swing modulo scheduling) inmediatamente antes de la primera pasada de planificación. Esta pasada examina los bucles más internos y reordena sus instrucciones solapando distintas iteraciones.

<!--
@opindex fmodulo-sched-allow-regmoves
@opindex fno-modulo-sched-allow-regmoves
-->

### -fmodulo-sched-allow-regmoves

Realiza una planificación modular basada en SMS más agresiva, permitiendo movimientos de registros. Al establecer este indicador se eliminan determinadas aristas de antidependencia, lo que desencadena la generación de movimientos de registros basados en el análisis de intervalos de vida. Esta opción solo es efectiva con `-fmodulo-sched` habilitada.

<!--
@opindex fno-branch-count-reg
@opindex fbranch-count-reg
-->

### -fno-branch-count-reg

Deshabilita la pasada de optimización que busca oportunidades de utilizar instrucciones de «decremento y salto» sobre un registro contador en lugar de secuencias de instrucciones que decrementan un registro, lo comparan con cero y después saltan en función del resultado. Esta opción solo tiene sentido en arquitecturas que admiten tales instrucciones, entre ellas x86, PowerPC, IA-64 y S/390. Téngase en cuenta que `-fno-branch-count-reg` no elimina del flujo de instrucciones generado las instrucciones de decremento y salto introducidas por otras pasadas de optimización.

El valor predeterminado es `-fbranch-count-reg` en `-O1` y superiores, excepto en `-Og`.

<!--
@opindex fno-function-cse
@opindex ffunction-cse
-->

### -fno-function-cse

No coloca direcciones de funciones en registros; hace que cada instrucción que llama a una función constante contenga explícitamente la dirección de la función.

Esta opción da lugar a código menos eficiente, pero ciertos trucos poco habituales que modifican la salida ensamblador pueden verse confundidos por las optimizaciones realizadas cuando no se utiliza esta opción.

El valor predeterminado es `-ffunction-cse`.

<!--
@opindex ffuse-ops-with-volatile-access
@opindex fno-fuse-ops-with-volatile-access
-->

### -ffuse-ops-with-volatile-access

Permite una optimización limitada de operaciones con acceso a memoria volatile cuando hacerlo no modifica la semántica descrita en «¿Cuándo se accede a un objeto volatile?» (Volatiles).

El valor predeterminado es `-ffuse-ops-with-volatile-access`.

<!--
@opindex fno-zero-initialized-in-bss
@opindex fzero-initialized-in-bss
-->

### -fno-zero-initialized-in-bss

Si el objetivo admite una sección BSS, GCC coloca de manera predeterminada en BSS las variables inicializadas a cero. Esto puede ahorrar espacio en el código resultante.

Esta opción desactiva dicho comportamiento porque algunos programas dependen explícitamente de que las variables se coloquen en la sección de datos; por ejemplo, para que el ejecutable resultante pueda encontrar el comienzo de esa sección y/o formular supuestos basados en ello.

El valor predeterminado es `-fzero-initialized-in-bss`, excepto en Ada.

<!--
@opindex fthread-jumps
@opindex fno-thread-jumps
-->

### -fthread-jumps

Realiza optimizaciones que comprueban si un salto lleva a una ubicación donde se encuentra otra comparación subsumida por la primera. Si es así, se redirige el primer salto al destino del segundo o a un punto inmediatamente posterior a este, dependiendo de si se sabe que la condición es verdadera o falsa.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex fsplit-wide-types
@opindex fno-split-wide-types
-->

### -fsplit-wide-types

Al utilizar un tipo que ocupa varios registros, como `long long` en un sistema de 32 bits, separa los registros y los asigna de manera independiente. Normalmente esto genera mejor código para esos tipos, pero puede dificultar la depuración.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex fsplit-wide-types-early
@opindex fno-split-wide-types-early
-->

### -fsplit-wide-types-early

Divide completamente los tipos anchos en una fase temprana, en lugar de hacerlo muy tarde. Esta opción no tiene efecto a menos que `-fsplit-wide-types` esté activada.

Es el valor predeterminado en algunos objetivos.

<!--
@opindex fcse-follow-jumps
@opindex fno-cse-follow-jumps
-->

### -fcse-follow-jumps

En la eliminación de subexpresiones comunes (CSE), examina a través de instrucciones de salto cuando el destino del salto no se alcanza por ninguna otra ruta. Por ejemplo, cuando CSE encuentra una sentencia `if` con una cláusula `else`, sigue el salto cuando la condición comprobada es falsa.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fcse-skip-blocks
-->

### -fcse-skip-blocks

Es similar a `-fcse-follow-jumps`, pero hace que CSE siga los saltos que omiten condicionalmente bloques. Cuando CSE encuentra una sentencia `if` sencilla sin cláusula else, `-fcse-skip-blocks` hace que siga el salto que evita el cuerpo de la sentencia `if`.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex frerun-cse-after-loop
@opindex fno-rerun-cse-after-loop
-->

### -frerun-cse-after-loop

Vuelve a ejecutar la eliminación de subexpresiones comunes después de realizar las optimizaciones de bucles.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fgcse
@opindex fno-gcse
-->

### -fgcse

Realiza una pasada de eliminación global de subexpresiones comunes. Esta pasada también realiza propagación global de constantes y copias.

**Nota:** al compilar un programa que utiliza saltos goto calculados, una extensión de GCC, puede obtenerse un mejor rendimiento en tiempo de ejecución si se deshabilita la pasada de eliminación global de subexpresiones comunes añadiendo `-fno-gcse` a la línea de órdenes.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fgcse-lm
@opindex fno-gcse-lm
-->

### -fgcse-lm

Cuando `-fgcse-lm` está habilitada, la eliminación global de subexpresiones comunes intenta desplazar las cargas que solo quedan invalidadas por escrituras sobre sí mismas. Esto permite transformar un bucle que contiene una secuencia de carga/escritura en una carga fuera del bucle y una copia/escritura dentro de él.

Habilitada de manera predeterminada cuando se habilita `-fgcse`.

<!--
@opindex fgcse-sm
@opindex fno-gcse-sm
-->

### -fgcse-sm

Cuando `-fgcse-sm` está habilitada, se ejecuta una pasada de desplazamiento de escrituras después de la eliminación global de subexpresiones comunes. Esta pasada intenta sacar escrituras de los bucles. Cuando se utiliza junto con `-fgcse-lm`, los bucles que contienen una secuencia de carga/escritura pueden transformarse en una carga antes del bucle y una escritura después.

No está habilitada en ningún nivel de optimización.

<!--
@opindex fgcse-las
@opindex fno-gcse-las
-->

### -fgcse-las

Cuando `-fgcse-las` está habilitada, la pasada de eliminación global de subexpresiones comunes elimina las cargas redundantes que siguen a escrituras en la misma ubicación de memoria (tanto redundancias parciales como completas).

No está habilitada en ningún nivel de optimización.

<!--
@opindex fgcse-after-reload
@opindex fno-gcse-after-reload
-->

### -fgcse-after-reload

Cuando `-fgcse-after-reload` está habilitada, se realiza una pasada de eliminación de cargas redundantes después de la recarga. El propósito de esta pasada es eliminar los derrames redundantes de registros.

Habilitada por `-O3`, `-fprofile-use` y `-fauto-profile`.

<!--
@opindex faggressive-loop-optimizations
@opindex fno-aggressive-loop-optimizations
-->

### -faggressive-loop-optimizations

Esta opción indica al optimizador de bucles que utilice las restricciones del lenguaje para deducir límites para el número de iteraciones de un bucle. Esto presupone que el código del bucle no incurre en comportamiento indefinido, por ejemplo causando desbordamientos de enteros con signo o accesos a arrays fuera de límites. Los límites del número de iteraciones de un bucle se utilizan para orientar el desenrollado, el pelado de bucles y las optimizaciones de las pruebas de salida de bucle.

Esta opción está habilitada de manera predeterminada.

<!--
@opindex funconstrained-commons
@opindex fno-unconstrained-commons
-->

### -funconstrained-commons

Esta opción indica al compilador que las variables declaradas en bloques comunes (por ejemplo, Fortran) pueden sustituirse posteriormente por otras con arrays finales más largos. Esto impide ciertas optimizaciones que dependen de conocer los límites del array.

<!--
@opindex fcrossjumping
@opindex fno-crossjumping
-->

### -fcrossjumping

Realiza una transformación de saltos cruzados (cross-jumping). Esta transformación unifica código equivalente y ahorra tamaño de código. El código resultante puede o no rendir mejor que sin esta transformación.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fauto-inc-dec
@opindex fno-auto-inc-dec
-->

### -fauto-inc-dec

Combina incrementos o decrementos de direcciones con accesos a memoria. Esta pasada se omite siempre en las arquitecturas que no disponen de instrucciones para admitirla. Habilitada de manera predeterminada en `-O1` y superiores en las arquitecturas que la admiten.

<!--
@opindex fdce
@opindex fno-dce
-->

### -fdce

Realiza eliminación de código muerto (DCE) en RTL. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fdse
@opindex fno-dse
-->

### -fdse

Realiza eliminación de escrituras muertas (DSE) en RTL. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fif-conversion
@opindex fno-if-conversion
-->

### -fif-conversion

Intenta transformar saltos condicionales en equivalentes sin saltos. Esto incluye el uso de instrucciones de movimiento condicional, mínimo, máximo, establecimiento de indicadores y valor absoluto, así como algunos trucos realizables mediante aritmética estándar. El uso de ejecución condicional en chips donde está disponible se controla mediante `-fif-conversion2`.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`, pero no con `-Og`.

<!--
@opindex fif-conversion2
@opindex fno-if-conversion2
-->

### -fif-conversion2

Utiliza ejecución condicional (cuando está disponible) para transformar saltos condicionales en equivalentes sin saltos.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`, pero no con `-Og`.

<!--
@opindex fdeclone-ctor-dtor
@opindex fno-declone-ctor-dtor
-->

### -fdeclone-ctor-dtor

La ABI de C++ requiere varios puntos de entrada para constructores y destructores: uno para un subobjeto base, otro para un objeto completo y otro para un destructor virtual que llama después a operator delete. Para una jerarquía con bases virtuales, las variantes de base y completa son clones, es decir, dos copias de la función. Con esta opción, las variantes de base y completa se transforman en thunks que llaman a una implementación común.

Habilitada por `-Os`.

<!--
@opindex fdelete-null-pointer-checks
@opindex fno-delete-null-pointer-checks
-->

### -fdelete-null-pointer-checks

Presupone que los programas no pueden desreferenciar punteros nulos de forma segura y que ningún elemento de código o datos reside en la dirección cero. Esta opción habilita optimizaciones sencillas de plegado de constantes en todos los niveles de optimización. Además, otras pasadas de optimización de GCC utilizan este indicador para controlar análisis globales de flujo de datos que eliminan comprobaciones inútiles de punteros nulos; estos análisis presuponen que un acceso a memoria a la dirección cero siempre provoca una excepción (trap), de modo que, si se comprueba un puntero después de haberlo desreferenciado, no puede ser nulo.

Téngase en cuenta, sin embargo, que en algunos entornos este supuesto no se cumple. Utilícese `-fno-delete-null-pointer-checks` para deshabilitar esta optimización en programas que dependen de ese comportamiento.

Esta opción está habilitada de manera predeterminada en la mayoría de los objetivos. En AVR y MSP430 está completamente deshabilitada.

Las pasadas que utilizan la información de flujo de datos se habilitan de manera independiente en distintos niveles de optimización.

<!--
@opindex fdevirtualize
@opindex fno-devirtualize
-->

### -fdevirtualize

Intenta convertir llamadas a funciones virtuales en llamadas directas. Esto se realiza tanto dentro de un procedimiento como de manera interprocedimental, como parte de la expansión en línea indirecta (`-findirect-inlining`) y de la propagación interprocedimental de constantes (`-fipa-cp`).

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fdevirtualize-speculatively
@opindex fno-devirtualize-speculatively
-->

### -fdevirtualize-speculatively

Intenta convertir llamadas a funciones virtuales en llamadas directas especulativas. Basándose en el análisis del grafo de herencia de tipos, determina para una llamada dada el conjunto de destinos probables. Si el conjunto es pequeño, preferiblemente de tamaño 1, transforma la llamada en una condición que decide entre llamadas directas e indirectas. Las llamadas especulativas permiten más optimizaciones, como la expansión en línea. Cuando parecen inútiles después de otras optimizaciones, vuelven a su forma original.

<!--
@opindex fdevirtualize-at-ltrans
@opindex fno-devirtualize-at-ltrans
-->

### -fdevirtualize-at-ltrans

Transmite información adicional necesaria para la desvirtualización agresiva cuando se ejecuta el optimizador en tiempo de enlace en modo de transformación local. Esta opción permite una mayor desvirtualización, pero aumenta considerablemente el tamaño de los datos transmitidos. Por este motivo está deshabilitada de manera predeterminada.

<!--
@opindex fexpensive-optimizations
@opindex fno-expensive-optimizations
-->

### -fexpensive-optimizations

Realiza varias optimizaciones menores que son relativamente costosas.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fext-dce
@opindex fno-ext-dce
-->

### -fext-dce / -fno-ext-dce

Realiza eliminación de código muerto en extensiones de cero y de signo, con análisis especial de flujo de datos.

<!--
@opindex free
@opindex fno-ree
-->

### -free

Intenta eliminar instrucciones de extensión redundantes. Esto es especialmente útil en la arquitectura x86-64, que extiende implícitamente con ceros los registros de 64 bits tras escribir en su mitad inferior de 32 bits.

Habilitada para Alpha, AArch64, LoongArch, PowerPC, RISC-V, SPARC, h83000 y x86 en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fno-lifetime-dse
@opindex flifetime-dse
-->

### -fno-lifetime-dse

En C++, el valor de un objeto solo se ve afectado por cambios dentro de su vida útil: cuando comienza el constructor, el objeto tiene un valor indeterminado, y todos los cambios realizados durante la vida del objeto quedan muertos cuando este se destruye. Normalmente la eliminación de escrituras muertas aprovecha esto; si el código depende de que el valor del almacenamiento del objeto persista más allá de la vida útil del objeto, puede utilizar este indicador para deshabilitar esta optimización. Para conservar las escrituras anteriores al comienzo del constructor (por ejemplo, porque su operator new pone a cero el almacenamiento del objeto), pero seguir tratando el objeto como muerto después del destructor, puede utilizar `-flifetime-dse=1`. El comportamiento predeterminado puede seleccionarse explícitamente con `-flifetime-dse=2`. `-flifetime-dse=0` equivale a `-fno-lifetime-dse`.

<!--
@opindex flive-range-shrinkage
@opindex fno-live-range-shrinkage
-->

### -flive-range-shrinkage

Intenta reducir la presión sobre los registros acortando sus intervalos de vida. Esto es útil para procesadores rápidos con conjuntos de registros pequeños o de tamaño moderado.

<!--
@opindex fira-algorithm
-->

### -fira-algorithm=algorithm

Utiliza el algoritmo de coloreado especificado para el asignador integrado de registros. El argumento *algorithm* puede ser `priority`, que especifica el coloreado por prioridades de Chow, o `CB`, que especifica el coloreado de Chaitin-Briggs. El coloreado de Chaitin-Briggs no está implementado para todas las arquitecturas, pero en los objetivos que lo admiten es el valor predeterminado porque genera mejor código.

<!--
@opindex fira-region
-->

### -fira-region=region

Utiliza las regiones especificadas para el asignador integrado de registros. El argumento *region* debe ser uno de los siguientes:

<!--
@table @samp
-->

#### all

Utiliza todos los bucles como regiones de asignación de registros. Esto puede ofrecer los mejores resultados en máquinas con un conjunto de registros pequeño y/o irregular.

#### mixed

Utiliza todos los bucles excepto aquellos con poca presión sobre los registros como regiones. Este valor suele dar los mejores resultados en la mayoría de los casos y para la mayoría de las arquitecturas, y está habilitado de manera predeterminada cuando se compila optimizando para velocidad (`-O`, `-O2`, …).

#### one

Utiliza todas las funciones como una única región. Esto suele dar lugar al menor tamaño de código, y está habilitado de manera predeterminada para `-Os` o `-O0`.

<!--
@end table
@opindex fira-hoist-pressure
@opindex fno-ira-hoist-pressure
-->

### -fira-hoist-pressure

Utiliza IRA para evaluar la presión sobre los registros en la pasada de elevación de código al decidir qué expresiones elevar. Esta opción suele dar lugar a código más pequeño, pero puede ralentizar el compilador.

Esta opción está habilitada en el nivel `-Os` para todos los objetivos.

<!--
@opindex fira-loop-pressure
@opindex fno-ira-loop-pressure
-->

### -fira-loop-pressure

Utiliza IRA para evaluar la presión sobre los registros en los bucles al decidir si desplazar invariantes de bucle. Esta opción suele generar código más rápido y pequeño en máquinas con bancos de registros grandes (>= 32 registros), pero puede ralentizar el compilador.

Esta opción está habilitada en el nivel `-O3` para algunos objetivos.

<!--
@opindex fno-ira-share-save-slots
@opindex fira-share-save-slots
-->

### -fno-ira-share-save-slots

Deshabilita la compartición de ranuras de pila utilizadas para guardar registros físicos utilizados por la llamada que permanecen vivos a través de una llamada. Cada registro físico obtiene una ranura de pila independiente y, como consecuencia, los marcos de pila de las funciones son mayores.

<!--
@opindex fno-ira-share-spill-slots
@opindex fira-share-spill-slots
-->

### -fno-ira-share-spill-slots

Deshabilita la compartición de ranuras de pila asignadas a pseudorregistros. Cada pseudorregistro al que no se asigna un registro físico obtiene una ranura de pila independiente y, como consecuencia, los marcos de pila de las funciones son mayores.

<!--
@opindex flra-remat
@opindex fno-lra-remat
-->

### -flra-remat

Habilita la rematerialización sensible al CFG en LRA. En lugar de cargar los valores de pseudorregistros derramados, LRA intenta rematerializar (recalcular) los valores si resulta rentable.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fdelayed-branch
@opindex fno-delayed-branch
-->

### -fdelayed-branch

Si la máquina objetivo lo admite, intenta reordenar instrucciones para aprovechar las ranuras de instrucciones disponibles después de instrucciones de salto retardado.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`, pero no en `-Og`.

<!--
@opindex fschedule-insns
@opindex fno-schedule-insns
-->

### -fschedule-insns

Si la máquina objetivo lo admite, intenta reordenar instrucciones para eliminar detenciones de ejecución debidas a la falta de disponibilidad de los datos requeridos. Esto ayuda a máquinas que tienen instrucciones lentas de coma flotante o de carga desde memoria al permitir emitir otras instrucciones hasta que se requiere el resultado de la carga o de la instrucción de coma flotante.

Convencionalmente habilitada en los niveles de optimización `-O2` y `-O3`. Sin embargo, muchos objetivos modifican este comportamiento. Por ejemplo, en x86 está deshabilitada en todos los niveles, mientras que en AArch64 solo está habilitada en `-O3`.

<!--
@opindex fschedule-insns2
@opindex fno-schedule-insns2
-->

### -fschedule-insns2

Similar a `-fschedule-insns`, pero solicita una pasada adicional de planificación de instrucciones después de realizar la asignación de registros. Esto es especialmente útil en máquinas con un número relativamente pequeño de registros y cuyas instrucciones de carga desde memoria tardan más de un ciclo.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fno-sched-interblock
@opindex fsched-interblock
-->

### -fno-sched-interblock

Deshabilita la planificación de instrucciones entre bloques básicos, que normalmente está habilitada cuando se planifica antes de la asignación de registros, es decir, con `-fschedule-insns` o en `-O2` o superior.

<!--
@opindex fno-sched-spec
@opindex fsched-spec
-->

### -fno-sched-spec

Deshabilita el desplazamiento especulativo de instrucciones que no son de carga, que normalmente está habilitado al planificar antes de la asignación de registros, es decir, con `-fschedule-insns` o en `-O2` o superior.

<!--
@opindex fsched-pressure
@opindex fno-sched-pressure
-->

### -fsched-pressure

Habilita la planificación de instrucciones sensible a la presión de registros antes de la asignación de registros. Esto solo tiene sentido cuando está habilitada la planificación anterior a la asignación de registros, es decir, con `-fschedule-insns` o en `-O2` o superior. El uso de esta opción puede mejorar el código generado y disminuir su tamaño al impedir que la presión de registros supere el número de registros físicos disponibles y se produzcan los consiguientes derrames durante la asignación de registros.

<!--
@opindex fsched-spec-load
@opindex fno-sched-spec-load
-->

### -fsched-spec-load

Permite el desplazamiento especulativo de algunas instrucciones de carga. Esto solo tiene sentido al planificar antes de la asignación de registros, es decir, con `-fschedule-insns` o en `-O2` o superior.

<!--
@opindex fsched-spec-load-dangerous
@opindex fno-sched-spec-load-dangerous
-->

### -fsched-spec-load-dangerous

Permite el desplazamiento especulativo de un mayor número de instrucciones de carga. Esto solo tiene sentido al planificar antes de la asignación de registros, es decir, con `-fschedule-insns` o en `-O2` o superior.

<!--
@opindex fsched-stalled-insns
@opindex fno-sched-stalled-insns
-->

### -fsched-stalled-insns / -fsched-stalled-insns=n

Define cuántas instrucciones (si las hay) pueden trasladarse prematuramente de la cola de instrucciones detenidas a la lista de instrucciones listas durante la segunda pasada de planificación. `-fno-sched-stalled-insns` significa que ninguna instrucción se traslada prematuramente; `-fsched-stalled-insns=0` significa que no hay límite para el número de instrucciones encoladas que pueden trasladarse prematuramente. `-fsched-stalled-insns` sin un valor equivale a `-fsched-stalled-insns=1`.

<!--
@opindex fsched-stalled-insns-dep
@opindex fno-sched-stalled-insns-dep
-->

### -fsched-stalled-insns-dep / -fsched-stalled-insns-dep=n

Define cuántos grupos de instrucciones (ciclos) se examinan en busca de una dependencia respecto de una instrucción detenida que sea candidata a retirarse prematuramente de la cola de instrucciones detenidas. Esto solo tiene efecto durante la segunda pasada de planificación y únicamente si se utiliza `-fsched-stalled-insns`. `-fno-sched-stalled-insns-dep` equivale a `-fsched-stalled-insns-dep=0`. `-fsched-stalled-insns-dep` sin un valor equivale a `-fsched-stalled-insns-dep=1`.

<!--
@opindex fsched2-use-superblocks
@opindex fno-sched2-use-superblocks
-->

### -fsched2-use-superblocks

Al planificar después de la asignación de registros, utiliza la planificación por superbloques. Esto permite el desplazamiento a través de los límites de los bloques básicos, lo que da lugar a planificaciones más rápidas. Esta opción es experimental, pues no todas las descripciones de máquinas utilizadas por GCC modelan la CPU con suficiente fidelidad para evitar resultados poco fiables del algoritmo.

Esto solo tiene sentido al planificar después de la asignación de registros, es decir, con `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fsched-group-heuristic
@opindex fno-sched-group-heuristic
-->

### -fsched-group-heuristic

Habilita la heurística de grupos en el planificador. Esta heurística favorece la instrucción que pertenece a un grupo de planificación. Está habilitada de manera predeterminada cuando se habilita la planificación, es decir, con `-fschedule-insns` o `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fsched-critical-path-heuristic
@opindex fno-sched-critical-path-heuristic
-->

### -fsched-critical-path-heuristic

Habilita la heurística de la ruta crítica en el planificador. Esta heurística favorece las instrucciones de la ruta crítica. Está habilitada de manera predeterminada cuando se habilita la planificación, es decir, con `-fschedule-insns` o `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fsched-spec-insn-heuristic
@opindex fno-sched-spec-insn-heuristic
-->

### -fsched-spec-insn-heuristic

Habilita la heurística de instrucciones especulativas en el planificador. Esta heurística favorece las instrucciones especulativas cuyas dependencias son más débiles. Está habilitada de manera predeterminada cuando se habilita la planificación, es decir, con `-fschedule-insns` o `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fsched-rank-heuristic
@opindex fno-sched-rank-heuristic
-->

### -fsched-rank-heuristic

Habilita la heurística de rango en el planificador. Esta heurística favorece la instrucción perteneciente a un bloque básico de mayor tamaño o frecuencia. Está habilitada de manera predeterminada cuando se habilita la planificación, es decir, con `-fschedule-insns` o `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fsched-last-insn-heuristic
@opindex fno-sched-last-insn-heuristic
-->

### -fsched-last-insn-heuristic

Habilita la heurística de la última instrucción en el planificador. Esta heurística favorece la instrucción que depende menos de la última instrucción planificada. Está habilitada de manera predeterminada cuando se habilita la planificación, es decir, con `-fschedule-insns` o `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fsched-dep-count-heuristic
@opindex fno-sched-dep-count-heuristic
-->

### -fsched-dep-count-heuristic

Habilita la heurística del número de dependientes en el planificador. Esta heurística favorece la instrucción de la que dependen más instrucciones. Está habilitada de manera predeterminada cuando se habilita la planificación, es decir, con `-fschedule-insns` o `-fschedule-insns2` o en `-O2` o superior.

<!--
@opindex fspeculatively-call-stored-functions
@opindex fno-speculatively-call-stored-functions
-->

### -fspeculatively-call-stored-functions

Intenta convertir llamadas indirectas mediante punteros a funciones cargados desde un campo de una estructura cuando todas las escrituras visibles en ese campo almacenan un único candidato. Al hacerlo, convierte la llamada en una condición que decide entre la llamada directa y la indirecta original. Estas llamadas especulativas suelen permitir más optimizaciones, como la expansión en línea. Cuando parecen inútiles tras otras optimizaciones, vuelven a convertirse a su forma original.

<!--
@opindex freschedule-modulo-scheduled-loops
@opindex fno-reschedule-modulo-scheduled-loops
-->

### -freschedule-modulo-scheduled-loops

La planificación modular se realiza antes de la planificación tradicional. Si un bucle se planifica modularmente, las pasadas posteriores de planificación pueden cambiar su planificación. Utilícese esta opción para controlar ese comportamiento.

<!--
@opindex fselective-scheduling
@opindex fno-selective-scheduling
-->

### -fselective-scheduling

Planifica instrucciones mediante el algoritmo de planificación selectiva. La planificación selectiva se ejecuta en lugar de la primera pasada del planificador.

<!--
@opindex fselective-scheduling2
@opindex fno-selective-scheduling2
-->

### -fselective-scheduling2

Planifica instrucciones mediante el algoritmo de planificación selectiva. La planificación selectiva se ejecuta en lugar de la segunda pasada del planificador.

<!--
@opindex fsel-sched-pipelining
@opindex fno-sel-sched-pipelining
-->

### -fsel-sched-pipelining

Habilita la segmentación por software de los bucles más internos durante la planificación selectiva. Esta opción no tiene efecto a menos que esté activada una de las opciones `-fselective-scheduling` o `-fselective-scheduling2`.

<!--
@opindex fsel-sched-pipelining-outer-loops
@opindex fno-sel-sched-pipelining-outer-loops
-->

### -fsel-sched-pipelining-outer-loops

Al aplicar segmentación a los bucles durante la planificación selectiva, también segmenta los bucles externos. Esta opción no tiene efecto a menos que esté activada `-fsel-sched-pipelining`.

<!--
@opindex fsemantic-interposition
@opindex fno-semantic-interposition
-->

### -fsemantic-interposition

Algunos formatos de objetos, como ELF, permiten la interposición de símbolos por parte del enlazador dinámico. Esto significa que, para los símbolos exportados desde el DSO, el compilador no puede realizar propagación interprocedimental, expansión en línea y otras optimizaciones, ante la posibilidad de que la función o variable en cuestión cambie. Aunque esta característica es útil, por ejemplo, para sustituir funciones de asignación de memoria por una implementación de depuración, resulta costosa en términos de calidad del código.

Con `-fno-semantic-interposition`, el compilador presupone que, si se produce interposición de funciones, la función sustituta tendrá exactamente la misma semántica (y los mismos efectos secundarios). Del mismo modo, si se produce interposición de variables, el constructor de la variable será el mismo. El indicador no tiene efecto en funciones declaradas explícitamente inline (en las que nunca se permite que la interposición cambie la semántica) ni en símbolos declarados explícitamente débiles.

<!--
@opindex fshrink-wrap
@opindex fno-shrink-wrap
-->

### -fshrink-wrap

Emite los prólogos de las funciones únicamente antes de las partes de la función que los necesitan, en lugar de al comienzo de la función. Este indicador está habilitado de manera predeterminada en `-O` y superiores.

<!--
@opindex fshrink-wrap-separate
@opindex fno-shrink-wrap-separate
-->

### -fshrink-wrap-separate

Aplica shrink-wrapping por separado a distintas partes del prólogo y del epílogo, de modo que esas partes solo se ejecuten cuando sean necesarias. Esta opción está activada de manera predeterminada, pero no tiene efecto a menos que también esté activada `-fshrink-wrap` y el objetivo la admita.

<!--
@opindex fcaller-saves
@opindex fno-caller-saves
-->

### -fcaller-saves

Habilita la asignación de valores a registros cuyo contenido queda destruido por llamadas a funciones, emitiendo instrucciones adicionales para guardar y restaurar los registros en torno a dichas llamadas. Esta asignación solo se realiza cuando parece producir mejor código.

Esta opción está siempre habilitada de manera predeterminada en determinadas máquinas, normalmente aquellas que no disponen de registros preservados por las llamadas que puedan utilizarse en su lugar.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fcombine-stack-adjustments
@opindex fno-combine-stack-adjustments
-->

### -fcombine-stack-adjustments

Realiza un seguimiento de los ajustes de pila (inserciones y extracciones, pushes y pops) y de las referencias a memoria de pila, e intenta encontrar formas de combinarlos.

Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-ra
@opindex fno-ipa-ra
-->

### -fipa-ra

Utiliza registros salvados por el llamador para la asignación si ninguna función llamada utiliza esos registros. En ese caso no es necesario guardarlos y restaurarlos en torno a las llamadas. Esto solo es posible si las funciones llamadas forman parte de la misma unidad de compilación que la función actual y se compilan antes que ella.

Habilitada en los niveles `-O2`, `-O3` y `-Os`; sin embargo, la opción se deshabilita si el código generado va a instrumentarse para la generación de perfiles (`-p` o `-pg`) o si no se puede conocer con exactitud el uso de registros de la función llamada (esto sucede en objetivos que no exponen prólogos y epílogos en RTL).

<!--
@opindex fconserve-stack
@opindex fno-conserve-stack
-->

### -fconserve-stack

Intenta minimizar el uso de la pila. El compilador intenta utilizar menos espacio de pila, aunque ello ralentice el programa. Esta opción implica establecer el parámetro `large-stack-frame` en 100 y el parámetro `large-stack-frame-growth` en 400.

<!--
@opindex ftree-reassoc
@opindex fno-tree-reassoc
-->

### -ftree-reassoc

Realiza reasociación sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex fcode-hoisting
@opindex fno-code-hoisting
-->

### -fcode-hoisting

Realiza elevación de código. La elevación de código intenta adelantar tanto como sea posible la evaluación de expresiones ejecutadas en todas las rutas hacia la salida de una función. Esto resulta especialmente útil como optimización del tamaño del código, pero a menudo también ayuda a su velocidad. Este indicador está habilitado de manera predeterminada en `-O2` y superiores.

<!--
@opindex ftree-pre
@opindex fno-tree-pre
-->

### -ftree-pre

Realiza eliminación de redundancias parciales (PRE) sobre árboles. Este indicador está habilitado de manera predeterminada en `-O2` y `-O3`.

<!--
@opindex ftree-partial-pre
@opindex fno-tree-partial-pre
-->

### -ftree-partial-pre

Hace más agresiva la eliminación de redundancias parciales (PRE). Este indicador está habilitado de manera predeterminada en `-O3`.

<!--
@opindex ftree-forwprop
@opindex fno-tree-forwprop
-->

### -ftree-forwprop

Realiza propagación hacia delante sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-fre
@opindex fno-tree-fre
-->

### -ftree-fre

Realiza eliminación de redundancias completas (FRE) sobre árboles. La diferencia entre FRE y PRE es que FRE solo considera expresiones que se calculan en todas las rutas que conducen al cálculo redundante. Este análisis es más rápido que PRE, aunque descubre menos redundancias. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-phiprop
@opindex fno-tree-phiprop
-->

### -ftree-phiprop

Realiza elevación de cargas desde punteros condicionales sobre árboles. Esta pasada está habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fhoist-adjacent-loads
@opindex fno-hoist-adjacent-loads
-->

### -fhoist-adjacent-loads

Eleva especulativamente cargas de ambas ramas de un if-then-else si las cargas proceden de ubicaciones adyacentes de la misma estructura y la arquitectura objetivo dispone de una instrucción de movimiento condicional. Este indicador está habilitado de manera predeterminada en `-O2` y superiores.

<!--
@opindex ftree-copy-prop
@opindex fno-tree-copy-prop
-->

### -ftree-copy-prop

Realiza propagación de copias sobre árboles. Esta pasada elimina operaciones de copia innecesarias. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-pure-const
@opindex fno-ipa-pure-const
-->

### -fipa-pure-const

Descubre qué funciones son puras o constantes. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-reference
@opindex fno-ipa-reference
-->

### -fipa-reference

Descubre qué variables estáticas no escapan de la unidad de compilación. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-reference-addressable
@opindex fno-ipa-reference-addressable
-->

### -fipa-reference-addressable

Descubre variables estáticas de solo lectura, de solo escritura y no direccionables. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-reorder-for-locality
@opindex fno-ipa-reorder-for-locality
-->

### -fipa-reorder-for-locality

Agrupa cadenas de llamadas próximas entre sí en la disposición binaria para mejorar la localidad del código y minimizar las distancias de salto entre funciones llamadas frecuentemente. A diferencia de `-freorder-functions`, esta pasada considera las cadenas de llamadas entre funciones y las agrupa, en lugar de agrupar todas las funciones calientes, normales, frías o nunca ejecutadas en secciones separadas. A diferencia de `-fprofile-reorder-functions`, pretende mejorar la localidad del código durante toda la ejecución del programa, en lugar de centrarse en su arranque. Esta opción es incompatible con una opción explícita `-flto-partition=`, puesto que impone un esquema de partición personalizado.

Si se utiliza esta opción, se recomienda utilizar también realimentación de perfiles, pero, por lo demás, esta opción no está habilitada de manera predeterminada.

<!--
@opindex fipa-stack-alignment
@opindex fno-ipa-stack-alignment
-->

### -fipa-stack-alignment

Reduce la alineación de pila en los puntos de llamada si es posible. Habilitada de manera predeterminada.

<!--
@opindex fipa-pta
@opindex fno-ipa-pta
-->

### -fipa-pta

Realiza análisis interprocedimental de punteros y análisis interprocedimental de modificación y referencia. Esta opción puede provocar un consumo excesivo de memoria y tiempo de compilación en unidades de compilación grandes. No está habilitada de manera predeterminada en ningún nivel de optimización.

<!--
@opindex fipa-profile
@opindex fno-ipa-profile
-->

### -fipa-profile

Realiza propagación interprocedimental de perfiles. Las funciones llamadas únicamente desde funciones frías se marcan como frías. También se identifican funciones ejecutadas una sola vez (como `cold`, `noreturn`, constructores o destructores estáticos). Las funciones frías y las partes sin bucles de las funciones ejecutadas una sola vez se optimizan entonces para tamaño. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-modref
@opindex fno-ipa-modref
-->

### -fipa-modref

Realiza análisis interprocedimental mod/ref. Esta optimización analiza los efectos secundarios de las funciones (ubicaciones de memoria modificadas o referenciadas) y permite una mejor optimización a través del límite de llamada a función. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex fipa-cp
@opindex fno-ipa-cp
-->

### -fipa-cp

Realiza propagación interprocedimental de constantes. Esta optimización analiza el programa para determinar cuándo los valores pasados a funciones son constantes y optimiza en consecuencia. Esta optimización puede aumentar sustancialmente el rendimiento si la aplicación pasa constantes a las funciones. Este indicador está habilitado de manera predeterminada en `-O2`, `-Os` y `-O3`. También lo habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fipa-cp-clone
@opindex fno-ipa-cp-clone
-->

### -fipa-cp-clone

Realiza clonación de funciones para reforzar la propagación interprocedimental de constantes. Cuando está habilitada, la propagación interprocedimental de constantes clona funciones cuando una función visible externamente puede ser llamada con argumentos constantes. Puesto que esta optimización puede crear múltiples copias de funciones, puede aumentar significativamente el tamaño del código. Este indicador está habilitado de manera predeterminada en `-O3`. También lo habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fipa-bit-cp
@opindex fno-ipa-bit-cp
-->

### -fipa-bit-cp

Cuando está habilitada, realiza propagación interprocedimental de constantes bit a bit. Este indicador está habilitado de manera predeterminada en `-O2` y mediante `-fprofile-use` y `-fauto-profile`. Requiere que esté habilitada `-fipa-cp`.

<!--
@opindex fipa-vrp
@opindex fno-ipa-vrp
-->

### -fipa-vrp

Cuando está habilitada, realiza propagación interprocedimental de rangos de valores. Este indicador está habilitado de manera predeterminada en `-O2`. Requiere que esté habilitada `-fipa-cp`.

<!--
@opindex fipa-icf
@opindex fipa-icf-functions
@opindex fipa-icf-variables
@opindex fno-ipa-icf
@opindex fno-ipa-icf-functions
@opindex fno-ipa-icf-variables
-->

### -fipa-icf-functions / -fipa-icf-variables / -fipa-icf

Realiza plegado de código idéntico (Identical Code Folding) para funciones (`-fipa-icf-functions`), variables de solo lectura (`-fipa-icf-variables`) o ambas (`-fipa-icf`).

La optimización reduce el tamaño del código y puede perturbar las trazas de desenrollado de pila al sustituir una función por una equivalente con un nombre distinto. La optimización funciona de manera más efectiva con la optimización en tiempo de enlace habilitada.

Aunque el comportamiento es similar a la optimización ICF del enlazador Gold, ICF de GCC funciona en niveles distintos y, por tanto, las optimizaciones no son iguales: hay equivalencias que solo encuentra GCC y equivalencias que solo encuentra Gold.

`-fipa-icf` está habilitada de manera predeterminada en `-O2` y `-Os`.

<!--
@opindex flate-combine-instructions
@opindex fno-late-combine-instructions
-->

### -flate-combine-instructions

Habilita dos pasadas de combinación de instrucciones que se ejecutan relativamente tarde en el proceso de compilación. Una de las pasadas se ejecuta antes de la asignación de registros y la otra después. El objetivo principal de las pasadas es sustituir las definiciones en todos sus usos.

La mayoría de los objetivos habilitan este indicador de manera predeterminada en `-O2` y `-Os`.

<!--
@opindex flive-patching
-->

### -flive-patching=level

Controla las optimizaciones de GCC para producir una salida adecuada para la aplicación de parches en vivo.

Si la optimización del compilador utiliza el cuerpo de una función o información extraída de su cuerpo para optimizar o cambiar otra función, esta última se denomina función afectada por la primera. Si se parchea una función, también deberían parchearse sus funciones afectadas.

Las funciones afectadas están determinadas por las optimizaciones interprocedimentales del compilador. Por ejemplo, un llamador resulta afectado al expandir una función en línea en su llamador, al clonar una función y cambiar su llamador para que invoque el nuevo clon, o al extraer información sobre la pureza o constancia de una función para optimizar sus llamadores directos o indirectos, etc.

Normalmente, cuantas más optimizaciones IPA se habilitan, mayor es el número de funciones afectadas por cada función. Para controlar el número de funciones afectadas y calcular más fácilmente su lista, las optimizaciones IPA pueden habilitarse parcialmente en dos niveles diferentes.

El argumento *level* debe ser uno de los siguientes:

<!--
@table @samp
-->

#### inline-clone

Habilita únicamente las optimizaciones de expansión en línea y clonación, lo que incluye expansión en línea, clonación, sustitución escalar interprocedimental de agregados y expansión parcial en línea. Como resultado, al parchear una función, todos sus llamadores y los llamadores de sus clones resultan afectados y, por tanto, también deben parchearse.

`-flive-patching=inline-clone` deshabilita los siguientes indicadores de optimización:

~~~text
-fwhole-program  -fipa-pta  -fipa-reference  -fipa-ra
-fipa-icf  -fipa-icf-functions  -fipa-icf-variables
-fipa-bit-cp  -fipa-vrp  -fipa-pure-const
-fipa-reference-addressable
-fipa-stack-alignment -fipa-modref
~~~

#### inline-only-static

Habilita únicamente la expansión en línea de funciones estáticas. Como resultado, al parchear una función estática, todos sus llamadores resultan afectados y, por tanto, también deben parchearse.

Además de todos los indicadores que deshabilita `-flive-patching=inline-clone`, `-flive-patching=inline-only-static` deshabilita los siguientes indicadores de optimización adicionales:

~~~text
-fipa-cp-clone  -fipa-sra  -fpartial-inlining  -fipa-cp
~~~

<!-- @end table -->

Cuando se especifica `-flive-patching` sin ningún valor, el valor predeterminado es *inline-clone*.

Este indicador está deshabilitado de manera predeterminada.

Téngase en cuenta que `-flive-patching` no se admite con la optimización en tiempo de enlace (`-flto`).

<!--
@opindex fisolate-erroneous-paths-dereference
@opindex fno-isolate-erroneous-paths-dereference
-->

### -fisolate-erroneous-paths-dereference

Detecta rutas que desencadenan comportamiento erróneo o indefinido debido a la desreferenciación de un puntero nulo (con `-fdelete-null-pointer-checks` habilitada) o a una división por cero. Aísla esas rutas del flujo de control principal y convierte la sentencia con comportamiento erróneo o indefinido en una trampa (trap). Este indicador está habilitado de manera predeterminada en `-O2` y superiores.

<!--
@opindex fisolate-erroneous-paths-attribute
@opindex fno-isolate-erroneous-paths-attribute
-->

### -fisolate-erroneous-paths-attribute

Detecta rutas que desencadenan comportamiento erróneo o indefinido debido al uso de un valor nulo de una manera prohibida por un atributo `returns_nonnull` o `nonnull`. Aísla esas rutas del flujo de control principal y convierte la sentencia con comportamiento erróneo o indefinido en una trampa. Actualmente no está habilitada, pero podría habilitarse mediante `-O2` en el futuro.

<!--
@opindex ftree-sink
@opindex fno-tree-sink
-->

### -ftree-sink

Realiza desplazamiento de escrituras hacia delante sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-bit-ccp
@opindex fno-tree-bit-ccp
-->

### -ftree-bit-ccp

Realiza propagación condicional dispersa de constantes bit a bit sobre árboles y propaga información sobre alineación de punteros. Esta pasada solo opera sobre variables escalares locales y está habilitada de manera predeterminada en `-O1` y superiores, excepto en `-Og`. Requiere que esté habilitada `-ftree-ccp`.

<!--
@opindex ftree-ccp
@opindex fno-tree-ccp
-->

### -ftree-ccp

Realiza propagación condicional dispersa de constantes (CCP) sobre árboles. Esta pasada solo opera sobre variables escalares locales y está habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fssa-backprop
@opindex fno-ssa-backprop
-->

### -fssa-backprop

Propaga información sobre los usos de un valor hacia atrás por la cadena de definiciones para simplificar dichas definiciones. Por ejemplo, esta pasada elimina operaciones de signo si el signo de un valor nunca importa. El indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex fssa-phiopt
@opindex fno-ssa-phiopt
-->

### -fssa-phiopt

Realiza búsqueda de patrones en nodos PHI de SSA para optimizar código condicional. Esta pasada está habilitada de manera predeterminada en `-O1` y superiores, excepto en `-Og`.

<!--
@opindex ftree-switch-conversion
@opindex fno-tree-switch-conversion
-->

### -ftree-switch-conversion

Realiza la conversión de inicializaciones simples en un switch a inicializaciones a partir de un array escalar. Este indicador está habilitado de manera predeterminada en `-O2` y superiores.

<!--
@opindex ftree-tail-merge
@opindex fno-tree-tail-merge
-->

### -ftree-tail-merge

Busca secuencias de código idénticas. Cuando las encuentra, sustituye una por un salto a la otra. Esta optimización se conoce como fusión de colas (tail merging) o saltos cruzados (cross jumping). Este indicador está habilitado de manera predeterminada en `-O2` y superiores. El tiempo de compilación de esta pasada puede limitarse mediante los parámetros `max-tail-merge-comparisons` y `max-tail-merge-iterations`.

<!--
@opindex ftree-cselim
@opindex fno-tree-cselim
-->

### -ftree-cselim

Realiza eliminación de escrituras condicionales sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores en los objetivos que disponen de instrucciones de movimiento condicional.

<!--
@opindex ftree-dce
@opindex fno-tree-dce
-->

### -ftree-dce

Realiza eliminación de código muerto (DCE) sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-builtin-call-dce
@opindex fno-tree-builtin-call-dce
-->

### -ftree-builtin-call-dce

Realiza eliminación condicional de código muerto (DCE) para llamadas a funciones incorporadas que pueden establecer `errno` pero que, por lo demás, carecen de efectos secundarios. Este indicador está habilitado de manera predeterminada en `-O2` y superiores si no se especifica también `-Os`.

<!--
@opindex ffinite-loops
@opindex fno-finite-loops
-->

### -ffinite-loops

Presupone que un bucle con salida acabará tomando esa salida y no continuará indefinidamente. Esto permite al compilador eliminar bucles que por lo demás carecen de efectos secundarios, sin considerar como tal un eventual bucle sin fin.

Esta opción está habilitada de manera predeterminada en `-O2` para C++ con `-std=c++11` o superior.

<!--
@opindex ftree-dominator-opts
@opindex fno-tree-dominator-opts
-->

### -ftree-dominator-opts

Realiza diversas simplificaciones escalares sencillas (propagación de constantes y copias, eliminación de redundancias, propagación de rangos y simplificación de expresiones) basadas en un recorrido del árbol de dominadores. También realiza encadenamiento de saltos (jump threading) para reducir los saltos a otros saltos. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-dse
@opindex fno-tree-dse
-->

### -ftree-dse

Realiza eliminación de escrituras muertas (DSE) sobre árboles. Una escritura muerta es una escritura en una ubicación de memoria que posteriormente queda sobrescrita por otra escritura sin ninguna carga intermedia. En este caso puede eliminarse la escritura anterior. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-ch
@opindex fno-tree-ch
-->

### -ftree-ch

Realiza copia de cabeceras de bucles sobre árboles. Esto resulta beneficioso, ya que aumenta la eficacia de las optimizaciones de desplazamiento de código. También ahorra un salto. Este indicador está habilitado de manera predeterminada en `-O1` y superiores. No está habilitado para `-Os`, ya que normalmente aumenta el tamaño del código.

<!--
@opindex ftree-loop-optimize
@opindex fno-tree-loop-optimize
-->

### -ftree-loop-optimize

Realiza optimizaciones de bucles sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-loop-linear
@opindex fno-tree-loop-linear
@opindex floop-strip-mine
@opindex fno-loop-strip-mine
@opindex floop-block
@opindex fno-loop-block
-->

### -ftree-loop-linear / -floop-strip-mine / -floop-block

Realiza optimizaciones de nidos de bucles. Equivale a `-floop-nest-optimize`. Para utilizar esta transformación de código, GCC debe estar configurado con `--with-isl` para habilitar la infraestructura de transformación de bucles Graphite.

<!--
@opindex fgraphite-identity
@opindex fno-graphite-identity
-->

### -fgraphite-identity

Habilita la transformación identidad de Graphite. Para cada SCoP generamos la representación poliédrica y la transformamos de nuevo a GIMPLE. Mediante `-fgraphite-identity` podemos comprobar los costes o beneficios de la transformación GIMPLE -> GRAPHITE -> GIMPLE. El generador de código isl también realiza algunas optimizaciones mínimas, como la división de índices y la eliminación de código muerto en los bucles.

<!--
@opindex floop-nest-optimize
@opindex fno-loop-nest-optimize
-->

### -floop-nest-optimize

Habilita el optimizador de nidos de bucles basado en isl. Se trata de un optimizador genérico de nidos de bucles basado en los algoritmos de optimización Pluto. Calcula una estructura de bucles optimizada para la localidad de los datos y el paralelismo. Esta opción es experimental.

<!--
@opindex floop-parallelize-all
@opindex fno-loop-parallelize-all
-->

### -floop-parallelize-all

Utiliza el análisis de dependencias de datos de Graphite para identificar los bucles que pueden paralelizarse. Paraleliza todos los bucles para los que el análisis pueda determinar que no contienen dependencias transportadas entre iteraciones, sin comprobar si resulta rentable paralelizarlos.

<!--
@opindex ftree-coalesce-vars
@opindex fno-tree-coalesce-vars
-->

### -ftree-coalesce-vars

Al transformar el programa para salir de la representación SSA, intenta reducir las copias fusionando versiones de distintas variables definidas por el usuario, en lugar de únicamente temporales del compilador. Esto puede limitar gravemente la capacidad de depurar un programa optimizado compilado con `-fno-var-tracking-assignments`. En su forma negativa, este indicador impide la fusión SSA de variables del usuario. Esta opción está habilitada de manera predeterminada si está habilitada la optimización; en caso contrario, tiene muy poco efecto.

<!--
@opindex ftree-loop-if-convert
@opindex fno-tree-loop-if-convert
-->

### -ftree-loop-if-convert

Intenta transformar saltos condicionales en los bucles más internos en equivalentes sin saltos. La intención es eliminar el flujo de control de los bucles más internos para mejorar la capacidad de la pasada de vectorización de manejar esos bucles. Está habilitada de manera predeterminada si está habilitada la vectorización.

<!--
@opindex ftree-loop-distribution
@opindex fno-tree-loop-distribution
-->

### -ftree-loop-distribution

Realiza distribución de bucles. Este indicador puede mejorar el rendimiento de la caché en cuerpos de bucles grandes y permitir otras optimizaciones de bucles, como la paralelización o la vectorización. Por ejemplo, el bucle

~~~fortran
DO I = 1, N
  A(I) = B(I) + C
  D(I) = E(I) * F
ENDDO
~~~

se transforma en

~~~fortran
DO I = 1, N
   A(I) = B(I) + C
ENDDO
DO I = 1, N
   D(I) = E(I) * F
ENDDO
~~~

Este indicador está habilitado de manera predeterminada en `-O3`. También lo habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex ftree-loop-distribute-patterns
@opindex fno-tree-loop-distribute-patterns
-->

### -ftree-loop-distribute-patterns

Realiza distribución de bucles con patrones para los que puede generarse código mediante llamadas a una biblioteca. Este indicador está habilitado de manera predeterminada en `-O2` y superiores, y mediante `-fprofile-use` y `-fauto-profile`.

Esta pasada distribuye los bucles de inicialización y genera una llamada a memset para poner a cero. Por ejemplo, el bucle

~~~fortran
DO I = 1, N
  A(I) = 0
  B(I) = A(I) + I
ENDDO
~~~

se transforma en

~~~fortran
DO I = 1, N
   A(I) = 0
ENDDO
DO I = 1, N
   B(I) = A(I) + I
ENDDO
~~~

y el bucle de inicialización se transforma en una llamada a memset para poner a cero.

<!--
@opindex floop-interchange
@opindex fno-loop-interchange
-->

### -floop-interchange

Realiza intercambio de bucles fuera de Graphite. Este indicador puede mejorar el rendimiento de la caché en nidos de bucles y permitir otras optimizaciones de bucles, como la vectorización. Por ejemplo, el bucle

~~~c
for (int i = 0; i < N; i++)
  for (int j = 0; j < N; j++)
    for (int k = 0; k < N; k++)
      c[i][j] = c[i][j] + a[i][k]*b[k][j];
~~~

se transforma en

~~~c
for (int i = 0; i < N; i++)
  for (int k = 0; k < N; k++)
    for (int j = 0; j < N; j++)
      c[i][j] = c[i][j] + a[i][k]*b[k][j];
~~~

Este indicador está habilitado de manera predeterminada en `-O3`. También lo habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex floop-unroll-and-jam
@opindex fno-loop-unroll-and-jam
-->

### -floop-unroll-and-jam

Aplica transformaciones de desenrollado y fusión (unroll and jam) a los bucles en los que sean factibles. En un nido de bucles, esto desenrolla el bucle externo por algún factor y fusiona los múltiples bucles internos resultantes. Este indicador está habilitado de manera predeterminada en `-O3`. También lo habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex ftree-loop-im
@opindex fno-tree-loop-im
-->

### -ftree-loop-im

Realiza desplazamiento de invariantes de bucle sobre árboles. Esta pasada solo desplaza invariantes difíciles de manejar en el nivel RTL (llamadas a funciones, operaciones que se expanden a secuencias de instrucciones no triviales). Con `-funswitch-loops` también desplaza fuera del bucle los operandos de condiciones invariantes, de modo que podamos utilizar únicamente un análisis trivial de invariancia al sacar condiciones fuera de los bucles (loop unswitching). La pasada también incluye desplazamiento de escrituras.

<!--
@opindex ftree-loop-ivcanon
@opindex fno-tree-loop-ivcanon
-->

### -ftree-loop-ivcanon

Crea un contador canónico del número de iteraciones en bucles para los que determinar dicho número requiere un análisis complicado. Las optimizaciones posteriores pueden entonces determinarlo fácilmente. Es útil especialmente en relación con el desenrollado.

<!--
@opindex ftree-scev-cprop
@opindex fno-tree-scev-cprop
-->

### -ftree-scev-cprop

Realiza sustitución del valor final. Si una variable se modifica en un bucle de tal modo que su valor al salir del bucle puede determinarse utilizando únicamente su valor inicial y el número de iteraciones del bucle, sustituye los usos del valor final por ese cálculo, siempre que sea suficientemente barato. Esto reduce las dependencias de datos y puede permitir otras simplificaciones. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex fivopts
@opindex fno-ivopts
-->

### -fivopts

Realiza optimizaciones de variables de inducción (reducción de coste, fusión de variables de inducción y eliminación de variables de inducción) sobre árboles. Habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-parallelize-loops
@opindex fno-tree-parallelize-loops
-->

### -ftree-parallelize-loops / -ftree-parallelize-loops=n

Paraleliza bucles, es decir, divide su espacio de iteraciones para ejecutarlo en múltiples hilos. Esto solo es posible para bucles cuyas iteraciones son independientes y pueden reordenarse arbitrariamente. La optimización solo es rentable en máquinas multiprocesador, para bucles de uso intensivo de CPU, en lugar de estar limitados, por ejemplo, por el ancho de banda de memoria. Esta opción implica `-pthread` y, por tanto, solo se admite en objetivos que dispongan de soporte para `-pthread`.

Cuando se especifica un valor positivo *n*, el número de hilos queda fijado en tiempo de compilación y no puede modificarse después de compilar. El compilador genera «`#pragma omp parallel num_threads(n)`».

Cuando se utiliza sin `=n` (es decir, `-ftree-parallelize-loops`), el número de hilos se determina en tiempo de ejecución del programa mediante la variable de entorno `OMP_NUM_THREADS`. Si `OMP_NUM_THREADS` no está establecida, el entorno de ejecución OpenMP detecta automáticamente el número de procesadores disponibles y utiliza ese valor. Esto permite crear binarios que se adaptan a distintas configuraciones de hardware sin recompilación.

<!--
@opindex ftree-pta
@opindex fno-tree-pta
-->

### -ftree-pta

Realiza análisis de destinos de punteros (points-to analysis) local a la función sobre árboles. Este indicador está habilitado de manera predeterminada en `-O1` y superiores, excepto en `-Og`.

<!--
@opindex ftree-sra
@opindex fno-tree-sra
-->

### -ftree-sra

Realiza sustitución escalar de agregados. Esta pasada sustituye referencias a estructuras por escalares para evitar materializar estructuras en memoria demasiado pronto. Este indicador está habilitado de manera predeterminada en `-O1` y superiores, excepto en `-Og`.

<!--
@opindex fstore-merging
@opindex fno-store-merging
-->

### -fstore-merging

Realiza fusión de escrituras estrechas en direcciones de memoria consecutivas. Esta pasada fusiona escrituras contiguas de valores inmediatos más estrechos que una palabra en un número menor de escrituras más anchas para reducir el número de instrucciones. Está habilitada de manera predeterminada en `-O2` y superiores, así como en `-Os`.

<!--
@opindex ftree-ter
@opindex fno-tree-ter
-->

### -ftree-ter

Realiza sustitución de expresiones temporales durante la fase SSA->normal. Los temporales de un solo uso y una sola definición se sustituyen en su ubicación de uso por la expresión que los define. Esto da lugar a código que no es GIMPLE, pero proporciona a los expansores árboles mucho más complejos con los que trabajar, lo que da lugar a una mejor generación de RTL. Está habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-slsr
@opindex fno-tree-slsr
-->

### -ftree-slsr

Realiza reducción de coste en código lineal sobre árboles. Reconoce expresiones relacionadas que implican multiplicaciones y las sustituye por cálculos menos costosos cuando es posible. Está habilitada de manera predeterminada en `-O1` y superiores.

<!--
@opindex ftree-vectorize
@opindex fno-tree-vectorize
-->

### -ftree-vectorize

Realiza vectorización sobre árboles. Este indicador habilita `-ftree-loop-vectorize` y `-ftree-slp-vectorize` si no se han especificado explícitamente.

<!--
@opindex ftree-loop-vectorize
@opindex fno-tree-loop-vectorize
-->

### -ftree-loop-vectorize

Realiza vectorización de bucles sobre árboles. Este indicador está habilitado de manera predeterminada en `-O2` y mediante `-ftree-vectorize`, `-fprofile-use` y `-fauto-profile`.

<!--
@opindex ftree-slp-vectorize
@opindex fno-tree-slp-vectorize
-->

### -ftree-slp-vectorize

Realiza vectorización de bloques básicos sobre árboles. Este indicador está habilitado de manera predeterminada en `-O2` y mediante `-ftree-vectorize`, `-fprofile-use` y `-fauto-profile`.

<!--
@opindex ftrivial-auto-var-init
-->

### -ftrivial-auto-var-init=choice

Inicializa variables automáticas u objetos temporales con un patrón o con ceros para aumentar la seguridad y la previsibilidad de un programa, impidiendo la divulgación y el uso de memoria no inicializada. GCC sigue considerando no inicializada una variable automática que carece de inicializador explícito; `-Wuninitialized` y `-Wanalyzer-use-of-uninitialized-value` seguirán emitiendo mensajes de advertencia sobre tales variables automáticas u objetos temporales, y el compilador realizará optimizaciones como si la variable no estuviera inicializada.

Con esta opción, GCC también inicializará a cero cualquier relleno de variables automáticas u objetos temporales que sean de tipo estructura o unión. Sin embargo, la implementación actual no puede inicializar variables automáticas cuya inicialización se omite mediante una sentencia `switch` o `goto`. Utilícese `-Wtrivial-auto-var-init` para informar de todos estos casos.

Los tres valores de *choice* son:

- `uninitialized`: no inicializa ninguna variable automática.
- `pattern`: inicializa las variables automáticas con valores que probablemente convertirán los errores de lógica en fallos posteriores, que se reconocen fácilmente en un volcado de fallo y sin ser valores en los que los programadores puedan apoyarse para obtener una semántica útil del programa. El valor actual es un patrón de bytes repetibles con el byte «0xFE». Los valores utilizados para la inicialización con patrón podrían cambiar en el futuro.
- `zero`: inicializa las variables automáticas con ceros.

El valor predeterminado es `uninitialized`, excepto para C++26, en cuyo caso, si no se especifica en absoluto `-ftrivial-auto-var-init=`, las variables automáticas u objetos temporales se inicializan a cero, pero no se realiza la inicialización a cero de los bits de relleno.

Téngase en cuenta que los valores de inicialización, ya sean `zero` o `pattern`, se refieren a la representación de datos (en memoria o en registros de máquina), y no a su interpretación como valores numéricos. Esta distinción puede ser importante en lenguajes que admiten tipos con sesgos o multiplicadores implícitos, y con extensiones como `hardbool` (véase «Atributos comunes»). Por ejemplo, una variable que utiliza 8 bits para representar cantidades (con sesgo) en el `rango 160..400` se inicializará con los patrones de bits `0x00` o `0xFE`, dependiendo de *choice*, independientemente de que esas representaciones correspondan o no a valores de ese rango; e incluso si corresponden, la interpretación del valor contenido en la variable dependerá del sesgo. Una variable `hardbool` que utiliza, por ejemplo, `0x5A` y `0xA5` para `false` y `true` respectivamente, provocará una trampa con cualquiera de las opciones de inicializador trivial; es decir, la inicialización `zero` no se convertirá en la representación de `false`, aunque sí lo haría para una variable `static` del mismo tipo. Esto significa que, por lo general, el patrón de inicialización no depende del tipo de la variable inicializada. Una excepción notable es que las variables booleanas (no endurecidas) que caben en registros se inicializan con `false` (cero), incluso cuando se solicita `pattern`.

Se puede controlar este comportamiento para una variable concreta utilizando el atributo estándar de variable `uninitialized` (véase «Atributos comunes») o `[[indeterminate]]` de C++26.

<!--
@opindex fvect-cost-model
@opindex fno-vect-cost-model
-->

### -fvect-cost-model=model

Modifica el modelo de costes utilizado para la vectorización. El argumento *model* debe ser uno de `unlimited`, `dynamic`, `cheap` o `very-cheap`.

Con el modelo `unlimited` se presupone que la ruta de código vectorizada es rentable, mientras que con el modelo `dynamic` una comprobación en tiempo de ejecución protege la ruta vectorizada para habilitarla únicamente para números de iteraciones que probablemente se ejecuten más rápidamente que el bucle escalar original. El modelo `cheap` deshabilita la vectorización de bucles cuando esta resultaría prohibitivamente costosa, por ejemplo, debido a comprobaciones necesarias en tiempo de ejecución de dependencia de datos o alineación; por lo demás, equivale al modelo `dynamic`. El modelo `very-cheap` deshabilita la vectorización de bucles cuando se requiere alguna comprobación en tiempo de ejecución de dependencia de datos o alineación; también deshabilita la vectorización de bucles de epílogo, pero por lo demás equivale al modelo `cheap`.

El modelo de costes predeterminado depende de otros indicadores de optimización y es `dynamic` o `cheap`.

<!--
@opindex fsimd-cost-model
-->

### -fsimd-cost-model=model

Modifica el modelo de costes utilizado para la vectorización de bucles marcados con la directiva simd de OpenMP. El argumento *model* debe ser uno de `unlimited`, `dynamic` o `cheap`. Todos los valores de *model* tienen el mismo significado descrito en `-fvect-cost-model`; de manera predeterminada se utiliza el modelo definido con `-fvect-cost-model`.

<!--
@opindex ftree-vrp
@opindex fno-tree-vrp
-->

### -ftree-vrp

Realiza propagación de rangos de valores sobre árboles. Es similar a la pasada de propagación de constantes, pero en lugar de valores se propagan rangos de valores. Esto permite a los optimizadores eliminar comprobaciones de rango innecesarias, como comprobaciones de límites de arrays y de punteros nulos. Está habilitada de manera predeterminada en `-O2` y superiores. La eliminación de comprobaciones de punteros nulos solo se realiza si está habilitada `-fdelete-null-pointer-checks`.

<!--
@opindex fsplit-paths
@opindex fno-split-paths
-->

### -fsplit-paths

Divide las rutas que conducen a las aristas de retorno de los bucles. Esto puede mejorar la eliminación de código muerto y la eliminación de subexpresiones comunes. Está habilitada de manera predeterminada en `-O3` y superiores.

<!--
@opindex fsplit-ivs-in-unroller
@opindex fno-split-ivs-in-unroller
-->

### -fsplit-ivs-in-unroller

Permite expresar los valores de las variables de inducción en iteraciones posteriores del bucle desenrollado utilizando el valor de la primera iteración. Esto rompe cadenas largas de dependencias, mejorando así la eficiencia de las pasadas de planificación.

Una combinación de `-fweb` y CSE suele ser suficiente para obtener el mismo efecto. Sin embargo, esto no es fiable cuando el cuerpo del bucle es más complicado que un único bloque básico. Tampoco funciona en absoluto en algunas arquitecturas debido a restricciones de la pasada CSE.

Esta optimización está habilitada de manera predeterminada.

<!--
@opindex fvariable-expansion-in-unroller
@opindex fno-variable-expansion-in-unroller
-->

### -fvariable-expansion-in-unroller

Con esta opción, el compilador crea múltiples copias de algunas variables locales al desenrollar un bucle, lo que puede producir código superior.

Esta optimización está habilitada de manera predeterminada para objetivos PowerPC, pero deshabilitada de manera predeterminada en los demás.

<!--
@opindex fpartial-inlining
@opindex fno-partial-inlining
-->

### -fpartial-inlining

Expande en línea partes de funciones. Esta opción solo tiene efecto cuando la propia expansión en línea está habilitada mediante `-finline-functions` o `-finline-small-functions`.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fpredictive-commoning
@opindex fno-predictive-commoning
-->

### -fpredictive-commoning

Realiza la optimización de reutilización predictiva de cálculos (predictive commoning), es decir, reutiliza cálculos (especialmente cargas y escrituras en memoria) realizados en iteraciones anteriores de los bucles.

Esta opción está habilitada en `-O3`. También la habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fprefetch-loop-arrays
@opindex fno-prefetch-loop-arrays
-->

### -fprefetch-loop-arrays

Si la máquina objetivo lo admite, genera instrucciones de precarga de memoria para mejorar el rendimiento de bucles que acceden a arrays grandes.

Esta opción puede generar código mejor o peor; los resultados dependen mucho de la estructura de los bucles del código fuente.

Deshabilitada en `-Os`.

<!--
@opindex fno-printf-return-value
@opindex fprintf-return-value
-->

### -fno-printf-return-value

No sustituye por constantes los valores de retorno conocidos de funciones de salida con formato como `sprintf`, `snprintf`, `vsprintf` y `vsnprintf` (pero no `printf` de `fprintf`). Esta transformación permite a GCC optimizar o incluso eliminar ramas basándose en el valor de retorno conocido de estas funciones cuando se las llama con argumentos constantes o cuyos valores se sabe que están en un rango que permite determinar el valor de retorno exacto. Por ejemplo, cuando está en vigor `-fprintf-return-value`, tanto la rama como el cuerpo de la sentencia `if` (pero no la llamada a `snprint`) pueden eliminarse mediante optimización cuando `i` es un entero de 32 bits o menos, porque se garantiza que el valor de retorno sea como máximo 8.

~~~c
char buf[9];
if (snprintf (buf, "%08x", i) >= sizeof buf)
  ...
~~~

La opción `-fprintf-return-value` depende de otras optimizaciones y obtiene los mejores resultados con `-O2` y superiores. Funciona conjuntamente con las opciones `-Wformat-overflow` y `-Wformat-truncation`. La opción `-fprintf-return-value` está habilitada de manera predeterminada.

<!--
@opindex fno-peephole
@opindex fpeephole
@opindex fno-peephole2
@opindex fpeephole2
-->

### -fno-peephole / -fno-peephole2

Deshabilita cualquier optimización de mirilla (peephole) específica de la máquina. La diferencia entre `-fno-peephole` y `-fno-peephole2` reside en cómo se implementan en el compilador; algunos objetivos utilizan una, otros la otra y unos pocos ambas.

`-fpeephole` está habilitada de manera predeterminada. `-fpeephole2` está habilitada en `-O2`, `-O3` y `-Os`.

<!--
@opindex fno-guess-branch-probability
@opindex fguess-branch-probability
-->

### -fno-guess-branch-probability

No estima las probabilidades de salto mediante heurísticas.

GCC utiliza heurísticas para estimar las probabilidades de salto si no se proporcionan mediante realimentación de perfiles (`-fprofile-arcs`). Estas heurísticas se basan en el grafo de flujo de control. Si se especifican algunas probabilidades de salto mediante `__builtin_expect`, las heurísticas se utilizan para estimar las probabilidades del resto del grafo de flujo de control, teniendo en cuenta la información de `__builtin_expect`. Las interacciones entre las heurísticas y `__builtin_expect` pueden ser complejas y, en algunos casos, puede resultar útil deshabilitar las heurísticas para comprender más fácilmente los efectos de `__builtin_expect`.

También es posible especificar la probabilidad esperada de la expresión mediante la función incorporada `__builtin_expect_with_probability`.

El valor predeterminado es `-fguess-branch-probability` en `-O`, `-O2`, `-O3` y `-Os`.

<!--
@opindex freorder-blocks
@opindex fno-reorder-blocks
-->

### -freorder-blocks

Reordena los bloques básicos en la función compilada para reducir el número de saltos tomados y mejorar la localidad del código.

Habilitada en `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex freorder-blocks-algorithm
@opindex fno-reorder-blocks-algorithm
-->

### -freorder-blocks-algorithm=algorithm

Utiliza el algoritmo especificado para reordenar bloques básicos. El argumento *algorithm* puede ser `simple`, que no aumenta el tamaño del código (excepto a veces debido a efectos secundarios como la alineación), o `stc`, el algoritmo de «caché de trazas por software», que intenta colocar junto todo el código ejecutado frecuentemente, minimizando el número de saltos ejecutados mediante copias adicionales de código.

El valor predeterminado es `simple` en `-O1` y `-Os`, y `stc` en `-O2` y `-O3`.

<!--
@opindex freorder-blocks-and-partition
@opindex fno-reorder-blocks-and-partition
-->

### -freorder-blocks-and-partition

Además de reordenar los bloques básicos de la función compilada para reducir el número de saltos tomados, divide los bloques básicos calientes y fríos en secciones separadas de los archivos ensamblador y `.o`, para mejorar el rendimiento de la paginación y la localidad de caché.

Esta optimización se desactiva automáticamente en presencia de manejo de excepciones o tablas de desenrollado (en objetivos que utilizan setjump/longjump o un esquema específico del objetivo), para secciones linkonce, para funciones con un atributo de sección definido por el usuario y en cualquier arquitectura que no admita secciones con nombre. Cuando se utiliza `-fsplit-stack`, esta opción no se habilita de manera predeterminada (para evitar errores del enlazador), pero puede habilitarse explícitamente (si se utiliza un enlazador que funcione).

Habilitada para x86 en `-O2`, `-O3` y `-Os`.

<!--
@opindex freorder-functions
@opindex fno-reorder-functions
-->

### -freorder-functions

Reordena las funciones en el archivo objeto para mejorar la localidad del código. A diferencia de `-fipa-reorder-for-locality`, esta opción da prioridad a agrupar todas las funciones de una categoría (calientes/normales/frías/nunca ejecutadas).

Esto se implementa utilizando subsecciones especiales `.text.hot` para las funciones ejecutadas con mayor frecuencia y `.text.unlikely` para las funciones de ejecución improbable. La reordenación la realiza el enlazador, por lo que el formato del archivo objeto debe admitir secciones con nombre y el enlazador debe colocarlas de manera razonable.

Esta opción no es efectiva a menos que se proporcione realimentación de perfiles (véase `-fprofile-arcs` para más detalles) o se anoten manualmente las funciones con los atributos `hot` o `cold` (véase «Atributos comunes»).

Habilitada en `-O2`, `-O3` y `-Os`.

<!--
@opindex fstrict-aliasing
@opindex fno-strict-aliasing
-->

### -fstrict-aliasing

Permite al compilador aplicar las reglas de aliasing más estrictas que sean aplicables al lenguaje que se compila. Para C (y C++), esto activa optimizaciones basadas en el tipo de las expresiones. En particular, no se permite acceder a un objeto de un tipo mediante una expresión de un tipo diferente, a menos que los tipos sean *tipos compatibles*, difieran únicamente en el signo o los calificadores, o la expresión sea de un tipo carácter. También se permite acceder a objetos escalares mediante un tipo vectorial correspondiente.

Por ejemplo, un `unsigned int` puede ser alias de un `int`, pero no de un `void*` ni de un `double`. Un tipo carácter puede ser alias de cualquier otro tipo.

<!-- @anchor{Type-punning} -->

Preste especial atención a código como este:

~~~c
union a_union {
  int i;
  double d;
};

int f() {
  union a_union t;
  t.d = 3.0;
  return t.i;
}
~~~

La práctica de leer de un miembro de una unión diferente del último miembro escrito (denominada «type-punning», reinterpretación de tipos) es habitual. Incluso con `-fstrict-aliasing`, el type-punning está permitido en C siempre que se acceda a la memoria mediante el tipo unión. En ISO C++, el type-punning mediante un tipo unión constituye comportamiento indefinido, pero GCC lo admite como extensión. Por tanto, el código anterior funciona como se espera. Véase «Implementación de estructuras, uniones, enumeraciones y campos de bits». Sin embargo, este código podría no hacerlo:

~~~c
int f() {
  union a_union t;
  int* ip;
  t.d = 3.0;
  ip = &t.i;
  return *ip;
}
~~~

De manera similar, acceder tomando la dirección, convirtiendo el puntero resultante y desreferenciando el resultado tiene comportamiento indefinido, incluso si la conversión utiliza un tipo unión, por ejemplo:

~~~c
int f() {
  double d = 3.0;
  return ((union a_union *) &d)->i;
}
~~~

La opción `-fstrict-aliasing` está habilitada en `-O2`, `-O3` y `-Os`.

<!--
@opindex fipa-strict-aliasing
@opindex fno-ipa-strict-aliasing
-->

### -fipa-strict-aliasing

Controla si las reglas de `-fstrict-aliasing` se aplican a través de los límites entre funciones. Téngase en cuenta que, si varias funciones se expanden en línea en una sola, ya no se considera que los accesos a memoria atraviesen un límite entre funciones.

La opción `-fipa-strict-aliasing` está habilitada de manera predeterminada y solo es efectiva en combinación con `-fstrict-aliasing`.

<!--
@opindex falign-functions
@opindex fno-align-functions
-->

### -falign-functions / -falign-functions=n / -falign-functions=n:m / -falign-functions=n:m:n2 / -falign-functions=n:m:n2:m2

Alinea el comienzo de las funciones a la siguiente potencia de dos mayor o igual que *n*, saltando hasta *m*-1 bytes. Esto garantiza que la CPU pueda obtener al menos los primeros *m* bytes de la función sin atravesar un límite de alineación de *n* bytes.

Esta es una optimización de rendimiento del código y la alineación se ignora para funciones consideradas frías. Si se requiere alineación para todas las funciones, utilícese `-fmin-function-alignment`.

Si no se especifica *m*, su valor predeterminado es *n*.

Ejemplos: `-falign-functions=32` alinea las funciones al siguiente límite de 32 bytes; `-falign-functions=24` alinea al siguiente límite de 32 bytes únicamente si puede hacerse saltando 23 bytes o menos; `-falign-functions=32:7` alinea al siguiente límite de 32 bytes únicamente si puede hacerse saltando 6 bytes o menos.

El segundo par de valores *n2*:*m2* permite especificar una alineación secundaria: `-falign-functions=64:7:32:3` alinea al siguiente límite de 64 bytes si puede hacerse saltando 6 bytes o menos; en caso contrario, alinea al siguiente límite de 32 bytes si puede hacerse saltando 2 bytes o menos.

Si no se especifica *m2*, su valor predeterminado es *n2*.

Algunos ensambladores solo admiten este indicador cuando *n* es una potencia de dos; en ese caso se redondea hacia arriba.

`-fno-align-functions` y `-falign-functions=1` son equivalentes y significan que no se alinean las funciones.

Si no se especifica *n* o es cero, se utiliza un valor predeterminado dependiente de la máquina. El valor máximo permitido de la opción *n* es 65536.

Habilitada en `-O2` y `-O3`.

<!--
@opindex flimit-function-alignment
@opindex fno-limit-function-alignment
-->

### -flimit-function-alignment

Si se habilita esta opción, el compilador intenta evitar una alineación excesiva innecesaria de funciones. Intenta indicar al ensamblador que alinee según la cantidad especificada por `-falign-functions`, pero sin saltar más bytes que el tamaño de la función.

<!--
@opindex falign-labels
@opindex fno-align-labels
-->

### -falign-labels / -falign-labels=n / -falign-labels=n:m / -falign-labels=n:m:n2 / -falign-labels=n:m:n2:m2

Alinea todos los destinos de salto a un límite que sea potencia de dos.

Los parámetros de esta opción son análogos a los de `-falign-functions`. `-fno-align-labels` y `-falign-labels=1` son equivalentes y significan que no se alinean las etiquetas.

Si `-falign-loops` o `-falign-jumps` son aplicables y mayores que este valor, se utilizan sus valores en su lugar.

Si no se especifica *n* o es cero, se utiliza un valor predeterminado dependiente de la máquina, que muy probablemente sea `1`, lo que significa que no hay alineación. El valor máximo permitido de la opción *n* es 65536.

Habilitada en `-O2` y `-O3`.

<!--
@opindex falign-loops
@opindex fno-align-loops
-->

### -falign-loops / -falign-loops=n / -falign-loops=n:m / -falign-loops=n:m:n2 / -falign-loops=n:m:n2:m2

Alinea los bucles a un límite que sea potencia de dos. Si los bucles se ejecutan muchas veces, esto compensa cualquier ejecución de las instrucciones ficticias de relleno.

Esta es una optimización de rendimiento del código y la alineación se ignora para bucles considerados fríos.

Si `-falign-labels` es mayor que este valor, se utiliza su valor en su lugar.

Los parámetros de esta opción son análogos a los de `-falign-functions`. `-fno-align-loops` y `-falign-loops=1` son equivalentes y significan que no se alinean los bucles. El valor máximo permitido de la opción *n* es 65536.

Si no se especifica *n* o es cero, se utiliza un valor predeterminado dependiente de la máquina.

Habilitada en `-O2` y `-O3`.

<!--
@opindex falign-jumps
@opindex fno-align-jumps
-->

### -falign-jumps / -falign-jumps=n / -falign-jumps=n:m / -falign-jumps=n:m:n2 / -falign-jumps=n:m:n2:m2

Alinea los destinos de salto a un límite que sea potencia de dos, para los destinos que solo pueden alcanzarse mediante un salto. En este caso no es necesario ejecutar operaciones ficticias.

Esta es una optimización de rendimiento del código y la alineación se ignora para saltos considerados fríos.

Si `-falign-labels` es mayor que este valor, se utiliza su valor en su lugar.

Los parámetros de esta opción son análogos a los de `-falign-functions`. `-fno-align-jumps` y `-falign-jumps=1` son equivalentes y significan que no se alinean los bucles.

Si no se especifica *n* o es cero, se utiliza un valor predeterminado dependiente de la máquina. El valor máximo permitido de la opción *n* es 65536.

Habilitada en `-O2` y `-O3`.

<!--
@opindex fmin-function-alignment=@var{n}
-->

### -fmin-function-alignment

Especifica la alineación mínima de las funciones a la siguiente potencia de dos mayor o igual que *n*. A diferencia de `-falign-functions`, esta alineación también se aplica a todas las funciones (incluso las consideradas frías). La alineación tampoco se ve afectada por `-flimit-function-alignment`.

<!--
@opindex fno-allocation-dce
@opindex fallocation-dce
-->

### -fno-allocation-dce

No elimina asignaciones de C++ no utilizadas (mediante operator `new` y operator `delete`) durante la eliminación de código muerto.

Véase también `-fmalloc-dce`.

<!--
@opindex fallow-store-data-races
@opindex fno-allow-store-data-races
-->

### -fallow-store-data-races

Permite al compilador realizar optimizaciones que pueden introducir nuevas carreras de datos en escrituras, sin demostrar que la variable no pueda ser accedida concurrentemente por otros hilos. No afecta a la optimización de datos locales. Es seguro utilizar esta opción si se sabe que los datos globales no serán accedidos por múltiples hilos.

Ejemplos de optimizaciones habilitadas por `-fallow-store-data-races` incluyen la elevación de código o las conversiones de condicionales que pueden hacer que un valor que ya estaba en memoria se vuelva a escribir con ese mismo valor. Tal reescritura es segura en un contexto de un solo hilo, pero puede ser insegura en un contexto multihilo. Téngase en cuenta que en algunos procesadores pueden requerirse conversiones de condicionales para habilitar la vectorización.

Habilitada en `-Ofast`.

<!--
@opindex funit-at-a-time
@opindex fno-unit-at-a-time
-->

### -funit-at-a-time

Esta opción se conserva por razones de compatibilidad. `-funit-at-a-time` no tiene efecto, mientras que `-fno-unit-at-a-time` implica `-fno-toplevel-reorder` y `-fno-section-anchors`.

Habilitada de manera predeterminada.

<!--
@opindex fno-toplevel-reorder
@opindex ftoplevel-reorder
-->

### -fno-toplevel-reorder

No reordena las funciones, variables y sentencias `asm` de nivel superior. Las emite en el mismo orden en el que aparecen en el archivo de entrada. Cuando se utiliza esta opción, no se eliminan las variables estáticas sin referencias. Esta opción está destinada a admitir código existente que depende de un orden determinado. Para código nuevo, es mejor utilizar atributos cuando sea posible.

`-ftoplevel-reorder` es el valor predeterminado en `-O1` y superiores, y también en `-O0` si se solicita explícitamente `-fsection-anchors`. Además, `-fno-toplevel-reorder` implica `-fno-section-anchors`.

<!--
@opindex funreachable-traps
@opindex fno-unreachable-traps
-->

### -funreachable-traps

Con esta opción, el compilador convierte las llamadas a `__builtin_unreachable` en trampas, en lugar de utilizarlas para la optimización. Esto también afecta a todas las llamadas de ese tipo generadas implícitamente por el compilador.

Esta opción tiene el mismo efecto que `-fsanitize=unreachable -fsanitize-trap=unreachable`, pero no afecta a los valores de esas opciones. Si `-fsanitize=unreachable` está habilitada, esa opción tiene prioridad sobre esta.

Esta opción está habilitada de manera predeterminada en `-O0` y `-Og`.

<!--
@opindex fweb
@opindex fno-web
-->

### -fweb

Construye redes (webs) como las utilizadas habitualmente para la asignación de registros y asigna a cada red un pseudorregistro individual. Esto permite a la pasada de asignación de registros operar directamente sobre los pseudorregistros, pero también refuerza otras pasadas de optimización, como CSE, el optimizador de bucles y el eliminador de código muerto trivial. Sin embargo, puede imposibilitar la depuración, dado que las variables ya no permanecen en un «registro de origen».

Habilitada de manera predeterminada con `-funroll-loops`.

<!--
@opindex fwhole-program
@opindex fno-whole-program
-->

### -fwhole-program

Supone que la unidad de compilación actual representa todo el programa que se está compilando. Todas las funciones y variables públicas, con excepción de `main` y las fusionadas mediante el atributo `externally_visible`, se convierten en funciones estáticas y, en consecuencia, los optimizadores interprocedimentales las optimizan de manera más agresiva.

Con `-flto` esta opción tiene una utilidad limitada. En la mayoría de los casos, la lista exacta de símbolos utilizados o exportados desde el binario se conoce por la información de resolución que el complemento del enlazador transmite al optimizador en tiempo de enlace. Sigue siendo útil si no se utiliza un complemento del enlazador o durante el paso de enlace incremental cuando se produce código final (con `-flto -flinker-output=nolto-rel`).

<!--
@opindex flto
@opindex fno-lto
-->

### -flto[=n]

Esta opción ejecuta el optimizador estándar en tiempo de enlace. Cuando se invoca con código fuente, genera GIMPLE (una de las representaciones internas de GCC) y lo escribe en secciones ELF especiales del archivo objeto. Cuando se enlazan los archivos objeto, todos los cuerpos de las funciones se leen de estas secciones ELF y se instancian como si hubieran formado parte de la misma unidad de traducción.

Para utilizar el optimizador en tiempo de enlace, se deben especificar `-flto` y las opciones de optimización tanto en tiempo de compilación como durante el enlace final. Se recomienda compilar todos los archivos que participan en un mismo enlace con las mismas opciones y especificar también esas opciones en tiempo de enlace.

Por ejemplo:

~~~bash
gcc -c -O2 -flto foo.c
gcc -c -O2 -flto bar.c
gcc -o myprog -flto -O2 foo.o bar.o
~~~

Las dos primeras invocaciones a GCC guardan una representación en bytecode de GIMPLE en secciones ELF especiales dentro de `foo.o` y `bar.o`. La invocación final lee el bytecode GIMPLE de `foo.o` y `bar.o`, fusiona ambos archivos en una única imagen interna y compila el resultado como de costumbre. Dado que tanto `foo.o` como `bar.o` se fusionan en una única imagen, todos los análisis y optimizaciones interprocedimentales de GCC funcionan entre los dos archivos como si fueran uno solo. Esto significa, por ejemplo, que el expansor en línea puede expandir funciones de `bar.o` dentro de funciones de `foo.o` y viceversa.

Otra forma (más sencilla) de habilitar la optimización en tiempo de enlace es:

~~~bash
gcc -o myprog -flto -O2 foo.c bar.c
~~~

Lo anterior genera bytecode para `foo.c` y `bar.c`, los fusiona en una única representación GIMPLE y los optimiza como de costumbre para producir `myprog`.

Lo importante es recordar que para habilitar las optimizaciones en tiempo de enlace es necesario utilizar el controlador de GCC para realizar el paso de enlace. GCC realiza automáticamente la optimización en tiempo de enlace si alguno de los objetos involucrados se compiló con la opción de línea de órdenes `-flto`. Siempre puede anular la decisión automática de realizar optimización en tiempo de enlace pasando `-fno-lto` a la orden de enlace.

Para que la optimización de programa completo sea efectiva, es necesario formular ciertos supuestos. El compilador necesita saber a qué funciones y variables pueden acceder las bibliotecas y el entorno de ejecución desde fuera de la unidad optimizada en tiempo de enlace. Cuando el enlazador lo admite, su complemento (véase `-fuse-linker-plugin`) transmite al compilador información sobre los símbolos utilizados y visibles externamente. Cuando no está disponible el complemento del enlazador, debe utilizarse `-fwhole-program` para permitir al compilador formular estos supuestos, lo que conduce a decisiones de optimización más agresivas.

Cuando se compila un archivo con `-flto` sin `-fuse-linker-plugin`, el archivo objeto generado es mayor que un archivo objeto normal porque contiene bytecodes GIMPLE y el código final habitual (véase `-ffat-lto-objects`). Esto significa que los archivos objeto con información LTO pueden enlazarse como archivos objeto normales; si se pasa `-fno-lto` al enlazador, no se aplican optimizaciones interprocedimentales. Téngase en cuenta que cuando `-fno-fat-lto-objects` está habilitada, la etapa de compilación es más rápida, pero no puede realizarse un enlace normal, sin LTO, sobre esos archivos.

Al producir el binario final, GCC solo aplica optimizaciones en tiempo de enlace a los archivos que contienen bytecode. Por tanto, se pueden combinar archivos objeto y bibliotecas con bytecodes GIMPLE y código objeto final. GCC selecciona automáticamente qué archivos optimizar en modo LTO y cuáles enlazar sin procesamiento adicional.

En general, las opciones especificadas en tiempo de enlace prevalecen sobre las especificadas en tiempo de compilación, aunque en algunos casos GCC intenta deducir las opciones de enlace a partir de los ajustes utilizados para compilar los archivos de entrada.

Si no se especifica una opción de nivel de optimización `-O` en tiempo de enlace, GCC utiliza el nivel de optimización más alto utilizado al compilar los archivos objeto. Téngase en cuenta que, por lo general, no es efectivo especificar una opción de nivel de optimización únicamente en tiempo de enlace y no en tiempo de compilación, por dos razones. En primer lugar, compilar sin optimización suprime pasadas del compilador que recopilan información necesaria para una optimización efectiva en tiempo de enlace. En segundo lugar, algunas pasadas tempranas de optimización solo pueden realizarse en tiempo de compilación y no en tiempo de enlace.

GCC conserva algunos indicadores de generación de código al generar bytecodes, ya que deben utilizarse durante el enlace final. Actualmente, las siguientes opciones y sus ajustes se toman del primer archivo objeto que las especifica explícitamente: `-fcommon`, `-fexceptions`, `-fnon-call-exceptions`, `-fgnu-tm` y todos los indicadores de objetivo `-m`.

Las opciones siguientes, `-fPIC`, `-fpic`, `-fpie` y `-fPIE`, se combinan según el siguiente esquema:

~~~text
-fPIC + -fpic = -fpic
-fPIC + -fno-pic = -fno-pic
-fpic/-fPIC + (no option) = (no option)
-fPIC + -fPIE = -fPIE
-fpic + -fPIE = -fpie
-fPIC/-fpic + -fpie = -fpie
~~~

Ciertos indicadores que modifican la ABI deben coincidir en todas las unidades de compilación, y se ignoran los intentos de anularlos en tiempo de enlace con un valor incompatible. Esto incluye opciones como `-freg-struct-return` y `-fpcc-struct-return`.

Otras opciones, como `-ffp-contract`, `-fno-strict-overflow`, `-fwrapv`, `-fno-trapv` o `-fno-strict-aliasing`, se transmiten a la etapa de enlace y se fusionan de manera conservadora para las unidades de traducción con ajustes contradictorios. En concreto, `-fno-strict-overflow`, `-fwrapv` y `-fno-trapv` tienen prioridad; y, por ejemplo, `-ffp-contract=off` prevalece sobre `-ffp-contract=fast`. Pueden anularse en tiempo de enlace.

Las opciones de diagnóstico, como `-Wstringop-overflow`, se transmiten a la etapa de enlace y su ajuste coincide con el de la etapa de compilación con granularidad de función. Téngase en cuenta que esto solo importa para diagnósticos emitidos durante la optimización. Cabe señalar que las transformaciones de código, como la expansión en línea, pueden hacer que se habiliten o deshabiliten advertencias para regiones si el código no es coherente con el ajuste en tiempo de compilación.

Cuando necesite pasar opciones al ensamblador mediante `-Wa` o `-Xassembler`, hay que asegurarse de compilar esas unidades de traducción con `-fno-lto` o de utilizar coherentemente las mismas opciones del ensamblador en todas las unidades de traducción. Como alternativa, también se puede especificar opciones del ensamblador en tiempo de enlace LTO.

Para habilitar la generación de información de depuración, es necesario proporcionar `-g` en tiempo de compilación. Si alguno de los archivos de entrada en tiempo de enlace se construyó con la generación de información de depuración habilitada, el enlace habilitará también dicha generación. Cualquier ajuste elaborado de información de depuración, como el nivel DWARF `-gdwarf-5`, debe repetirse explícitamente en la línea de órdenes del enlazador y se desaconseja mezclar ajustes distintos en diferentes unidades de traducción.

Si LTO encuentra objetos con enlace C declarados con tipos incompatibles en distintas unidades de traducción que deben enlazarse entre sí (comportamiento indefinido según ISO C99 6.2.7), puede emitirse un diagnóstico no fatal. El comportamiento sigue siendo indefinido en tiempo de ejecución. Pueden emitirse diagnósticos similares para otros lenguajes.

Otra característica de LTO es que es posible aplicar optimizaciones interprocedimentales a archivos escritos en distintos lenguajes:

~~~bash
gcc -c -flto foo.c
g++ -c -flto bar.cc
gfortran -c -flto baz.f90
g++ -o myprog -flto -O3 foo.o bar.o baz.o -lgfortran
~~~

Cabe señalar que el enlace final se realiza con `g++` para obtener las bibliotecas de ejecución de C++, y se añade `-lgfortran` para obtener las bibliotecas de ejecución de Fortran. En general, al mezclar lenguajes en modo LTO, deben utilizarse las mismas opciones de enlace que al mezclar lenguajes en una compilación normal (sin LTO).

Si se almacenan archivos objeto que contienen bytecode GIMPLE en un archivo de biblioteca, por ejemplo `libfoo.a`, es posible extraerlos y utilizarlos en un enlace LTO si se utiliza un enlazador con soporte de complementos. Para crear bibliotecas estáticas adecuadas para LTO, utilícese `gcc-ar` y `gcc-ranlib` en lugar de `ar` y `ranlib`; para mostrar los símbolos de archivos objeto con bytecode GIMPLE, utilícese `gcc-nm`. Estas órdenes requieren que `ar`, `ranlib` y `nm` se hayan compilado con soporte de complementos. En tiempo de enlace, utilícese el indicador `-fuse-linker-plugin` para garantizar que la biblioteca participa en el proceso de optimización LTO:

~~~bash
gcc -o myprog -O2 -flto -fuse-linker-plugin a.o b.o -lfoo
~~~

Con el complemento del enlazador habilitado, el enlazador extrae los archivos GIMPLE necesarios de `libfoo.a` y los transmite a GCC en ejecución para integrarlos en la imagen GIMPLE agregada que se optimizará.

Si no se utiliza un enlazador con soporte de complementos y/o no se habilita el complemento del enlazador, los objetos de `libfoo.a` se extraen y enlazan como de costumbre, pero no participan en el proceso de optimización LTO. Para que una biblioteca estática sea adecuada tanto para la optimización LTO como para el enlace habitual, compílense los archivos objeto con `-flto -ffat-lto-objects`.

Las optimizaciones en tiempo de enlace no requieren la presencia del programa completo para funcionar. Si el programa no requiere que se exporte ningún símbolo, es posible combinar `-flto` y `-fwhole-program` para permitir que los optimizadores interprocedimentales utilicen supuestos más agresivos, lo que puede mejorar las oportunidades de optimización. No es necesario utilizar `-fwhole-program` cuando está activo el complemento del enlazador (véase `-fuse-linker-plugin`).

La implementación actual de LTO no intenta generar bytecode portable entre distintos tipos de anfitriones. Los archivos de bytecode están versionados y existe una comprobación estricta de versión, por lo que los archivos generados en una versión de GCC no funcionan con una versión anterior o posterior de GCC.

La optimización en tiempo de enlace no funciona bien con la generación de información de depuración en sistemas distintos de los que utilizan una combinación de ELF y DWARF.

Si se especifica el argumento opcional *n*, la optimización y la generación de código realizadas en tiempo de enlace se ejecutan en paralelo mediante *n* trabajos paralelos, utilizando un programa `make` instalado. La variable de entorno `MAKE` puede utilizarse para sustituir el programa empleado.

También se puede especificar `-flto=jobserver` para utilizar el modo servidor de trabajos de GNU make y determinar el número de trabajos paralelos. Esto resulta útil cuando el Makefile que llama a GCC ya se está ejecutando en paralelo. Para que funcione, debe anteponerse un `+` a la receta de la orden en el Makefile padre. Es probable que esta opción solo funcione si `MAKE` es GNU make. Incluso sin el valor de la opción, GCC intenta detectar automáticamente un servidor de trabajos de GNU make en ejecución.

Utilícese `-flto=auto` para utilizar el servidor de trabajos de GNU make, si está disponible, o recurrir en caso contrario a la detección automática del número de hilos de CPU presentes en el sistema.

<!--
@opindex flto-partition
@opindex fno-lto-partition
-->

### -flto-partition=alg

Especifica el algoritmo de particionado utilizado por el optimizador en tiempo de enlace. El valor puede ser `1to1` para especificar un particionado que refleje los archivos fuente originales; `balanced` para especificar un particionado en fragmentos de igual tamaño (siempre que sea posible); `max` para crear una partición nueva para cada símbolo siempre que sea posible; o `cache` para equilibrar los tamaños de los fragmentos manteniendo juntos los símbolos relacionados para mejorar el almacenamiento en caché en LTO incremental. Especificar `none` como algoritmo deshabilita completamente el particionado y la transmisión de datos.

El valor predeterminado es `balanced`. Aunque `1to1` puede utilizarse como solución alternativa para diversos problemas de ordenación del código, el particionado `max` solo está destinado a pruebas internas.

El valor `one` especifica que debe utilizarse exactamente una partición, mientras que `none` omite el particionado y ejecuta el paso de optimización en tiempo de enlace directamente desde la fase WPA.

<!--
@opindex flto-incremental
@opindex fno-lto-incremental
-->

### -flto-incremental=path

Habilita LTO incremental, con su caché en el directorio existente indicado. Puede acortar considerablemente los ciclos de edición y compilación con LTO.

Cuando se utiliza con LTO (`-flto`), se almacena en caché la salida de las unidades de traducción dentro de LTO. Es probable que las unidades de traducción almacenadas en caché vuelvan a encontrarse al recompilar con pequeños cambios de código, reduciendo así el tiempo de recompilación.

Varias instancias de GCC pueden utilizar la misma caché en paralelo.

<!--
@opindex flto-incremental-cache-size
@opindex fno-lto-incremental-cache-size
-->

### -flto-incremental-cache-size=n

Especifica el número de entradas de caché en LTO incremental a partir del cual se purgan las entradas antiguas. Es un límite flexible; temporalmente puede haber más entradas.

<!--
@opindex flto-compression-level
-->

### -flto-compression-level=n

Esta opción especifica el nivel de compresión utilizado para el lenguaje intermedio escrito en los archivos objeto LTO, y solo tiene sentido junto con el modo LTO (`-flto`). Actualmente GCC admite dos algoritmos de compresión LTO. Para zstd, los valores válidos van de 0 (sin compresión) a 19 (compresión máxima), mientras que zlib admite valores de 0 a 9. Los valores fuera de este rango se limitan al mínimo o máximo de los valores admitidos. Si no se especifica la opción, se utiliza un ajuste de compresión equilibrado predeterminado.

<!--
@opindex flto-toplevel-asm-heuristics
-->

### -flto-toplevel-asm-heuristics

Habilita heurísticas para encontrar símbolos utilizados en `asm` básico de nivel superior. Esto restringirá las optimizaciones en tiempo de enlace que podrían provocar el cambio de nombre o la eliminación de dichos símbolos, lo que daría lugar a errores de símbolos ausentes por parte del enlazador.

Este indicador está destinado a proyectos que no han pasado a utilizar `asm` extendido de nivel superior (véase «Asm extendido»), que especifica directamente el uso sin falsos positivos.

Las heurísticas son sencillas y no analizan sintácticamente el ensamblador. Las heurísticas examinan el ensamblador de nivel superior en busca de todos los identificadores posibles; si se encuentra un identificador entre los símbolos declarados, el símbolo se marcará para restringir las optimizaciones en tiempo de enlace. Los símbolos estáticos deshabilitan más optimizaciones. Los identificadores seguidos de ':' también deshabilitan más optimizaciones, porque podrían ser símbolos definidos localmente en ensamblador, incluso cuando la declaración está marcada como 'extern'.

<!--
@opindex fuse-linker-plugin
-->

### -fuse-linker-plugin

Habilita el uso de un complemento del enlazador durante la optimización en tiempo de enlace. Esta opción depende del soporte de complementos del enlazador, disponible en gold o en GNU ld 2.21 o posterior.

Esta opción permite extraer de los archivos de biblioteca los archivos objeto con bytecode GIMPLE. Esto mejora la calidad de la optimización al exponer más código al optimizador en tiempo de enlace. Esta información especifica a qué símbolos se puede acceder externamente (mediante objetos no LTO o durante el enlace dinámico). Las mejoras resultantes de calidad de código en binarios (y bibliotecas compartidas que utilizan visibilidad oculta) son similares a las de `-fwhole-program`. Véase `-flto` para una descripción del efecto de este indicador y de cómo utilizarlo.

Esta opción está habilitada de manera predeterminada cuando el soporte LTO en GCC está habilitado y GCC se configuró para utilizar un enlazador con soporte de complementos (GNU ld 2.21 o posterior, o gold).

<!--
@opindex ffat-lto-objects
@opindex fno-fat-lto-objects
-->

### -ffat-lto-objects

Los objetos LTO gruesos (fat LTO objects) son archivos objeto que contienen tanto el lenguaje intermedio como el código objeto. Esto permite utilizarlos tanto para el enlace LTO como para el enlace normal. Esta opción solo es efectiva al compilar con `-flto` y se ignora en tiempo de enlace.

`-fno-fat-lto-objects` mejora el tiempo de compilación respecto de LTO simple, pero requiere que toda la cadena de herramientas conozca LTO. Requiere un enlazador con soporte de complementos para el funcionamiento básico. Además, `nm`, `ar` y `ranlib` deben admitir complementos del enlazador para permitir un entorno de construcción con funcionalidad completa (capaz de construir bibliotecas estáticas, etc.). GCC proporciona los envoltorios `gcc-ar`, `gcc-nm` y `gcc-ranlib` para transmitir las opciones adecuadas a estas herramientas. Con LTO no grueso, es necesario modificar los Makefiles para utilizarlos.

Téngase en cuenta que las versiones modernas de binutils proporcionan un mecanismo de carga automática de complementos. Instalar el complemento del enlazador en `$libdir/bfd-plugins` tiene el mismo efecto que utilizar los envoltorios de órdenes (`gcc-ar`, `gcc-nm` y `gcc-ranlib`).

El valor predeterminado es `-fno-fat-lto-objects` en objetivos con soporte de complementos del enlazador.

<!--
@opindex fcompare-elim
@opindex fno-compare-elim
-->

### -fcompare-elim

Después de la asignación de registros y de la división de instrucciones posterior a la asignación de registros, identifica instrucciones aritméticas que calculan indicadores del procesador similares a los de una operación de comparación basada en esa aritmética. Si es posible, elimina la operación explícita de comparación.

Esta pasada solo se aplica a determinados objetivos que no pueden representar explícitamente la operación de comparación antes de que se complete la asignación de registros.

Habilitada en `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex ffold-mem-offsets
@opindex fno-fold-mem-offsets
-->

### -ffold-mem-offsets / -fno-fold-mem-offsets

Intenta eliminar instrucciones de suma incorporándolas a las cargas y escrituras de memoria.

Habilitada en los niveles `-O2` y `-O3`.

<!--
@opindex fcprop-registers
@opindex fno-cprop-registers
-->

### -fcprop-registers

Después de la asignación de registros y de la división de instrucciones posterior a dicha asignación, realiza una pasada de propagación de copias para intentar reducir las dependencias de planificación y, ocasionalmente, eliminar la copia.

Habilitada en los niveles `-O1`, `-O2`, `-O3` y `-Os`.

<!--
@opindex fprofile-correction
@opindex fno-profile-correction
-->

### -fprofile-correction

Los perfiles recopilados mediante un binario instrumentado para programas multihilo pueden ser incoherentes debido a actualizaciones de contadores que se han perdido. Cuando se especifica esta opción, GCC utiliza heurísticas para corregir o suavizar tales incoherencias. De manera predeterminada, GCC emite un mensaje de error cuando detecta un perfil incoherente.

Esta opción está habilitada por `-fauto-profile`.

<!--
@opindex fprofile-partial-training
@opindex fno-profile-partial-training
-->

### -fprofile-partial-training

Con `-fprofile-use`, todas las partes de los programas que no se ejecutan durante las ejecuciones de entrenamiento se optimizan agresivamente para tamaño en lugar de velocidad. En algunos casos no resulta práctico entrenar todas las posibles rutas calientes del programa. (Por ejemplo, puede contener funciones específicas de un hardware determinado y el entrenamiento puede no cubrir todas las configuraciones de hardware en las que posteriormente se ejecuta el programa). Con `-fprofile-partial-training` se ignora la realimentación de perfiles para todas las funciones que no se ejecutaron durante las ejecuciones de entrenamiento, haciendo que se optimicen como si se hubiesen compilado sin realimentación de perfiles. Esto produce mejor rendimiento cuando el entrenamiento no es representativo, a costa de un tamaño de código significativamente mayor.

<!--
@opindex fprofile-use
@opindex fno-profile-use
-->

### -fprofile-use / -fprofile-use=path

Habilita optimizaciones dirigidas por realimentación de perfiles y las siguientes optimizaciones, muchas de las cuales generalmente solo son rentables cuando se dispone de realimentación de perfiles:

~~~text
-fbranch-probabilities  -fprofile-values
-funroll-loops  -fpeel-loops  -ftracer  -fvpt
-finline-functions  -fipa-cp  -fipa-cp-clone  -fipa-bit-cp
-fpredictive-commoning  -fsplit-loops  -funswitch-loops
-fgcse-after-reload  -ftree-loop-vectorize  -ftree-slp-vectorize
-fvect-cost-model=dynamic  -ftree-loop-distribute-patterns
-fprofile-reorder-functions
~~~

Antes de poder utilizar esta opción, debe generar información de perfiles. Véase la sección 3.13, «Opciones de instrumentación de programas», para información sobre la opción `-fprofile-generate`.

De manera predeterminada, GCC emite un mensaje de error si los perfiles de realimentación no coinciden con el código fuente. Este error puede convertirse en una advertencia mediante `-Wno-error=coverage-mismatch`. Téngase en cuenta que esto puede dar lugar a código deficientemente optimizado. Además, de manera predeterminada, GCC también emite una advertencia si los perfiles de realimentación no existen (véase `-Wmissing-profile`).

Si se especifica *path*, GCC busca en *path* los archivos de datos de realimentación de perfiles. Véase `-fprofile-dir`.

<!--
@opindex fauto-profile
@opindex fno-auto-profile
-->

### -fauto-profile / -fauto-profile=path

Habilita optimizaciones dirigidas por realimentación basada en muestreo y las siguientes optimizaciones, muchas de las cuales generalmente solo son rentables cuando se dispone de realimentación de perfiles:

~~~text
-fbranch-probabilities  -fprofile-values
-funroll-loops  -fpeel-loops  -ftracer  -fvpt
-finline-functions  -fipa-cp  -fipa-cp-clone  -fipa-bit-cp
-fpredictive-commoning  -fsplit-loops  -funswitch-loops
-fgcse-after-reload  -ftree-loop-vectorize  -ftree-slp-vectorize
-fvect-cost-model=dynamic  -ftree-loop-distribute-patterns
-fprofile-correction
~~~

*path* es el nombre de un archivo que contiene información de perfiles AutoFDO. Si se omite, el valor predeterminado es `fbdata.afdo` en el directorio actual.

Para producir un archivo de datos de perfiles AutoFDO es necesario ejecutar el programa con la utilidad `perf` en un sistema objetivo GNU/Linux admitido. Para más información, véase [la documentación de perf](https://perfwiki.github.io/main/).

Por ejemplo:

~~~bash
perf record -e br_inst_retired:near_taken -b -o perf.data \
    -- your_program
~~~

A continuación, utilícese la herramienta `create_gcov` para convertir los datos de perfil sin procesar a un formato que GCC pueda utilizar. También se debe proporcionar a esta herramienta el binario del programa sin despojar de símbolos. Véase [AutoFDO](https://github.com/google/autofdo).

Por ejemplo:

~~~bash
create_gcov --binary=your_program.unstripped --profile=perf.data \
    --gcov=profile.afdo
~~~

<!--
@opindex fauto-profile-inlining
@opindex fno-auto-profile-inlining
-->

### -fauto-profile-inlining

Cuando se dispone de un perfil automático, expande en línea todas las funciones pertinentes que se expandieron en línea en la ejecución de entrenamiento, antes de leer la realimentación de perfiles. Esto mejora la sensibilidad al contexto del perfil. Habilitada de manera predeterminada.

<!-- @end table -->

Las siguientes opciones controlan el comportamiento del compilador respecto a la aritmética de coma flotante. Estas opciones establecen compromisos entre velocidad y corrección. Todas deben habilitarse específicamente.

<!--
@table @gcctabopt
@opindex fexcess-precision
-->

### -fexcess-precision=style

Esta opción permite controlar la precisión excedente en máquinas donde las operaciones de coma flotante tienen lugar en un formato con mayor precisión o rango que el estándar IEEE y los tipos de coma flotante de intercambio. Un ejemplo de tal objetivo es la coma flotante x87 de los procesadores x86, que utiliza internamente una representación de 80 bits en lugar del formato IEEE de 64 bits. Para la mayoría de los programas, la precisión excedente es inocua, pero algunos programas pueden depender de los requisitos de los estándares de los lenguajes C o C++ para el tratamiento de los valores IEEE.

De manera predeterminada está en vigor `-fexcess-precision=fast`; esto significa que las operaciones pueden realizarse con una precisión más amplia que la de los tipos especificados en el código fuente si ello produce código más rápido, y no es predecible cuándo se realiza el redondeo a los tipos especificados en el código fuente. Al compilar C o C++, si se especifica `-fexcess-precision=standard`, la precisión excedente sigue las reglas especificadas en ISO C99 o C++; en particular, tanto las conversiones explícitas de tipo como las asignaciones hacen que los valores se redondeen a sus tipos semánticos (mientras que `-ffloat-store` solo afecta a las asignaciones). Esta opción está habilitada de manera predeterminada para C o C++ si se utiliza una opción de conformidad estricta como `-std=c99` o `-std=c++17`. `-ffast-math` habilita `-fexcess-precision=fast` de manera predeterminada, independientemente de que se utilice una opción de conformidad estricta. Si se especifica `-fexcess-precision=16`, las constantes y los resultados de expresiones de tipos `_Float16` y `__bf16` se calculan sin precisión excedente.

<!-- @opindex mfpmath -->

`-fexcess-precision=standard` no está implementada para lenguajes distintos de C o C++. En x86 no tiene efecto si se especifica `-mfpmath=sse` o `-mfpmath=sse+387`; en el primer caso se aplica la semántica IEEE sin precisión excedente y, en el segundo, el redondeo es impredecible.

<!--
@opindex ffloat-store
@opindex fno-float-store
-->

### -ffloat-store

No almacena variables de coma flotante en registros e inhibe otras opciones que podrían cambiar si un valor de coma flotante se obtiene de un registro o de memoria. Esta opción ha sido generalmente sustituida por `-fexcess-precision=standard`, que es más general. Si se utiliza `-ffloat-store`, puede ser necesario modificar el programa para almacenar explícitamente cálculos intermedios en variables temporales, puesto que `-ffloat-store` solo realiza el redondeo al formato IEEE en las asignaciones y no en las conversiones explícitas de tipo como hace `-fexcess-precision=standard`.

<!--
@opindex ffast-math
@opindex fno-fast-math
-->

### -ffast-math

Establece las opciones `-fno-math-errno`, `-funsafe-math-optimizations`, `-ffinite-math-only`, `-fno-rounding-math`, `-fno-signaling-nans`, `-fcx-limited-range` y `-fexcess-precision=fast`.

Esta opción hace que se defina la macro del preprocesador `__FAST_MATH__`.

Ninguna opción `-O`, aparte de `-Ofast`, activa esta opción, ya que puede producir resultados incorrectos en programas que dependen de una implementación exacta de las reglas/especificaciones IEEE o ISO para las funciones matemáticas. Sin embargo, puede producir código más rápido para programas que no necesitan las garantías de estas especificaciones.

<!--
@opindex fno-math-errno
@opindex fmath-errno
-->

### -fno-math-errno

No establece `errno` después de llamar a funciones matemáticas que se ejecutan mediante una sola instrucción, por ejemplo, `sqrt`. Un programa que depende de las excepciones IEEE para el tratamiento de errores matemáticos puede querer utilizar este indicador para ganar velocidad manteniendo la compatibilidad con la aritmética IEEE.

Ninguna opción `-O`, aparte de `-Ofast`, activa esta opción, ya que puede producir resultados incorrectos en programas que dependen de una implementación exacta de las reglas/especificaciones IEEE o ISO para las funciones matemáticas. Sin embargo, puede producir código más rápido para programas que no necesitan las garantías de estas especificaciones.

El valor predeterminado es `-fmath-errno`.

En sistemas Darwin, la biblioteca matemática nunca establece `errno`. Por tanto, no hay razón para que el compilador considere la posibilidad de que lo haga, y `-fno-math-errno` es el valor predeterminado.

<!--
@opindex funsafe-math-optimizations
@opindex fno-unsafe-math-optimizations
-->

### -funsafe-math-optimizations

Permite optimizaciones de aritmética de coma flotante que (a) presuponen que los argumentos y resultados son válidos y (b) pueden infringir los estándares IEEE o ANSI. Cuando se utiliza en tiempo de enlace, puede incluir bibliotecas o archivos de arranque que cambien la palabra de control predeterminada de la FPU u otras optimizaciones similares.

Ninguna opción `-O`, aparte de `-Ofast`, activa esta opción, ya que puede producir resultados incorrectos para programas que dependen de una implementación exacta de las reglas/especificaciones IEEE o ISO para funciones matemáticas. Sin embargo, puede producir código más rápido para programas que no requieren las garantías de estas especificaciones. Habilita `-fno-signed-zeros`, `-fno-trapping-math`, `-fassociative-math` y `-freciprocal-math`.

El valor predeterminado es `-fno-unsafe-math-optimizations`.

<!--
@opindex fassociative-math
@opindex fno-associative-math
-->

### -fassociative-math

Permite reasociar operandos en series de operaciones de coma flotante. Esto infringe el estándar de los lenguajes ISO C y C++ al poder cambiar el resultado del cálculo. NOTA: la reordenación puede cambiar el signo de cero, ignorar NaN e inhibir o crear subdesbordamientos o desbordamientos (y, por tanto, no puede utilizarse en código que dependa del comportamiento del redondeo, como `(x + 2**52) - 2**52`). También puede reordenar comparaciones de coma flotante, por lo que no debe utilizarse cuando se requieren comparaciones ordenadas. Esta opción requiere que estén en vigor tanto `-fno-signed-zeros` como `-fno-trapping-math`. Además, no tiene mucho sentido con `-frounding-math`. Para Fortran, la opción se habilita automáticamente cuando están en vigor tanto `-fno-signed-zeros` como `-fno-trapping-math`.

El valor predeterminado es `-fno-associative-math`.

<!--
@opindex freciprocal-math
@opindex fno-reciprocal-math
-->

### -freciprocal-math

Permite utilizar el recíproco de un valor en lugar de dividir por el valor, si ello permite optimizaciones. Por ejemplo, `x / y` puede sustituirse por `x * (1/y)`, lo que resulta útil si `(1/y)` está sujeto a eliminación de subexpresiones comunes. Téngase en cuenta que esto pierde precisión y aumenta el número de operaciones de coma flotante sobre el valor.

El valor predeterminado es `-fno-reciprocal-math`.

<!--
@opindex ffinite-math-only
@opindex fno-finite-math-only
-->

### -ffinite-math-only

Permite optimizaciones de aritmética de coma flotante que presuponen que los argumentos y los resultados no son NaN ni infinitos positivos o negativos.

Ninguna opción `-O`, aparte de `-Ofast`, activa esta opción, ya que puede producir resultados incorrectos en programas que dependen de una implementación exacta de las reglas/especificaciones IEEE o ISO para las funciones matemáticas. Sin embargo, puede producir código más rápido para programas que no requieren las garantías de estas especificaciones.

El valor predeterminado es `-fno-finite-math-only`.

<!--
@opindex fno-signed-zeros
@opindex fsigned-zeros
-->

### -fno-signed-zeros

Permite optimizaciones de aritmética de coma flotante que ignoran el signo de cero. La aritmética IEEE especifica el comportamiento de los valores distintos +0.0 y −0.0, lo que prohíbe simplificar expresiones como x+0.0 o 0.0*x (incluso con `-ffinite-math-only`). Esta opción implica que el signo de un resultado cero no es significativo.

El valor predeterminado es `-fsigned-zeros`.

<!--
@opindex fno-trapping-math
@opindex ftrapping-math
-->

### -fno-trapping-math

Compila código presuponiendo que las operaciones de coma flotante no pueden generar trampas visibles para el usuario. Estas trampas incluyen división por cero, desbordamiento, subdesbordamiento, resultado inexacto y operación inválida. Esta opción requiere que esté en vigor `-fno-signaling-nans`. Establecer esta opción puede permitir código más rápido si, por ejemplo, se depende de la aritmética IEEE «sin interrupción» (non-stop).

Ninguna opción `-O`, aparte de `-Ofast`, activa esta opción, ya que puede producir resultados incorrectos en programas que dependen de una implementación exacta de las reglas/especificaciones IEEE o ISO para funciones matemáticas.

El valor predeterminado es `-ftrapping-math`.

Futuras versiones de GCC pueden proporcionar un control más fino de este ajuste mediante la directiva `FENV_ACCESS` de C99. Esta opción de línea de órdenes se utilizará junto con `-frounding-math` para especificar el estado predeterminado de `FENV_ACCESS`.

<!--
@opindex frounding-math
@opindex fno-rounding-math
-->

### -frounding-math

Deshabilita transformaciones y optimizaciones que presuponen el comportamiento predeterminado de redondeo de coma flotante (redondeo al más próximo). Esta opción debe especificarse para programas que cambian dinámicamente el modo de redondeo de coma flotante o que pueden ejecutarse con un modo de redondeo no predeterminado. Esta opción deshabilita el plegado de constantes de expresiones de coma flotante en tiempo de compilación (que puede verse afectado por el modo de redondeo) y las transformaciones aritméticas que no son seguras en presencia de modos de redondeo dependientes del signo.

El valor predeterminado es `-fno-rounding-math`.

Esta opción es experimental y actualmente no garantiza deshabilitar todas las optimizaciones de GCC afectadas por el modo de redondeo. Futuras versiones de GCC pueden proporcionar un control más fino de este ajuste mediante la directiva `FENV_ACCESS` de C99. Esta opción de línea de órdenes se utilizará junto con `-ftrapping-math` para especificar el estado predeterminado de `FENV_ACCESS`.

<!--
@opindex fsignaling-nans
@opindex fno-signaling-nans
-->

### -fsignaling-nans

Compila código presuponiendo que los NaN señalizantes IEEE pueden generar trampas visibles para el usuario durante operaciones de coma flotante. Establecer esta opción deshabilita optimizaciones que pueden cambiar el número de excepciones visibles con NaN señalizantes. Esta opción implica `-ftrapping-math`.

Esta opción hace que se defina la macro del preprocesador `__SUPPORT_SNAN__`.

El valor predeterminado es `-fno-signaling-nans`.

Esta opción es experimental y actualmente no garantiza deshabilitar todas las optimizaciones de GCC que afectan al comportamiento de los NaN señalizantes.

<!--
@opindex fsingle-precision-constant
@opindex fno-single-precision-constant
-->

### -fsingle-precision-constant

Trata las constantes de coma flotante como de precisión simple en lugar de convertirlas implícitamente en constantes de doble precisión.

<!--
@opindex fcx-limited-range
@opindex fno-cx-limited-range
-->

### -fcx-limited-range

Cuando se habilita, esta opción establece que no se necesita un paso de reducción de rango al realizar división compleja. Además, no se comprueba si el resultado de una multiplicación o división compleja es `NaN + I*NaN` ni se intenta recuperar la situación en ese caso. La opción está habilitada por `-ffast-math`.

Esta opción controla el ajuste predeterminado de la directiva ISO C99 `CX_LIMITED_RANGE`. No obstante, la opción se aplica a todos los lenguajes.

<!--
@opindex fcx-fortran-rules
@opindex fno-cx-fortran-rules
-->

### -fcx-fortran-rules

La multiplicación y la división complejas siguen las reglas de Fortran. Se realiza reducción de rango como parte de la división compleja, pero no se comprueba si el resultado de una multiplicación o división compleja es `NaN + I*NaN` ni se intenta recuperar la situación en ese caso.

<!--
@opindex fcx-method
-->

### -fcx-method=method

La multiplicación y la división complejas siguen el *method* indicado. El argumento *method* debe ser uno de `limited-range`, `fortran` o `stdc`.

El valor predeterminado es respetar las restricciones específicas del lenguaje, lo que significa `fortran` para Fortran y `stdc` en los demás casos.

<!-- @end table -->

Las siguientes opciones controlan optimizaciones que pueden mejorar el rendimiento, pero que no están habilitadas por ninguna opción `-O`. Esta sección incluye opciones experimentales que pueden producir código defectuoso.

<!--
@table @gcctabopt
@opindex fbranch-probabilities
@opindex fno-branch-probabilities
-->

### -fbranch-probabilities

Después de ejecutar un programa compilado con `-fprofile-arcs` (véase la sección 3.13, «Opciones de instrumentación de programas»), puede compilarlo una segunda vez utilizando `-fbranch-probabilities`, para mejorar las optimizaciones en función del número de veces que se tomó cada rama. Cuando termina un programa compilado con `-fprofile-arcs`, guarda los recuentos de ejecución de aristas en un archivo llamado `sourcename.gcda` por cada archivo fuente. La información de este archivo de datos depende mucho de la estructura del código generado, por lo que debe utilizar el mismo código fuente y las mismas opciones de optimización para ambas compilaciones. Véanse los detalles de la denominación de archivos en `-fprofile-arcs`.

Con `-fbranch-probabilities`, GCC coloca una nota `REG_BR_PROB` en cada `JUMP_INSN` y `CALL_INSN`. Estas pueden utilizarse para mejorar la optimización. Actualmente solo se utilizan en un lugar: en `reorg.cc`, en lugar de adivinar qué ruta es más probable que tome un salto, se utilizan los valores `REG_BR_PROB` para determinar exactamente qué ruta se toma con mayor frecuencia.

Habilitada por `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fprofile-values
@opindex fno-profile-values
-->

### -fprofile-values

Si se combina con `-fprofile-arcs`, añade código para recopilar algunos datos sobre valores de expresiones del programa.

Con `-fbranch-probabilities`, vuelve a leer los datos recopilados al perfilar los valores de las expresiones para utilizarlos en optimizaciones.

Habilitada por `-fprofile-generate`, `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fprofile-reorder-functions
@opindex fno-profile-reorder-functions
-->

### -fprofile-reorder-functions

La reordenación de funciones basada en instrumentación de perfiles recopila el momento de primera ejecución de cada función y ordena estas funciones en orden ascendente, con el fin de optimizar el arranque del programa mediante una carga más eficiente de los segmentos de texto.

Habilitada con `-fprofile-use`.

<!--
@opindex fvpt
@opindex fno-vpt
-->

### -fvpt

Si se combina con `-fprofile-arcs`, esta opción indica al compilador que añada código para recopilar información sobre los valores de las expresiones.

Con `-fbranch-probabilities`, vuelve a leer los datos recopilados y realiza efectivamente las optimizaciones basadas en ellos. Actualmente, las optimizaciones incluyen la especialización de operaciones de división utilizando el conocimiento sobre el valor del denominador.

Habilitada con `-fprofile-use` y `-fauto-profile`.

<!--
@opindex frename-registers
@opindex fno-rename-registers
-->

### -frename-registers

Intenta evitar dependencias falsas en el código planificado utilizando registros sobrantes después de la asignación de registros. Esta optimización beneficia principalmente a procesadores con muchos registros. Sin embargo, dependiendo del formato de información de depuración adoptado por el objetivo, puede imposibilitar la depuración, puesto que las variables ya no permanecen en un «registro de origen».

Habilitada de manera predeterminada con `-funroll-loops`.

<!--
@opindex fschedule-fusion
@opindex fno-schedule-fusion
-->

### -fschedule-fusion

Realiza una pasada dependiente del objetivo sobre el flujo de instrucciones para planificar juntas las instrucciones del mismo tipo, porque la máquina objetivo puede ejecutarlas de forma más eficiente si son adyacentes en el flujo de instrucciones.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex fdep-fusion
@opindex fno-dep-fusion
-->

### -fdep-fusion

Detecta pares de macrooperaciones fusionables que consisten en instrucciones de un solo uso y sus usos, y coloca esos pares juntos en el flujo de instrucciones para aumentar las oportunidades de fusión en el hardware. Esta pasada se ejecuta una vez antes de la asignación de registros y otra antes del renombrado de registros.

Habilitada en los niveles `-O2`, `-O3` y `-Os`.

<!--
@opindex ftracer
@opindex fno-tracer
-->

### -ftracer

Realiza duplicación de colas para aumentar el tamaño de los superbloques. Esta transformación simplifica el flujo de control de la función y permite que otras optimizaciones hagan mejor su trabajo.

Habilitada por `-fprofile-use` y `-fauto-profile`.

<!--
@opindex funroll-loops
@opindex fno-unroll-loops
-->

### -funroll-loops

Desenrolla bucles cuyo número de iteraciones puede determinarse en tiempo de compilación o al entrar en el bucle. `-funroll-loops` implica `-frerun-cse-after-loop`, `-fweb` y `-frename-registers`. También activa el pelado completo de bucles (es decir, la eliminación completa de bucles con un número pequeño y constante de iteraciones). Esta opción aumenta el tamaño del código y puede o no hacer que se ejecute más rápido.

Habilitada por `-fprofile-use` y `-fauto-profile`.

<!--
@opindex funroll-all-loops
@opindex fno-unroll-all-loops
-->

### -funroll-all-loops

Desenrolla todos los bucles, incluso si su número de iteraciones es incierto cuando se entra en el bucle. Esto suele hacer que los programas se ejecuten más lentamente. `-funroll-all-loops` implica las mismas opciones que `-funroll-loops`.

<!--
@opindex fpeel-loops
@opindex fno-peel-loops
-->

### -fpeel-loops

Pela bucles sobre los que existe información suficiente de que no realizan muchas iteraciones (procedente de realimentación de perfiles o análisis estático). También activa el pelado completo de bucles (es decir, la eliminación completa de bucles con un número pequeño y constante de iteraciones).

Habilitada por `-O3`, `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fno-malloc-dce
@opindex fmalloc-dce
-->

### -fmalloc-dce

Controla si `malloc` (y sus variantes como `calloc` o `strdup`) puede eliminarse mediante optimización, siempre que su valor de retorno solo se utilice como parámetro de una llamada a `free` o se compare con `NULL`. Si se utiliza `-fmalloc-dce=1`, solo se permiten llamadas a `free`, mientras que con `-fmalloc-dce=2` también se consideran seguras de eliminar las comparaciones con el puntero `NULL`.

El valor predeterminado es `-fmalloc-dce=2`. Véase también `-fallocation-dce`.

<!--
@opindex fmove-loop-invariants
@opindex fno-move-loop-invariants
-->

### -fmove-loop-invariants

Habilita la pasada de desplazamiento de invariantes de bucle en el optimizador de bucles RTL. Habilitada en el nivel `-O1` y superiores, excepto en `-Og`.

<!--
@opindex fmove-loop-stores
@opindex fno-move-loop-stores
-->

### -fmove-loop-stores

Habilita la pasada de desplazamiento de escrituras de bucle en el optimizador de bucles GIMPLE. Esto desplaza escrituras invariantes a un punto posterior al final del bucle a cambio de mantener el valor almacenado en un registro a lo largo de la iteración. Téngase en cuenta que, para que esta opción tenga efecto, también debe estar habilitada `-ftree-loop-im`. Habilitada en el nivel `-O1` y superiores, excepto en `-Og`.

<!--
@opindex fsplit-loops
@opindex fno-split-loops
-->

### -fsplit-loops

Divide un bucle en dos si contiene una condición que es siempre verdadera para un lado del espacio de iteraciones y falsa para el otro.

Habilitada por `-fprofile-use` y `-fauto-profile`.

<!--
@opindex funswitch-loops
@opindex fno-unswitch-loops
-->

### -funswitch-loops

Desplaza fuera del bucle las ramas con condiciones invariantes en el bucle, con duplicados del bucle en ambas ramas (modificados según el resultado de la condición).

Habilitada por `-fprofile-use` y `-fauto-profile`.

<!--
@opindex fversion-loops-for-strides
@opindex fno-version-loops-for-strides
-->

### -fversion-loops-for-strides

Si un bucle itera sobre un array con un paso variable, crea otra versión del bucle que presupone que el paso es siempre uno. Por ejemplo:

~~~c
for (int i = 0; i < n; ++i)
  x[i * stride] = ...;
~~~

se convierte en:

~~~c
if (stride == 1)
  for (int i = 0; i < n; ++i)
    x[i] = ...;
else
  for (int i = 0; i < n; ++i)
    x[i * stride] = ...;
~~~

Esto resulta particularmente útil para arrays de forma asumida en Fortran, donde (por ejemplo) permite una mejor vectorización presuponiendo accesos contiguos. Este indicador está habilitado de manera predeterminada en `-O3`. También lo habilitan `-fprofile-use` y `-fauto-profile`.

<!--
@opindex ffunction-sections
@opindex fno-function-sections
@opindex fdata-sections
@opindex fno-data-sections
-->

### -ffunction-sections / -fdata-sections

Coloca cada función o elemento de datos en su propia sección en el archivo de salida, si el objetivo admite secciones arbitrarias. El nombre de la función o del elemento de datos determina el nombre de la sección en el archivo de salida.

Utilícense estas opciones en sistemas donde el enlazador pueda realizar optimizaciones para mejorar la localidad de referencia en el espacio de instrucciones. La mayoría de los sistemas que utilizan el formato de objetos ELF tienen enlazadores con tales optimizaciones. En AIX, el enlazador reorganiza secciones (CSECT) basándose en el grafo de llamadas. El efecto sobre el rendimiento varía.

Junto con la recolección de basura del enlazador (opción `--gc-sections` del enlazador), estas opciones pueden producir ejecutables enlazados estáticamente de menor tamaño (después de eliminar símbolos).

En sistemas ELF/DWARF, estas opciones no degradan la calidad de la información de depuración. Podría haber problemas con otros formatos de archivo objeto/información de depuración.

Utilícense estas opciones únicamente cuando ello aporte beneficios significativos. Cuando se especifican estas opciones, el ensamblador y el enlazador crean archivos objeto y ejecutables mayores y también son más lentos. Estas opciones afectan a la generación de código. Impiden optimizaciones por parte del compilador y del ensamblador que utilizan ubicaciones relativas dentro de una unidad de traducción, puesto que las ubicaciones se desconocen hasta el tiempo de enlace. Un ejemplo de tal optimización es la relajación de llamadas a instrucciones de llamada corta.

<!--
@opindex fstdarg-opt
@opindex fno-stdarg-opt
-->

### -fstdarg-opt

Optimiza el prólogo de funciones de argumentos variádicos respecto al uso de dichos argumentos.

<!--
@opindex fsection-anchors
@opindex fno-section-anchors
-->

### -fsection-anchors

Intenta reducir el número de cálculos de direcciones simbólicas utilizando símbolos «ancla» compartidos para direccionar objetos cercanos. Esta transformación puede ayudar a reducir el número de entradas y accesos a la GOT en algunos objetivos.

Por ejemplo, la implementación de la siguiente función `foo`:

~~~c
static int a, b, c;
int foo (void) { return a + b + c; }
~~~

normalmente calcula las direcciones de las tres variables, pero si se compila con `-fsection-anchors`, accede a las variables desde un punto de anclaje común. El efecto es similar al siguiente pseudocódigo (que no es C válido):

~~~c
int foo (void)
{
  register int *xr = &x;
  return xr[&a - &x] + xr[&b - &x] + xr[&c - &x];
}
~~~

No todos los objetivos admiten esta opción.

<!--
@opindex fzero-call-used-regs
-->

### -fzero-call-used-regs=choice

Pone a cero los registros utilizados por llamadas al retornar de una función para aumentar la seguridad del programa, ya sea mitigando ataques de programación orientada a retornos (ROP) o evitando fugas de información a través de registros.

Los posibles valores de *choice* son los mismos que para el atributo `zero_call_used_regs` (véase «Atributos comunes»). El valor predeterminado es `skip`.

Se puede controlar este comportamiento para una función concreta utilizando el atributo de función `zero_call_used_regs` (véase «Atributos comunes»).

<!--
@end table
-->

---

**Nota editorial:** se conservan las listas de opciones originales y las marcas de índice. Los cuatro fragmentos adjuntos 0052–0055 coinciden por SHA de blob con la rama de exportación. Se conserva la redacción del original sobre la región one de IRA, la lista de optimizaciones y las referencias cruzadas; pendientes de cotejo editorial. Los cuatro adjuntos 0056–0059 se han cotejado mediante git hash-object con la rama de exportación. Se mantienen los ejemplos Fortran y C, las listas de indicadores de parcheo en vivo y las alternativas de inicialización. Se conserva la redacción del original sobre interposición de variables, C++26 y el rango con sesgo 160..400, pendiente de cotejo editorial. Se completa la entrada -ftrivial-auto-var-init con el comienzo de 0060. Se conservan las grafías originales «printf of fprintf», snprint, setjump/longjump y la referencia a bucles en -falign-jumps; requieren cotejo editorial. Los cuatro adjuntos 0060–0063 se cotejaron mediante git hash-object con la rama de exportación. Se ha reunido la entrada -flto que continúa de 0062 a 0063, conservando los cinco ejemplos y los supuestos del original, incluida la redacción sobre funciones y variables estáticas en -fwhole-program. Las marcas de índice finales de 0063 preceden a la entrada que empieza en 0064. Los tres adjuntos 0064–0066 coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conservan las listas de opciones de PGO y AutoFDO y los seis ejemplos, incluido el pseudocódigo no válido en C identificado por el original. Se mantiene la afirmación del manual sobre `reorg.cc` y las opciones experimentales; queda pendiente cotejo editorial. La sección queda completa según la cola; no se ha realizado el cotejo completo con el HTML oficial ni la revisión humana. No se han ejecutado ensayos.

**Continuación:** [3.13 — Opciones de instrumentación de programas](03-13-instrumentacion.md), iniciada con el bloque 0067.

[Anterior: 3.11](03-11-depuracion.md) · [Índice](README.md) · [Siguiente: 3.13](03-13-instrumentacion.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
