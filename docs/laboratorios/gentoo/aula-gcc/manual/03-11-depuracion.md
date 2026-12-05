# 3.11. Opciones para depurar programas

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción de la sección completa según la cola Texinfo, bloques 0049–0051; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 12779–13306](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L12779-L13306) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!--
@node Debugging Options
@cindex options, debugging
@cindex debugging information options
-->

Para indicar a GCC que emita información adicional destinada a un depurador, en casi todos los casos basta con añadir `-g` a las demás opciones. Algunos formatos de depuración pueden coexistir (como DWARF con CTF) cuando cada uno se habilita explícitamente añadiendo su opción de línea de órdenes correspondiente.

GCC permite utilizar `-g` con `-O`. Los atajos que toma el código optimizado pueden resultar sorprendentes en ocasiones: algunas variables declaradas pueden no existir en absoluto; el flujo de control puede desplazarse brevemente a lugares inesperados; algunas sentencias pueden no ejecutarse porque calculan resultados constantes o sus valores ya están disponibles; otras pueden ejecutarse en lugares distintos porque se han desplazado fuera de los bucles. Sin embargo, es posible depurar la salida optimizada. Esto hace razonable utilizar el optimizador para programas que podrían contener errores.

Si no utiliza otra opción de optimización, considérese utilizar `-Og` (véase la sección 3.12, opciones de optimización) con `-g`. Si no se especifica ninguna opción `-O`, algunas pasadas del compilador que recopilan información útil para la depuración no se ejecutan en absoluto, por lo que `-Og` puede proporcionar una mejor experiencia de depuración.

<!--
@table @gcctabopt
@opindex g
@opindex debug
-->

### -g / --debug

Genera información de depuración en el formato nativo del sistema operativo (stabs, COFF, XCOFF o DWARF). GDB puede trabajar con esta información.

En la mayoría de los sistemas que utilizan stabs, `-g` habilita información adicional que solo GDB puede utilizar; mejora la depuración en GDB, pero probablemente hará que otros depuradores fallen o se nieguen a leer el programa. Si se desea controlar con certeza si se genera dicha información adicional, utilícese `-gvms` (véase más abajo).

<!--
@opindex ggdb
-->

### -ggdb

Genera información de depuración para utilizar con GDB. Esto significa utilizar el formato más expresivo disponible (DWARF, stabs o el formato nativo si no se admite ninguno de los anteriores), incluidas las extensiones de GDB siempre que sea posible.

<!--
@opindex gdwarf
-->

### -gdwarf / -gdwarf-version

Genera información de depuración en formato DWARF (si está admitido). El valor de *version* puede ser 2, 3, 4 o 5; el predeterminado para la mayoría de los objetivos es 5 (excepto VxWorks, TPF y Darwin/macOS, cuyo valor predeterminado es 2, y AIX, cuyo valor predeterminado es 4).

Téngase en cuenta que, con DWARF versión 2, algunas adaptaciones a plataformas requieren y utilizan siempre ciertas extensiones no conflictivas de DWARF 3 en las tablas de desenrollado de pila.

La versión 4 puede requerir GDB 7.0 y `-fvar-tracking-assignments` para obtener el máximo beneficio. La versión 5 requiere GDB 8.0 o posterior.

GCC ya no admite DWARF versión 1, que es sustancialmente distinta de la versión 2 y posteriores. Por razones históricas, otras opciones relacionadas con DWARF, como `-fno-dwarf2-cfi-asm`), conservan una referencia a DWARF versión 2 en su nombre, pero se aplican a todas las versiones de DWARF admitidas actualmente.

<!--
@opindex gbtf
-->

### -gbtf

Solicita información de depuración BTF. BTF es el formato de depuración predeterminado para el objetivo eBPF. En otros objetivos, como x86, puede generarse información BTF junto con información DWARF cuando se habilitan explícitamente ambos formatos mediante sus respectivas opciones de línea de órdenes.

<!--
@opindex gprune-btf
@opindex gno-prune-btf
-->

### -gprune-btf / -gno-prune-btf

