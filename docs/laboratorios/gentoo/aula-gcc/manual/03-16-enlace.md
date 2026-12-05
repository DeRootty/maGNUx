# 3.16. Opciones de enlace

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0079–0081; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 18363–18831](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L18363-L18831) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

Estas opciones entran en juego cuando el compilador enlaza archivos objeto en un archivo de salida ejecutable. Carecen de sentido si el compilador no está realizando un paso de enlace.

<!--
@node Link Options
@cindex link options
@cindex options, linking
@table @gcctabopt
@cindex file names
-->

### object-file-name

Un nombre de archivo que no termina en un sufijo especial reconocido se considera el nombre de un archivo objeto o biblioteca. (El enlazador distingue los archivos objeto de las bibliotecas según el contenido del archivo). Si se realiza el enlace, estos archivos objeto se utilizan como entrada del enlazador.

<!--
@opindex c
@opindex S
@opindex E
-->

### -c / -S / -E

Si se utiliza cualquiera de estas opciones, no se ejecuta el enlazador y no deben utilizarse nombres de archivos objeto como argumentos. Véase «Opciones generales».

<!--
@opindex flink-libatomic
@opindex fno-link-libatomic
-->

### -flink-libatomic

Habilita el enlace de libatomic si el objetivo lo admite; está habilitado de manera predeterminada. La forma negativa `-fno-link-libatomic` puede utilizarse para deshabilitar explícitamente el enlace de libatomic.

<!--
@opindex flinker-output
-->

### -flinker-output=type

Esta opción controla la generación de código del optimizador en tiempo de enlace. De manera predeterminada, el complemento del enlazador determina automáticamente la salida del enlazador. Para depurar el compilador y cuando se desea realizar un enlace incremental con un archivo objeto no LTO, puede resultar útil controlar manualmente el tipo.

Si *type* es `exec`, la generación de código produce un binario estático. En este caso, tanto `-fpic` como `-fpie` se deshabilitan.

Si *type* es `dyn`, la generación de código produce una biblioteca compartida. En este caso se conserva `-fpic` o `-fPIC`, pero no se habilita automáticamente. Esto permite construir bibliotecas compartidas sin código independiente de posición en arquitecturas donde es posible, es decir, en x86.

Si *type* es `pie`, la generación de código produce un ejecutable `-fpie`. Esto da lugar a optimizaciones similares a `exec`, salvo que `-fpie` no se deshabilita si se especificó en tiempo de compilación.

Si *type* es `rel`, el compilador presupone que se realiza un enlace incremental. Las secciones que contienen código intermedio para optimización en tiempo de enlace se fusionan, preoptimizan y escriben en el archivo objeto resultante. Además, si se especifica `-ffat-lto-objects`, se produce código binario para un futuro enlace no LTO. El archivo objeto producido mediante enlace incremental es más pequeño que una biblioteca estática producida a partir de los mismos archivos objeto. En tiempo de enlace, el resultado del enlace incremental también se carga más rápidamente que una biblioteca estática, suponiendo que se utiliza la mayoría de los objetos de la biblioteca.

Por último, `nolto-rel` configura el compilador para el enlace incremental en el que se fuerza la generación de código, se produce un binario final y se elimina el código intermedio para optimización posterior en tiempo de enlace. Cuando se enlazan varios archivos objeto, el código resultante está mejor optimizado que con las optimizaciones en tiempo de enlace deshabilitadas (por ejemplo, se realiza expansión en línea entre módulos), pero se pierden la mayoría de las ventajas de las optimizaciones de programa completo.

Durante el enlace incremental (mediante `-r`), el complemento del enlazador utiliza `rel` de manera predeterminada. Se necesita GNU Binutils 2.44 o posterior para enlazar incrementalmente objetos LTO y no LTO en un único archivo objeto mixto. Si alguno de los archivos objeto de un enlace incremental no puede utilizarse para optimización en tiempo de enlace, el complemento del enlazador emite una advertencia y utiliza `nolto-rel`. Para mantener la optimización de programa completo, enlace en su lugar tales objetos en una biblioteca estática.

<!--
@opindex fuse-ld=bfd
@opindex fno-use-ld=bfd
-->

### -fuse-ld=bfd

Utiliza el enlazador `bfd` en lugar del enlazador predeterminado.

<!--
@opindex fuse-ld=gold
@opindex fno-use-ld=gold
-->

### -fuse-ld=gold

Utiliza el enlazador `gold` en lugar del enlazador predeterminado.

<!--
@opindex fuse-ld=lld
@opindex fno-use-ld=lld
-->

### -fuse-ld=lld

