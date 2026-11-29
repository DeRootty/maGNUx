# 3.9. Opciones para solicitar o suprimir advertencias

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloque 0021; sección abierta. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 6566–6791](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L6566-L6791) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- @node Warning Options
@cindex options to control warnings
@cindex warning messages
@cindex messages, warning
@cindex suppressing warnings
-->

Las advertencias son mensajes de diagnóstico que informan de construcciones que no son intrínsecamente erróneas, pero que son arriesgadas o sugieren que puede haberse cometido un error.

Las siguientes opciones independientes del lenguaje no habilitan advertencias específicas, sino que controlan los tipos de diagnósticos producidos por GCC.

<!-- @table @gcctabopt
@cindex syntax checking
@opindex fsyntax-only
@opindex fno-syntax-only
-->

### -fsyntax-only

Comprueba si hay errores de sintaxis en el código, pero no hace nada más.

<!-- @opindex fmax-errors -->

### -fmax-errors=n

Limita el número máximo de mensajes de error a *n*, punto en el que GCC abandona en lugar de intentar continuar procesando el código fuente. Si *n* es 0 (valor predeterminado), no hay límite en el número de mensajes de error producidos. Si también se especifica `-Wfatal-errors`, esta última opción tiene prioridad sobre esta opción.

<!-- @opindex w
@opindex no-warnings
-->

### -w / --no-warnings

Suprime todos los mensajes de advertencia.

<!-- @opindex Werror
@opindex Wno-error
-->

### -Werror

Convierte todas las advertencias en errores.

<!-- @opindex Werror=
@opindex Wno-error=
-->

### -Werror=

Convierte la advertencia especificada en un error. Se añade el especificador de una advertencia; por ejemplo, `-Werror=switch` convierte en errores las advertencias controladas por `-Wswitch`. Este indicador tiene una forma negativa que permite anular `-Werror` para advertencias específicas; por ejemplo, `-Wno-error=switch` hace que las advertencias de `-Wswitch` no sean errores, incluso cuando `-Werror` está en vigor.

El mensaje de cada advertencia controlable incluye la opción que controla esa advertencia. Dicha opción puede utilizarse entonces con `-Werror=` y `-Wno-error=`, como se ha descrito anteriormente. (La impresión de la opción en el mensaje de advertencia puede desactivarse mediante el indicador `-fno-diagnostics-show-option`).

Téngase en cuenta que especificar `-Werror=`*foo* implica automáticamente `-W`*foo*. Sin embargo, `-Wno-error=`*foo* no implica nada.

<!-- @opindex Wfatal-errors
@opindex Wno-fatal-errors
-->

### -Wfatal-errors

Esta opción hace que el compilador aborte la compilación al producirse el primer error, en lugar de intentar continuar e imprimir más mensajes de error.

<!-- @end table -->

Puede solicitar muchas advertencias específicas mediante opciones que comienzan por `-W`, por ejemplo, `-Wunused-variable` para solicitar advertencias sobre declaraciones de variables que nunca se utilizan. Cada una de estas opciones de advertencia específicas también tiene una forma negativa que comienza por `-Wno-` para desactivar las advertencias; por ejemplo, `-Wno-unused-variable`. Este manual enumera solo una de las dos formas, la que no sea la predeterminada. Para otras opciones específicas del lenguaje, véanse también las secciones [Opciones del dialecto C++](03-05-dialecto-cpp.md) y [Opciones de los dialectos Objective-C y Objective-C++](03-06-dialectos-objc.md). Se pueden producir advertencias adicionales habilitando el analizador estático; véase [Static Analyzer Options](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Static-Analyzer-Options.html).

Algunas opciones, como `-Wall` y `-Wextra`, activan otras opciones, como `-Wunused`, que pueden activar a su vez otras opciones, como `-Wunused-variable`. El efecto combinado de las formas positivas y negativas es que las opciones más específicas tienen prioridad sobre las menos específicas, independientemente de su posición en la línea de órdenes. Para opciones de igual especificidad, surte efecto la última. Las opciones habilitadas o deshabilitadas mediante pragmas (véase [Diagnostic Pragmas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Diagnostic-Pragmas.html)) surten efecto como si aparecieran al final de la línea de órdenes.

Cuando se solicita una opción de advertencia no reconocida (por ejemplo, `-Wunknown-warning`), GCC emite un error que indica que no se reconoce la opción. Sin embargo, si se utiliza la forma `-Wno-`, el comportamiento es ligeramente distinto: no se produce ningún diagnóstico para `-Wno-unknown-warning`, a menos que se estén produciendo otros diagnósticos. Esto permite utilizar opciones `-Wno-` nuevas con compiladores antiguos, pero si algo sale mal, el compilador advierte de que hay una opción no reconocida.

La eficacia de algunas advertencias depende de que también estén habilitadas las optimizaciones. Por ejemplo, `-Wsuggest-final-types` es más eficaz con la optimización en tiempo de enlace. Puede que otras advertencias no se emitan en absoluto si la optimización no está habilitada. Aunque, en general, la optimización mejora la eficacia de las advertencias sobre problemas de flujo de control y de datos, en algunos casos también puede ocasionar falsos positivos.

<!-- @table @gcctabopt
@opindex pedantic
@opindex Wpedantic
@opindex Wno-pedantic
-->

### -Wpedantic / -pedantic / --pedantic