Poda la información BTF antes de emitirla. Al podar, solo se emitirá información de tipos para los tipos utilizados por variables globales y funciones de ámbito de archivo. Si se compila para el objetivo BPF con BPF CO-RE habilitado, también se emitirá información de tipos para los tipos utilizados en reubicaciones BPF CO-RE. Además, los tipos struct y union a los que solo se hace referencia mediante punteros desde miembros de otros tipos struct o union se podarán y sustituirán por BTF_KIND_FWD, como si esos tipos solo estuvieran presentes en la entrada como declaraciones adelantadas.

Esta opción reduce considerablemente el tamaño de la información BTF generada, pero con una pérdida significativa de la cantidad de información detallada de tipos. Es útil principalmente al compilar para el objetivo BPF, para minimizar el tamaño del objeto resultante y eliminar información BTF que no es inmediatamente pertinente para el proceso de carga del programa BPF.

Está habilitada de manera predeterminada para el objetivo BPF al generar información BTF.

<!--
@opindex gctf
-->

### -gctf / -gctflevel

Solicita información de depuración CTF y utiliza *level* para especificar cuánta debe generarse. Si se especifica `-gctf` sin un valor para *level*, el nivel predeterminado de información de depuración CTF es 2.

Puede generarse información CTF junto con información DWARF cuando se habilitan explícitamente ambos formatos mediante sus respectivas opciones de línea de órdenes.

El nivel 0 no genera ninguna información CTF. Así, `-gctf0` anula `-gctf`.

El nivel 1 genera información CTF únicamente para trazas de llamadas hacia atrás. Incluye información sobre los puntos de llamada, pero no información de tipos.

El nivel 2 genera información de tipos únicamente para entidades (funciones, objetos de datos, etc.) de ámbito de archivo o global.

<!--
@opindex gvms
-->

### -gvms

Genera información de depuración en formato Alpha/VMS (si está admitido). Es el formato que utiliza DEBUG en sistemas Alpha/VMS.

<!--
@opindex gcodeview
@opindex gno-codeview
-->

### -gcodeview

Genera información de depuración en formato CodeView (si está admitido). Es el formato que utiliza Microsoft Visual C++ en Windows.

### -glevel / -ggdblevel / -gvmslevel

Solicita información de depuración y utiliza además *level* para especificar cuánta información. El nivel predeterminado es 2.

El nivel 0 no genera ninguna información de depuración. Así, `-g0` anula `-g`.

El nivel 1 genera información mínima, suficiente para realizar trazas de llamadas hacia atrás en partes del programa que no se pretende depurar. Incluye descripciones de funciones y variables externas y tablas de números de línea, pero no información sobre variables locales.

El nivel 2 es el ajuste normal para generar código depurable. La salida incluye toda la información del nivel 1, además de información sobre variables locales y typedefs, para permitir recorrer el código paso a paso y examinar su estado. Para C++, también se emite información adicional que ayuda a depurar funciones de espacios de nombres, clases y plantillas.

El nivel 3 incluye información adicional, como todas las definiciones de macros presentes en el programa. Algunos depuradores admiten la expansión de macros cuando se utiliza `-g3`.

Si se utilizan varias opciones `-g`, con o sin números de nivel, la última es la efectiva.

`-gdwarf` no acepta un nivel de depuración concatenado, para evitar confusión con `-gdwarf-level`. Utilícese en su lugar una opción adicional `-glevel` para cambiar el nivel de depuración de DWARF.

<!--
@opindex feliminate-unused-debug-symbols
@opindex fno-eliminate-unused-debug-symbols
-->

### -fno-eliminate-unused-debug-symbols

De manera predeterminada, no se genera información de depuración para los símbolos que no se utilizan realmente. Utilícese esta opción si se desea información para todos los símbolos.

<!--
@opindex femit-class-debug-always
@opindex fno-emit-class-debug-always
-->

### -femit-class-debug-always

En lugar de emitir información de depuración para una clase C++ en un solo archivo objeto, emítala en todos los archivos objeto que utilizan la clase. Esta opción solo debería utilizarse con depuradores incapaces de manejar la forma en que GCC emite normalmente información de depuración para clases, porque aumenta su tamaño hasta un factor de dos.

<!--
@opindex fmerge-debug-strings
@opindex fno-merge-debug-strings
-->

### -fno-merge-debug-strings

