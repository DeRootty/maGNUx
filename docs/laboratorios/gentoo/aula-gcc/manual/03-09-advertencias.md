# 3.9. Opciones para solicitar o suprimir advertencias

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0021–0023; sección abierta. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 6566–7291](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L6566-L7291) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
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

### -Wall / --all-warnings

Habilita todas las advertencias sobre construcciones que algunos usuarios consideran cuestionables y que son fáciles de evitar (o modificar para impedir la advertencia), incluso en combinación con macros. También habilita algunas advertencias específicas del lenguaje descritas en [Opciones del dialecto C++](03-05-dialecto-cpp.md) y [Opciones de los dialectos Objective-C y Objective-C++](03-06-dialectos-objc.md).

`-Wall` activa los siguientes indicadores de advertencia:

~~~text
-Waddress
-Waligned-new (solo C++ y Objective-C++)
-Warray-bounds=1 (solo con -O2)
-Warray-compare
-Warray-parameter=2
-Wbool-compare
-Wbool-operation
-Wc++11-compat  -Wc++14-compat  -Wc++17compat  -Wc++20compat
-Wcatch-value (solo C++ y Objective-C++)
-Wchar-subscripts
-Wclass-memaccess (solo C++ y Objective-C++)
-Wcomment
-Wdangling-else
-Wdangling-pointer=2
-Wdelete-non-virtual-dtor (solo C++ y Objective-C++)
-Wduplicate-decl-specifier (solo C y Objective-C)
-Wenum-compare (en C/ObjC; está activada por defecto en C++)
-Wenum-int-mismatch (solo C y Objective-C)
-Wformat=1
-Wformat-contains-nul
-Wformat-diag
-Wformat-extra-args
-Wformat-overflow=1
-Wformat-truncation=1
-Wformat-zero-length
-Wframe-address
-Wimplicit (solo C y Objective-C)
-Wimplicit-function-declaration (solo C y Objective-C)
-Wimplicit-int (solo C y Objective-C)
-Winfinite-recursion
-Winit-self (solo C++ y Objective-C++)
-Wint-in-bool-context
-Wlogical-not-parentheses
-Wmain (solo para C/ObjC y salvo con -ffreestanding)
-Wmaybe-uninitialized
-Wmemset-elt-size
-Wmemset-transposed-args
-Wmisleading-indentation (solo para C/C++)
-Wmismatched-dealloc
-Wmismatched-new-delete (solo C++ y Objective-C++)
-Wmissing-attributes
-Wmissing-braces (solo para C/ObjC)
-Wmultistatement-macros
-Wnarrowing (solo C++ y Objective-C++)
-Wnonnull
-Wnonnull-compare
-Wopenmp-simd (solo C y C++)
-Woverloaded-virtual=1 (solo C++ y Objective-C++)
-Wpacked-not-aligned
-Wparentheses
-Wpessimizing-move (solo C++ y Objective-C++)
-Wpointer-sign (solo para C/ObjC)
-Wrange-loop-construct (solo C++ y Objective-C++)
-Wreorder (solo C++ y Objective-C++)
-Wrestrict
-Wreturn-type
-Wself-move (solo C++ y Objective-C++)
-Wsequence-point
-Wsign-compare (solo C++ y Objective-C++)
-Wsizeof-array-div
-Wsizeof-pointer-div
-Wsizeof-pointer-memaccess
-Wstrict-aliasing
-Wstrict-overflow=1
-Wswitch
-Wtautological-compare
-Wtrigraphs
-Wuninitialized
-Wunknown-pragmas
-Wunused
-Wunused-but-set-variable
-Wunused-const-variable=1 (solo para C/ObjC)
-Wunused-function
-Wunused-label
-Wunused-local-typedefs
-Wunused-value
-Wunused-variable
-Wuse-after-free=2
-Wvla-parameter
-Wvolatile-register-var
-Wzero-length-bounds
~~~

Téngase en cuenta que algunos indicadores de advertencia no están implícitos en `-Wall`. Algunos advierten sobre construcciones que los usuarios generalmente no consideran cuestionables, pero que en ocasiones quizá desee comprobar; otros advierten sobre construcciones que son necesarias o difíciles de evitar en algunos casos, y no existe una manera sencilla de modificar el código para suprimir la advertencia. Algunos de ellos son habilitados por `-Wextra`, pero muchos deben habilitarse individualmente.

