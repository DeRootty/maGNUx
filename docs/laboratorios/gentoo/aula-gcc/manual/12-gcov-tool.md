# 12. gcov-tool: tratamiento de perfiles Gcda fuera de línea

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloque 0356, apartados 12.1–12.2. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo HTML íntegro.
**Original:** [gcov-tool.texi, líneas 1–267](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/gcov-tool.texi#L1-L267), blob `abf1ca6ed62b2c100e4bdecba9e473ee240e58c2`.
Copyright © 2014–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0356, gcov-tool.texi 1–267 -->
<a id="bloque-0356"></a>

<!--
@ignore
@c man begin COPYRIGHT
Copyright @copyright{} 2014-2026 Free Software Foundation, Inc.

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
@setfilename gcov-tool
@settitle offline gcda profile processing tool
@end ignore
-->

<!--
@node Gcov-tool
@chapter @command{gcov-tool}&#45;&#45;-an Offline Gcda Profile Processing Tool
-->

`gcov-tool` es una herramienta que puede utilizar junto con GCC para manipular o procesar archivos de perfil gcda fuera de línea.

<!--
@menu
* Gcov-tool Intro::             Introduction to gcov-tool.
* Invoking Gcov-tool::          How to use gcov-tool.
@end menu
-->

## 12.1. Introducción a gcov-tool

<!-- @node Gcov-tool Intro -->

`gcov-tool` es una herramienta fuera de línea para procesar los archivos de perfil gcda de GCC.

Actualmente gcov-tool admite las siguientes funcionalidades:

- Combinar dos conjuntos de perfiles con pesos.
- Leer un flujo de perfiles con nombres de archivo asociados y combinarlo con un conjunto de perfiles con pesos.
- Leer un conjunto de perfiles y reescribir su contenido. Se pueden escalar o normalizar los valores de los contadores.

Ejemplos de casos de uso de esta herramienta:

- Recopilar perfiles para diferentes conjuntos de entradas y utilizar esta herramienta para combinarlos. Se puede especificar el peso para tener en cuenta la importancia relativa de cada entrada.
- Recopilar perfiles de sistemas objetivo sin sistema de archivos (entornos autónomos, *freestanding*). Combinar los perfiles recopilados con los perfiles asociados presentes en el sistema anfitrión. Se puede especificar el peso para tener en cuenta la importancia relativa de cada entrada.
- Reescribir el perfil después de eliminar un subconjunto de los archivos gcda, manteniendo la coherencia del resumen y del histograma.
- También puede utilizarse para depurar código de libgcov, puesto que la herramienta comparte la mayor parte del código con la biblioteca de ejecución.

Obsérvese que, en la operación de combinación, este perfil generado fuera de línea puede contener valores ligeramente distintos de los del perfil combinado en línea. A continuación se enumeran diferencias habituales:

- **Diferencia de histograma:** esta herramienta fuera de línea vuelve a calcular el histograma después de combinar los contadores. El histograma resultante es, por tanto, preciso. La combinación en línea no dispone de esta capacidad: combina dos histogramas y el resultado es una aproximación.
- **Diferencia de suma de comprobación del resumen:** la suma de comprobación del resumen utiliza una operación CRC32. El valor depende del orden de la lista enlazada de objetos gcov-info. Ese orden es distinto en gcov-tool y en la combinación en línea. Es de esperar que las sumas de comprobación del resumen sean diferentes. Esto no tiene realmente importancia, ya que el compilador no utiliza esa suma de comprobación en ningún lugar.
- **Diferencia de valores de contadores de perfiles de valores:** algunos valores de contadores de perfiles de valores dependen de la ejecución, como las direcciones del montón. Es normal observar diferencias en esta clase de contadores.

## 12.2. Invocación de gcov-tool

<!-- @node Invoking Gcov-tool -->

~~~text
gcov-tool [global-options] SUB_COMMAND [sub_command-options] profile_dir
~~~

`gcov-tool` acepta las siguientes opciones:

<!--
@ignore
@c man begin SYNOPSIS
gcov-tool [@option{-v}|@option{&#45;&#45;version}] [@option{-h}|@option{&#45;&#45;help}]

gcov-tool merge [merge-options] @var{directory1} @var{directory2}
     [@option{-o}|@option{&#45;&#45;output} @var{directory}]
     [@option{-v}|@option{&#45;&#45;verbose}]
     [@option{-w}|@option{&#45;&#45;weight} @var{w1,w2}]

gcov-tool merge-stream [merge-stream-options] [@var{file}]
     [@option{-v}|@option{&#45;&#45;verbose}]
     [@option{-w}|@option{&#45;&#45;weight} @var{w1,w2}]

gcov-tool rewrite [rewrite-options] @var{directory}
     [@option{-n}|@option{&#45;&#45;normalize} @var{long_long_value}]
     [@option{-o}|@option{&#45;&#45;output} @var{directory}]
     [@option{-s}|@option{&#45;&#45;scale} @var{float_or_simple-frac_value}]
     [@option{-v}|@option{&#45;&#45;verbose}]

gcov-tool overlap [overlap-options] @var{directory1} @var{directory2}
     [@option{-f}|@option{&#45;&#45;function}]
     [@option{-F}|@option{&#45;&#45;fullname}]
     [@option{-h}|@option{&#45;&#45;hotonly}]
     [@option{-o}|@option{&#45;&#45;object}]
     [@option{-t}|@option{&#45;&#45;hot_threshold}] @var{float}
     [@option{-v}|@option{&#45;&#45;verbose}]

@c man end
@c man begin SEEALSO
gpl(7), gfdl(7), fsf-funding(7), gcc(1), gcov(1) and the Info entry for
@file{gcc}.
@c man end
@end ignore
-->

**`-h`, `--help`**

Muestra ayuda sobre el uso de `gcov-tool` (en la salida estándar) y termina sin efectuar ningún otro procesamiento.

**`-v`, `--version`**

Muestra el número de versión de `gcov-tool` (en la salida estándar) y termina sin efectuar ningún otro procesamiento.

### merge

Combina dos directorios de perfiles.

- `-o directory`, `--output directory`: establece el directorio de perfiles de salida. El nombre predeterminado es `merged_profile`.
- `-v`, `--verbose`: activa el modo detallado.
- `-w w1,w2`, `--weight w1,w2`: establece los pesos de combinación de `directory1` y `directory2`, respectivamente. Los pesos predeterminados son 1 para ambos.

### merge-stream

Recopila perfiles con nombres de archivo asociados a partir de un flujo de datos *gcfn* y *gcda*. Lee el flujo del archivo especificado por `file` o de `stdin`. Combina los perfiles con los perfiles asociados en el sistema de archivos anfitrión. Aplica los pesos opcionales al combinar los perfiles.

Para generar un flujo de datos *gcfn* y *gcda* en el sistema objetivo, consúltense las funciones `__gcov_filename_to_gcfn()` y `__gcov_info_to_gcda()` declaradas en `#include <gcov.h>`.

- `-v`, `--verbose`: activa el modo detallado.
- `-w w1,w2`, `--weight w1,w2`: establece los pesos de combinación de los perfiles del flujo de datos *gcfn* y *gcda* y de los perfiles asociados en el sistema de archivos anfitrión, respectivamente. Los pesos predeterminados son 1 para ambos.

### rewrite

Lee el directorio de perfiles especificado y reescribe los perfiles en un directorio nuevo.

- `-n long_long_value`, `--normalize <long_long_value>`: normaliza el perfil. El valor especificado es el valor máximo de contador del nuevo perfil.
- `-o directory`, `--output directory`: establece el directorio de perfiles de salida. El nombre de salida predeterminado es `rewrite_profile`.
- `-s float_or_simple-frac_value`, `--scale float_or_simple-frac_value`: escala los contadores del perfil. El valor especificado puede ser un valor de coma flotante o una fracción simple, como 1, 2, 2/3 y 5/3.
- `-v`, `--verbose`: activa el modo detallado.

### overlap

Calcula la puntuación de solapamiento entre los dos directorios de perfiles especificados. La puntuación se calcula a partir de los perfiles de aristas. Se define como la suma de `min (p1_counter[i] / p1_sum_all, p2_counter[i] / p2_sum_all)` para todos los contadores de aristas i, donde `p1_counter[i]` y `p2_counter[i]` son dos contadores correspondientes y `p1_sum_all` y `p2_sum_all` son la suma de los valores de los contadores en el perfil 1 y el perfil 2, respectivamente.

- `-f`, `--function`: imprime la puntuación de solapamiento a nivel de función.
- `-F`, `--fullname`: imprime el nombre de archivo gcda completo.
- `-h`, `--hotonly`: imprime información únicamente de los objetos o funciones calientes.
- `-o`, `--object`: imprime la puntuación de solapamiento a nivel de objeto.
- `-t float`, `--hot_threshold <float>`: establece el umbral del valor de contador caliente.
- `-v`, `--verbose`: activa el modo detallado.

**Fin del capítulo 12.**

---

[Anterior: gcov](11-gcov.md) · [Índice](README.md) · [Siguiente: gcov-dump](13-gcov-dump.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