Indica al enlazador que no fusione cadenas idénticas de la información de depuración de distintos archivos objeto. No todos los ensambladores o enlazadores admiten la fusión. La fusión disminuye el tamaño de la información de depuración en el archivo de salida a costa de aumentar el tiempo de procesamiento del enlace. Está habilitada de manera predeterminada.

<!--
@opindex fdebug-prefix-map
-->

### -fdebug-prefix-map=old=new

Al compilar archivos que residen en el directorio *old*, registra información de depuración que los describe como si residieran en el directorio *new*. Esto puede utilizarse para sustituir una ruta del momento de construcción por una del momento de instalación en la información de depuración. También se puede cambiar una ruta absoluta a una relativa utilizando `.` como *new*. Esto puede producir construcciones más reproducibles, independientes de la ubicación, pero puede requerir una orden adicional para indicar a GDB dónde encontrar los archivos fuente. Véanse también `-ffile-prefix-map` y `-fcanon-prefix-map`.

<!--
@opindex fvar-tracking
@opindex fno-var-tracking
-->

### -fvar-tracking

Ejecuta la pasada de seguimiento de variables. Calcula dónde se almacenan las variables en cada posición del código. A continuación se genera mejor información de depuración (si el formato la admite).

Está habilitada de manera predeterminada al compilar con optimización (`-Os`, `-O`, `-O2`, …), información de depuración (`-g`) y un formato que la admita.

<!--
@opindex fvar-tracking-assignments
@opindex fno-var-tracking-assignments
-->

### -fvar-tracking-assignments

Anota las asignaciones a variables de usuario al principio de la compilación e intenta conservar las anotaciones a lo largo de toda la compilación hasta el final, para mejorar la información de depuración mientras se optimiza. Se recomienda utilizar `-gdwarf-4` junto con ella.

Puede habilitarse incluso si el seguimiento de variables está deshabilitado, en cuyo caso se crean y mantienen anotaciones, pero se descartan al final. De manera predeterminada, este indicador se habilita junto con `-fvar-tracking`, excepto cuando está habilitada la planificación selectiva.

<!--
@opindex fvar-tracking-uninit
@opindex fno-var-tracking-uninit
-->

### -fvar-tracking-uninit / -fno-var-tracking-uninit

Realiza el seguimiento de variables y también marca las variables no inicializadas en la información de depuración.

Este indicador está habilitado de manera predeterminada por `-fvar-tracking`; también implica `-fvar-tracking`. Para realizar seguimiento de variables sin marcar variables no inicializadas, utilícese `-fvar-tracking` `-fno-var-tracking-uninit`.

<!--
@opindex gsplit-dwarf
@opindex gno-split-dwarf
-->

### -gsplit-dwarf

Si está habilitada la información DWARF, separa tanta información de depuración como sea posible en un archivo de salida independiente con la extensión `.dwo`. Esta opción permite al sistema de construcción evitar enlazar archivos con información de depuración. Para ser útil, requiere un depurador capaz de leer archivos `.dwo`.

<!--
@opindex gdwarf32
@opindex gdwarf64
-->

### -gdwarf32 / -gdwarf64

Si está habilitada la información DWARF, `-gdwarf32` selecciona el formato DWARF de 32 bits y `-gdwarf64` selecciona el de 64 bits. El valor predeterminado depende del objetivo, aunque en la mayoría es `-gdwarf32`. El formato de 32 bits es más pequeño, pero no admite más de 2 GiB de información de depuración en ninguna sección de información de depuración DWARF. El formato de 64 bits permite información de mayor tamaño y puede que aún no esté bien admitido por todos los consumidores.

<!--
@opindex gdescribe-dies
@opindex gno-describe-dies
-->

### -gdescribe-dies

Añade atributos de descripción a algunas DIE de DWARF que no tienen atributo de nombre, como las variables artificiales, las referencias externas y las DIE de parámetros de puntos de llamada.

<!--
@opindex gpubnames
-->

### -gpubnames

Genera las secciones DWARF `.debug_pubnames` y `.debug_pubtypes`.

<!--
@opindex ggnu-pubnames
-->

### -ggnu-pubnames

Genera las secciones `.debug_pubnames` y `.debug_pubtypes` en un formato adecuado para su conversión en un índice GDB. Solo es útil con un enlazador capaz de generar índices GDB versión 7.

<!--
@opindex gno-pubnames
-->

### -gno-pubnames