<!-- @opindex W
@opindex Wextra
@opindex Wno-extra
@opindex extra-warnings
-->

### -Wextra / --extra-warnings

Habilita algunos indicadores de advertencia adicionales que no habilita `-Wall`. (Esta opción solía llamarse `-W`. El nombre antiguo sigue admitiéndose, pero el nuevo es más descriptivo).

~~~text
-Wabsolute-value (solo para C/ObjC)
-Walloc-size
-Wcalloc-transposed-args
-Wcast-function-type
-Wclobbered
-Wdangling-reference (solo C++)
-Wdeprecated-copy (solo C++ y Objective-C++)
-Wempty-body
-Wenum-conversion (solo para C/ObjC)
-Wexpansion-to-defined
-Wignored-qualifiers (solo para C/C++)
-Wimplicit-fallthrough=3
-Wmaybe-uninitialized
-Wmissing-field-initializers
-Wmissing-parameter-name (solo C/ObjC)
-Wmissing-parameter-type (solo C/ObjC)
-Wold-style-declaration (solo C/ObjC)
-Wmultiple-parameter-fwd-decl-lists (solo C/ObjC)
-Woverride-init (solo C/ObjC)
-Wredundant-move (solo C++ y Objective-C++)
-Wshift-negative-value (en C++11 a C++17 y en C99 y posteriores)
-Wsign-compare (solo C++ y Objective-C++)
-Wsized-deallocation (solo C++ y Objective-C++)
-Wstring-compare
-Wtype-limits
-Wuninitialized
-Wunterminated-string-initialization (solo C/ObjC)
-Wunused-parameter (solo con -Wunused o -Wall)
-Wunused-but-set-parameter (solo con -Wunused o -Wall)
~~~

La opción `-Wextra` también imprime mensajes de advertencia en los siguientes casos:

- Se compara un puntero con el cero entero mediante `<`, `<=`, `>` o `>=`.
- (Solo C++) En una expresión condicional aparecen tanto un enumerador como un no enumerador.
- (Solo C++) Bases virtuales ambiguas.
- (Solo C++) Acceder mediante un subíndice a un array que se ha declarado `register`.
- (Solo C++) Tomar la dirección de una variable que se ha declarado `register`.
- (Solo C++) Una clase base no se inicializa en el constructor de copia de una clase derivada.

<!-- @opindex Wabi
@opindex Wno-abi
-->

### -Wabi (solo C, Objective-C, C++ y Objective-C++)

Advierte sobre código afectado por cambios en la ABI. Esto incluye código que puede no ser compatible con la ABI de C++ independiente del proveedor, así como con la psABI del objetivo particular. Estas últimas advertencias también se controlan por separado mediante `-Wpsabi`, que está implícita en `-Wabi`.

Puesto que ahora G++ actualiza de manera predeterminada la ABI con cada versión principal, normalmente `-Wabi` solo advierte de problemas de compatibilidad de la ABI de C++ si se añade posteriormente una comprobación dentro de una serie de versiones para un problema de ABI descubierto desde la versión inicial. `-Wabi` advierte de más cuestiones si se selecciona una versión anterior de la ABI (con `-fabi-version=`*n*).

`-Wabi` también puede utilizarse con un número de versión explícito para advertir de la compatibilidad de la ABI de C++ con un nivel concreto de `-fabi-version`; por ejemplo, `-Wabi=2` para advertir sobre cambios con respecto a `-fabi-version=2`.

Si se proporciona un número de versión explícito y no se especifica `-fabi-compat-version`, el número de versión de esta opción se utiliza para los alias de compatibilidad. Si no se proporciona un número de versión explícito con esta opción, pero se especifica `-fabi-compat-version`, ese número de versión se utiliza para las advertencias de la ABI de C++.

Aunque se ha hecho un esfuerzo por advertir de todos estos casos, probablemente haya algunos de los que no se advierta, aun cuando G++ genere código incompatible. También puede haber casos en los que se emitan advertencias pese a que el código generado sea compatible.

Debería reescribir su código para evitar estas advertencias si le preocupa que el código generado por G++ pueda no ser compatible a nivel binario con el generado por otros compiladores.

Las incompatibilidades conocidas en `-fabi-version=2` (que era el valor predeterminado de GCC 3.4 a 4.9) incluyen:

