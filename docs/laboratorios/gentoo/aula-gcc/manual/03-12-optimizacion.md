# 3.12. Opciones que controlan la optimización

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0052–0053; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 13307–13835](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L13307-L13835) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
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

Según el objetivo y cómo se haya configurado GCC, en cada nivel `-O` puede habilitarse un conjunto de optimizaciones ligeramente distinto del que se enumera aquí. Puede invocar GCC con `-Q --help=optimizers` para conocer el conjunto exacto de optimizaciones habilitadas en cada nivel. Véase la sección 3.2, «Opciones que controlan el tipo de salida», para consultar ejemplos.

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

GCC habilita esta opción de manera predeterminada. Si desea obligar al compilador a comprobar si se hace referencia a una variable, independientemente de que esté activada la optimización, utilice `-fno-keep-static-consts`.

<!--
@opindex fmerge-constants
@opindex fno-merge-constants
-->

---

**Nota editorial:** se conservan las listas de opciones originales y las marcas de índice. Los fragmentos adjuntos 0052–0053 coinciden con la rama de exportación. La sección continúa en 0054; no se ha realizado el cotejo completo con el HTML oficial ni la revisión humana. No se han ejecutado ensayos.

**Punto de continuación:** bloque `0054-03-12-invoke.texi`, líneas 13836–14084; entrada `-fmerge-constants`.

[Anterior: 3.11](03-11-depuracion.md) · [Índice](README.md)