No genera las secciones DWARF `.debug_pubnames` y `.debug_pubtypes`.

<!--
@opindex fdebug-types-section
@opindex fno-debug-types-section
-->

### -fdebug-types-section

Al utilizar DWARF versión 4 o posterior, las DIE de tipos pueden colocarse en su propia sección `.debug_types` en lugar de integrarlas en `.debug_info`. Es más eficiente colocarlas en una sección comdat independiente, puesto que el enlazador puede eliminar duplicados. Pero no todos los consumidores de DWARF admiten aún `.debug_types` y, en algunos objetos, esta sección genera información de depuración de mayor tamaño en lugar de reducirlo.

<!--
@opindex grecord-gcc-switches
@opindex gno-record-gcc-switches
-->

### -grecord-gcc-switches / -gno-record-gcc-switches

Este indicador hace que las opciones de línea de órdenes utilizadas para invocar el compilador que puedan afectar a la generación de código se añadan al atributo DW_AT_producer de la información de depuración DWARF. Las opciones se concatenan con espacios que las separan entre sí y de la versión del compilador.

Está habilitado de manera predeterminada.

Véase también `-frecord-gcc-switches` para otra forma de almacenar las opciones del compilador en el archivo objeto.

<!--
@opindex gstrict-dwarf
@opindex gno-strict-dwarf
-->

### -gstrict-dwarf

No permite utilizar extensiones de una versión posterior del estándar DWARF a la seleccionada con `-gdwarf-version`. En la mayoría de los objetivos se permite utilizar extensiones DWARF no conflictivas de versiones posteriores del estándar.

<!--
@opindex gno-strict-dwarf
-->

### -gno-strict-dwarf

Permite utilizar extensiones de una versión posterior del estándar DWARF a la seleccionada con `-gdwarf-version`.

<!--
@opindex gas-loc-support
-->

### -gas-loc-support

Informa al compilador de que el ensamblador admite directivas `.loc`. Puede utilizarse entonces para que el ensamblador genere tablas de números de línea DWARF2+.

Esto es generalmente deseable, porque las tablas generadas por el ensamblador son mucho más compactas que las que puede generar el compilador.

Esta opción está habilitada de manera predeterminada si, al configurar GCC, se detecta que el ensamblador admite tales directivas.

<!--
@opindex gno-as-loc-support
-->

### -gno-as-loc-support

Fuerza a GCC a generar internamente las tablas de números de línea DWARF2+, si deben generarse dichas tablas.

<!--
@opindex gas-locview-support
-->

### -gas-locview-support

Informa al compilador de que el ensamblador admite la asignación de `view` y la comprobación de aserciones de reinicio en directivas `.loc`.

Está habilitada de manera predeterminada si, al configurar GCC, se detecta que el ensamblador las admite.

<!--
@opindex gno-as-locview-support
-->

### -gno-as-locview-support

Fuerza a GCC a asignar internamente números de vista, si se solicita explícitamente `-gvariable-location-views`.

<!--
@opindex gcolumn-info
@opindex gno-column-info
-->

### -gcolumn-info / -gno-column-info

Emite información de columna de ubicación en la información de depuración DWARF, en lugar de solo archivo y línea.

Está habilitada de manera predeterminada.

<!--
@opindex gstatement-frontiers
@opindex gno-statement-frontiers
-->

### -gstatement-frontiers / -gno-statement-frontiers

Hace que GCC cree marcadores en la representación interna al comienzo de las sentencias y los mantenga aproximadamente en su lugar durante la compilación, utilizándolos para orientar la salida de marcadores `is_stmt` en la tabla de números de línea. Está habilitada de manera predeterminada al compilar con optimización (`-Os`, `-O1`, `-O2`, …) y emitir información DWARF 2 en el nivel normal.

<!--
@opindex gvariable-location-views
@opindex gvariable-location-views=incompat5
@opindex gno-variable-location-views
-->

### -gvariable-location-views / -gvariable-location-views=incompat5 / -gno-variable-location-views