Utiliza el enlazador `lld` de LLVM en lugar del enlazador predeterminado.

<!--
@opindex fuse-ld=mold
@opindex fno-use-ld=mold
-->

### -fuse-ld=mold

Utiliza el Modern Linker (`mold`) en lugar del enlazador predeterminado.

<!--
@opindex fuse-ld=wild
@opindex fno-use-ld=wild
-->

### -fuse-ld=wild

Utiliza el enlazador Wild (`wild`) en lugar del enlazador predeterminado.

<!--
@cindex Libraries
@opindex l
-->

### -llibrary / -l library

Busca la biblioteca denominada *library* al enlazar. (La segunda alternativa, con la biblioteca como argumento separado, solo existe para cumplir POSIX y no se recomienda).

GCC pasa la opción `-l` directamente al enlazador. Consúltese la documentación del enlazador para conocer los detalles exactos. La descripción general siguiente se aplica al enlazador GNU.

El enlazador busca la biblioteca en una lista estándar de directorios. Los directorios examinados incluyen varios directorios estándar del sistema, además de los que especifique mediante `-L`.

Las bibliotecas estáticas son archivos de objetos agrupados (archives) y tienen nombres como `liblibrary.a`. Algunos objetivos también admiten bibliotecas compartidas, que normalmente tienen nombres como `liblibrary.so`. Si se encuentran tanto bibliotecas estáticas como compartidas, el enlazador da preferencia al enlace con la biblioteca compartida, salvo que se utilice `-static`.

Importa el lugar de la orden en que se escribe esta opción: el enlazador busca y procesa las bibliotecas y los archivos objeto en el orden en que se especifican. Así, `foo.o -lz bar.o` busca la biblioteca `z` después del archivo `foo.o`, pero antes de `bar.o`. Si `bar.o` hace referencia a funciones de `z`, es posible que esas funciones no se carguen.

<!--
@opindex lobjc
-->

### -lobjc

Es necesario este caso especial de la opción `-l` para enlazar un programa Objective-C u Objective-C++.

<!--
@opindex nostartfiles
-->

### -nostartfiles

No utiliza los archivos estándar de arranque del sistema al enlazar. Las bibliotecas estándar del sistema se utilizan normalmente, salvo que se utilice `-nostdlib`, `-nolibc` o `-nodefaultlibs`.

<!--
@opindex nodefaultlibs
-->

### -nodefaultlibs

No utiliza las bibliotecas estándar del sistema al enlazar. Solo se pasan al enlazador las bibliotecas que especifique, y se ignoran las opciones que especifican el enlace de las bibliotecas del sistema, como `-static-libgcc` o `-shared-libgcc`. Los archivos estándar de arranque se utilizan normalmente, salvo que se utilice `-nostartfiles`.

El compilador puede generar llamadas a `memcmp`, `memset`, `memcpy` y `memmove`. Estas entradas se resuelven normalmente mediante entradas de libc. Cuando se especifica esta opción, estos puntos de entrada deben proporcionarse mediante algún otro mecanismo.

<!--
@opindex nolibc
-->

### -nolibc

No utiliza la biblioteca C ni las bibliotecas del sistema estrechamente acopladas a ella al enlazar. Sigue enlazando con los archivos de arranque, `libgcc` o las bibliotecas de soporte de lenguajes proporcionadas por la cadena de herramientas, como `libgnat`, `libgfortran` o `libstdc++`, salvo que también se utilicen opciones que impidan su inclusión. Esto elimina normalmente `-lc` de la línea de órdenes de enlace, así como las bibliotecas del sistema que normalmente la acompañan y que carecen de sentido cuando se presupone la ausencia de una biblioteca C, por ejemplo, `-lpthread` o `-lm` en algunas configuraciones. Está destinado a objetivos de placa desnuda (bare-board), cuando realmente no hay una biblioteca C disponible.

<!--
@opindex nostdlib
@opindex no-standard-libraries
-->

### -nostdlib / --no-standard-libraries

No utiliza los archivos estándar de arranque ni las bibliotecas estándar del sistema al enlazar. No se pasan al enlazador archivos de arranque y solo se le pasan las bibliotecas que especifique; se ignoran las opciones que especifican el enlace de las bibliotecas del sistema, como `-static-libgcc` o `-shared-libgcc`.

El compilador puede generar llamadas a `memcmp`, `memset`, `memcpy` y `memmove`. Estas entradas se resuelven normalmente mediante entradas de libc. Cuando se especifica esta opción, estos puntos de entrada deben proporcionarse mediante algún otro mecanismo.