- Una plantilla con un parámetro de plantilla que no es de tipo, de tipo referencia, recibía un nombre codificado incorrectamente (*name mangling*):

  ~~~cpp
  extern int N;
  template <int &> struct S {};
  void n (S<N>) {2}
  ~~~

  Esto se corrigió en `-fabi-version=3`.

- Los tipos vectoriales SIMD declarados mediante `__attribute ((vector_size))` recibían nombres codificados de forma no estándar, lo que no permite sobrecargar funciones que reciben vectores de tamaños distintos.

  La codificación de nombres se cambió en `-fabi-version=4`.

- `__attribute ((const))` y `noreturn` se codificaban como calificadores de tipo, y `decltype` de una declaración simple se simplificaba hasta desaparecer.

  Estos problemas de codificación de nombres se corrigieron en `-fabi-version=5`.

- Los enumeradores con ámbito que se pasan como argumentos a una función variádica se promocionan como los enumeradores sin ámbito, lo que provoca una queja de `va_arg`. En la mayoría de los objetivos esto no afecta realmente a la ABI de paso de parámetros, pues no existe una forma de pasar un argumento menor que `int`.

  Asimismo, la ABI cambió la codificación de nombres de los paquetes de argumentos de plantilla, `const_cast`, `static_cast`, incremento/decremento prefijo y una función con ámbito de clase utilizada como argumento de plantilla.

  Estos problemas se corrigieron en `-fabi-version=6`.

- Las lambdas en el ámbito de argumentos predeterminados recibían nombres codificados incorrectamente, y la ABI cambió la codificación del nombre de `nullptr_t`.

  Estos problemas se corrigieron en `-fabi-version=7`.

- Al codificar el nombre de un tipo de función con calificadores cv de función, el tipo de función no calificado se trataba incorrectamente como candidato a sustitución.

  Esto se corrigió en `-fabi-version=8`, valor predeterminado de GCC 5.1.

- `decltype(nullptr)` tenía incorrectamente una alineación de 1, lo que daba lugar a accesos no alineados. Téngase en cuenta que esto no afectaba a la ABI de una función con un parámetro `nullptr_t`, pues los parámetros tienen una alineación mínima.

  Esto se corrigió en `-fabi-version=9`, valor predeterminado de GCC 5.2.

- Los atributos específicos del objetivo que afectan a la identidad de un tipo, como las convenciones de llamada ia32 en un tipo de función (stdcall, regparm, etc.), no afectaban al nombre codificado, lo que daba lugar a colisiones de nombres cuando se utilizaban punteros a funciones como argumentos de plantilla.

  Esto se corrigió en `-fabi-version=10`, valor predeterminado de GCC 6.1.

<!-- @opindex Wpsabi
@opindex Wno-psabi
-->

### -Wpsabi (solo C, Objective-C, C++ y Objective-C++)

`-Wpsabi` habilita advertencias sobre cambios en la ABI específicos del procesador, como cambios en los requisitos de alineación o en la manera de pasar argumentos a funciones. En varios objetivos, incluidos AArch64, ARM, x86, MIPS, RS6000/PowerPC y S/390, estos detalles han cambiado entre distintas versiones de GCC y/o distintas versiones de los estándares de los lenguajes C o C++, de formas que afectan a la compatibilidad binaria del código compilado. Con `-Wpsabi`, GCC puede detectar usos potencialmente incompatibles y advertir sobre ellos.

`-Wpsabi` está habilitada de manera predeterminada y también está implícita en `-Wabi`.

<!-- @opindex Wchanges-meaning
@opindex Wno-changes-meaning
-->

### -Wno-changes-meaning (solo C++ y Objective-C++)

C++ exige que los usos no calificados de un nombre dentro de una clase tengan el mismo significado en el ámbito completo de la clase, de modo que declarar el nombre después de utilizarlo está mal formado:

~~~cpp
struct A;
struct B1 { A a; typedef A A; }; // warning, 'A' changes meaning
struct B2 { A a; struct A { }; }; // error, 'A' changes meaning
~~~

De manera predeterminada, el caso B1 es solo una advertencia porque las dos declaraciones tienen el mismo tipo, mientras que el caso B2 es un error. Ambos diagnósticos pueden deshabilitarse con `-Wno-changes-meaning`. Como alternativa, el caso de error puede rebajarse a advertencia mediante `-Wno-error=changes-meaning` o `-fpermissive`.

Ambos diagnósticos también se suprimen mediante `-fms-extensions`.

<!-- @opindex Wchar-subscripts
@opindex Wno-char-subscripts
-->

