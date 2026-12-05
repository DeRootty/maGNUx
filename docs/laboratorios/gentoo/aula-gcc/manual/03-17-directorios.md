# 3.17. Opciones de búsqueda de directorios

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0082–0084; traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [invoke.texi, líneas 18832–18940](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L18832-L18940), blob `9207a021e64224b74d5019719c3d7e39a2663807`; [cppdiropts.texi, líneas 1–200](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/cppdiropts.texi#L1-L200), blob `51432e50fd85f150b195180905673021f12c08b0`. GCC 16.1.0.
Copyright © 1988–2026 Free Software Foundation, Inc. El fragmento cppdiropts.texi conserva su aviso específico © 1999–2026. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

Estas opciones especifican los directorios en los que buscar archivos de cabecera, bibliotecas y componentes del compilador:

<!--
@node Directory Options
@cindex directory options
@cindex options, directory search
@cindex search path
@table @gcctabopt
@include cppdiropts.texi
@opindex I
@opindex iquote
@opindex isystem
@opindex idirafter
@opindex include-directory
@opindex include-directory-after
-->

### -I dir / -iquote dir / -isystem dir / -idirafter dir / --include-directory-after=dir / --include-directory-after dir / --include-directory=dir / --include-directory dir

Añade el directorio *dir* a la lista de directorios en los que buscar archivos de cabecera durante el preprocesamiento. `--include-directory` es un alias de `-I`, mientras que `--include-directory-after` es un alias de `-idirafter`.

<!-- @ifset cppmanual -->
*Referencia exclusiva del manual CPP:* véase «Ruta de búsqueda».
<!-- @end ifset -->

Si *dir* comienza por `=` o `$SYSROOT`, el `=` o `$SYSROOT` se sustituye por el prefijo sysroot; véanse `--sysroot` y `-isysroot`.

Los directorios especificados con `-iquote` se aplican únicamente a la forma entre comillas de la directiva, `#include "file"`. Los directorios especificados con `-I`, `-isystem` o `-idirafter` se aplican a la búsqueda tanto para `#include "file"` como para `#include <file>`.

Se puede especificar cualquier número o combinación de estas opciones en la línea de órdenes para buscar archivos de cabecera en varios directorios. El orden de búsqueda es el siguiente:

<!-- @enumerate -->
1. Para la forma entre comillas de la directiva de inclusión, se busca primero en el directorio del archivo actual.
2. Para la forma entre comillas de la directiva de inclusión, se busca en los directorios especificados mediante opciones `-iquote` de izquierda a derecha, según aparecen en la línea de órdenes.
3. Se examinan los directorios especificados mediante opciones `-I` de izquierda a derecha.
4. Se examinan los directorios especificados mediante opciones `-isystem` de izquierda a derecha.
5. Se examinan los directorios estándar del sistema.
6. Se examinan los directorios especificados mediante opciones `-idirafter` de izquierda a derecha.
<!-- @end enumerate -->

Se puede utilizar `-I` para sustituir un archivo de cabecera del sistema por su propia versión, dado que estos directorios se examinan antes que los directorios estándar de archivos de cabecera del sistema. Sin embargo, no se debería utilizar esta opción para añadir directorios que contengan archivos de cabecera del sistema proporcionados por el proveedor; utilícese `-isystem` para ello.

Las opciones `-isystem` y `-idirafter` también marcan el directorio como directorio del sistema, de modo que recibe el mismo tratamiento especial que se aplica a los directorios estándar del sistema.

<!-- @ifset cppmanual -->
*Referencia exclusiva del manual CPP:* véase «Cabeceras del sistema».
<!-- @end ifset -->

Si un directorio estándar de inclusión del sistema, o un directorio especificado con `-isystem`, se especifica también con `-I`, se ignora la opción `-I`. Se sigue buscando en el directorio, pero como directorio del sistema, en su posición normal dentro de la cadena de inclusión del sistema. Esto garantiza que no se alteren inadvertidamente el procedimiento de GCC para corregir cabeceras del sistema defectuosas ni el orden de la directiva `#include_next`. Si realmente necesita cambiar el orden de búsqueda de los directorios del sistema, utilícense las opciones `-nostdinc` y/o `-isystem`.

<!-- @ifset cppmanual -->
*Referencia exclusiva del manual CPP:* véase «Cabeceras del sistema».
<!-- @end ifset -->

<!--
@opindex I-
@opindex include-barrier
-->

### -I- / --include-barrier

Divide la ruta de inclusión.

Esta opción está obsoleta. Utilícese `-iquote` en su lugar para los directorios `-I` anteriores a `-I-` y elimine la opción `-I-`.

Los directorios especificados con opciones `-I` antes de `-I-` se examinan únicamente en busca de cabeceras solicitadas con `#include "file"`; no se examinan para `#include <file>`. Si se especifican directorios adicionales con opciones `-I` después de `-I-`, estos directorios se examinan para todas las directivas `#include`.

Además, `-I-` impide utilizar el directorio del archivo actual como primer directorio de búsqueda para `#include "file"`. No hay manera de anular este efecto de `-I-`.

<!-- @ifset cppmanual -->
*Referencia exclusiva del manual CPP:* véase «Ruta de búsqueda».
<!-- @end ifset -->

<!--
@opindex iprefix
@opindex include-prefix
-->

### -iprefix prefix / --include-prefix=prefix / --include-prefix prefix

Especifica *prefix* como prefijo para las opciones `-iwithprefix` posteriores. Si el prefijo representa un directorio, debería incluir la barra final `/`.

<!--
@opindex iwithprefix
@opindex iwithprefixbefore
@opindex include-with-prefix
@opindex include-with-prefix-after
@opindex include-with-prefix-before
-->

### -iwithprefix dir / -iwithprefixbefore dir / --include-with-prefix=prefix / --include-with-prefix prefix / --include-with-prefix-after=prefix / --include-with-prefix-after prefix / --include-with-prefix-before=prefix / --include-with-prefix-before prefix

Añade *dir* al prefijo especificado previamente con `-iprefix` y añade el directorio resultante a la ruta de búsqueda de inclusión. `-iwithprefixbefore` lo coloca en la misma posición en la que lo haría `-I`; `-iwithprefix` lo coloca donde lo haría `-idirafter`.

`--include-with-prefix` y `--include-with-prefix-after` son ambos alias de `-iwithprefix`, mientras que `--include-with-prefix-before` es un alias de `-iwithprefixbefore`.

<!--
@opindex isysroot
-->

### -isysroot dir

Esta opción es como `--sysroot`, pero se aplica únicamente a los archivos de cabecera (excepto para los objetivos Darwin, donde se aplica tanto a archivos de cabecera como a bibliotecas). Véase la opción `--sysroot` para más información.

<!--
@opindex imultilib
-->

### -imultilib dir

Utiliza *dir* como subdirectorio del directorio que contiene cabeceras C++ específicas del objetivo.

<!--
@opindex imultiarch
-->

### -imultiarch dir

Utiliza *dir* como subdirectorio del directorio que contiene cabeceras C++ específicas de la arquitectura.

<!--
@opindex nostdinc
@opindex no-standard-includes
-->

### -nostdinc / --no-standard-includes

No busca archivos de cabecera en los directorios estándar del sistema. Solo se examinan los directorios especificados explícitamente mediante opciones `-I`, `-iquote`, `-isystem` y/o `-idirafter` (y el directorio del archivo actual, si procede).

<!--
@opindex nostdinc++
-->

### -nostdinc++

No busca archivos de cabecera en los directorios estándar específicos de C++, pero sigue examinando los demás directorios estándar. (Esta opción se utiliza al construir la biblioteca C++).

<!--
@opindex embed-dir
@opindex embed-directory
-->

### --embed-dir=dir / --embed-directory=dir / --embed-directory dir

Añade el directorio *dir* a la lista de directorios examinados para la directiva de preprocesamiento `#embed` o la macro `__has_embed`. No hay directorios predeterminados para `#embed`.

Si *dir* comienza por `=` o `$SYSROOT`, el `=` o `$SYSROOT` se sustituye por el prefijo sysroot; véanse `--sysroot` y `-isysroot`.

<!--
@opindex iplugindir=
-->

### -iplugindir=dir

Establece el directorio en el que buscar los complementos que se especifican mediante `-fplugin=name` en lugar de `-fplugin=path/name.so`. Esta opción no está destinada a ser utilizada por el usuario, sino únicamente a ser transmitida por el controlador.

<!--
@opindex L
@opindex library-directory
-->

### -Ldir / --library-directory=dir / --library-directory dir

Añade el directorio *dir* a la lista de directorios que se examinan para `-l`.

<!--
@opindex B
@opindex prefix
-->

### -Bprefix / --prefix=prefix / --prefix prefix

Esta opción especifica dónde encontrar los ejecutables, bibliotecas, archivos de inclusión y archivos de datos del propio compilador.

El programa controlador del compilador ejecuta uno o varios de los subprogramas `cpp`, `cc1`, `as` y `ld`. Prueba *prefix* como prefijo para cada programa que intenta ejecutar, tanto con como sin `machine/version/` para la máquina objetivo y la versión del compilador correspondientes.

Para cada subprograma que se va a ejecutar, el controlador del compilador prueba primero el prefijo `-B`, si lo hay. Si no se encuentra ese nombre, o si no se especifica `-B`, el controlador prueba dos prefijos estándar, `/usr/lib/gcc/` y `/usr/local/lib/gcc/`. Si ninguno de ellos da lugar a un nombre de archivo que se encuentre, se busca el nombre del programa sin modificar utilizando los directorios especificados en la variable de entorno `PATH`.

El compilador comprueba si la ruta proporcionada mediante `-B` se refiere a un directorio y, si es necesario, añade un carácter separador de directorio al final de la ruta.

Los prefijos `-B` que especifican efectivamente nombres de directorio también se aplican a las bibliotecas en el enlazador, porque el compilador traduce estas opciones a opciones `-L` para el enlazador. También se aplican a los archivos de inclusión en el preprocesador, porque el compilador traduce estas opciones a opciones `-isystem` para el preprocesador. En este caso, el compilador añade `include` al prefijo.

El archivo de soporte de ejecución `libgcc.a` también puede buscarse utilizando el prefijo `-B`, si es necesario. Si no se encuentra allí, se prueban los dos prefijos estándar anteriores, y nada más. El archivo se omite del enlace si no se encuentra por esos medios.

Otra manera de especificar un prefijo muy parecido al prefijo `-B` es utilizar la variable de entorno `GCC_EXEC_PREFIX`. Véase «Variables de entorno».

Como solución improvisada especial, si la ruta proporcionada mediante `-B` es `[dir/]stageN/`, donde *N* es un número comprendido entre 0 y 9, se sustituye por `[dir/]include`. Esto facilita el arranque de construcción del propio compilador (bootstrapping).

<!--
@opindex no-canonical-prefixes
-->

### -no-canonical-prefixes / --no-canonical-prefixes

No expande enlaces simbólicos, ni resuelve referencias a `/../` o `/./`, ni convierte la ruta en absoluta al generar un prefijo relativo.

<!--
@opindex sysroot
-->

### --sysroot=dir / --sysroot dir

Utiliza *dir* como directorio raíz lógico para cabeceras y bibliotecas. Por ejemplo, si el compilador normalmente busca cabeceras en `/usr/include` y bibliotecas en `/usr/lib`, busca en su lugar en `dir/usr/include` y `dir/usr/lib`.

Si se utiliza tanto esta opción como `-isysroot`, la opción `--sysroot` se aplica a las bibliotecas, mientras que `-isysroot` se aplica a los archivos de cabecera.

El enlazador GNU (a partir de la versión 2.16) dispone del soporte necesario para esta opción. Si el enlazador no admite esta opción, el aspecto de `--sysroot` relativo a los archivos de cabecera sigue funcionando, pero el relativo a las bibliotecas no.

<!--
@opindex no-sysroot-suffix
-->

### --no-sysroot-suffix

Para algunos objetivos se añade un sufijo al directorio raíz especificado con `--sysroot`, dependiendo de las demás opciones utilizadas, de modo que las cabeceras pueden encontrarse, por ejemplo, en `dir/suffix/usr/include` en lugar de `dir/usr/include`. Esta opción deshabilita la adición de dicho sufijo.

<!--
@end table
-->

---

**Nota editorial:** se integra cppdiropts.texi en el lugar indicado por @include cppdiropts.texi. Se preservan las cuatro referencias exclusivas del manual CPP identificadas por cppmanual, las marcas de índice, las variantes de opción y el orden de búsqueda de seis pasos. Los tres archivos adjuntos coinciden por SHA de blob con la rama de exportación, comprobados mediante git hash-object. Se conserva la forma obsoleta -I- y las condiciones específicas del original. Pendientes revisión humana y cotejo HTML; no se han ejecutado ensayos.

**Continuación:** [3.18 — Convenciones de generación de código](03-18-generacion-codigo.md), bloques 0085–0088.

[Anterior: 3.16](03-16-enlace.md) · [Índice](README.md) · [Siguiente: 3.18](03-18-generacion-codigo.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