Una de las bibliotecas estándar que se omiten mediante `-nostdlib` y `-nodefaultlibs` es `libgcc.a`, una biblioteca de subrutinas internas que GCC utiliza para superar las limitaciones de determinadas máquinas o atender necesidades especiales de algunos lenguajes. (Véase «Interfaz con la salida de GCC» en GNU Compiler Collection (GCC) Internals para una discusión más amplia de `libgcc.a`). En la mayoría de los casos se necesita `libgcc.a` incluso cuando se desea evitar otras bibliotecas estándar. En otras palabras, cuando especifique `-nostdlib` o `-nodefaultlibs`, normalmente también se debería especificar `-lgcc`. Esto garantiza que no tenga referencias sin resolver a las subrutinas internas de la biblioteca GCC. (Un ejemplo de tal subrutina interna es `__main`, utilizada para garantizar que se llaman los constructores C++; véase «collect2» en GNU Compiler Collection (GCC) Internals).

<!--
@cindex @option{-lgcc}, use with @option{-nostdlib}
@cindex @option{-nostdlib} and unresolved references
@cindex unresolved references and @option{-nostdlib}
@cindex @option{-lgcc}, use with @option{-nodefaultlibs}
@cindex @option{-nodefaultlibs} and unresolved references
@cindex unresolved references and @option{-nodefaultlibs}
@opindex nostdlib++
-->

### -nostdlib++

No enlaza implícitamente con las bibliotecas estándar de C++.

<!--
@opindex e
@opindex entry
-->

### -e entry / --entry=entry / --entry entry

Especifica que el punto de entrada del programa sea *entry*. El argumento lo interpreta el enlazador; el enlazador GNU acepta un nombre de símbolo o una dirección.

<!--
@opindex pie
-->

### -pie / --pie

Produce un ejecutable independiente de posición y enlazado dinámicamente en los objetivos que lo admitan. Para obtener resultados predecibles, también se debe especificar el mismo conjunto de opciones utilizado para la compilación (`-fpie`, `-fPIE` o las subopciones de modelo) al especificar esta opción del enlazador.

<!--
@opindex no-pie
-->

### -no-pie

No produce un ejecutable independiente de posición y enlazado dinámicamente.

<!--
@opindex static-pie
-->

### -static-pie / --static-pie

Produce un ejecutable estático independiente de posición en los objetivos que lo admitan. Un ejecutable estático independiente de posición es similar a un ejecutable estático, pero puede cargarse en cualquier dirección sin un enlazador dinámico. Para obtener resultados predecibles, también se debe especificar el mismo conjunto de opciones utilizado para la compilación (`-fpie`, `-fPIE` o las subopciones de modelo) al especificar esta opción del enlazador.

<!--
@opindex pthread
-->

### -pthread

Enlaza con la biblioteca de hilos POSIX. Esta opción se admite en objetivos GNU/Linux, en la mayoría de los demás derivados de Unix y también en objetivos x86 Cygwin y MinGW. En algunos objetivos esta opción también establece indicadores para el preprocesador, por lo que debería utilizarse de manera coherente tanto para la compilación como para el enlace.

<!--
@opindex r
-->

### -r

Produce un objeto reubicable como salida. Esto también se conoce como enlace parcial.

<!--
@opindex rdynamic
-->

### -rdynamic

Pasa el indicador `-export-dynamic` al enlazador ELF, en los objetivos que lo admiten. Esto indica al enlazador que añada todos los símbolos, no solo los utilizados, a la tabla dinámica de símbolos. Esta opción es necesaria para algunos usos de `dlopen` o para permitir obtener trazas de llamadas desde dentro de un programa.

<!--
@opindex s
-->

### -s

Elimina toda la información de la tabla de símbolos y de reubicación del ejecutable.

<!--
@opindex static
-->

### -static / --static

En sistemas que admiten el enlace dinámico, anula `-pie` e impide enlazar con las bibliotecas compartidas. En otros sistemas, esta opción no tiene efecto.

<!--
@opindex shared
-->

### -shared / --shared

Produce un objeto compartido que posteriormente puede enlazarse con otros objetos para formar un ejecutable. No todos los sistemas admiten esta opción. Para obtener resultados predecibles, también se debe especificar el mismo conjunto de opciones utilizado para la compilación (`-fpic`, `-fPIC` o las subopciones de modelo) al especificar esta opción del enlazador.