### -Wchar-subscripts

Advierte si un subíndice de array tiene tipo `char`. Esta es una causa común de error, ya que los programadores suelen olvidar que este tipo tiene signo en algunas máquinas. Véanse [Characters implementation](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Characters-implementation.html) y [carácter con o sin signo del tipo char](03-04-dialecto-c.md).

Esta advertencia está habilitada por `-Wall`. Cuando está habilitada, se emite independientemente de que `char` sea de manera predeterminada sin signo en el objetivo, y tampoco se ve afectada por las opciones `-fsigned-char` o `-funsigned-char`.

<!-- @opindex Wno-coverage-mismatch
@opindex Wcoverage-mismatch
-->

### -Wno-coverage-mismatch

Advierte si los perfiles de realimentación no coinciden al utilizar la opción `-fprofile-use`. Si se modifica un archivo fuente entre la compilación con `-fprofile-generate` y la compilación con `-fprofile-use`, los archivos con la realimentación del perfil pueden dejar de coincidir con el archivo fuente y GCC no puede utilizar la información de realimentación del perfil. De manera predeterminada, esta advertencia está habilitada y se trata como un error. Puede utilizarse `-Wno-coverage-mismatch` para deshabilitar la advertencia o `-Wno-error=coverage-mismatch` para deshabilitar el error. Deshabilitar el error de esta advertencia puede dar lugar a código mal optimizado y solo resulta útil en el caso de cambios muy pequeños, como correcciones de errores de una base de código existente. No se recomienda deshabilitar completamente la advertencia.

<!-- @opindex Wno-coverage-too-many-conditions
@opindex Wcoverage-too-many-conditions
-->

### -Wno-coverage-too-many-conditions

Advierte si se utiliza `-fcondition-coverage` y una expresión tiene demasiados términos, por lo que GCC renuncia a la cobertura. Se renuncia a la cobertura cuando hay más términos en la expresión condicional que bits en un `gcov_type_unsigned`. Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wno-coverage-too-many-paths
@opindex Wcoverage-too-many-paths
-->

### -Wno-coverage-too-many-paths

Advierte si se utiliza `-fpath-coverage` y una función tiene demasiadas rutas, por lo que GCC renuncia a la cobertura. La renuncia se controla mediante `-fpath-coverage-limit`. Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wno-coverage-invalid-line-number
@opindex Wcoverage-invalid-line-number
-->

### -Wno-coverage-invalid-line-number

Advierte cuando una función termina antes de donde comienza a causa de macros de numeración de líneas no válidas. La advertencia solo se emite con `--coverage` habilitada.

De manera predeterminada, esta advertencia está habilitada y se trata como un error. Puede utilizarse `-Wno-coverage-invalid-line-number` para deshabilitar la advertencia o `-Wno-error=coverage-invalid-line-number` para deshabilitar el error.

<!-- @opindex Wno-cpp
@opindex Wcpp
-->

### -Wno-cpp (solo C, Objective-C, C++, Objective-C++ y Fortran)

Suprime los mensajes de advertencia emitidos por las directivas `#warning`.

<!-- @opindex Wdouble-promotion
@opindex Wno-double-promotion
-->

### -Wdouble-promotion (solo C, C++, Objective-C y Objective-C++)

Emite una advertencia cuando un valor de tipo `float` se promociona implícitamente a `double`. Las CPU con una unidad de coma flotante de «precisión simple» de 32 bits implementan `float` en hardware, pero emulan `double` en software. En una máquina de este tipo, realizar cálculos utilizando valores `double` resulta mucho más costoso debido a la sobrecarga necesaria para la emulación por software.

Es fácil realizar cálculos accidentalmente con `double`, porque los literales de coma flotante son implícitamente de tipo `double`. Por ejemplo, en:

~~~c
float area(float radius)
{
   return 3.14159 * radius * radius;
}
~~~

el compilador realiza todo el cálculo con `double` porque el literal de coma flotante es un `double`.

<!-- @opindex Wduplicate-decl-specifier
@opindex Wno-duplicate-decl-specifier
-->

### -Wduplicate-decl-specifier (solo C y Objective-C)

Advierte si una declaración tiene duplicado el especificador `const`, `volatile`, `restrict` o `_Atomic`. Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wformat
@opindex Wno-format
@opindex ffreestanding
@opindex fno-freestanding
@opindex fno-builtin
@opindex Wformat=
-->