Amplía las listas de ubicaciones de variables con números de vista progresivos implícitos en la tabla de números de línea. Esto permite a los consumidores de información de depuración inspeccionar el estado en determinados puntos del programa, incluso si en ese punto no hay instrucciones asociadas con las ubicaciones correspondientes del código fuente. Si el ensamblador carece de soporte para números de vista en tablas de números de línea, el compilador emite la tabla de números de línea, lo que generalmente las hace algo menos compactas. Las tablas de números de línea y listas de ubicaciones ampliadas son plenamente compatibles con versiones anteriores, por lo que pueden ser utilizadas por consumidores que desconozcan estas ampliaciones, aunque no obtendrán ningún beneficio de ellas.

Está habilitada de manera predeterminada al emitir información DWARF 2 en el nivel normal, siempre que exista soporte del ensamblador, esté habilitada `-fvar-tracking-assignments` y no lo esté `-gstrict-dwarf`. Cuando no existe soporte del ensamblador, puede seguir habilitada, pero fuerza a GCC a emitir tablas internas de números de línea, y si `-ginternal-reset-location-views` no está habilitada, es casi seguro que ello provoque discordancias silenciosas en las vistas de ubicación.

Existe una representación propuesta de los números de vista que no es compatible con versiones anteriores del formato de listas de ubicaciones introducido en DWARF 5, que puede habilitarse con `-gvariable-location-views=incompat5`. Esta opción puede eliminarse en el futuro; solo se proporciona como implementación de referencia de la representación propuesta. No se espera que los consumidores admitan este formato ampliado, y quedarían incapacitados para decodificar las listas de ubicaciones que lo utilicen.

<!--
@opindex ginternal-reset-location-views
@opindex gno-internal-reset-location-views
-->

### -ginternal-reset-location-views / -gno-internal-reset-location-views

Intenta determinar las vistas de ubicación que pueden omitirse de las listas de vistas. Esto requiere que el compilador tenga estimaciones muy precisas de la longitud de las instrucciones, lo que no siempre ocurre, y puede provocar que se generen silenciosamente listas incorrectas cuando se utiliza un ensamblador que no admite listas de vistas de ubicación. El ensamblador GNU señala tales errores como `view number mismatch`. Solo se habilita en las adaptaciones a plataformas que definen una función de estimación fiable.

<!--
@opindex ginline-points
@opindex gno-inline-points
-->

### -ginline-points / -gno-inline-points

Genera información de depuración ampliada para funciones expandidas en línea. Se insertan marcadores de seguimiento de vistas de ubicación en los puntos de entrada expandidos en línea, de modo que los números de dirección y de vista puedan calcularse y emitirse en la información de depuración. Puede habilitarse independientemente de las vistas de ubicación, en cuyo caso no se emitirán los números de vista, pero solo puede habilitarse junto con los marcadores de comienzo de sentencias, y solo está habilitada de manera predeterminada si las vistas de ubicación están habilitadas.

<!--
@opindex gz
@opindex gno-z
-->

### -gz[=type]

Genera secciones de depuración comprimidas en formato DWARF, si está admitido. Si no se especifica *type*, el tipo predeterminado depende de las capacidades del ensamblador y del enlazador utilizados. *type* puede ser `none` (no comprimir secciones de depuración), `zlib` (compresión zlib en formato ELF gABI) o `zstd` (compresión zstd en formato ELF gABI). Si el enlazador no admite la escritura de secciones comprimidas, se rechaza la opción. En caso contrario, si el ensamblador no las admite, `-gz` se ignora silenciosamente al producir archivos objeto.

<!--
@opindex femit-struct-debug-baseonly
-->

### -femit-struct-debug-baseonly

Emite información de depuración para tipos semejantes a estructuras únicamente cuando el nombre base del archivo fuente de la compilación coincide con el nombre base del archivo en el que se define la estructura.

Esta opción reduce considerablemente el tamaño de la información de depuración, pero con una pérdida potencial significativa de información de tipos para el depurador. Véase `-femit-struct-debug-reduced` para una opción menos agresiva. Véase `-femit-struct-debug-detailed` para un control más detallado.

Solo funciona con salida de depuración DWARF.

<!--
@opindex femit-struct-debug-reduced
-->

### -femit-struct-debug-reduced

Emite información de depuración para tipos semejantes a estructuras únicamente cuando el nombre base del archivo fuente de la compilación coincide con el nombre base del archivo en que se define el tipo, salvo que la estructura sea una plantilla o esté definida en una cabecera del sistema.

