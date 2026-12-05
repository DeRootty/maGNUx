# 11. gcov: programa de cobertura de pruebas

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0349–0350; apartados 11.1 y 11.2 parcial. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [gcov.texi, líneas 1–590](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/gcov.texi#L1-L590), blob `7080f7c4a2a425fd68d595c0634da86252a3b364`.
Copyright © 1996–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0349, gcov.texi 1–232 -->
<a id="bloque-0349"></a>

<!--
@ignore
@c man begin COPYRIGHT
Copyright @copyright{} 1996-2026 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document
under the terms of the GNU Free Documentation License, Version 1.3 or
any later version published by the Free Software Foundation; with the
Invariant Sections being ``GNU General Public License'' and ``Funding
Free Software'', the Front-Cover texts being (a) (see below), and with
the Back-Cover Texts being (b) (see below).  A copy of the license is
included in the gfdl(7) man page.

(a) The FSF's Front-Cover Text is:

     A GNU Manual

(b) The FSF's Back-Cover Text is:

     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
@c man end
@c Set file name and title for the man page.
@setfilename gcov
@settitle coverage testing tool
@end ignore
-->

<!-- @node Gcov -->
<!-- @chapter @command{gcov}---a Test Coverage Program -->

`gcov` es una herramienta que puede utilizar junto con GCC para comprobar la cobertura de código de sus programas.

<!--
@menu
* Gcov Intro::                  Introduction to gcov.
* Invoking Gcov::               How to use gcov.
* Gcov and Optimization::       Using gcov with GCC optimization.
* Gcov Data Files::             The files used by gcov.
* Cross-profiling::             Data file relocation.
* Freestanding Environments::   How to use profiling and test
                                coverage in freestanding environments.
@end menu
-->

## 11.1. Introducción a gcov

<!-- @node Gcov Intro -->
<!-- @c man begin DESCRIPTION -->

`gcov` es un programa de cobertura de pruebas. Utilícelo junto con GCC para analizar sus programas, ayudar a crear código más eficiente y de ejecución más rápida y descubrir las partes de su programa que no han sido probadas. Puede utilizar `gcov` como herramienta de perfilado para ayudar a descubrir dónde tendrán mayor efecto sobre su código los esfuerzos de optimización. También puede utilizar `gcov` junto con la otra herramienta de perfilado, `gprof`, para evaluar qué partes de su código consumen la mayor cantidad de tiempo de computación.

Las herramientas de perfilado le ayudan a analizar el rendimiento de su código. Mediante un perfilador como `gcov` o `gprof`, puede averiguar algunas estadísticas básicas de rendimiento, como:

- Con qué frecuencia se ejecuta cada línea de código.
- Qué líneas de código se ejecutan realmente.
- Cuánto tiempo de computación consume cada sección de código.

Una vez que conoce estos aspectos del funcionamiento de su código cuando se compila, puede examinar cada módulo para ver cuáles deben optimizarse. `gcov` le ayuda a determinar dónde trabajar en la optimización.

Los desarrolladores de software también utilizan las pruebas de cobertura junto con conjuntos de pruebas, para asegurarse de que el software sea realmente lo bastante bueno para publicarlo. Los conjuntos de pruebas pueden verificar que un programa funciona como se espera; un programa de cobertura comprueba qué parte del programa ejercita el conjunto de pruebas. Los desarrolladores pueden determinar entonces qué tipos de casos de prueba necesitan añadir a los conjuntos de pruebas para mejorar tanto las pruebas como el producto final.

Debe compilar su código sin optimización si tiene previsto utilizar `gcov`, porque la optimización, al combinar algunas líneas de código en una función, podría no proporcionarle tanta información como necesita para buscar «puntos calientes» donde el código consume una gran cantidad de tiempo de computación. Asimismo, como `gcov` acumula estadísticas por línea (en la resolución más baja), funciona mejor con un estilo de programación que coloca una sola sentencia en cada línea. Si utiliza macros complicadas que se expanden a bucles u otras estructuras de control, las estadísticas resultan menos útiles: solo informan sobre la línea en la que aparece la llamada a la macro. Si sus macros complejas se comportan como funciones, puede sustituirlas por funciones en línea para solucionar este problema.

`gcov` crea un archivo de registro llamado `sourcefile.gcov` que indica cuántas veces se ha ejecutado cada línea de un archivo fuente `sourcefile.c`. Puede utilizar estos archivos de registro junto con `gprof` para ayudar a ajustar con precisión el rendimiento de sus programas. `gprof` proporciona información de tiempos que puede utilizar junto con la información que obtiene de `gcov`.

`gcov` funciona únicamente con código compilado con GCC. No es compatible con ningún otro mecanismo de perfilado o cobertura de pruebas.

<!-- @c man end -->

## 11.2. Invocación de gcov

<!-- @node Invoking Gcov -->


~~~
gcov [options] files
~~~

`gcov` acepta las siguientes opciones:

<!--
@ignore
@c man begin SYNOPSIS
gcov [@option{-v}|@option{--version}] [@option{-h}|@option{--help}]
     [@option{-a}|@option{--all-blocks}]
     [@option{-b}|@option{--branch-probabilities}]
     [@option{-c}|@option{--branch-counts}]
     [@option{-g}|@option{--conditions}]
     [@option{-e}|@option{--prime-paths}]
     [@option{--prime-paths-lines[=@var{type}]}]
     [@option{--prime-paths-source[=@var{type}]}]
     [@option{-d}|@option{--display-progress}]
     [@option{-f}|@option{--function-summaries}]
     [@option{--include} @var{regex}]
     [@option{--exclude} @var{regex}]
     [@option{-j}|@option{--json-format}]
     [@option{-H}|@option{--human-readable}]
     [@option{-k}|@option{--use-colors}]
     [@option{-l}|@option{--long-file-names}]
     [@option{-m}|@option{--demangled-names}]
     [@option{-M}|@option{--filter-on-demangled}]
     [@option{-n}|@option{--no-output}]
     [@option{-o}|@option{--object-directory} @var{directory|file}]
     [@option{-p}|@option{--preserve-paths}]
     [@option{-q}|@option{--use-hotness-colors}]
     [@option{-r}|@option{--relative-only}]
     [@option{-s}|@option{--source-prefix} @var{directory}]
     [@option{-t}|@option{--stdout}]
     [@option{-u}|@option{--unconditional-branches}]
     [@option{-x}|@option{--hash-filenames}]
     @var{files}
@c man end
@c man begin SEEALSO
gpl(7), gfdl(7), fsf-funding(7), gcc(1) and the Info entry for @file{gcc}.
@c man end
@end ignore
-->

<!-- @c man begin OPTIONS -->

**`-a`, `--all-blocks`**

Escribe los recuentos individuales de ejecución de cada bloque básico. Normalmente gcov solo muestra los recuentos de ejecución de los bloques principales de una línea. Con esta opción puede determinar si hay bloques dentro de una sola línea que no se ejecutan.

**`-b`, `--branch-probabilities`**

Escribe las frecuencias de las ramas en el archivo de salida y la información resumida de las ramas en la salida estándar. Esta opción permite ver con qué frecuencia se tomó cada rama de su programa. No se mostrarán las ramas incondicionales, salvo que se indique la opción `-u`.

**`-c`, `--branch-counts`**

Escribe las frecuencias de las ramas como el número de veces que se tomaron, en lugar del porcentaje de veces que se tomaron.

**`-g`, `--conditions`**

Escribe la cobertura de condiciones en el archivo de salida y la información resumida de condiciones en la salida estándar. Esta opción permite ver si las condiciones de su programa tuvieron al menos una vez un efecto independiente sobre el resultado de la expresión booleana (cobertura modificada de condición/decisión). Para ello debe compilar el fuente con `-fcondition-coverage`.

**`-e`, `--prime-paths`**

Escribe la cobertura de caminos en el archivo de salida y la información resumida de caminos en la salida estándar. Esta opción permite ver cuántos caminos primos se recorrieron al menos una vez. Un camino es una secuencia de bloques básicos. Un camino es simple si no tiene bloques repetidos (sin bucles), excepto quizá el primero y el último, y es primo si es un camino simple de longitud maximal. Para la salida normal, esta opción solo incluye el número de caminos cubiertos. Para obtener información más detallada sobre los caminos puede utilizar `--prime-paths-lines` o `--prime-paths-source`. Con `--json-format` se incluyen en la salida todos los detalles de los caminos. Para ello debe compilar el fuente con `-fpath-coverage`.

**`--prime-paths-lines [=type]`**

Escribe la cobertura de caminos en el archivo de salida y la información resumida de caminos en la salida estándar. Esta opción permite ver cuántos caminos primos se recorrieron al menos una vez y un informe compacto de los caminos cubiertos o no cubiertos y de cómo cubrirlos. Este modo es útil para generar informes automatizados y realizar el seguimiento del progreso. Puede omitirse `type`, o ser uno de los siguientes:

- `uncovered`: incluye los caminos no cubiertos (no recorridos). Es el valor predeterminado.
- `covered`: incluye los caminos cubiertos (recorridos).
- `both`: incluye todos los caminos. Equivale a utilizar tanto `covered` como `uncovered`.

Este es un ejemplo de la salida de `--prime-paths-lines`:


~~~
paths covered 12 of 15
path  2 not covered: lines 8 8(false) 11(true) 11 13(true) 13(true) 14 17
path  3 not covered: lines 8 8(false) 11(true) 11 13(true) 13(false) 16 17
path  4 not covered: lines 8 8(false) 11(true) 11 13(false) 16 17
~~~

Esto significa que para cubrir el camino 2 debe ejecutar las líneas 8, 11, 13, 14 y 17, evaluando la decisión de 8 como falsa y las decisiones de 11 y 13 como `false`.

> Nota editorial: el ejemplo indica true para las decisiones de las líneas 11 y 13 del camino 2, mientras que la explicación original dice false. Se conservan ambos sin rectificar; pendiente de cotejo.

<!-- Bloque 0350, gcov.texi 233–590 -->
<a id="bloque-0350"></a>

**`--prime-paths-source [=type]`**

Escribe la cobertura de caminos en el archivo de salida y la información resumida de caminos en la salida estándar. Esta opción permite ver cuántos caminos primos se recorrieron al menos una vez y un informe detallado sobre los caminos no cubiertos y cómo cubrirlos. Este modo es útil para comprender los caminos y las interacciones entre secciones del programa. Puede omitirse `type`, o ser uno de los siguientes:

- `uncovered`: incluye los caminos no cubiertos (no recorridos). Es el valor predeterminado.
- `covered`: incluye los caminos cubiertos (recorridos).
- `both`: incluye todos los caminos. Equivale a utilizar tanto `covered` como `uncovered`.

Este es un ejemplo de la salida de `--prime-paths-source`:


~~~
path 10 not covered:
BB  3:           8:  for (i = 0; i < 10; i++)
BB  3:           9:    total += i;
BB  4: (false)   8:  for (i = 0; i < 10; i++)
BB  5: (true)   11:  int v = total > 100 ? 1 : 2;
BB  6:          11:  int v = total > 100 ? 1 : 2;
BB  8: (false)  13:  if (total != 45 && v == 1)
BB 11:          16:    printf ("Success\n");
BB 12:          17:  return 0;
~~~

La primera columna (BB) es la secuencia de bloques básicos (véase `-w`). La columna central (true/false) es la decisión correspondiente a esa línea. La tercera columna es el número de línea. La cuarta columna es la propia línea. Estas líneas deben ejecutarse en este orden para cubrir el camino 10.

**`-d`, `--display-progress`**

Muestra el progreso en la salida estándar.

**`-f`, `--function-summaries`**

Emite resúmenes para cada función, además del resumen a nivel de archivo.

**`--include regex`**

Incluye las funciones que coinciden con `regex`. Esta opción hace que `gcov` solo informe sobre las funciones que coinciden con la expresión regular extendida `regex`. Esta opción puede combinarse con `--exclude`. Si una función coincide tanto con inclusiones como con exclusiones, se aplica la última inclusión/exclusión. De forma predeterminada `gcov` informa sobre todas las funciones, pero si se utiliza `--include`, solo se informará sobre las funciones que coincidan con la inclusión.

**`--exclude regex`**

Excluye las funciones que coinciden con `regex`. Esta opción hace que `gcov` no informe sobre las funciones que coinciden con la expresión regular extendida `regex`. Esta opción puede combinarse con `--include`. Si una función coincide tanto con inclusiones como con exclusiones, se aplica la última inclusión/exclusión. De forma predeterminada `gcov` informa sobre todas las funciones, y si se utiliza `--exclude`, se omitirán las funciones que coincidan con ella.

**`-h`, `--help`**

Muestra ayuda sobre el uso de `gcov` (en la salida estándar) y termina sin efectuar ningún procesamiento adicional.

**`-j`, `--json-format`**

Emite el archivo gcov en un formato intermedio JSON fácil de analizar, cuya generación no requiere el código fuente. El archivo JSON se comprime mediante el algoritmo de compresión gzip y los archivos tienen la extensión `.gcov.json.gz`.

La estructura del JSON es la siguiente:


~~~
{
  "current_working_directory": "foo/bar",
  "data_file": "a.out",
  "format_version": "2",
  "gcc_version": "11.1.1 20210510"
  "files": ["$file"]
}
~~~

Los campos del elemento raíz tienen el significado siguiente:

- `current_working_directory`: directorio de trabajo en el que se compiló una unidad de compilación.
- `data_file`: nombre del archivo de datos (GCDA).
- `format_version`: versión semántica del formato. Cambios en la versión *2*: se añade `calls`, información sobre llamadas a funciones.
- `gcc_version`: versión del compilador GCC.

Cada `file` tiene la forma siguiente:


~~~
{
  "file": "a.c",
  "functions": ["$function"],
  "lines": ["$line"]
}
~~~

Los campos del elemento `file` tienen el significado siguiente:

- `file_name`: nombre del archivo fuente.

Cada `function` tiene la forma siguiente:


~~~
{
  "blocks": 2,
  "blocks_executed": 2,
  "demangled_name": "foo",
  "end_column": 1,
  "end_line": 4,
  "execution_count": 1,
  "name": "foo",
  "start_column": 5,
  "start_line": 1
}
~~~

Los campos del elemento `function` tienen el significado siguiente:

- `blocks`: número de bloques que hay en la función.
- `blocks_executed`: número de bloques ejecutados de la función.
- `demangled_name`: nombre de la función con su codificación de nombre revertida.
- `end_column`: columna del archivo fuente donde termina la función.
- `end_line`: línea del archivo fuente donde termina la función.
- `execution_count`: número de ejecuciones de la función.
- `name`: nombre de la función.
- `start_column`: columna del archivo fuente donde comienza la función.
- `start_line`: línea del archivo fuente donde comienza la función.

Observe que los números de línea y de columna comienzan en 1. En la implementación actual, `start_line` y `start_column` no incluyen los parámetros de plantilla ni el tipo de retorno que precede a la función, aunque es probable que esto se corrija en el futuro.

Cada `line` tiene la forma siguiente:


~~~
{
  "block_ids": ["$block_id"],
  "branches": ["$branch"],
  "calls": ["$call"],
  "count": 2,
  "conditions": ["$condition"],
  "line_number": 15,
  "unexecuted_block": false,
  "function_name": "foo",
}
~~~

Las ramas y llamadas solo están presentes con la opción `-b`. Los campos del elemento `line` tienen el significado siguiente:

- `block_ids`: identificadores de los bloques básicos que pertenecen a la línea.
- `count`: número de ejecuciones de la línea.
- `line_number`: número de línea.
- `unexecuted_block`: indicador de si la línea contiene un bloque no ejecutado (no se ejecutan todas las sentencias de la línea).
- `function_name`: nombre de una función a la que pertenece esta `line` (puede no estar establecido para una línea con sentencias expandidas en línea).

Cada `branch` tiene la forma siguiente:


~~~
{
  "count": 11,
  "destination_block_id": 17,
  "fallthrough": true,
  "source_block_id": 13,
  "throw": false
}
~~~

Los campos del elemento `branch` tienen el significado siguiente:

- `count`: número de ejecuciones de la rama.
- `fallthrough`: verdadero cuando la rama es de continuación directa.
- `throw`: verdadero cuando la rama es excepcional.
- `isource_block_id`: identificador del bloque básico en el que se produce esta rama.
- `destination_block_id`: identificador del bloque básico al que salta esta rama.

Cada `call` tiene la forma siguiente:


~~~
{
  "destination_block_id": 1,
  "returned": 11,
  "source_block_id": 13
}
~~~

Los campos del elemento `call` tienen el significado siguiente:

- `returned`: número de veces que retornó una llamada a función (el recuento de llamadas es igual a `line::count`).
- `isource_block_id`: identificador del bloque básico en el que se produce esta llamada.
- `destination_block_id`: identificador del bloque básico en el que continúa esta llamada después de retornar.

Cada `condition` tiene la forma siguiente:


~~~
{
  "count": 4,
  "covered": 2,
  "not_covered_false": [],
  "not_covered_true": [0, 1],
}
~~~

Los campos del elemento `condition` tienen el significado siguiente:

- `count`: número de resultados de condiciones en esta expresión.
- `covered`: número de resultados de condiciones cubiertos en esta expresión.
- `not_covered_true`: términos, por índice, no observados como verdaderos en esta expresión.
- `not_covered_false`: términos, por índice, no observados como falsos en esta expresión.

> Nota editorial: los ejemplos del original utilizan file y source_block_id, mientras que las respectivas descripciones utilizan file_name e isource_block_id. Se preservan las grafías de cada parte, pendientes de cotejo con el formato real.

**`-H`, `--human-readable`**

Escribe los recuentos en formato legible para humanos (como 24.6k).

**`-k`, `--use-colors`**

Utiliza colores para las líneas de código que tienen cobertura cero. Utilizamos el color rojo para las líneas no excepcionales y el cian para las excepcionales. Se utilizan los mismos colores para los bloques básicos con la opción `-a`.

**`-l`, `--long-file-names`**

Crea nombres de archivo largos para los archivos fuente incluidos. Por ejemplo, si el archivo de cabecera `x.h` contiene código y fue incluido en el archivo `a.c`, ejecutar `gcov` sobre el archivo `a.c` producirá un archivo de salida llamado `a.c##x.h.gcov` en lugar de `x.h.gcov`. Esto puede ser útil si `x.h` se incluye en múltiples archivos fuente y desea ver las contribuciones individuales. Si utiliza la opción `-p`, tanto el nombre del archivo que incluye como el del archivo incluido serán nombres de ruta completos.

**`-m`, `--demangled-names`**

Muestra en la salida los nombres de función con la codificación de nombres revertida. De forma predeterminada muestra los nombres codificados.

**`-M`, `--filter-on-demangled`**

Hace que `--include` y `--exclude` comparen nombres con la codificación revertida. Esto solo afecta a la comparación y no implica `--demangled-names`, pero puede combinarse con ella de forma segura.

**`-n`, `--no-output`**

No crea el archivo de salida de `gcov`.

**`-o directory|file`, `--object-directory directory`, `--object-file file`**

Especifica el directorio que contiene los archivos de datos gcov o el nombre de ruta del objeto. Los archivos de datos `.gcno` y `.gcda` se buscan utilizando esta opción. Si se especifica un directorio, los archivos de datos están en ese directorio y se nombran según el nombre del archivo de entrada, sin su extensión. Si se especifica aquí un archivo, los archivos de datos se nombran según ese archivo, sin su extensión.

**`-p`, `--preserve-paths`**

Conserva la información de ruta completa en los nombres de los archivos `.gcov` generados. Sin esta opción, solo se utiliza el componente del nombre de archivo. Con esta opción se utilizan todos los directorios, sustituyendo los caracteres `/` por caracteres `#`, eliminando los componentes de directorio `.` y renombrando como `^` los componentes `..` que no pueden eliminarse. Esto es útil si los archivos fuente están en varios directorios diferentes.

**Punto de continuación:** bloque `0351-11-gcov.texi`, desde la línea 591 de `gcov.texi`.

---

[Anterior: capítulo 10, Compatibilidad binaria](10-compatibilidad-binaria.md) · [Índice](README.md)