### -Wformat / -Wformat=n

Comprueba las llamadas a `printf`, `scanf`, etc., para asegurarse de que los argumentos suministrados tienen tipos apropiados para la cadena de formato especificada y de que las conversiones especificadas en la cadena de formato tienen sentido. Esto incluye las funciones estándar y otras especificadas mediante atributos de formato (véase [Common Attributes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)), de las familias `printf`, `scanf`, `strftime` y `strfmon` (una extensión de X/Open, no incluida en el estándar C), u otras familias específicas del objetivo. Las funciones que se comprueban sin que se hayan especificado atributos de formato dependen de la versión del estándar seleccionada, y tales comprobaciones de funciones sin el atributo especificado quedan deshabilitadas mediante `-ffreestanding` o `-fno-builtin`.

Los formatos se comprueban con respecto a las características de formato admitidas por GNU libc versión 2.2. Estas incluyen todas las características de ISO C90 y C99, así como características de la Single Unix Specification y algunas extensiones BSD y GNU. Otras implementaciones de bibliotecas pueden no admitir todas estas características; GCC no permite advertir sobre características que excedan las limitaciones de una biblioteca concreta. Sin embargo, si se utiliza `-Wpedantic` con `-Wformat`, se emiten advertencias sobre características de formato que no están en la versión del estándar seleccionada (pero no para formatos de `strfmon`, pues estos no están en ninguna versión del estándar C). Véase [Opciones que controlan el dialecto C](03-04-dialecto-c.md).

<!-- @table @gcctabopt
@opindex Wformat
@opindex Wformat=1
-->

#### -Wformat=1 / -Wformat

La opción `-Wformat` equivale a `-Wformat=1`, y `-Wno-format` equivale a `-Wformat=0`. Puesto que `-Wformat` comprueba también los argumentos de formato nulos para varias funciones, `-Wformat` implica asimismo `-Wnonnull`. Algunos aspectos de este nivel de comprobación de formatos pueden deshabilitarse mediante las opciones `-Wno-format-contains-nul`, `-Wno-format-diag`, `-Wno-format-extra-args` y `-Wno-format-zero-length`. `-Wformat` está habilitada por `-Wall`.

<!-- @opindex Wformat=2 -->

#### -Wformat=2

Habilita `-Wformat` más comprobaciones adicionales de formato. Actualmente equivale a `-Wformat -Wformat-nonliteral -Wformat-security -Wformat-y2k`.

<!-- @end table
@opindex Wno-format-contains-nul
@opindex Wformat-contains-nul
-->

### -Wno-format-contains-nul

Si se especifica `-Wformat`, no advierte sobre cadenas de formato que contienen bytes NUL.

<!-- @opindex Wno-format-diag
@opindex Wformat-diag
-->

### -Wno-format-diag

Si se especifica `-Wformat`, no advierte sobre cadenas de formato que no son apropiadas para los diagnósticos de GCC.

<!-- @opindex Wno-format-extra-args
@opindex Wformat-extra-args
-->

### -Wno-format-extra-args

Si se especifica `-Wformat`, no advierte sobre argumentos sobrantes de una función de formato `printf` o `scanf`. El estándar C especifica que tales argumentos se ignoran.

Cuando los argumentos no utilizados se encuentran entre argumentos utilizados que se especifican mediante indicaciones de número de operando `$`, normalmente se siguen emitiendo advertencias, ya que la implementación no podría saber qué tipo pasar a `va_arg` para omitir los argumentos no utilizados. Sin embargo, en el caso de los formatos de `scanf`, esta opción suprime la advertencia si todos los argumentos no utilizados son punteros, ya que la Single Unix Specification establece que tales argumentos no utilizados están permitidos.

<!-- @opindex Wformat-overflow
@opindex Wno-format-overflow
-->

### -Wformat-overflow / -Wformat-overflow=level

Advierte sobre llamadas a funciones de entrada/salida con formato, como `sprintf` y `vsprintf`, que podrían desbordar el búfer de destino. Cuando el número exacto de bytes escritos por una directiva de formato no puede determinarse en tiempo de compilación, se estima a partir de heurísticas que dependen del argumento *level* y de la optimización. Aunque habilitar la optimización mejorará en la mayoría de los casos la precisión de la advertencia, también puede dar lugar a falsos positivos.

<!-- @table @gcctabopt
@opindex Wformat-overflow
@opindex Wno-format-overflow
-->
