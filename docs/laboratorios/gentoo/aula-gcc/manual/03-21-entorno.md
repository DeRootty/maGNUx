# 3.21. Variables de entorno que afectan a GCC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0165–0167; cotejada con el [HTML oficial de esta sección](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Environment-Variables.html), pendiente de revisión humana. Traducción no oficial asistida por IA.
**Original:** [invoke.texi, líneas 37452–37624](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L37452-L37624), blob `9207a021e64224b74d5019719c3d7e39a2663807`; [cppenv.texi, líneas 1–99](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/cppenv.texi#L1-L99), blob `0469ecd3feb1f3d44762d3ffa47dd1f4f8f630a4`. GCC 16.1.0.
Copyright © 1988–2026 y 1999–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0165, invoke.texi 37452–37621 -->

<!-- @node Environment Variables -->

<!-- @section Environment Variables Affecting GCC -->

<!-- @cindex environment variables -->

<!-- @c man begin ENVIRONMENT -->

En esta sección se describen varias variables de entorno que afectan al funcionamiento de GCC. Algunas indican los directorios o prefijos que se utilizan al buscar distintos tipos de archivos. Otras configuran distintos aspectos del entorno de compilación.

<!-- @xref{Driver,, Controlling the Compilation Driver @file{gcc}, gccint, GNU Compiler Collection (GCC) Internals}. -->

También se pueden indicar los lugares de búsqueda mediante opciones como `-B`, `-I` y `-L` (véase [Opciones de búsqueda de directorios](03-17-directorios.md)). Las rutas indicadas mediante estas opciones tienen prioridad sobre las indicadas mediante variables de entorno, que a su vez tienen prioridad sobre las establecidas por la configuración de GCC. Véase [Control del controlador de compilación `gcc`](https://gcc.gnu.org/onlinedocs/gccint/Driver.html) en *GNU Compiler Collection (GCC) Internals*.

<!-- @table @env -->

<!-- @vindex LANG -->

<!-- @vindex LC_CTYPE -->

<!-- @c @vindex LC_COLLATE -->

<!-- @vindex LC_MESSAGES -->

<!-- @c @vindex LC_MONETARY -->

<!-- @c @vindex LC_NUMERIC -->

<!-- @c @vindex LC_TIME -->

<!-- @vindex LC_ALL -->

<!-- @cindex locale -->

<!-- @item LANG -->

### `LANG`

<!-- @itemx LC_CTYPE -->

### `LC_CTYPE`

<!-- @c @itemx LC_COLLATE -->

<!-- @itemx LC_MESSAGES -->

### `LC_MESSAGES`

<!-- @c @itemx LC_MONETARY -->

<!-- @c @itemx LC_NUMERIC -->

<!-- @c @itemx LC_TIME -->

<!-- @itemx LC_ALL -->

### `LC_ALL`

Estas variables de entorno controlan cómo utiliza GCC la información de localización para adaptar los mensajes de diagnóstico e informativos a distintas convenciones nacionales. GCC consulta las categorías de configuración regional `LC_CTYPE` y `LC_MESSAGES` si se ha configurado para ello. Estas categorías pueden tomar cualquier valor admitido por la instalación. Un valor habitual es `en_GB.UTF-8`, que corresponde al inglés del Reino Unido con codificación UTF-8.

Si está definida la variable de entorno `LC_ALL`, su valor prevalece sobre `LC_CTYPE` y `LC_MESSAGES`. En caso contrario, `LC_CTYPE` y `LC_MESSAGES` toman por defecto el valor de la variable de entorno `LANG`. Si no está definida ninguna de estas variables, GCC utiliza el comportamiento tradicional de C en inglés.

<!-- @xref{Preprocessor Options}. -->

Estas variables de entorno no afectan a la codificación de los archivos de entrada ni a la de las cadenas de los archivos de salida generados por GCC; las controlan, respectivamente, las opciones `-finput-charset` y `-fexec-charset`. Véase [Opciones que controlan el preprocesador](03-14-preprocesador.md).

<!-- @vindex TMPDIR -->

<!-- @item TMPDIR -->

### `TMPDIR`

Si se define `TMPDIR`, su valor indica el directorio que se utiliza para los archivos temporales. GCC utiliza estos archivos para guardar la salida de una etapa de compilación que servirá de entrada a la siguiente. Por ejemplo, la salida del preprocesador es la entrada del compilador propiamente dicho.

<!-- @vindex GCC_DIAGNOSTICS_LOG -->

<!-- @item GCC_DIAGNOSTICS_LOG -->

### `GCC_DIAGNOSTICS_LOG`

Si se define `GCC_DIAGNOSTICS_LOG`, se emite información adicional sobre el subsistema de diagnósticos. Si su valor es una cadena vacía, la información se escribe en la salida de error estándar (`stderr`). De lo contrario, GCC intenta abrir el archivo indicado y escribir en él la información.

El contenido exacto y el formato de esta información pueden cambiar. Está destinada a quienes desarrollan GCC, no a los usuarios finales.

<!-- @vindex GCC_COMPARE_DEBUG -->

<!-- @item GCC_COMPARE_DEBUG -->

### `GCC_COMPARE_DEBUG`

Definir `GCC_COMPARE_DEBUG` es casi equivalente a pasar `-fcompare-debug` al controlador del compilador. Para más detalles, véase la [documentación de esta opción](03-19-desarrolladores.md#-fcompare-debugopts).

<!-- @vindex GCC_EXEC_PREFIX -->

<!-- @item GCC_EXEC_PREFIX -->

### `GCC_EXEC_PREFIX`

Si se define `GCC_EXEC_PREFIX`, su valor indica el prefijo que se añade a los nombres de los subprogramas que ejecuta el compilador. No se inserta ninguna barra al concatenar el prefijo con el nombre de un subprograma, pero se puede especificar un prefijo que termine en barra.

Si no se define `GCC_EXEC_PREFIX`, GCC intenta determinar un prefijo adecuado a partir de la ruta con la que se lo invoca.

Si GCC no encuentra el subprograma con el prefijo indicado, lo busca en los lugares habituales.

El valor predeterminado de `GCC_EXEC_PREFIX` es `prefix/lib/gcc/`, donde *`prefix`* es el prefijo de instalación del compilador. En muchos casos, *`prefix`* es el valor de `prefix` en el momento de ejecutar el script `configure`.

Los demás prefijos indicados mediante `-B` tienen prioridad sobre este prefijo.

Este prefijo también se utiliza para localizar archivos como `crt0.o`, que se emplean en el enlace.

Además, el prefijo se usa de forma particular para determinar en qué directorios buscar los archivos de cabecera. Para cada directorio estándar cuyo nombre normalmente comienza por `/usr/local/lib/gcc` (más exactamente, por el valor de `GCC_INCLUDE_DIR`), GCC intenta sustituir ese comienzo por el prefijo indicado para obtener un nombre de directorio alternativo. Así, con `-Bfoo/`, GCC busca en `foo/bar` justo antes de buscar en el directorio estándar `/usr/local/lib/bar`.
Al buscar archivos de cabecera, si un directorio estándar comienza por el *`prefix`* configurado, se sustituye el valor de *`prefix`* por `GCC_EXEC_PREFIX`.

<!-- @vindex COMPILER_PATH -->

<!-- @item COMPILER_PATH -->

### `COMPILER_PATH`

El valor de `COMPILER_PATH` es una lista de directorios separados por dos puntos, como `PATH`. Si GCC no encuentra los subprogramas mediante `GCC_EXEC_PREFIX`, los busca en los directorios de esta lista.

<!-- @vindex LIBRARY_PATH -->

<!-- @item LIBRARY_PATH -->

### `LIBRARY_PATH`

El valor de `LIBRARY_PATH` es una lista de directorios separados por dos puntos, como `PATH`. Cuando GCC está configurado como compilador nativo y no encuentra los archivos especiales del enlazador mediante `GCC_EXEC_PREFIX`, los busca en estos directorios. Al enlazar con GCC también se utilizan estos directorios para buscar las bibliotecas ordinarias de la opción `-l`, aunque los directorios indicados mediante `-L` se consultan primero.

<!-- @vindex GCC_EXTRA_DIAGNOSTIC_OUTPUT -->

<!-- @item GCC_EXTRA_DIAGNOSTIC_OUTPUT -->

### `GCC_EXTRA_DIAGNOSTIC_OUTPUT`

Si se asigna a `GCC_EXTRA_DIAGNOSTIC_OUTPUT` uno de los valores siguientes, al emitir sugerencias de corrección se escribe texto adicional en `stderr`. Las opciones `-fdiagnostics-parseable-fixits` y `-fno-diagnostics-parseable-fixits` tienen prioridad sobre esta variable de entorno.

<!-- @table @samp -->

<!-- @item fixits-v1 -->

#### `fixits-v1`

Emite sugerencias de corrección que pueden procesarse automáticamente, de forma equivalente a `-fdiagnostics-parseable-fixits`. En particular, las columnas se expresan como un recuento de bytes: la primera columna comienza en el byte 1.

<!-- @item fixits-v2 -->

#### `fixits-v2`

Como `fixits-v1`, pero las columnas se cuentan por su posición en pantalla, según `-fdiagnostics-column-unit=display`.

<!-- @end table -->

<!-- @vindex EXPERIMENTAL_SARIF_SOCKET -->

<!-- @item EXPERIMENTAL_SARIF_SOCKET -->

### `EXPERIMENTAL_SARIF_SOCKET`

Si se define `EXPERIMENTAL_SARIF_SOCKET` en el entorno, el compilador intenta conectarse a un socket de flujo de dominio UNIX con ese nombre. Por cada diagnóstico que se produce, envía al socket una notificación JSON-RPC 2.0 `OnSarifResult` cuyo valor es un objeto SARIF `result`.

El compilador falla de inmediato si se ha definido `EXPERIMENTAL_SARIF_SOCKET` y no puede conectarse al socket.

Esta función es experimental y puede cambiar o retirarse sin previo aviso.

<!-- @end table -->

<!-- @noindent -->

Otras variables de entorno afectan al comportamiento del preprocesador.

<!-- @include cppenv.texi -->

<!-- Bloque 0166, cppenv.texi 1–99 -->

<!-- @c Copyright (C) 1999-2026 Free Software Foundation, Inc. -->

<!-- @c This is part of the CPP and GCC manuals. -->

<!-- @c For copying conditions, see the file gcc.texi. -->

<!-- @c Environment variables affecting the preprocessor -->

<!-- @c If this file is included with the flag ``cppmanual'' set, it is -->

<!-- @c formatted for inclusion in the CPP manual; otherwise the main GCC manual. -->

<!-- @vtable @env -->

<!-- @item CPATH -->

### `CPATH`

<!-- @itemx C_INCLUDE_PATH -->

### `C_INCLUDE_PATH`

<!-- @itemx CPLUS_INCLUDE_PATH -->

### `CPLUS_INCLUDE_PATH`

<!-- @itemx OBJC_INCLUDE_PATH -->

### `OBJC_INCLUDE_PATH`

<!-- @c Commented out until ObjC++ is part of GCC: -->

<!-- @c @itemx OBJCPLUS_INCLUDE_PATH -->

El valor de cada variable, al igual que el de `PATH`, es una lista de directorios en los que se buscan archivos de cabecera. Los directorios están separados por un carácter especial, `PATH_SEPARATOR`, que depende del objetivo y se determina al construir GCC. En objetivos basados en Microsoft Windows, ese carácter es el punto y coma; en casi todos los demás, son los dos puntos.

`CPATH` indica una lista de directorios en los que se busca como si se hubieran indicado con `-I`, pero después de todas las rutas proporcionadas mediante opciones `-I` en la línea de órdenes. Esta variable de entorno se usa con independencia del lenguaje que se esté preprocesando.

Las demás variables de entorno solo se aplican al preprocesar el lenguaje indicado por cada una. Cada variable especifica una lista de directorios en los que se busca como si se hubieran indicado con `-isystem`, pero después de todas las rutas proporcionadas mediante opciones `-isystem` en la línea de órdenes.

En todas estas variables, un elemento vacío indica al compilador que busque en el directorio de trabajo actual. Los elementos vacíos pueden aparecer al comienzo o al final de una ruta. Por ejemplo, si el valor de `CPATH` es `:/special/include`, el efecto es el mismo que el de `-I. -I/special/include`.

<!-- @c man end -->

<!-- @ifset cppmanual -->

<!-- Solo en el manual de CPP: Véase @ref{Search Path}. -->

<!-- @end ifset -->

<!-- @c man begin ENVIRONMENT -->

<!-- @cindex dependencies for make as output -->

<!-- @item DEPENDENCIES_OUTPUT -->

### `DEPENDENCIES_OUTPUT`

Si se define esta variable, su valor indica cómo generar la salida de dependencias para Make a partir de los archivos de cabecera que no son del sistema y que ha procesado el compilador. Los archivos de cabecera del sistema no se incluyen en la salida de dependencias.

El valor de `DEPENDENCIES_OUTPUT` puede ser solo un nombre de archivo. En ese caso, las reglas de Make se escriben en dicho archivo y el nombre del objetivo se deduce del nombre del archivo fuente. El valor también puede tener la forma `file target`: en ese caso, las reglas se escriben en el archivo *`file`* y se utiliza *`target`* como nombre del objetivo.

<!-- @ifset cppmanual -->

<!-- (@pxref{Invocation}), -->

<!-- @end ifset -->

<!-- @ifclear cppmanual -->

<!-- (@pxref{Preprocessor Options}), -->

<!-- @end ifclear -->

En otras palabras, esta variable de entorno equivale a combinar las opciones `-MM` y `-MF` (véase [Opciones que controlan el preprocesador](03-14-preprocesador.md)), con la opción `-MT` si se necesita.

<!-- @cindex dependencies for make as output -->

<!-- @item SUNPRO_DEPENDENCIES -->

### `SUNPRO_DEPENDENCIES`

<!-- @ifset cppmanual -->

<!-- @xref{Invocation}. -->

<!-- @end ifset -->

<!-- @ifclear cppmanual -->

<!-- @xref{Preprocessor Options}. -->

<!-- @end ifclear -->

Esta variable funciona igual que [`DEPENDENCIES_OUTPUT`](#dependencies_output), salvo que no se omiten los archivos de cabecera del sistema: implica `-M` en lugar de `-MM`. Sin embargo, se omite la dependencia del archivo principal de entrada. Véase [Opciones que controlan el preprocesador](03-14-preprocesador.md).

<!-- @item SOURCE_DATE_EPOCH -->

### `SOURCE_DATE_EPOCH`

Si se define esta variable, su valor indica la marca temporal UNIX que sustituye a la fecha y hora actuales en las macros `__DATE__` y `__TIME__`, para que las marcas temporales incorporadas sean reproducibles.

El valor de `SOURCE_DATE_EPOCH` debe ser una marca temporal UNIX: el número de segundos transcurridos desde el 1 de enero de 1970 a las 00:00:00, sin contar los segundos intercalares, representado en ASCII. Es idéntico a la salida de `date +%s` en GNU/Linux y en otros sistemas que admiten la extensión `%s` de la orden `date`.

Se recomienda que el proceso de construcción establezca como valor una marca temporal conocida, como la fecha y hora de la última modificación del código fuente o del paquete.

<!-- @end vtable -->

<!-- Bloque 0167, invoke.texi 37622–37624 -->

<!-- @c man end -->

---

[Anterior: 3.20 — Opciones específicas del objetivo](03-20-objetivos.md) · [Índice](README.md) · [Siguiente: 3.22 — Cabeceras precompiladas](03-22-cabeceras-precompiladas.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