**Nota del original:** en algunos sistemas, `gcc -shared` necesita construir código auxiliar suplementario para que funcionen los constructores. En sistemas con múltiples variantes de bibliotecas (multilib), `gcc -shared` debe seleccionar las bibliotecas de soporte correctas con las que enlazar. No proporcionar los indicadores correctos puede ocasionar defectos sutiles. Proporcionarlos en casos en que no son necesarios es inocuo. `-shared` suprime la adición de código de arranque destinado a alterar el entorno de coma flotante, como hacen `-ffast-math`, `-Ofast` o `-funsafe-math-optimizations` en algunos objetivos.

<!--
@opindex shared-libgcc
@opindex static-libgcc
-->

### -shared-libgcc / -static-libgcc

En sistemas que proporcionan `libgcc` como biblioteca compartida, estas opciones fuerzan el uso de la versión compartida o estática, respectivamente. Si no se construyó una versión compartida de `libgcc` al configurar el compilador, estas opciones no tienen efecto.

Existen diversas situaciones en las que una aplicación debería utilizar la versión compartida de `libgcc` en lugar de la estática. La más habitual es cuando la aplicación desea lanzar y capturar excepciones entre diferentes bibliotecas compartidas. En ese caso, cada una de las bibliotecas, así como la propia aplicación, deberían utilizar la versión compartida de `libgcc`.

Por tanto, el controlador G++ añade automáticamente `-shared-libgcc` siempre que construya una biblioteca compartida o un ejecutable principal, porque los programas C++ suelen utilizar excepciones y, por ello, esta es la opción adecuada.

Si, en cambio, utiliza el controlador GCC para crear bibliotecas compartidas, puede observar que no siempre se enlazan con la versión compartida de `libgcc`. Si GCC detecta, durante su configuración, que dispone de un enlazador no GNU o de un enlazador GNU que no admite `--eh-frame-hdr`, enlaza de manera predeterminada la versión compartida de `libgcc` en las bibliotecas compartidas. En caso contrario, aprovecha el enlazador y elimina mediante optimización el enlace con la versión compartida de `libgcc`, enlazando de manera predeterminada con la versión estática. Esto permite que las excepciones se propaguen a través de dichas bibliotecas compartidas sin incurrir en costes de reubicación en el momento de cargar la biblioteca.

Sin embargo, si se espera que una biblioteca o ejecutable principal lance o capture excepciones, debe enlazarlo mediante el controlador G++ o utilizando `-shared-libgcc`, de modo que quede enlazado con la versión compartida de `libgcc`.

<!--
@opindex static-libasan
-->

### -static-libasan

Cuando se utiliza la opción `-fsanitize=address` para enlazar un programa, el controlador GCC enlaza automáticamente con `libasan`. Si `libasan` está disponible como biblioteca compartida y no se utiliza `-static`, se enlaza con la versión compartida de `libasan`. La opción `-static-libasan` indica al controlador GCC que enlace `libasan` estáticamente, sin que necesariamente se enlacen otras bibliotecas estáticamente.

<!--
@opindex static-libhwasan
-->

### -static-libhwasan

Cuando se utiliza la opción `-fsanitize=hwaddress` para enlazar un programa, el controlador GCC enlaza automáticamente con `libhwasan`. Si `libhwasan` está disponible como biblioteca compartida y no se utiliza `-static`, se enlaza con la versión compartida de `libhwasan`. La opción `-static-libhwasan` indica al controlador GCC que enlace `libhwasan` estáticamente, sin que necesariamente se enlacen otras bibliotecas estáticamente.

<!--
@opindex static-liblsan
-->

### -static-liblsan

Cuando se utiliza la opción `-fsanitize=leak` para enlazar un programa, el controlador GCC enlaza automáticamente con `liblsan`. Si `liblsan` está disponible como biblioteca compartida y no se utiliza `-static`, se enlaza con la versión compartida de `liblsan`. La opción `-static-liblsan` indica al controlador GCC que enlace `liblsan` estáticamente, sin que necesariamente se enlacen otras bibliotecas estáticamente.

<!--
@opindex static-libtsan
-->

### -static-libtsan

Cuando se utiliza la opción `-fsanitize=thread` para enlazar un programa, el controlador GCC enlaza automáticamente con `libtsan`. Si `libtsan` está disponible como biblioteca compartida y no se utiliza `-static`, se enlaza con la versión compartida de `libtsan`. La opción `-static-libtsan` indica al controlador GCC que enlace `libtsan` estáticamente, sin que necesariamente se enlacen otras bibliotecas estáticamente.

<!--
@opindex static-libubsan
-->

### -static-libubsan

