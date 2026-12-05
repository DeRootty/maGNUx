# 3.14. Opciones que controlan el preprocesador

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0074–0078; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [invoke.texi, líneas 18276–18336](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L18276-L18336), blob `9207a021e64224b74d5019719c3d7e39a2663807`; [cppopts.texi, líneas 1–636](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/cppopts.texi#L1-L636), blob `94490775509f4b240551d5e4b0592a721f99ad21`. GCC 16.1.0.
Copyright © 1988–2026 Free Software Foundation, Inc. El fragmento cppopts.texi conserva su aviso específico © 1999–2026. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

Estas opciones controlan el preprocesador de C, que se ejecuta sobre cada archivo fuente C antes de la compilación propiamente dicha.

Si se utiliza la opción `-E`, no se realiza nada excepto el preprocesamiento. Algunas de estas opciones solo tienen sentido junto con `-E`, porque hacen que la salida del preprocesador no sea adecuada para la compilación propiamente dicha.

Además de las opciones enumeradas aquí, hay diversas opciones para controlar las rutas de búsqueda de archivos de inclusión documentadas en «Opciones de directorios». Las opciones para controlar los diagnósticos del preprocesador se enumeran en «Opciones de advertencia».

<!--
@node Preprocessor Options
@cindex preprocessor options
@cindex options, preprocessor
@table @gcctabopt
@include cppopts.texi
@opindex D
@opindex define-macro
-->

### -D name / --define-macro=name / --define-macro name

Predefine *name* como una macro, con la definición `1`.

### -D name=definition / --define-macro=name=definition / --define-macro name=definition

El contenido de *definition* se tokeniza y procesa como si apareciera durante la tercera fase de traducción en una directiva `#define`. En particular, los caracteres de nueva línea incrustados truncan la definición.

Si se invoca el preprocesador desde un shell o un programa similar, puede que necesite utilizar la sintaxis de entrecomillado del shell para proteger caracteres, como los espacios, que tienen un significado en su sintaxis.

Si se desea definir una macro semejante a una función en la línea de órdenes, escríbase su lista de argumentos entre paréntesis antes del signo igual (si lo hay). Los paréntesis tienen significado para la mayoría de los shells, por lo que debería entrecomillar la opción. Con `sh` y `csh` funciona `-D'name(args...)=definition'`.

Las opciones `-D` y `-U` se procesan en el orden en que se proporcionan en la línea de órdenes. Todas las opciones `-imacros file` y `-include file` se procesan después de todas las opciones `-D` y `-U`.

<!--
@opindex U
@opindex undefine-macro
-->

### -U name / --undefine-macro=name / --undefine-macro name

Cancela cualquier definición anterior de *name*, ya sea incorporada o proporcionada mediante una opción `-D`.

<!--
@opindex include
-->

### -include file / --include=file / --include file

Procesa *file* como si `#include "file"` apareciera como primera línea del archivo fuente principal. Sin embargo, el primer directorio en el que se busca *file* es el directorio de trabajo del preprocesador *en lugar del* directorio que contiene el archivo fuente principal. Si no se encuentra allí, se busca normalmente en el resto de la cadena de búsqueda de `#include "..."`.

Si se proporcionan varias opciones `-include`, los archivos se incluyen en el orden en que aparecen en la línea de órdenes.

<!--
@opindex imacros
-->

### -imacros file / --imacros=file / --imacros file

Exactamente como `-include`, salvo que se descarta cualquier salida producida al examinar *file*. Las macros que define permanecen definidas. Esto permite adquirir todas las macros de una cabecera sin procesar también sus declaraciones.

Todos los archivos especificados mediante `-imacros` se procesan antes que todos los archivos especificados mediante `-include`.

<!--
@opindex undef
-->

### -undef

No predefine ninguna macro específica del sistema ni de GCC. Las macros predefinidas estándar permanecen definidas.

*Referencia exclusiva del manual CPP:* véase «Macros predefinidas estándar».

<!--
@ifset cppmanual
@end ifset
@opindex pthread
-->

### -pthread

Define las macros adicionales necesarias para utilizar la biblioteca de hilos POSIX. Se debería utilizar esta opción de manera coherente tanto al compilar como al enlazar. Se admite en objetivos GNU/Linux, en la mayoría de los demás derivados de Unix y también en objetivos x86 Cygwin y MinGW.

<!--
@opindex M
@opindex dependencies
@cindex @command{make}
@cindex dependencies, @command{make}
-->

### -M / --dependencies

En lugar de emitir el resultado del preprocesamiento, emite una regla adecuada para `make` que describe las dependencias del archivo fuente principal. El preprocesador emite una regla de `make` que contiene el nombre del archivo objeto de ese archivo fuente, dos puntos y los nombres de todos los archivos incluidos, incluidos los procedentes de opciones `-include` o `-imacros` de la línea de órdenes.

Salvo que se especifique explícitamente (mediante `-MT` o `-MQ`), el nombre del archivo objeto consta del nombre del archivo fuente con cualquier sufijo sustituido por el sufijo de archivo objeto y sin los componentes iniciales de directorio. Si hay muchos archivos incluidos, la regla se divide en varias líneas utilizando una barra inversa seguida de una nueva línea. La regla no contiene órdenes.

Esta opción no suprime la salida de depuración del preprocesador, como `-dM`. Para evitar mezclar tal salida con las reglas de dependencias, debería especificar explícitamente el archivo de salida de dependencias mediante `-MF`, o utilizar una variable de entorno como `DEPENDENCIES_OUTPUT` (véase «Variables de entorno»). La salida de depuración se sigue enviando normalmente al flujo de salida habitual.

Pasar `-M` al controlador implica `-E` y suprime las advertencias mediante un `-w` implícito.

<!--
@opindex MM
@opindex user-dependencies
-->

### -MM / --user-dependencies

Como `-M`, pero no menciona las cabeceras que se encuentran en directorios de cabeceras del sistema ni las cabeceras incluidas directa o indirectamente desde una de ellas.

Esto implica que la elección entre corchetes angulares y comillas dobles en una directiva `#include` no determina por sí sola si esa cabecera aparece en la salida de dependencias de `-MM`.

<!--
@anchor{dashMF}
@opindex MF
-->

### -MF file

Cuando se utiliza con `-M` o `-MM`, especifica un archivo en el que escribir las dependencias. Si no se proporciona ningún indicador `-MF`, el preprocesador envía las reglas al mismo lugar al que enviaría la salida preprocesada.

Cuando se utiliza con las opciones del controlador `-MD` o `-MMD`, `-MF` anula el archivo de salida de dependencias predeterminado.

Si *file* es `-`, las dependencias se escriben en `stdout`.

<!--
@opindex MG
@opindex print-missing-file-dependencies
-->

### -MG / --print-missing-file-dependencies

Junto con una opción como `-M` que solicita la generación de dependencias, `-MG` presupone que las cabeceras ausentes son archivos generados y las añade a la lista de dependencias sin producir un error. El nombre del archivo de dependencia se toma directamente de la directiva `#include` sin anteponer ninguna ruta. `-MG` también suprime la salida preprocesada, ya que una cabecera ausente hace que esta sea inútil.

Esta característica se utiliza en la actualización automática de Makefiles.

<!--
@opindex Mno-modules
-->

### -Mno-modules

Deshabilita la generación de dependencias para las interfaces de módulos compiladas.

<!--
@opindex MP
-->

### -MP

Esta opción indica a CPP que añada un objetivo ficticio (phony) para cada dependencia distinta del archivo principal, haciendo que cada uno no dependa de nada. Estas reglas auxiliares evitan errores que produce `make` si se eliminan cabeceras sin actualizar el `Makefile` para que coincida.

Esta es una salida típica:

~~~text
test.o: test.c test.h

test.h:
~~~

<!--
@opindex MT
-->

### -MT target

Cambia el objetivo de la regla emitida al generar dependencias. De manera predeterminada, CPP toma el nombre del archivo de entrada principal, elimina cualquier componente de directorio y cualquier sufijo de archivo, como `.c`, y añade el sufijo habitual de archivo objeto de la plataforma. El resultado es el objetivo.

Una opción `-MT` establece el objetivo exactamente en la cadena especificada. Si se desean varios objetivos, se pueden especificar como un único argumento de `-MT` o utilizar múltiples opciones `-MT`.

Por ejemplo, `-MT '$(objpfx)foo.o'` podría producir:

~~~text
$(objpfx)foo.o: foo.c
~~~

<!--
@opindex MQ
-->

### -MQ target

Igual que `-MT`, pero protege mediante entrecomillado cualquier carácter que sea especial para Make. `-MQ '$(objpfx)foo.o'` produce:

~~~text
$$(objpfx)foo.o: foo.c
~~~

El objetivo predeterminado se protege automáticamente, como si se hubiera proporcionado con `-MQ`.

<!--
@opindex MD
@opindex write-dependencies
-->

### -MD / --write-dependencies

`-MD` equivale a `-M -MF file`, salvo que no implica `-E`. El controlador determina *file* basándose en si se proporciona una opción `-o`. Si es así, utiliza su argumento, pero con un sufijo `.d`; de lo contrario, toma el nombre del archivo de entrada, elimina cualquier componente de directorio y sufijo, y aplica un sufijo `.d`.

Si `-MD` se utiliza junto con `-E`, se entiende que cualquier indicador `-o` especifica el archivo de salida de dependencias (véase `-MF`), pero si se utiliza sin `-E`, se entiende que cada `-o` especifica un archivo objeto de destino.

Como no implica `-E`, `-MD` puede utilizarse para generar un archivo de salida de dependencias como efecto secundario del proceso de compilación.

<!--
@opindex MMD
@opindex write-user-dependencies
-->

### -MMD / --write-user-dependencies

Como `-MD`, salvo que solo menciona las cabeceras de usuario, no las del sistema.

<!--
@opindex fpreprocessed
@opindex fno-preprocessed
-->

### -fpreprocessed

Indica al preprocesador que el archivo de entrada ya ha sido preprocesado. Esto suprime operaciones como la expansión de macros, la conversión de trígrafos, el empalme de líneas mediante nuevas líneas escapadas y el procesamiento de la mayoría de las directivas. El preprocesador sigue reconociendo y eliminando comentarios, por lo que puede pasar al compilador sin problemas un archivo preprocesado con `-C`. En este modo, el preprocesador integrado es poco más que un tokenizador para los frontales.

`-fpreprocessed` está implícita si el archivo de entrada tiene una de las extensiones `.i`, `.ii` o `.mi`. Estas son las extensiones que GCC utiliza para los archivos preprocesados creados mediante `-save-temps`.

<!--
@opindex fdirectives-only
@opindex fno-directives-only
-->

### -fdirectives-only

Al preprocesar, procesa las directivas, pero no expande macros.

El comportamiento de la opción depende de las opciones `-E` y `-fpreprocessed`.

Con `-E`, el preprocesamiento se limita al tratamiento de directivas como `#define`, `#ifdef` y `#error`. No se realizan otras operaciones del preprocesador, como la expansión de macros y la conversión de trígrafos. Además, se habilita implícitamente la opción `-dD`.

Con `-fpreprocessed` se deshabilita la predefinición de macros de línea de órdenes y de la mayoría de las macros incorporadas. Las macros como `__LINE__`, que dependen del contexto, se tratan normalmente. Esto permite compilar archivos preprocesados previamente con `-E -fdirectives-only`.

Con `-E` y `-fpreprocessed` simultáneamente, prevalecen las reglas de `-fpreprocessed`. Esto permite el preprocesamiento completo de archivos preprocesados anteriormente con `-E -fdirectives-only`.

<!--
@opindex fdollars-in-identifiers
@opindex fno-dollars-in-identifiers
-->

### -fdollars-in-identifiers

Acepta `$` en los identificadores.

*Referencia exclusiva del manual CPP:* véase «Caracteres de identificadores».

<!--
@anchor{fdollars-in-identifiers}
@ifset cppmanual
@end ifset
@opindex fextended-identifiers
@opindex fno-extended-identifiers
-->

### -fextended-identifiers

Acepta nombres universales de caracteres y caracteres extendidos en los identificadores. Esta opción está habilitada de manera predeterminada para C99 (y versiones posteriores del estándar C) y C++.

<!--
@opindex fcanonical-system-headers
@opindex fno-canonical-system-headers
-->

### -fno-canonical-system-headers

Al preprocesar, no acorta las rutas de las cabeceras del sistema mediante canonicalización.

<!--
@opindex fmax-include-depth
-->

### -fmax-include-depth=depth

Establece la profundidad máxima de las directivas `#include` anidadas. El valor predeterminado es 200.

<!--
@opindex fsearch-include-path
@opindex fno-search-include-path
-->

### -fsearch-include-path[=kind]

Busca archivos de entrada en la ruta de búsqueda de `#include`, no solo en el directorio actual. Esto resulta especialmente útil con módulos C++20, para los cuales es necesario compilar directamente tanto las unidades de cabecera como las unidades de interfaz de módulos:

~~~bash
g++ -c -std=c++20 -fmodules -fsearch-include-path bits/stdc++.h bits/std.cc
~~~

El valor predeterminado de *kind* es `user`, que busca en la ruta de `#include "..."`; también se puede especificar explícitamente `system` para la ruta de búsqueda de `#include <...>`.

<!--
@opindex ftabstop
-->

### -ftabstop=width

Establece la distancia entre tabulaciones. Esto ayuda al preprocesador a informar de los números de columna correctos en advertencias o errores, incluso si aparecen tabulaciones en la línea. Si el valor es menor que 1 o mayor que 100, se ignora la opción. El valor predeterminado es 8.

<!--
@opindex ftrack-macro-expansion
-->

### -ftrack-macro-expansion[=level]

Realiza un seguimiento de las ubicaciones de los tokens a través de las expansiones de macros. Esto permite al compilador emitir un diagnóstico sobre la pila de expansión de macros actual cuando se produce un error de compilación en una expansión de macro. El uso de esta opción hace que el preprocesador y el compilador consuman más memoria. El parámetro *level* puede utilizarse para elegir el nivel de precisión del seguimiento de ubicaciones de tokens y reducir así el consumo de memoria si es necesario. El valor `0` de *level* desactiva esta opción. El valor `1` realiza un seguimiento de las ubicaciones de los tokens en un modo degradado para minimizar la sobrecarga de memoria. En este modo, todos los tokens resultantes de la expansión de un argumento de una macro semejante a una función tienen la misma ubicación. El valor `2` realiza un seguimiento completo de las ubicaciones de los tokens. Este valor es el que más memoria consume. Cuando se proporciona esta opción sin argumento, el valor predeterminado del parámetro es `2`.

Téngase en cuenta que `-ftrack-macro-expansion=2` está activada de manera predeterminada.

<!--
@opindex fmacro-prefix-map
-->

### -fmacro-prefix-map=old=new

Al preprocesar archivos que residen en el directorio *old*, expande las macros `__FILE__` y `__BASE_FILE__` como si los archivos residieran en el directorio *new*. Esto puede utilizarse para cambiar una ruta absoluta a relativa utilizando `.` como *new*, lo que puede producir construcciones más reproducibles e independientes de la ubicación. Esta opción también afecta a `__builtin_FILE()` durante la compilación. Véanse también `-ffile-prefix-map` y `-fcanon-prefix-map`.

<!--
@opindex fexec-charset
@cindex character set, execution
-->

### -fexec-charset=charset

Establece el conjunto de caracteres de ejecución utilizado para las constantes de cadena y de carácter. El valor predeterminado es UTF-8. *charset* puede ser cualquier codificación admitida por la rutina de biblioteca `iconv` del sistema.

<!--
@opindex fwide-exec-charset
@cindex character set, wide execution
-->

### -fwide-exec-charset=charset

Establece el conjunto de caracteres anchos de ejecución utilizado para las constantes de cadena y de carácter anchos. El valor predeterminado es uno de UTF-32BE, UTF-32LE, UTF-16BE o UTF-16LE, según corresponda a la anchura de `wchar_t` y al orden de bytes big-endian o little-endian utilizado para generar código. Como con `-fexec-charset`, *charset* puede ser cualquier codificación admitida por la rutina de biblioteca `iconv` del sistema; sin embargo, tendrá problemas con las codificaciones que no encajen exactamente en `wchar_t`.

<!--
@opindex finput-charset
@cindex character set, input
-->

### -finput-charset=charset

Establece el conjunto de caracteres de entrada utilizado para la traducción desde el conjunto de caracteres del archivo de entrada al conjunto de caracteres fuente utilizado por GCC. El valor predeterminado es UTF-8. *charset* puede ser cualquier codificación admitida por la rutina de biblioteca `iconv` del sistema.

Si el conjunto de caracteres de entrada es UTF-8, se emiten advertencias sobre secuencias de unidades de código mal formadas si `-Winvalid-utf8` está habilitada. En caso contrario, no se emiten diagnósticos cuando el conjunto de caracteres de entrada coincide con el de ejecución. Si son distintos, las secuencias de unidades de código mal formadas producen un error durante la transcodificación al conjunto de caracteres de ejecución.

<!--
@ifclear cppmanual
@opindex fpch-deps
@opindex fno-pch-deps
-->

### -fpch-deps

Al utilizar cabeceras precompiladas (véase «Cabeceras precompiladas»), este indicador hace que los indicadores de salida de dependencias enumeren también los archivos de los que depende la cabecera precompilada. Si no se especifica, solo se enumeran las cabeceras precompiladas y no los archivos que se utilizaron para crearlas, porque dichos archivos no se consultan cuando se utiliza una cabecera precompilada.

<!--
@opindex fpch-preprocess
@opindex fno-pch-preprocess
-->

### -fpch-preprocess

Esta opción permite utilizar una cabecera precompilada (véase «Cabeceras precompiladas») junto con `-E`. Inserta una directiva especial `#pragma`, `#pragma GCC pch_preprocess "filename"`, en la salida para marcar el lugar donde se encontró la cabecera precompilada y su *filename*. Cuando se utiliza `-fpreprocessed`, GCC reconoce esta directiva `#pragma` y carga la PCH.

Esta opción está desactivada de manera predeterminada, porque la salida preprocesada resultante solo es realmente adecuada como entrada a GCC. Se activa mediante `-save-temps`.

No se debería escribir esta directiva `#pragma` en su propio código, pero es seguro editar el nombre de archivo si el archivo PCH está disponible en una ubicación distinta. El nombre de archivo puede ser absoluto o relativo al directorio actual de GCC.

<!--
@end ifclear
@opindex fworking-directory
@opindex fno-working-directory
-->

### -fworking-directory

Habilita la generación de marcadores de línea en la salida del preprocesador que permiten al compilador conocer el directorio de trabajo actual en el momento del preprocesamiento. Cuando esta opción está habilitada, el preprocesador emite, después del marcador de línea inicial, un segundo marcador de línea con el directorio de trabajo actual seguido de dos barras. GCC utiliza este directorio, cuando está presente en la entrada preprocesada, como el directorio emitido como directorio de trabajo actual en algunos formatos de información de depuración. Esta opción está implícitamente habilitada si se habilita la información de depuración, pero puede inhibirse con la forma negativa `-fno-working-directory`. Si el indicador `-P` está presente en la línea de órdenes, esta opción no tiene efecto, ya que no se emite ninguna directiva `#line`.

<!--
@ifset cppmanual
@opindex A
@opindex assert
-->

### -A predicate=answer / --assert predicate=answer / --assert=predicate=answer

**Solo en el manual CPP (rama cppmanual del original):** realiza una aserción con el predicado *predicate* y la respuesta *answer*. Esta forma se prefiere a la forma anterior `-A predicate(answer)`, que todavía se admite, porque no utiliza caracteres especiales del shell.

Las aserciones son una característica obsoleta del preprocesador, admitida únicamente por compatibilidad con cabeceras del sistema antiguas en algunos objetivos. Véase «Características obsoletas» para más detalles sobre su uso.

### -A -predicate=answer / --assert -predicate=answer / --assert=-predicate=answer

**Solo en el manual CPP (rama cppmanual del original):** cancela una aserción con el predicado *predicate* y la respuesta *answer*.

<!--
@end ifset
@opindex C
@opindex comments
-->

### -C / --comments

No descarta los comentarios. Todos los comentarios se transfieren al archivo de salida, salvo los comentarios de directivas procesadas, que se eliminan junto con la directiva.

Debería estar preparado para efectos secundarios al utilizar `-C`: hace que el preprocesador trate los comentarios como tokens por derecho propio. Por ejemplo, los comentarios que aparecen al principio de lo que sería una línea de directiva tienen el efecto de convertir esa línea en una línea de código fuente ordinaria, porque el primer token de la línea ya no es `#`.

<!--
@opindex CC
@opindex comments-in-macros
-->

### -CC / --comments-in-macros

No descarta los comentarios, incluso durante la expansión de macros. Es como `-C`, salvo que los comentarios contenidos dentro de las macros también se transfieren al archivo de salida donde se expande la macro.

Además de los efectos secundarios de la opción `-C`, la opción `-CC` hace que todos los comentarios de estilo C++ dentro de una macro se conviertan en comentarios de estilo C. Esto evita que el uso posterior de esa macro comente inadvertidamente el resto de la línea de código fuente.

La opción `-CC` se utiliza generalmente para admitir comentarios de lint.

<!--
@opindex P
@opindex no-line-commands
-->

### -P / --no-line-commands

Inhibe la generación de marcadores de línea en la salida del preprocesador. Esto puede ser útil al ejecutar el preprocesador sobre algo que no es código C y que se enviará a un programa al que podrían confundir los marcadores de línea.

*Referencia exclusiva del manual CPP:* véase «Salida del preprocesador».

<!--
@ifset cppmanual
@end ifset
@cindex traditional C language
@cindex C language, traditional
@opindex traditional-cpp
@opindex traditional
-->

### -traditional / --traditional / -traditional-cpp / --traditional-cpp

Intenta imitar el comportamiento de los preprocesadores de C anteriores al estándar, en contraposición a los preprocesadores ISO C.

En el manual CPP: véase «Modo tradicional». En el manual GCC: consúltese el manual GNU CPP para más detalles.

Téngase en cuenta que GCC no intenta emular de otro modo un compilador C anterior al estándar, y que estas opciones solo se admiten con el indicador `-E` o al invocar CPP explícitamente.

<!--
@ifset cppmanual
@end ifset
@ifclear cppmanual
@end ifclear
@opindex trigraphs
-->

### -trigraphs / --trigraphs

Admite los trígrafos ISO C. Son secuencias de tres caracteres, todas ellas comenzando por `??`, que ISO C define como sustitutos de caracteres individuales. Por ejemplo, `??/` representa una barra inversa, por lo que `'??/n'` es una constante de carácter para una nueva línea.

En el manual CPP: véase «Procesamiento inicial». En el manual GCC, los nueve trígrafos y sus sustituciones son:

~~~text
Trigraph:       ??(  ??)  ??<  ??>  ??=  ??/  ??'  ??!  ??-
Replacement:      [    ]    {    }    #    \    ^    |    ~
~~~

De manera predeterminada, GCC ignora los trígrafos, pero los convierte en los modos conformes al estándar. Véanse las opciones `-std` y `-ansi`.

<!--
@ifset cppmanual
@end ifset
@ifclear cppmanual
@end ifclear
@opindex remap
-->

### -remap

Habilita código especial para sortear las limitaciones de los sistemas de archivos que solo permiten nombres de archivo muy cortos, como MS-DOS.

<!--
@opindex H
@opindex trace-includes
-->

### -H / --trace-includes

Imprime el nombre de cada cabecera utilizada, además de las demás actividades normales. Cada nombre se sangra para mostrar a qué profundidad se encuentra en la pila de `#include`. También se imprimen las cabeceras precompiladas, incluso si se comprueba que no son válidas; una cabecera precompilada inválida se imprime con `...x` y una válida con `...!`.

<!--
@opindex d
@opindex dump
-->

### -dletters / --dump=letters / --dump letters

Indica que se realicen volcados de depuración durante la compilación según lo especificado por *letters*. Los indicadores documentados aquí son los pertinentes para el preprocesador. Otras letras son interpretadas por el compilador propiamente dicho o están reservadas para futuras versiones de GCC y, por tanto, se ignoran silenciosamente. Si se especifican letras cuyos comportamientos entran en conflicto, el resultado es indefinido.

En el manual GCC, véase «Opciones para desarrolladores» para más información.

<!--
@ifclear cppmanual
@end ifclear
@table @gcctabopt
@opindex dM
-->

### -dM / --dump=M

En lugar de la salida normal, genera una lista de directivas `#define` para todas las macros definidas durante la ejecución del preprocesador, incluidas las macros predefinidas. Esto le permite averiguar qué está predefinido en su versión del preprocesador. Suponiendo que no tenga ningún archivo `foo.h`, la orden:

~~~bash
touch foo.h; cpp -dM foo.h
~~~

muestra todas las macros predefinidas.

En el manual GCC: si se utiliza `-dM` sin la opción `-E`, `-dM` se interpreta como sinónimo de `-fdump-rtl-mach`. Véase «Opciones para desarrolladores».

<!--
@ifclear cppmanual
@end ifclear
@opindex dD
-->

### -dD / --dump=D

Como `-dM`, excepto que emite *tanto* las directivas `#define` como el resultado del preprocesamiento. Ambos tipos de salida se envían al archivo de salida estándar.

<!--
@opindex dN
-->

### -dN / --dump=N

Como `-dD`, pero emite únicamente los nombres de las macros, no sus expansiones.

<!--
@opindex dI
-->

### -dI / --dump=I

Emite directivas `#include` además del resultado del preprocesamiento.

<!--
@opindex dU
-->

### -dU / --dump=U

Como `-dD`, salvo que solo se emiten las macros que se expanden o cuya condición de estar definidas se comprueba en directivas del preprocesador; la salida se retrasa hasta el uso o comprobación de la macro; y también se emiten directivas `#undef` para las macros comprobadas que no están definidas en ese momento.

<!--
@end table
@opindex fdebug-cpp
@opindex fno-debug-cpp
-->

### -fdebug-cpp

Esta opción solo resulta útil para depurar GCC. Cuando se utiliza desde CPP o con `-E`, vuelca información de depuración sobre mapas de ubicaciones. Cada token de la salida va precedido del volcado del mapa al que pertenece su ubicación.

Cuando se utiliza desde GCC sin `-E`, esta opción no tiene efecto.

<!--
@opindex Wp
-->

### -Wp,option

Se puede utilizar `-Wp,option` para eludir el controlador del compilador y pasar *option* directamente al preprocesador. Si *option* contiene comas, se divide en varias opciones en las comas. Sin embargo, muchas opciones se modifican, traducen o interpretan mediante el controlador del compilador antes de pasarse al preprocesador, y `-Wp` elude forzosamente esta fase. La interfaz directa del preprocesador no está documentada y está sujeta a cambios, por lo que, siempre que sea posible, debería evitar utilizar `-Wp` y dejar que el controlador gestione las opciones.

<!--
@opindex Xpreprocessor
-->

### -Xpreprocessor option

Pasa *option* como opción al preprocesador. Puede utilizarse para suministrar opciones del preprocesador específicas del sistema que GCC no reconoce.

Si se desea pasar una opción que acepta un argumento, debe utilizar `-Xpreprocessor` dos veces, una para la opción y otra para el argumento.

<!--
@opindex no-integrated-cpp
-->

### -no-integrated-cpp / --no-integrated-cpp

Realiza el preprocesamiento como una pasada independiente antes de la compilación. De manera predeterminada, GCC realiza el preprocesamiento como parte integrada de la tokenización y del análisis sintáctico de la entrada.

Si se proporciona esta opción, se invoca dos veces el frontal del lenguaje correspondiente (`cc1`, `cc1plus` o `cc1obj` para C, C++ y Objective-C, respectivamente), una solo para el preprocesamiento y otra para la compilación propiamente dicha de la entrada preprocesada.

Esta opción puede ser útil junto con las opciones `-B` o `-wrapper` para especificar un preprocesador alternativo o realizar un procesamiento adicional del código fuente del programa entre el preprocesamiento normal y la compilación.

<!--
@end table
-->

---

**Nota editorial:** se integra cppopts.texi en el lugar indicado por @include cppopts.texi, conservando las ramas condicionales de ambos manuales e identificando explícitamente el material exclusivo de CPP (incluidas las aserciones obsoletas). El original utiliza @item --dependencies como alias sin cuerpo propio; se presenta junto a -M. Se conservan las marcas de índice, las variantes de opción y los ejemplos, incluidos los escapes Texinfo decodificados. Los cinco adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Pendientes revisión humana y cotejo con el HTML oficial; no se han ejecutado ensayos.

**Continuación:** [3.15 — Paso de opciones al ensamblador](03-15-ensamblador.md) (traducida previamente) · [3.16 — Enlace](03-16-enlace.md), bloques 0079–0081. Véase el [registro de entregas](registro-bloques.md) para el punto actual de la cola.

[Anterior: 3.13](03-13-instrumentacion.md) · [Índice](README.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