Esta opción reduce significativamente el tamaño de la información de depuración, con cierta pérdida potencial de información de tipos para el depurador. Véase `-femit-struct-debug-baseonly` para una opción más agresiva. Véase `-femit-struct-debug-detailed` para un control más detallado.

Solo funciona con salida de depuración DWARF.

<!--
@opindex femit-struct-debug-detailed
-->

### -femit-struct-debug-detailed[=spec-list]

Especifica los tipos semejantes a estructuras para los que el compilador genera información de depuración. La intención es reducir la información de depuración duplicada de estructuras entre distintos archivos objeto de un mismo programa.

Esta opción es una versión detallada de `-femit-struct-debug-reduced` y `-femit-struct-debug-baseonly`, que sirven para la mayoría de las necesidades.

Una especificación tiene la sintaxis:

~~~text
[dir:|ind:][ord:|gen:](any|sys|base|none)
~~~

La primera palabra opcional limita la especificación a estructuras utilizadas directamente (`dir:`) o indirectamente (`ind:`). Un tipo de estructura se utiliza directamente cuando es el tipo de una variable o miembro. Los usos indirectos surgen mediante punteros a estructuras. Es decir, cuando es válido utilizar una estructura incompleta, el uso es indirecto. Un ejemplo es `struct one direct; struct two * indirect;`.

La segunda palabra opcional limita la especificación a estructuras ordinarias (`ord:`) o genéricas (`gen:`). Las estructuras genéricas son algo complicadas de explicar. Para C++, son especializaciones no explícitas de clases plantilla, o clases que no son plantillas dentro de las anteriores. Otros lenguajes de programación tienen genéricos, pero `-femit-struct-debug-detailed` aún no los implementa.

La tercera palabra especifica los archivos fuente para aquellas estructuras para las que el compilador debe emitir información de depuración. Los valores `none` y `any` tienen el significado habitual. El valor `base` significa que el nombre base del archivo en el que aparece la declaración del tipo debe coincidir con el nombre base del archivo principal de compilación. En la práctica, al compilar `foo.c`, se genera información de depuración para los tipos declarados en dicho archivo y `foo.h`, pero no en otras cabeceras. El valor `sys` significa aquellos tipos que satisfacen `base` o están declarados en cabeceras del sistema o del compilador.

Puede que necesite experimentar para determinar los mejores ajustes para la aplicación.

El valor predeterminado es `-femit-struct-debug-detailed=all`.

Solo funciona con salida de depuración DWARF.

<!--
@opindex fdwarf2-cfi-asm
@opindex fno-dwarf2-cfi-asm
-->

### -fno-dwarf2-cfi-asm

Emite información de desenrollado DWARF como sección `.eh_frame` generada por el compilador, en lugar de utilizar las directivas `.cfi_*` de GAS.

<!--
@opindex feliminate-unused-debug-types
@opindex fno-eliminate-unused-debug-types
-->

### -fno-eliminate-unused-debug-types

Normalmente, al producir salida DWARF, GCC evita generar símbolos de depuración para tipos que no se utilizan en ningún lugar del archivo fuente que se está compilando. A veces es útil que GCC emita información de depuración para todos los tipos declarados en una unidad de compilación, independientemente de que se utilicen realmente en ella, por ejemplo, si en el depurador se desea convertir un valor a un tipo que no se utiliza realmente en el programa (pero está declarado). Sin embargo, con mayor frecuencia esto supone un desperdicio significativo de espacio.

<!--
@end table
-->

---

**Nota editorial:** los archivos 0049–0051 coinciden por SHA de blob con la rama de exportación. Se mantienen los marcadores de índice, las variantes de opción y la sintaxis de especificación. Se conserva el paréntesis sobrante de la entrada -gdwarf y el valor predeterminado -femit-struct-debug-detailed=all tal como aparecen en el original; requieren cotejo editorial. La sección está completa según la cola, pero no se ha cotejado íntegramente con el HTML oficial ni realizado la revisión humana. No se han ejecutado ejemplos ni ensayos.

**Continuación:** [3.12 — Opciones que controlan la optimización](03-12-optimizacion.md), iniciada con el bloque 0052.

[Anterior: 3.10](03-10-analisis-estatico.md) · [Índice](README.md) · [Siguiente: 3.12](03-12-optimizacion.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