Cuando se utiliza la opción `-fsanitize=undefined` para enlazar un programa, el controlador GCC enlaza automáticamente con `libubsan`. Si `libubsan` está disponible como biblioteca compartida y no se utiliza `-static`, se enlaza con la versión compartida de `libubsan`. La opción `-static-libubsan` indica al controlador GCC que enlace `libubsan` estáticamente, sin que necesariamente se enlacen otras bibliotecas estáticamente.

<!--
@opindex static-libstdc++
-->

### -static-libstdc++

Cuando se utiliza el programa `g++` para enlazar un programa C++, normalmente enlaza automáticamente con `libstdc++`. Si `libstdc++` está disponible como biblioteca compartida y no se utiliza `-static`, se enlaza con la versión compartida de `libstdc++`. Normalmente esto es adecuado. Sin embargo, a veces resulta útil fijar la versión de `libstdc++` utilizada por el programa sin llegar a un enlace completamente estático. La opción `-static-libstdc++` indica al controlador `g++` que enlace `libstdc++` estáticamente, sin que necesariamente se enlacen otras bibliotecas estáticamente.

<!--
@opindex symbolic
-->

### -symbolic / --symbolic

Vincula las referencias a símbolos globales al construir un objeto compartido. Advierte de cualquier referencia sin resolver (salvo que se anule mediante la opción del editor de enlaces `-Xlinker -z -Xlinker defs`). Solo unos pocos sistemas admiten esta opción.

<!--
@opindex T
@cindex linker script
-->

### -T script

Utiliza *script* como script del enlazador. Esta opción se admite en la mayoría de los sistemas que utilizan el enlazador GNU. En algunos objetivos, como los de placa desnuda sin sistema operativo, puede ser necesaria la opción `-T` al enlazar para evitar referencias a símbolos no definidos.

<!--
@opindex Xlinker
-->

### -Xlinker option

Pasa *option* como opción al enlazador. Puede utilizarse para suministrar opciones del enlazador específicas del sistema que GCC no reconoce.

Si se desea pasar una opción que acepta un argumento separado, debe utilizar `-Xlinker` dos veces, una para la opción y otra para el argumento. Por ejemplo, para pasar `-assert definitions`, debe escribir `-Xlinker -assert -Xlinker definitions`. No funciona escribir `-Xlinker "-assert definitions"`, porque esto pasa toda la cadena como un único argumento, que no es lo que espera el enlazador.

Cuando se utiliza el enlazador GNU, normalmente es más conveniente pasar argumentos a las opciones del enlazador utilizando la sintaxis `option=value` que como argumentos separados. Por ejemplo, puede especificar `-Xlinker -Map=output.map` en lugar de `-Xlinker -Map -Xlinker output.map`. Es posible que otros enlazadores no admitan esta sintaxis para opciones de línea de órdenes.

<!--
@opindex Wl
@opindex for-linker
-->

### -Wl,option / --for-linker=option / --for-linker option

Pasa *option* como opción al enlazador. Si *option* contiene comas, se divide en varias opciones en las comas. Se puede utilizar esta sintaxis para pasar un argumento a la opción. Por ejemplo, `-Wl,-Map,output.map` pasa `-Map output.map` al enlazador. Al utilizar el enlazador GNU, también se puede obtener el mismo efecto con `-Wl,-Map=output.map`.

<!--
@opindex u
@opindex force-link
-->

### -u symbol / --force-link=symbol / --force-link symbol

Simula que el símbolo *symbol* no está definido, para forzar el enlace de módulos de biblioteca que lo definan. Se puede utilizar `-u` varias veces con diferentes símbolos para forzar la carga de módulos de biblioteca adicionales.

<!--
@opindex Tbss
@opindex Tdata
@opindex Ttext
@opindex N
@opindex n
@opindex t
@opindex Z
@opindex z
-->

### -Tbss=addr / -Tdata=addr / -Ttext=addr / -N / -n / -t / -Z / -z keyword

Estas opciones se transmiten al enlazador sin que GCC las interprete. Consúltese la documentación del enlazador para conocer el significado de estas opciones.

<!--
@end table
-->

---

**Nota editorial:** los tres adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conserva la nota al pie de -shared como nota del original, las variantes de opción y las marcas de índice. Los ejemplos de órdenes se mantienen en línea, conforme a la fuente. Las afirmaciones de la fuente sobre rendimiento, soporte y bibliotecas se conservan con sus condiciones; no constituyen ensayos propios. Pendientes revisión humana y cotejo HTML.

**Continuación:** [3.17 — Opciones de búsqueda de directorios](03-17-directorios.md), bloques 0082–0084.

[Anterior: 3.15](03-15-ensamblador.md) · [Índice](README.md) · [Siguiente: 3.17](03-17-directorios.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