Emite todas las advertencias exigidas por ISO C e ISO C++ estrictos; diagnostica todos los programas que utilizan extensiones prohibidas y algunos otros programas que no se ajustan a ISO C e ISO C++. Se atiene a la versión del estándar ISO C o C++ especificada por cualquier opción `-std` utilizada.

Los programas válidos de ISO C e ISO C++ deberían compilarse correctamente con o sin esta opción (aunque unos pocos casos poco frecuentes requieren `-ansi` o una opción `-std` que especifique la versión del estándar). Sin embargo, sin esta opción también se admiten determinadas extensiones GNU y características tradicionales de C y C++. Con esta opción se diagnostican (o se rechazan con `-pedantic-errors`).

`-Wpedantic` no provoca mensajes de advertencia por el uso de las palabras clave alternativas cuyos nombres empiezan y terminan por `__`. Esta forma alternativa también puede utilizarse para deshabilitar las advertencias de los tipos `__intN` que no son ISO, es decir, `__intN__`. Las advertencias pedantes también se deshabilitan en la expresión que sigue a `__extension__`. Sin embargo, solo los archivos de cabecera del sistema deberían utilizar estas vías de escape; los programas de aplicación deberían evitarlas. Véase [Alternate Keywords](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Alternate-Keywords.html).

Algunas advertencias sobre programas no conformes se controlan mediante opciones distintas de `-Wpedantic`; en muchos casos están implícitas en `-Wpedantic`, pero pueden deshabilitarse por separado mediante su opción específica, por ejemplo, `-Wpedantic -Wno-pointer-sign`.

Cuando el estándar especificado mediante `-std` representa un dialecto extendido GNU de C, como `gnu90` o `gnu99`, existe un *estándar base* correspondiente, la versión de ISO C en la que se basa el dialecto extendido GNU. Las advertencias de `-Wpedantic` se emiten cuando las exige el estándar base. (No tiene sentido que tales advertencias se emitan solo para características que no están en el dialecto GNU C especificado, ya que por definición los dialectos GNU de C incluyen todas las características que el compilador admite con la opción dada y no habría nada de lo que advertir).

<!-- @opindex pedantic-errors -->

### -pedantic-errors / --pedantic-errors

Emite un error siempre que el *estándar base* (véase `-Wpedantic`) exige un diagnóstico, en algunos casos en los que hay comportamiento indefinido en tiempo de compilación y en algunos otros casos que no impiden la compilación de programas válidos según el estándar. No equivale a `-Werror=pedantic`: es poco probable que esta última opción resulte útil, pues solo convierte en errores los diagnósticos controlados por `-Wpedantic`, mientras que esta opción afecta también a diagnósticos obligatorios que están siempre habilitados o controlados por otras opciones distintas de `-Wpedantic`.

Si desea que los diagnósticos obligatorios que son advertencias de manera predeterminada sean errores, pero no desea habilitar también los diagnósticos de `-Wpedantic`, puede especificar `-pedantic-errors -Wno-pedantic` (o `-pedantic-errors -Wno-error=pedantic` para habilitarlos, pero solo como advertencias).

Algunos diagnósticos obligatorios son errores de manera predeterminada, pero pueden rebajarse a advertencias mediante `-fpermissive` o su opción de advertencia específica, por ejemplo, `-Wno-error=narrowing`.

Algunos diagnósticos de prácticas ajenas a ISO se controlan mediante opciones de advertencia específicas distintas de `-Wpedantic`, pero también se convierten en errores mediante `-pedantic-errors`. Por ejemplo:

~~~text
-Wattributes (para atributos estándar)
-Wchanges-meaning (C++)
-Wcomma-subscript (C++23 o posterior)
-Wdeclaration-after-statement (C90 o anterior)
-Welaborated-enum-base (C++11 o posterior)
-Wimplicit-int (C99 o posterior)
-Wimplicit-function-declaration (C99 o posterior)
-Wincompatible-pointer-types
-Wint-conversion
-Wlong-long (C90 o anterior)
-Wmain
-Wnarrowing (C++11 o posterior)
-Wpointer-arith
-Wpointer-sign
-Wincompatible-pointer-types
-Wregister (C++17 o posterior)
-Wvla (C90 o anterior)
-Wwrite-strings (C++11 o posterior)
~~~

<!-- @opindex fpermissive
@opindex fno-permissive
-->

### -fpermissive

Rebaja de errores a advertencias algunos diagnósticos obligatorios sobre código no conforme. Así, el uso de `-fpermissive` permite compilar cierto código no conforme. Algunos diagnósticos de C++ se controlan solo mediante este indicador, pero también rebaja algunos diagnósticos de C y C++ que tienen su propio indicador:

~~~text
-Wabbreviated-auto-in-template-arg (solo C++ y Objective-C++)
-Wdeclaration-missing-parameter-type (solo C y Objective-C)
-Wimplicit-function-declaration (solo C y Objective-C)
-Wimplicit-int (solo C y Objective-C)
-Wincompatible-pointer-types (solo C y Objective-C)
-Wint-conversion (solo C y Objective-C)
-Wnarrowing (solo C++ y Objective-C++)
-Wreturn-mismatch (solo C y Objective-C)
-Wtemplate-body (solo C++ y Objective-C++)
~~~

La opción `-fpermissive` es la predeterminada para los modos históricos del lenguaje C (`-std=c89`, `-std=gnu89`, `-std=c90`, `-std=gnu90`).

<!-- @opindex Wall
@opindex Wno-all
@opindex all-warnings
-->
