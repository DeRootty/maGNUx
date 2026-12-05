# 11. gcov: programa de cobertura de pruebas

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0349–0353; apartados 11.1–11.2 y 11.3 parcial. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [gcov.texi, líneas 1–1351](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/gcov.texi#L1-L1351), blob `7080f7c4a2a425fd68d595c0634da86252a3b364`.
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

<!-- Bloque 0351, gcov.texi 591–808 -->
<a id="bloque-0351"></a>

**`-q`, `--use-hotness-colors`**

Emite una salida coloreada al estilo de perf para las líneas calientes. La leyenda de la escala de colores se imprime al comienzo del archivo de salida.

**`-r`, `--relative-only`**

Solo emite información sobre archivos fuente con un nombre de ruta relativo (tras eliminar el prefijo del fuente). Las rutas absolutas suelen corresponder a archivos de cabecera del sistema y la cobertura de las funciones en línea que contienen normalmente carece de interés.

**`-s directory`, `--source-prefix directory`**

Un prefijo de los nombres de archivos fuente que se elimina al generar los archivos de cobertura de salida. Esta opción es útil cuando se construye en un directorio separado y no se desea la ruta al directorio de los fuentes al determinar los nombres de los archivos de salida. Observe que esta detección del prefijo se aplica antes de determinar si el archivo fuente tiene una ruta absoluta.

**`-t`, `--stdout`**

Emite la salida a la salida estándar en lugar de a archivos de salida.

**`-u`, `--unconditional-branches`**

Cuando se proporcionan las probabilidades de las ramas, incluye las de las ramas incondicionales. Normalmente las ramas incondicionales carecen de interés.

**`-v`, `--version`**

Muestra el número de versión de `gcov` (en la salida estándar) y termina sin efectuar ningún procesamiento adicional.

**`-w`, `--verbose`**

Imprime información detallada relativa a los bloques básicos y los arcos.

**`-x`, `--hash-filenames`**

Al utilizar `--preserve-paths`, gcov utiliza la ruta completa de los archivos fuente para crear un nombre de archivo de salida. Esto puede dar lugar a nombres de archivo largos que excedan los límites del sistema de archivos. Esta opción crea nombres de la forma `source-file##md5.gcov`, donde el componente `source-file` es la parte final del nombre de archivo y el componente `md5` se calcula a partir del nombre completo transformado que se habría utilizado de otro modo. La opción es una alternativa a `--preserve-paths` en sistemas que tienen un límite en el sistema de archivos.

`gcov` debe ejecutarse con el mismo directorio actual que cuando invocó el compilador. De lo contrario no podrá localizar los archivos fuente. `gcov` genera archivos llamados `mangledname.gcov` en el directorio actual. Estos contienen la información de cobertura del archivo fuente al que corresponden. Se genera un archivo `.gcov` por cada archivo fuente (o cabecera) que contiene código y que se compiló para producir los archivos de datos. La parte `mangledname` del nombre del archivo de salida suele ser simplemente el nombre del archivo fuente, pero puede ser algo más complicado si se indican las opciones `-l` o `-p`. Consulte esas opciones para conocer los detalles.

Si invoca `gcov` con varios archivos de entrada, las contribuciones de cada archivo de entrada se suman. Normalmente lo invocaría con la misma lista de archivos que en el enlace final de su ejecutable.

Los archivos `.gcov` contienen los campos separados por `:` junto con el código fuente del programa. El formato es:


~~~
execution_count:line_number:source line text
~~~

Puede aparecer información adicional de bloques a continuación de cada línea, cuando se solicita mediante una opción de línea de órdenes. El `execution_count` es `-` para líneas que no contienen código. Las líneas no ejecutadas se marcan con `#####` o `=====`, dependiendo de si son alcanzables por caminos no excepcionales o solo por caminos excepcionales como los manejadores de excepciones de C++, respectivamente. Si se indica la opción `-a`, los bloques no ejecutados se marcan con `$$$$$` o `%%%%%`, dependiendo de si un bloque básico es alcanzable mediante caminos no excepcionales o excepcionales. Los bloques básicos ejecutados que tienen una sentencia con `execution_count` cero terminan con el carácter `*` y se colorean en magenta con la opción `-k`. Esta funcionalidad no está soportada en Ada.

Observe que GCC puede eliminar por completo los cuerpos de las funciones que no se necesitan, por ejemplo, si se expanden en línea en todas partes. Tales funciones se marcan con `-`, lo que puede resultar confuso. Utilice las opciones `-fkeep-inline-functions` y `-fkeep-static-functions` para conservar estas funciones y permitir que gcov muestre correctamente su `execution_count`.

Algunas líneas de información al comienzo tienen un `line_number` de cero. Estas líneas de preámbulo tienen la forma:


~~~
-:0:tag:value
~~~

El orden y el número de estas líneas de preámbulo se ampliarán a medida que avance el desarrollo de `gcov`; no confíe en que permanezcan inalterados. Utilice `tag` para localizar una línea de preámbulo determinada.

La información adicional de bloques tiene la forma:


~~~
tag information
~~~

La `information` es legible por humanos, pero está diseñada para ser lo bastante sencilla como para que también pueda ser analizada por máquinas.

Al imprimir porcentajes, solo se imprimen 0 % y 100 % cuando los valores son *exactamente* 0 % y 100 %, respectivamente. Los demás valores que convencionalmente se redondearían a 0 % o 100 % se imprimen en su lugar como el valor más próximo que no esté en el límite.

Al utilizar `gcov`, primero debe compilar su programa con una opción especial de GCC, `--coverage`. Esto indica al compilador que genere información adicional que necesita gcov (básicamente un grafo de flujo del programa) y también incluye código adicional en los archivos objeto para generar la información adicional de perfilado que necesita gcov. Estos archivos adicionales se colocan en el directorio donde se encuentra el archivo objeto.

La ejecución del programa hará que se genere la salida de perfilado. Por cada archivo fuente compilado con `-fprofile-arcs`, se colocará un archivo `.gcda` correspondiente en el directorio del archivo objeto.

Ejecutar `gcov` con los nombres de archivos fuente de su programa como argumentos generará ahora un listado del código junto con la frecuencia de ejecución de cada línea. Por ejemplo, si su programa se llama `tmp.cpp`, esto es lo que verá cuando utilice el mecanismo básico de `gcov`:


~~~
$ g++ --coverage tmp.cpp -c
$ g++ --coverage tmp.o
$ a.out
$ gcov tmp.cpp -m
File 'tmp.cpp'
Lines executed:92.86% of 14
Creating 'tmp.cpp.gcov'
~~~

El archivo `tmp.cpp.gcov` contiene la salida de `gcov`. He aquí una muestra:


~~~
        -:    0:Source:tmp.cpp
        -:    0:Working directory:/home/gcc/testcase
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    0:Programs:1
        -:    1:#include <stdio.h>
        -:    2:
        -:    3:template<class T>
        -:    4:class Foo
        -:    5:{
        -:    6:  public:
       1*:    7:  Foo(): b (1000) {}
------------------
Foo<char>::Foo():
    #####:    7:  Foo(): b (1000) {}
------------------
Foo<int>::Foo():
        1:    7:  Foo(): b (1000) {}
------------------
       2*:    8:  void inc () { b++; }
------------------
Foo<char>::inc():
    #####:    8:  void inc () { b++; }
------------------
Foo<int>::inc():
        2:    8:  void inc () { b++; }
------------------
        -:    9:
        -:   10:  private:
        -:   11:  int b;
        -:   12:};
        -:   13:
        -:   14:template class Foo<int>;
        -:   15:template class Foo<char>;
        -:   16:
        -:   17:int
        1:   18:main (void)
        -:   19:{
        -:   20:  int i, total;
        1:   21:  Foo<int> counter;
        -:   22:
        1:   23:  counter.inc();
        1:   24:  counter.inc();
        1:   25:  total = 0;
        -:   26:
       11:   27:  for (i = 0; i < 10; i++)
       10:   28:    total += i;
        -:   29:
       1*:   30:  int v = total > 100 ? 1 : 2;
        -:   31:
        1:   32:  if (total != 45)
    #####:   33:    printf ("Failure\n");
        -:   34:  else
        1:   35:    printf ("Success\n");
        1:   36:  return 0;
        -:   37:}
~~~

Observe que la línea 7 se muestra varias veces en el informe. La primera aparición presenta el número total de ejecuciones de la línea y las dos siguientes pertenecen a instancias de los constructores de la clase Foo. Como también puede ver, la línea 30 contiene algunos bloques básicos no ejecutados y por ello el recuento de ejecución lleva un asterisco.

Cuando utiliza la opción `-a`, obtiene los recuentos individuales de bloques, y la salida tiene este aspecto:

<!-- Bloque 0352, gcov.texi 809–1114 -->
<a id="bloque-0352"></a>


~~~
        -:    0:Source:tmp.cpp
        -:    0:Working directory:/home/gcc/testcase
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    0:Programs:1
        -:    1:#include <stdio.h>
        -:    2:
        -:    3:template<class T>
        -:    4:class Foo
        -:    5:{
        -:    6:  public:
       1*:    7:  Foo(): b (1000) {}
------------------
Foo<char>::Foo():
    #####:    7:  Foo(): b (1000) {}
------------------
Foo<int>::Foo():
        1:    7:  Foo(): b (1000) {}
------------------
       2*:    8:  void inc () { b++; }
------------------
Foo<char>::inc():
    #####:    8:  void inc () { b++; }
------------------
Foo<int>::inc():
        2:    8:  void inc () { b++; }
------------------
        -:    9:
        -:   10:  private:
        -:   11:  int b;
        -:   12:};
        -:   13:
        -:   14:template class Foo<int>;
        -:   15:template class Foo<char>;
        -:   16:
        -:   17:int
        1:   18:main (void)
        -:   19:{
        -:   20:  int i, total;
        1:   21:  Foo<int> counter;
        1:   21-block  0
        -:   22:
        1:   23:  counter.inc();
        1:   23-block  0
        1:   24:  counter.inc();
        1:   24-block  0
        1:   25:  total = 0;
        -:   26:
       11:   27:  for (i = 0; i < 10; i++)
        1:   27-block  0
       11:   27-block  1
       10:   28:    total += i;
       10:   28-block  0
        -:   29:
       1*:   30:  int v = total > 100 ? 1 : 2;
        1:   30-block  0
    %%%%%:   30-block  1
        1:   30-block  2
        -:   31:
        1:   32:  if (total != 45)
        1:   32-block  0
    #####:   33:    printf ("Failure\n");
    %%%%%:   33-block  0
        -:   34:  else
        1:   35:    printf ("Success\n");
        1:   35-block  0
        1:   36:  return 0;
        1:   36-block  0
        -:   37:}
~~~

En este modo, cada bloque básico solo se muestra en una línea: la última línea del bloque. Un bloque de varias líneas solo contribuirá al recuento de ejecución de esa última línea, y no se mostrará que las demás líneas contienen código, salvo que terminen bloques anteriores en esas líneas. Se muestra el recuento total de ejecución de una línea y las líneas siguientes muestran los recuentos de ejecución de los bloques individuales que terminan en ella. Después de cada bloque se mostrarán los recuentos de ramas y llamadas del bloque si se indica la opción `-b`.

Debido a la forma en que GCC instrumenta las llamadas, puede mostrarse un recuento de llamadas después de una línea sin bloques individuales. Como puede ver, la línea 33 contiene un bloque básico que no se ejecutó.

<!-- @need 450 -->

Cuando utiliza la opción `-b`, la salida tiene este aspecto:


~~~
        -:    0:Source:tmp.cpp
        -:    0:Working directory:/home/gcc/testcase
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    0:Programs:1
        -:    1:#include <stdio.h>
        -:    2:
        -:    3:template<class T>
        -:    4:class Foo
        -:    5:{
        -:    6:  public:
       1*:    7:  Foo(): b (1000) {}
------------------
Foo<char>::Foo():
function Foo<char>::Foo() called 0 returned 0% blocks executed 0%
    #####:    7:  Foo(): b (1000) {}
------------------
Foo<int>::Foo():
function Foo<int>::Foo() called 1 returned 100% blocks executed 100%
        1:    7:  Foo(): b (1000) {}
------------------
       2*:    8:  void inc () { b++; }
------------------
Foo<char>::inc():
function Foo<char>::inc() called 0 returned 0% blocks executed 0%
    #####:    8:  void inc () { b++; }
------------------
Foo<int>::inc():
function Foo<int>::inc() called 2 returned 100% blocks executed 100%
        2:    8:  void inc () { b++; }
------------------
        -:    9:
        -:   10:  private:
        -:   11:  int b;
        -:   12:};
        -:   13:
        -:   14:template class Foo<int>;
        -:   15:template class Foo<char>;
        -:   16:
        -:   17:int
function main called 1 returned 100% blocks executed 81%
        1:   18:main (void)
        -:   19:{
        -:   20:  int i, total;
        1:   21:  Foo<int> counter;
call    0 returned 100%
branch  1 taken 100% (fallthrough)
branch  2 taken 0% (throw)
        -:   22:
        1:   23:  counter.inc();
call    0 returned 100%
branch  1 taken 100% (fallthrough)
branch  2 taken 0% (throw)
        1:   24:  counter.inc();
call    0 returned 100%
branch  1 taken 100% (fallthrough)
branch  2 taken 0% (throw)
        1:   25:  total = 0;
        -:   26:
       11:   27:  for (i = 0; i < 10; i++)
branch  0 taken 91% (fallthrough)
branch  1 taken 9%
       10:   28:    total += i;
        -:   29:
       1*:   30:  int v = total > 100 ? 1 : 2;
branch  0 taken 0% (fallthrough)
branch  1 taken 100%
        -:   31:
        1:   32:  if (total != 45)
branch  0 taken 0% (fallthrough)
branch  1 taken 100%
    #####:   33:    printf ("Failure\n");
call    0 never executed
branch  1 never executed
branch  2 never executed
        -:   34:  else
        1:   35:    printf ("Success\n");
call    0 returned 100%
branch  1 taken 100% (fallthrough)
branch  2 taken 0% (throw)
        1:   36:  return 0;
        -:   37:}
~~~

Para cada función se imprime una línea que muestra cuántas veces se llama a la función, cuántas veces retorna y qué porcentaje de los bloques de la función se ejecutó.

Para cada bloque básico se imprime una línea después de la última línea del bloque básico que describe la rama o llamada que termina el bloque básico. Pueden aparecer varias ramas y llamadas para una sola línea fuente si hay varios bloques básicos que terminan en esa línea. En ese caso, se asigna un número a cada una de las ramas y llamadas. No hay una forma sencilla de relacionar estas ramas y llamadas con las construcciones del fuente. Sin embargo, en general, la rama o llamada de menor número corresponderá a la construcción situada más a la izquierda de la línea fuente.

Para una rama, si se ejecutó al menos una vez, se imprimirá un porcentaje que indica el número de veces que se tomó la rama dividido por el número de veces que se ejecutó la rama. De lo contrario, se imprime el mensaje «never executed» (nunca ejecutada).

Para una llamada, si se ejecutó al menos una vez, se imprimirá un porcentaje que indica el número de veces que retornó la llamada dividido por el número de veces que se ejecutó. Normalmente será el 100 %, pero puede ser menor para funciones que llaman a `exit` o `longjmp` y por tanto pueden no retornar cada vez que se las llama.

Cuando utiliza la opción `-g`, la salida tiene este aspecto:


~~~
$ gcov -t -m -g tmp
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    1:#include <stdio.h>
        -:    2:
        -:    3:int
        1:    4:main (void)
        -:    5:{
        -:    6:  int i, total;
        1:    7:  total = 0;
        -:    8:
       11:    9:  for (i = 0; i < 10; i++)
condition outcomes covered 2/2
       10:   10:    total += i;
        -:   11:
       1*:   12:  int v = total > 100 ? 1 : 2;
condition outcomes covered 1/2
condition  0 not covered (true)
        -:   13:
       1*:   14:  if (total != 45 && v == 1)
condition outcomes covered 1/4
condition  0 not covered (true)
condition  1 not covered (true false)
    #####:   15:    printf ("Failure\n");
        -:   16:  else
        1:   17:    printf ("Success\n");
        1:   18:  return 0;
        -:   19:}
~~~

Para cada condición se imprime el número de resultados observados y el total, y si hay resultados no cubiertos se imprimirá una línea para cada condición que muestra el resultado no cubierto entre paréntesis. Las condiciones se identifican por su índice: el índice 0 corresponde a la condición situada más a la izquierda. En `a || (b && c)`, `a` es la condición 0, `b` la condición 1 y `c` la condición 2.

Se considera que un resultado está cubierto si tiene un efecto independiente en la decisión, también conocido como MC/DC con enmascaramiento (Modified Condition/Decision Coverage, cobertura modificada de condición/decisión). En este ejemplo la decisión se evalúa como verdadera y se evalúa `a`, pero no queda cubierta. Esto se debe a que `a` no puede afectar a la decisión de forma independiente: tanto `a` como `b` deben cambiar de valor para que cambie la decisión.


~~~
$ gcov -t -m -g tmp
        -:    0:Source:tmp.c
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    1:#include <stdio.h>
        -:    2:
        1:    3:int main()
        -:    4:{
        1:    5:  int a = 1;
        1:    6:  int b = 0;
        -:    7:
        1:    8:  if (a && b)
condition outcomes covered 1/4
condition  0 not covered (true false)
condition  1 not covered (true)
    #####:    9:    printf ("Success!\n");
        -:   10:  else
        1:   11:    printf ("Failure!\n");
        -:   12:}
~~~

<!-- @anchor{gcov prime paths example} -->
<a id="gcov-prime-paths-example"></a>

Cuando compila con `--coverage -fpath-coverage` y utiliza la opción `-e`, la salida tiene este aspecto:


~~~
$ gcov -t -e tmp
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    1:#include <stdio.h>
        -:    2:
paths covered 4 of 15
        1:    3:int main ()
        -:    4:{
        -:    5:  int i, total;
        1:    6:  total = 0;
        -:    7:
       11:    8:  for (i = 0; i < 10; i++)
       10:    9:    total += i;
        -:   10:
       1*:   11:  int v = total > 100 ? 1 : 2;
        -:   12:
       1*:   13:  if (total != 45 && v == 1)
    #####:   14:    printf ("Failure\n");
        -:   15:  else
        1:   16:    printf ("Success\n");
        1:   17:  return 0;
        -:   18:}
~~~

Esta salida es útil para averiguar aproximadamente dónde falta cobertura y comprobar cómo diferentes entradas cambian la cobertura. La opción `--prime-paths-source` es una herramienta útil para comprender los caminos.

<!-- Bloque 0353, gcov.texi 1115–1351 -->
<a id="bloque-0353"></a>


~~~
$ gcov -t --prime-paths-source tmp
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    1:#include <stdio.h>
        -:    2:
paths covered 4 of 15
path 1:
BB  2:           3:int main ()
BB  2:           6:  total = 0;
BB  2:           8:  for (i = 0; i < 10; i++)
BB  4: (false)   8:  for (i = 0; i < 10; i++)
BB  5: (true)   11:  int v = total > 100 ? 1 : 2;
BB  6:          11:  int v = total > 100 ? 1 : 2;
BB  8: (true)   13:  if (total != 45 && v == 1)
BB  9: (true)   13:  if (total != 45 && v == 1)
BB 10:          14:    printf ("Failure\n");
BB 12:          17:  return 0;
~~~

En este modo, gcov imprime detalles de los caminos que faltan. La primera columna enumera la secuencia de bloques básicos (BB). La segunda columna es la decisión que debe tomarse en esa línea, si la hay. Las últimas columnas son el número de línea y la propia línea. Esto es útil para comprender los caminos, en particular los que son difíciles de cubrir o incluso inalcanzables. Pueden repetirse líneas, por ejemplo el bucle `for`, si la misma línea forma parte de varios bloques básicos. Este modo está destinado a humanos y resulta adecuado para comprender qué código se ejercita durante las pruebas o para determinadas entradas. Esta salida es bastante detallada y, para centrarse en funciones específicas, puede combinarse con los filtros `--include` y `--exclude`.

Hay una salida más compacta disponible con `--prime-paths-lines`, que tiene este aspecto:


~~~
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        -:    1:#include <stdio.h>
        -:    2:
paths covered 4 of 15
path  1 not covered: lines 8 8(false) 11(true) 11 13(true) 13(true) 14 17
path  2 not covered: lines 8 8(false) 11(true) 11 13(true) 13(false) 16 17
path  3 not covered: lines 8 8(false) 11(true) 11 13(false) 16 17
path  4 not covered: lines 8 8(false) 11(false) 11 13(true) 13(true) 14 17
path  5 not covered: lines 8 8(false) 11(false) 11 13(true) 13(false) 16 17
path  6 not covered: lines 8 8(false) 11(false) 11 13(false) 16 17
path  8 not covered: lines 9 8(false) 11(true) 11 13(true) 13(true) 14 17
path  9 not covered: lines 9 8(false) 11(true) 11 13(true) 13(false) 16 17
path 10 not covered: lines 9 8(false) 11(true) 11 13(false) 16 17
path 11 not covered: lines 9 8(false) 11(false) 11 13(true) 13(true) 14 17
path 12 not covered: lines 9 8(false) 11(false) 11 13(true) 13(false) 16 17
        1:    3:int main ()
        -:    4:{
~~~

En este modo, cada camino que falta se desarrolla utilizando las líneas y las decisiones como en `--prime-paths-source`, pero se imprime en una sola línea. Este modo proporciona una buena visión de conjunto de los caminos y sirve para seguir cómo diferentes pruebas y entradas ejercitan el código.

Los recuentos de ejecución son acumulativos. Si el programa de ejemplo se ejecutara de nuevo sin eliminar el archivo `.gcda`, el recuento de cuántas veces se ejecutó cada línea del fuente se añadiría a los resultados de la ejecución o ejecuciones anteriores. Esto puede ser útil de diversas formas. Por ejemplo, podría utilizarse para acumular datos de varias ejecuciones del programa como parte de un conjunto de pruebas de verificación, o para proporcionar información a largo plazo más precisa sobre un gran número de ejecuciones del programa.

Los datos de los archivos `.gcda` se guardan inmediatamente antes de que el programa termine. Por cada archivo fuente compilado con `-fprofile-arcs`, el código de perfilado intenta primero leer un archivo `.gcda` existente; si el archivo no coincide con el ejecutable (diferente número de contadores de bloques básicos), ignorará el contenido del archivo. Después añade los nuevos recuentos de ejecución y finalmente escribe los datos en el archivo.

Puede generar informes sobre un subconjunto de funciones utilizando `--include` y `--exclude`. Esto es muy útil cuando se combina con `--stdout` al intentar comprender el comportamiento y la cobertura de una función determinada ejecutando una prueba, examinando la salida de `gcov`, probando otra entrada y ejecutando `gcov` de nuevo.


~~~
$ gcov -m --stdout --include inc tmp
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
       2*:    8:  void inc () { b++; }
------------------
Foo<char>::inc():
    #####:    8:  void inc () { b++; }
------------------
Foo<int>::inc():
        2:    8:  void inc () { b++; }
------------------
~~~

`gcov` compara por defecto los nombres codificados, lo que puede controlar con la opción `-M`. Observe que la comparación y la presentación de informes son independientes, por lo que puede comparar nombres codificados mientras imprime los nombres con la codificación revertida, y viceversa. Para generar un informe sobre la instanciación `int` de `Foo` comparando nombres codificados y nombres con la codificación revertida:


~~~
$ gcov -t -m -M tmp --include 'Foo<int>'
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        1:    7:  Foo(): b (1000) {}
        2:    8:  void inc () { b++; }
~~~


~~~
$ gcov -t -m tmp --include 'FooIi'
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        1:    7:  Foo(): b (1000) {}
        2:    8:  void inc () { b++; }
~~~

Los argumentos de `--include` y `--exclude` son expresiones regulares extendidas (como `grep -E`), de modo que el patrón `in.?` coincide tanto con `inc` como con `main`. Si se utiliza con `-M`, también coincidirían todas las instanciaciones `int` de `Foo`. `--include` y `--exclude` pueden utilizarse varias veces y, si un nombre coincide con varios filtros, tiene preferencia el último que coincida. Por ejemplo, para hacer coincidir `main` y la instanciación `int` de `inc`, omitiendo el constructor de `Foo`:


~~~
$ gcov -t -m -M --include in --exclude Foo --include '<int>::inc' tmp
        -:    0:Source:tmp.cpp
        -:    0:Graph:tmp.gcno
        -:    0:Data:tmp.gcda
        -:    0:Runs:1
        2:    8:  void inc () { b++; }
        1:   18:main (void)
        -:   19:{
        -:   20:  int i, total;
        1:   21:  Foo<int> counter;
        -:   22:
        1:   23:  counter.inc();
        1:   24:  counter.inc();
        1:   25:  total = 0;
        -:   26:
       11:   27:  for (i = 0; i < 10; i++)
       10:   28:    total += i;
        -:   29:
       1*:   30:  int v = total > 100 ? 1 : 2;
        -:   31:
        1:   32:  if (total != 45)
    #####:   33:    printf ("Failure\n");
        -:   34:  else
        1:   35:    printf ("Success\n");
        1:   36:  return 0;
~~~

## 11.3. Uso de gcov con la optimización de GCC

<!-- @node Gcov and Optimization -->

Si tiene previsto utilizar `gcov` para ayudar a optimizar su código, primero debe compilar su programa con una opción especial de GCC, `--coverage`. Aparte de eso, puede utilizar cualquier otra opción de GCC; pero si desea demostrar que se ejecutó cada línea de su programa, no debe compilar con optimización al mismo tiempo. En algunas máquinas el optimizador puede eliminar algunas líneas de código sencillas combinándolas con otras líneas. Por ejemplo, código como este:


~~~
if (a != b)
  c = 1;
else
  c = 0;
~~~

<!-- @noindent -->

puede compilarse en una sola instrucción en algunas máquinas. En este caso, no hay forma de que `gcov` calcule recuentos de ejecución separados para cada línea porque no hay código separado para cada línea. Por tanto, la salida de `gcov` tiene este aspecto si compiló el programa con optimización:


~~~
      100:   12:if (a != b)
      100:   13:  c = 1;
      100:   14:else
      100:   15:  c = 0;
~~~

La salida muestra que este bloque de código, combinado mediante la optimización, se ejecutó 100 veces. En cierto sentido este resultado es correcto, porque solo había una instrucción que representaba las cuatro líneas. Sin embargo, la salida no indica cuántas veces el resultado fue 0 y cuántas veces fue 1.

Las funciones susceptibles de expansión en línea pueden crear recuentos de líneas inesperados. Se muestran recuentos de líneas para el código fuente de la función susceptible de expansión en línea, pero lo que se muestra depende de dónde se expande en línea la función o de si no se expande en línea en absoluto.

Si la función no se expande en línea, el compilador debe emitir una copia de la función fuera de línea en cualquier archivo objeto que la necesite. Si `fileA.o` y `fileB.o` contienen ambos cuerpos fuera de línea de una determinada función susceptible de expansión en línea, ambos contendrán también contadores de cobertura para esa función. Cuando `fileA.o` y `fileB.o` se enlazan, el enlazador, en muchos sistemas, seleccionará uno de esos cuerpos fuera de línea para todas las llamadas a esa función y eliminará o ignorará el otro. Por desgracia, no eliminará los contadores de cobertura del cuerpo de función no utilizado. Por tanto, cuando se instrumenten, todos los usos de esa función salvo uno mostrarán recuentos cero.

Si la función se expande en línea en varios lugares, la estructura de bloques de cada ubicación podría no ser la misma. Por ejemplo, ahora podría ser posible calcular una condición en tiempo de compilación en algunas instancias. Como la cobertura de todos los usos de la función en línea se mostrará para las mismas líneas fuente, los propios recuentos de líneas podrían parecer incoherentes.

Las aplicaciones de larga duración pueden utilizar los mecanismos `__gcov_reset` y `__gcov_dump` para restringir la recopilación del perfil a la región del programa de interés. Llamar a `__gcov_reset(void)` pondrá a cero todos los contadores de perfilado en tiempo de ejecución, y llamar a `__gcov_dump(void)` hará que la información de perfilado recogida hasta ese momento se vuelque a los archivos de salida `.gcda`. Las aplicaciones instrumentadas utilizan un destructor estático con prioridad 99 para invocar la función `__gcov_dump`. Así, `__gcov_dump` se ejecuta después de todos los destructores estáticos definidos por el usuario, así como de los manejadores registrados con `atexit`.

**Punto de continuación:** bloque `0354-11-gcov.texi`, desde la línea 1352 de `gcov.texi`.

---

[Anterior: capítulo 10, Compatibilidad binaria](10-compatibilidad-binaria.md) · [Índice](README.md)
