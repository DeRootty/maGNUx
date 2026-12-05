# 3.22. Uso de cabeceras precompiladas

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloque 0168; cotejada con el [HTML oficial de esta sección](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Precompiled-Headers.html), pendiente de revisión humana. Traducción no oficial asistida por IA.
**Original:** [invoke.texi, líneas 37625–37759](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L37625-L37759), blob `9207a021e64224b74d5019719c3d7e39a2663807`. GCC 16.1.0.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0168, invoke.texi 37625–37759 -->

<!-- @node Precompiled Headers -->
<!-- @section Using Precompiled Headers -->
<!-- @cindex precompiled headers -->
<!-- @cindex speed of compilation -->

En los proyectos grandes es frecuente que todos los archivos fuente incluyan muchas cabeceras. El tiempo que el compilador dedica a procesarlas una y otra vez puede representar casi todo el tiempo necesario para construir el proyecto. Para acelerar la construcción, GCC permite *precompilar* un archivo de cabecera.

Para crear una cabecera precompilada, basta con compilarla como cualquier otro archivo. Si es necesario, utilícese la opción `-x` para que el controlador del compilador la trate como una cabecera de C o C++. Se puede utilizar una herramienta como `make` para mantener actualizada la cabecera precompilada cuando cambien las cabeceras que contiene.

<!-- @pxref{Search Path,,Search Path,cpp,The C Preprocessor} -->

Cuando aparece un `#include` durante la compilación, se busca una cabecera precompilada. Al buscar el archivo incluido (véase [Ruta de búsqueda](https://gcc.gnu.org/onlinedocs/cpp/Search-Path.html), en el manual del preprocesador de C), el compilador busca en cada directorio la cabecera precompilada justo antes de buscar el archivo de inclusión en ese mismo directorio. El nombre que se busca es el indicado en `#include` con el sufijo `.gch` añadido. Si la cabecera precompilada no se puede utilizar, se ignora.

Por ejemplo, si aparece `#include "all.h"` y `all.h.gch` se encuentra en el mismo directorio que `all.h`, se utiliza la cabecera precompilada si es posible; de lo contrario, se utiliza la cabecera original.

Otra posibilidad es colocar la cabecera precompilada en un directorio y utilizar `-I` para que se busque en él antes que en el directorio que contiene la cabecera original, o en lugar de buscar en este último. Para comprobar que siempre se utiliza la cabecera precompilada, se puede colocar en ese directorio un archivo con el mismo nombre que la cabecera original y que contenga una directiva `#error`.

Esto también funciona con `-include`. Otra manera de utilizar cabeceras precompiladas, útil en proyectos que no se diseñaron para emplearlas, consiste en incluir la mayoría de las cabeceras del proyecto desde otra cabecera, precompilar esta última e incluirla con `-include`. Si las cabeceras tienen guardas contra la inclusión múltiple, se omiten porque ya se han incluido en la cabecera precompilada.

Si se necesita precompilar la misma cabecera para distintos lenguajes, objetivos de compilación u opciones del compilador, se puede crear en su lugar un *directorio* con un nombre como `all.h.gch` y guardar en él cada cabecera precompilada, por ejemplo, mediante `-o`. No importa cómo se llamen los archivos dentro del directorio: se tienen en cuenta todas las cabeceras precompiladas que contiene. Se utiliza la primera que se encuentre y sea válida para la compilación en curso; la búsqueda no sigue ningún orden determinado.

Hay muchas otras posibilidades, limitadas solo por la imaginación, el buen criterio y las restricciones del sistema de construcción.

Solo se puede utilizar una cabecera precompilada si se cumplen estas condiciones:

<!-- @itemize -->

- Solo se puede utilizar una cabecera precompilada en una misma compilación.
- No se puede utilizar una cabecera precompilada una vez que aparece el primer token de C. Puede haber directivas del preprocesador antes de una cabecera precompilada, pero no se puede incluir una cabecera precompilada desde el interior de otra cabecera.
- La cabecera precompilada debe haberse generado para el mismo lenguaje que el de la compilación en curso. No se puede utilizar una cabecera precompilada de C en una compilación de C++.
- La cabecera precompilada debe haberse generado con el mismo binario del compilador que se utiliza en la compilación en curso.
- Las macros que se definen antes de incluir la cabecera precompilada deben definirse de la misma manera que al generarla, o bien no deben afectarla, lo que normalmente significa que no aparecen en ella.

  La opción `-D` permite definir una macro antes de incluir una cabecera precompilada. También se puede utilizar `#define`. Algunas opciones, como `-O` y `-Wdeprecated`, definen macros de forma implícita; se aplica la misma regla a esas macros.

- Si se genera información de depuración al utilizar la cabecera precompilada, mediante `-g` o una opción similar, al construir la cabecera precompilada se debe haber generado el mismo tipo de información de depuración. Sin embargo, una cabecera precompilada construida con `-g` se puede utilizar en una compilación que no genere información de depuración.
- Por lo general, se deben utilizar las mismas opciones `-m` al construir y al utilizar la cabecera precompilada. Véase [Opciones específicas del objetivo de compilación](03-20-objetivos.md) para los casos en que se flexibiliza esta regla.
- Cada una de las opciones siguientes debe ser la misma al construir y al utilizar la cabecera precompilada:

  `-fexceptions`

- Otras opciones de línea de órdenes que comienzan por `-f`, `-p` u `-O` deben indicarse de la misma manera que al generar la cabecera precompilada. Actualmente no está claro qué opciones se pueden cambiar sin riesgo y cuáles no. Lo más seguro es utilizar exactamente las mismas opciones al generar y al utilizar la cabecera precompilada. Se sabe que las siguientes pueden cambiarse sin riesgo:

  `-fmessage-length=`, `-fpreprocessed`, `-fsched-interblock`, `-fsched-spec`, `-fsched-spec-load`, `-fsched-spec-load-dangerous`, `-fsched-verbose=number`, `-fschedule-insns`, `-fvisibility=`, `-pedantic-errors`.

- La aleatorización de la disposición del espacio de direcciones (ASLR) puede hacer que los archivos de cabeceras precompiladas (PCH) no sean idénticos byte a byte. Si se necesita que el contenido de los archivos PCH sea estable, desactívese ASLR al generarlos.

<!-- @xref{Target-Specific Options} -->
<!-- @gccoptlist{-fexceptions} -->
<!-- @gccoptlist{-fmessage-length=  -fpreprocessed  -fsched-interblock
-fsched-spec  -fsched-spec-load  -fsched-spec-load-dangerous
-fsched-verbose=@var{number}  -fschedule-insns  -fvisibility=
-pedantic-errors} -->
<!-- @end itemize -->

Salvo en el último caso, el compilador ignora automáticamente la cabecera precompilada si no se cumplen las condiciones. Si se encuentra una combinación de opciones que no funciona y tampoco hace que se ignore la cabecera precompilada, conviene considerar la posibilidad de enviar un informe de error. Véase [Cómo informar de errores](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Bugs.html).

<!-- @ref{Bugs} -->

Si se utilizan opciones distintas al generar y al utilizar la cabecera precompilada, el comportamiento real combina los efectos de esas opciones. Por ejemplo, si se utiliza `-g` al generar la cabecera precompilada, pero no al utilizarla, puede que se obtenga o no información de depuración para las rutinas de la cabecera precompilada.

---

[Anterior: 3.21 — Variables de entorno](03-21-entorno.md) · [Índice](README.md) · [Siguiente: 3.23 — Módulos de C++](03-23-modulos-cpp.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
