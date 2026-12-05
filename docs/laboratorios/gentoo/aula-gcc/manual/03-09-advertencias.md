# 3.9. Opciones para solicitar o suprimir advertencias

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción de la sección completa según la cola Texinfo, bloques 0021–0042; revisión pendiente. Traducción no oficial asistida por IA, pendiente de revisión humana y cotejo con el HTML oficial.
**Original:** [gcc/doc/invoke.texi, líneas 6566–11528](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/invoke.texi#L6566-L11528) · GCC 16.1.0 · blob `9207a021e64224b74d5019719c3d7e39a2663807`.
**Fuente incluida:** [gcc/doc/cppwarnopts.texi, líneas 1–87](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/cppwarnopts.texi#L1-L87) · blob `354336c5b9091ec7ddc45ac928b7ad3b0070e3bc` · Copyright © 1999–2026 Free Software Foundation, Inc.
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

Se pueden solicitarse muchas advertencias específicas mediante opciones que comienzan por `-W`, por ejemplo, `-Wunused-variable` para solicitar advertencias sobre declaraciones de variables que nunca se utilizan. Cada una de estas opciones de advertencia específicas también tiene una forma negativa que comienza por `-Wno-` para desactivar las advertencias; por ejemplo, `-Wno-unused-variable`. Este manual enumera solo una de las dos formas, la que no sea la predeterminada. Para otras opciones específicas del lenguaje, véanse también las secciones [Opciones del dialecto C++](03-05-dialecto-cpp.md) y [Opciones de los dialectos Objective-C y Objective-C++](03-06-dialectos-objc.md). Se pueden producir advertencias adicionales habilitando el analizador estático; véase [Static Analyzer Options](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Static-Analyzer-Options.html).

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

Si se desea que los diagnósticos obligatorios que son advertencias de manera predeterminada sean errores, pero no se desea habilitar también los diagnósticos de `-Wpedantic`, puede especificar `-pedantic-errors -Wno-pedantic` (o `-pedantic-errors -Wno-error=pedantic` para habilitarlos, pero solo como advertencias).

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

Téngase en cuenta que algunos indicadores de advertencia no están implícitos en `-Wall`. Algunos advierten sobre construcciones que los usuarios generalmente no consideran cuestionables, pero que en ocasiones puede convenir comprobar; otros advierten sobre construcciones que son necesarias o difíciles de evitar en algunos casos, y no existe una manera sencilla de modificar el código para suprimir la advertencia. Algunos de ellos son habilitados por `-Wextra`, pero muchos deben habilitarse individualmente.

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

Se debería reescribir el código para evitar estas advertencias si preocupa que el código generado por G++ pueda no ser compatible a nivel binario con el generado por otros compiladores.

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

#### -Wformat-overflow / -Wformat-overflow=1

El nivel *1* de `-Wformat-overflow`, habilitado por `-Wformat`, emplea un enfoque conservador que solo advierte de las llamadas que con mayor probabilidad desbordan el búfer. En este nivel se supone que los argumentos numéricos de las directivas de formato con valores desconocidos tienen el valor uno y que las cadenas de longitud desconocida están vacías. Se supone que los argumentos numéricos de los que se sabe que están limitados a un subintervalo de su tipo, o los argumentos de cadena cuya salida está limitada bien por la precisión de su directiva o bien por un conjunto finito de literales de cadena, toman el valor dentro del intervalo que da lugar al mayor número de bytes en la salida. Por ejemplo, se diagnostica la siguiente llamada a `sprintf` porque, incluso si tanto *a* como *b* son iguales a cero, el carácter NUL final (`'\0'`) que la función añade al búfer de destino se escribirá más allá de su extremo. Aumentar el tamaño del búfer en un solo byte es suficiente para evitar la advertencia, aunque puede no ser suficiente para evitar el desbordamiento.

~~~c
void f (int a, int b)
{
  char buf [13];
  sprintf (buf, "a = %i, b = %i\n", a, b);
}
~~~

#### -Wformat-overflow=2

El nivel *2* advierte también de las llamadas que podrían desbordar el búfer de destino si se proporciona un argumento de longitud o magnitud suficiente. En el nivel *2*, se supone que los argumentos numéricos desconocidos tienen el valor mínimo representable para los tipos con signo con una precisión mayor que 1, y el valor máximo representable en los demás casos. Se supone que los argumentos de cadena desconocidos cuya longitud no puede considerarse limitada por la precisión de la directiva, por un conjunto finito de literales de cadena a los que pueden evaluarse o por el array de caracteres al que pueden apuntar, tienen una longitud de 1 carácter.

En el nivel *2*, se vuelve a diagnosticar la llamada del ejemplo anterior, pero esta vez porque, si *a* es igual a un `INT_MIN` de 32 bits, la primera directiva `%i` escribirá algunos de sus dígitos más allá del extremo del búfer de destino. Para que la llamada sea segura independientemente de los valores de las dos variables, debe aumentarse el tamaño del búfer de destino hasta al menos 34 bytes. GCC incluye el tamaño mínimo del búfer en una nota informativa que sigue a la advertencia.

Una alternativa a aumentar el tamaño del búfer de destino es restringir el intervalo de valores a los que se da formato. La longitud máxima de los argumentos de cadena puede limitarse especificando la precisión en la directiva de formato. Cuando puede suponerse que los argumentos numéricos de las directivas de formato están limitados por menos que la precisión de su tipo, elegir un modificador de longitud apropiado para el especificador de formato reducirá el tamaño necesario del búfer. Por ejemplo, si puede suponerse que *a* y *b* del ejemplo anterior están dentro de la precisión del tipo `short int`, utilizar la directiva de formato `%hi` o convertir el argumento a `short` reduce el tamaño máximo necesario del búfer a 24 bytes.

~~~c
void f (int a, int b)
{
  char buf [23];
  sprintf (buf, "a = %hi, b = %i\n", a, (short)b);
}
~~~

<!-- @end table
@opindex Wno-format-zero-length
@opindex Wformat-zero-length
-->

### -Wno-format-zero-length

Si se especifica `-Wformat`, no advierte sobre formatos de longitud cero. El estándar C especifica que los formatos de longitud cero están permitidos.

<!-- @opindex Wformat-nonliteral
@opindex Wno-format-nonliteral
-->

### -Wformat-nonliteral

Si se especifica `-Wformat`, advierte también si la cadena de formato no es un literal de cadena y, por tanto, no puede comprobarse, a menos que la función de formato reciba sus argumentos de formato como un `va_list`.

<!-- @opindex Wformat-security
@opindex Wno-format-security
-->

### -Wformat-security

Si se especifica `-Wformat`, advierte también sobre usos de funciones de formato que representan posibles problemas de seguridad. En la actualidad, advierte sobre llamadas a funciones `printf` y `scanf` en las que la cadena de formato no es un literal de cadena y no hay argumentos de formato, como en `printf (foo);`. Esto puede ser un agujero de seguridad si la cadena de formato procede de una entrada no fiable y contiene `%n`. (Actualmente, esto es un subconjunto de aquello sobre lo que advierte `-Wformat-nonliteral`, pero en el futuro pueden añadirse advertencias a `-Wformat-security` que no estén incluidas en `-Wformat-nonliteral`).

<!-- @opindex Wformat-signedness
@opindex Wno-format-signedness
-->

### -Wformat-signedness

Si se especifica `-Wformat`, advierte también si la cadena de formato exige un argumento sin signo y el argumento tiene signo, y viceversa.

<!-- @opindex Wformat-truncation
@opindex Wno-format-truncation
-->

### -Wformat-truncation / -Wformat-truncation=level

Advierte sobre llamadas a funciones de entrada/salida con formato, como `snprintf` y `vsnprintf`, que podrían dar lugar al truncamiento de la salida. Cuando el número exacto de bytes escritos por una directiva de formato no puede determinarse en tiempo de compilación, se estima a partir de heurísticas que dependen del argumento *level* y de la optimización. Aunque habilitar la optimización mejorará en la mayoría de los casos la precisión de la advertencia, también puede dar lugar a falsos positivos. Salvo que se indique lo contrario, la opción utiliza la misma lógica que `-Wformat-overflow`.

<!-- @table @gcctabopt
@opindex Wformat-truncation
@opindex Wno-format-truncation
-->

#### -Wformat-truncation / -Wformat-truncation=1

El nivel *1* de `-Wformat-truncation`, habilitado por `-Wformat`, emplea un enfoque conservador que solo advierte sobre llamadas a funciones acotadas cuyo valor de retorno no se utiliza y que con mayor probabilidad darán lugar al truncamiento de la salida.

#### -Wformat-truncation=2

El nivel *2* advierte también sobre llamadas a funciones acotadas cuyo valor de retorno se utiliza y que podrían dar lugar a truncamiento si se proporciona un argumento de longitud o magnitud suficiente.

<!-- @end table
@opindex Wformat-y2k
@opindex Wno-format-y2k
-->

### -Wformat-y2k

Si se especifica `-Wformat`, advierte también sobre formatos de `strftime` que pueden producir un año de solo dos dígitos.

<!-- @opindex Wnonnull
@opindex Wno-nonnull
-->

### -Wnonnull

Advierte sobre el paso de un puntero nulo para argumentos marcados como que requieren un valor no nulo mediante el atributo de función `nonnull`.

`-Wnonnull` está incluida en `-Wall` y `-Wformat`. Puede deshabilitarse mediante la opción `-Wno-nonnull`.

<!-- @opindex Wnonnull-compare
@opindex Wno-nonnull-compare
-->

### -Wnonnull-compare

Advierte al comparar con nulo, dentro de la función, un argumento marcado con el atributo de función `nonnull`.

`-Wnonnull-compare` está incluida en `-Wall`. Puede deshabilitarse mediante la opción `-Wno-nonnull-compare`.

<!-- @opindex Wnull-dereference
@opindex Wno-null-dereference
-->

### -Wnull-dereference

Advierte si el compilador detecta rutas que desencadenan un comportamiento erróneo o indefinido debido a la desreferenciación de un puntero nulo. Esta opción solo está activa cuando está activa `-fdelete-null-pointer-checks`, que se habilita mediante las optimizaciones en la mayoría de los objetivos. La precisión de las advertencias depende de las opciones de optimización utilizadas.

<!-- @opindex Wno-musttail-local-addr
@opindex Wmusttail-local-addr
-->

### -Wno-musttail-local-addr

No advierte sobre el paso de un puntero (o, en C++, una referencia) a una variable local o etiqueta como argumento de una llamada `musttail`. Esas variables salen del ámbito antes de la instrucción de llamada en cola.

<!-- @opindex Wmaybe-musttail-local-addr
@opindex Wno-maybe-musttail-local-addr
-->

### -Wmaybe-musttail-local-addr

Advierte cuando la dirección de una variable local puede escapar a una llamada `musttail`, a menos que ya salga del ámbito antes de la llamada `musttail`.

~~~cpp
int foo (int *);

int
bar (int *x)
{
  if (x[0] == 1)
    {
      int a = 42;
      foo (&a);
      /* Without the musttail attribute this call would not
         be tail called, because address of the a variable escapes
         and the second foo call could dereference it.  With the attribute
         the local variables are assumed to go out of scope immediately
         before the tail call instruction and the compiler warns about
         this.  */
      [[gnu::musttail]] return foo (nullptr);
    }
  else
    {
      {
        int a = 42;
        foo (&a);
      }
      /* The a variable isn't already in scope, so even when it
         escaped, even without musttail attribute it would be
         undefined behavior to dereference it and the compiler could
         turn this into a tail call.  No warning is diagnosed here.  */
      [[gnu::musttail]] return foo (nullptr);
    }
}
~~~

Esta advertencia está habilitada por `-Wextra`.

<!-- @opindex Wnrvo
@opindex Wno-nrvo
-->

### -Wnrvo (solo C++ y Objective-C++)

Advierte si el compilador no elide la copia desde una variable local al valor de retorno de una función en un contexto donde [class.copy.elision] lo permite. Esta elisión se conoce comúnmente como optimización del valor de retorno con nombre (*Named Return Value Optimization*). Por ejemplo, en el ejemplo siguiente el compilador no puede elidir las copias tanto de v1 como de v2, por lo que no elide ninguna.

~~~cpp
std::vector<int> f()
{
  std::vector<int> v1, v2;
  // ...
  if (cond) return v1;
  else return v2; // warning: not eliding copy
}
~~~

<!-- @opindex Winfinite-recursion
@opindex Wno-infinite-recursion
-->

### -Winfinite-recursion

Advierte sobre llamadas infinitamente recursivas. La advertencia es eficaz en todos los niveles de optimización, pero requiere optimización para detectar recursión infinita en llamadas entre dos o más funciones. `-Winfinite-recursion` está incluida en `-Wall`.

Compárese con `-Wanalyzer-infinite-recursion`, que proporciona un diagnóstico similar, pero está implementada de manera distinta (como parte de `-fanalyzer`).

<!-- @opindex Winit-self
@opindex Wno-init-self
-->


### -Winit-self (solo C, C++, Objective-C y Objective-C++)

Advierte sobre variables no inicializadas que se inicializan consigo mismas.
Téngase en cuenta que esta opción solo puede utilizarse con la opción `-Wuninitialized`.

Por ejemplo, GCC advierte de que `i` no está inicializada en el siguiente fragmento solo cuando se ha especificado `-Winit-self`:

~~~c
int f()
{
  int i = i;
  return i;
}
~~~

Esta advertencia está habilitada por `-Wall` en C++.

<!-- @opindex Wimplicit-int
@opindex Wno-implicit-int -->

### -Wno-implicit-int (solo C y Objective-C)

Esta opción controla las advertencias cuando una declaración no especifica un tipo. Esta advertencia está habilitada de manera predeterminada como error en C99 y dialectos posteriores de C, y también por `-Wall`. El error puede rebajarse a advertencia mediante `-fpermissive` (junto con determinados otros errores), o solo para este error mediante `-Wno-error=implicit-int`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

<!-- @opindex Wimplicit-function-declaration
@opindex Wno-implicit-function-declaration -->

### -Wno-implicit-function-declaration (solo C y Objective-C)

Esta opción controla las advertencias cuando se utiliza una función antes de declararla. Esta advertencia está habilitada de manera predeterminada como error en C99 y dialectos posteriores de C, y también por `-Wall`. El error puede rebajarse a advertencia mediante `-fpermissive` (junto con determinados otros errores), o solo para este error mediante `-Wno-error=implicit-function-declaration`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

<!-- @opindex Wimplicit
@opindex Wno-implicit -->

### -Wimplicit (solo C y Objective-C)

Equivale a `-Wimplicit-int` y `-Wimplicit-function-declaration`. Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Whardened
@opindex Wno-hardened -->

### -Whardened

Advierte cuando `-fhardened` no ha habilitado una opción de su conjunto (para el que debe consultarse `-fhardened`). Por ejemplo, utilizar `-fhardened` y `-fstack-protector` al mismo tiempo en la línea de órdenes hace que `-Whardened` emita una advertencia, porque `-fstack-protector-strong` no será habilitada por `-fhardened`.

Esta advertencia está habilitada de manera predeterminada y solo tiene efecto cuando `-fhardened` está habilitada.

<!-- @opindex Wimplicit-fallthrough
@opindex Wno-implicit-fallthrough -->

### -Wimplicit-fallthrough

`-Wimplicit-fallthrough` equivale a `-Wimplicit-fallthrough=3` y `-Wno-implicit-fallthrough` equivale a `-Wimplicit-fallthrough=0`.

<!-- @opindex Wimplicit-fallthrough= -->

### -Wimplicit-fallthrough=n

Advierte cuando la ejecución de un caso de una sentencia switch continúa en el siguiente caso. Por ejemplo:

~~~c
switch (cond)
  {
  case 1:
    a = 1;
    break;
  case 2:
    a = 2;
  case 3:
    a = 3;
    break;
  }
~~~

Esta advertencia no se emite cuando la última sentencia de un caso no puede continuar en el siguiente, por ejemplo, cuando hay una sentencia return o una llamada a una función declarada con el atributo noreturn. `-Wimplicit-fallthrough=` también tiene en cuenta las sentencias de flujo de control, como las sentencias if, y solo advierte cuando procede. Por ejemplo:

~~~c
switch (cond)
  {
  case 1:
    if (i > 3) {
      bar (5);
      break;
    } else if (i < 1) {
      bar (0);
    } else
      return;
  default:
    ...
  }
~~~

Puesto que en ocasiones es deseable que un caso de switch continúe en el siguiente, GCC proporciona un atributo, `__attribute__ ((fallthrough))`, que debe utilizarse junto con una sentencia nula para suprimir la advertencia que normalmente se produciría:

~~~c
switch (cond)
  {
  case 1:
    bar (0);
    __attribute__ ((fallthrough));
  default:
    ...
  }
~~~

C++17 y C23 proporcionan una forma estándar de suprimir la advertencia `-Wimplicit-fallthrough` mediante `[[fallthrough]];` en lugar del atributo GNU. En C++11 o C++14 los usuarios pueden utilizar `[[gnu::fallthrough]];`, que es una extensión GNU. En lugar de estos atributos, también es posible añadir un comentario de continuación de caso para silenciar la advertencia. Todo el cuerpo del comentario de estilo C o C++ debe coincidir con las expresiones regulares que se enumeran a continuación. El argumento *n* de la opción especifica qué clases de comentarios se aceptan:

- `-Wimplicit-fallthrough=0` deshabilita por completo la advertencia.
- `-Wimplicit-fallthrough=1` coincide con la expresión regular `.*`; cualquier comentario se utiliza como comentario de continuación de caso.
- `-Wimplicit-fallthrough=2` coincide, sin distinguir mayúsculas de minúsculas, con la expresión regular `.*falls?[ \t-]*thr(ough|u).*`.
- `-Wimplicit-fallthrough=3` coincide, distinguiendo mayúsculas de minúsculas, con una de las expresiones regulares siguientes:

~~~text
-fallthrough
@fallthrough@
lint -fallthrough[ \t]*
[ \t.!]*(ELSE,? |INTENTIONAL(LY)? )?FALL(S | |-)?THR(OUGH|U)[ \t.!]*(-[^\n\r]*)?
[ \t.!]*(Else,? |Intentional(ly)? )?Fall((s | |-)[Tt]|t)hr(ough|u)[ \t.!]*(-[^\n\r]*)?
[ \t.!]*([Ee]lse,? |[Ii]ntentional(ly)? )?fall(s | |-)?thr(ough|u)[ \t.!]*(-[^\n\r]*)?
~~~

- `-Wimplicit-fallthrough=4` coincide, distinguiendo mayúsculas de minúsculas, con una de las expresiones regulares siguientes:

~~~text
-fallthrough
@fallthrough@
lint -fallthrough[ \t]*
[ \t]*FALLTHR(OUGH|U)[ \t]*
~~~

- `-Wimplicit-fallthrough=5` no reconoce ningún comentario como comentario de continuación de caso; solo los atributos deshabilitan la advertencia.

Después del comentario, tras espacios en blanco opcionales y otros comentarios, deben aparecer las palabras clave `case` o `default`, o una etiqueta del usuario que preceda a alguna etiqueta `case` o `default`.

~~~c
switch (cond)
  {
  case 1:
    bar (0);
    /* FALLTHRU */
  default:
    ...
  }
~~~

La advertencia `-Wimplicit-fallthrough=3` está habilitada por `-Wextra`.

<!-- @opindex Wif-not-aligned
@opindex Wno-if-not-aligned -->

### -Wno-if-not-aligned (solo C, C++, Objective-C y Objective-C++)

Controla si deben emitirse las advertencias provocadas por el atributo `warn_if_not_aligned`. Estas advertencias están habilitadas de manera predeterminada.

<!-- @opindex Wignored-qualifiers
@opindex Wno-ignored-qualifiers -->

### -Wignored-qualifiers (solo C y C++)

Advierte si el tipo de retorno de una función tiene un calificador de tipo como `const`. Para ISO C, dicho calificador de tipo no tiene efecto, ya que el valor devuelto por una función no es un lvalue. Para C++, la advertencia solo se emite para tipos escalares o `void`. ISO C prohíbe tipos de retorno `void` calificados en las definiciones de funciones, por lo que estos tipos de retorno siempre reciben una advertencia, incluso sin esta opción.

Esta advertencia también está habilitada por `-Wextra`.

<!-- @opindex Wignored-attributes
@opindex Wno-ignored-attributes -->

### -Wno-ignored-attributes (solo C y C++)

Esta opción controla las advertencias cuando se ignora un atributo. Es distinta de la opción `-Wattributes` porque advierte siempre que el compilador decide descartar un atributo, no cuando el atributo es desconocido, se utiliza en un lugar incorrecto, etc. Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wmain
@opindex Wno-main -->

### -Wmain

Advierte si el tipo de `main` resulta sospechoso. `main` debe ser una función con enlace externo, que devuelve int y recibe cero, dos o tres argumentos de los tipos apropiados. Esta advertencia está habilitada de manera predeterminada en C++ y también se habilita mediante `-Wall` o `-Wpedantic`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

<!-- @opindex Wmisleading-indentation
@opindex Wno-misleading-indentation -->

### -Wmisleading-indentation (solo C y C++)

Advierte cuando el sangrado del código no refleja la estructura de los bloques. En concreto, se emite una advertencia para cláusulas `if`, `else`, `while` y `for` con una sentencia controlada que no utiliza llaves, seguida de una sentencia no controlada con el mismo sangrado.

En el ejemplo siguiente, la llamada a «bar» tiene un sangrado engañoso, como si estuviera controlada por la condición «if».

~~~c
  if (some_condition ())
    foo ();
    bar ();  /* Gotcha: this is not guarded by the "if".  */
~~~

Cuando se mezclan tabuladores y espacios, la advertencia utiliza la opción `-ftabstop=` para determinar si las sentencias están alineadas (el valor predeterminado es 8).

La advertencia no se emite para código que contiene lógica del preprocesador de varias líneas, como en el ejemplo siguiente.

~~~c
  if (flagA)
    foo (0);
#if SOME_CONDITION_THAT_DOES_NOT_HOLD
  if (flagB)
#endif
    foo (1);
~~~

La advertencia no se emite después de una directiva `#line`, pues normalmente indica código generado automáticamente y no pueden hacerse suposiciones acerca de la disposición del archivo al que se refiere la directiva.

Esta advertencia está habilitada por `-Wall` en C y C++.

<!-- @opindex Wmissing-attributes
@opindex Wno-missing-attributes -->


### -Wmissing-attributes

Advierte cuando en la declaración de una función falta uno o más atributos con los que está declarada una función relacionada y cuya ausencia puede afectar negativamente a la corrección o a la eficiencia del código generado. Por ejemplo, la advertencia se emite para declaraciones de alias que utilizan atributos para especificar requisitos menos restrictivos que los de sus destinos. Esto normalmente representa una oportunidad potencial de optimización. Por el contrario, la opción `-Wattribute-alias=2` controla las advertencias emitidas cuando el alias es más restrictivo que el destino, lo que podría dar lugar a una generación incorrecta de código.
Entre los atributos considerados se incluyen `alloc_align`, `alloc_size`, `cold`, `const`, `hot`, `leaf`, `malloc`, `nonnull`, `noreturn`, `nothrow`, `pure`, `returns_nonnull` y `returns_twice`.

En C++, la advertencia se emite cuando una especialización explícita de una plantilla primaria declarada con el atributo `alloc_align`, `alloc_size`, `assume_aligned`, `format`, `format_arg`, `malloc` o `nonnull` se declara sin él. Los atributos `deprecated`, `error` y `warning` suprimen la advertencia.
(Véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

Se puede utilizar el atributo `copy` para aplicar a una declaración el mismo conjunto de atributos que tiene otra declaración, sin enumerar explícitamente los atributos. Este atributo puede aplicarse a declaraciones de funciones, variables o tipos. Véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html).

`-Wmissing-attributes` está habilitada por `-Wall`.

Por ejemplo, puesto que la declaración de la plantilla primaria de función que aparece a continuación utiliza tanto el atributo `malloc` como `alloc_size`, se emite un diagnóstico para la declaración de la especialización explícita de la plantilla porque le falta uno de los atributos.

~~~cpp
template <class T>
T* __attribute__ ((malloc, alloc_size (1)))
allocate (size_t);

template <>
void* __attribute__ ((malloc))   // missing alloc_size
allocate<void> (size_t);
~~~

<!-- @opindex Wmissing-braces
@opindex Wno-missing-braces -->

### -Wmissing-braces

Advierte si un inicializador de un agregado o de una unión no está completamente delimitado por llaves. En el siguiente ejemplo, el inicializador de `a` no está completamente delimitado por llaves, pero el de `b` sí lo está.

~~~c
int a[2][2] = { 0, 1, 2, 3 };
int b[2][2] = { { 0, 1 }, { 2, 3 } };
~~~

Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wmissing-include-dirs
@opindex Wno-missing-include-dirs -->

### -Wmissing-include-dirs (solo C, C++, Objective-C, Objective-C++ y Fortran)

Advierte si no existe un directorio de inclusión proporcionado por el usuario. Esta opción está deshabilitada de manera predeterminada para C, C++, Objective-C y Objective-C++. Para Fortran está parcialmente habilitada de manera predeterminada, pues solo advierte para -I y -J.

<!-- @opindex Wmissing-profile
@opindex Wno-missing-profile -->

### -Wno-missing-profile

Esta opción controla las advertencias cuando faltan perfiles de realimentación al utilizar la opción `-fprofile-use`.
Esta opción diagnostica aquellos casos en los que se añade una función nueva o un archivo nuevo entre la compilación con `-fprofile-generate` y la compilación con `-fprofile-use`, sin regenerar los perfiles.
En estos casos, los archivos de datos de realimentación del perfil no contienen información de realimentación del perfil para la función o el archivo recién añadido, respectivamente. Asimismo, cuando se eliminan archivos de datos de recuento del perfil (.gcda), GCC no puede utilizar ninguna información de realimentación del perfil. En todos estos casos se emiten advertencias para informarle de que corresponde realizar una etapa de generación de perfiles.
Ignorar la advertencia puede dar lugar a código deficientemente optimizado.
Se puede utilizar `-Wno-missing-profile` para deshabilitar la advertencia, pero no se recomienda y solo debería hacerse cuando esté justificada la inexistencia de datos de perfil.

<!-- @opindex Wmismatched-dealloc
@opindex Wno-mismatched-dealloc -->

### -Wmismatched-dealloc

Advierte de llamadas a funciones de desasignación con argumentos de tipo puntero devueltos por funciones de asignación para las que las primeras no son desasignadoras adecuadas. Es posible asociar un par de funciones como asignadora y desasignadora correspondientes mediante el atributo `malloc`. Salvo que se deshabilite mediante la opción `-fno-builtin`, las funciones estándar `calloc`, `malloc`, `realloc` y `free`, así como las formas correspondientes de C++ `operator new` y `operator delete`, se asocian implícitamente como asignadoras y desasignadoras correspondientes. En el siguiente ejemplo, `mydealloc` es la función desasignadora de los punteros devueltos por `myalloc`.

~~~c
void mydealloc (void*);

__attribute__ ((malloc (mydealloc, 1))) void*
myalloc (size_t);

void f (void)
{
  void *p = myalloc (32);
  // ...use p...
  free (p);   // warning: not a matching deallocator for myalloc
  mydealloc (p);   // ok
}
~~~

En C++, la opción relacionada `-Wmismatched-new-delete` diagnostica las discordancias que implican a `operator new` o `operator delete`.

La opción `-Wmismatched-dealloc` está incluida en `-Wall`.

<!-- @opindex Wmultistatement-macros
@opindex Wno-multistatement-macros -->

### -Wmultistatement-macros

Advierte sobre macros inseguras de varias sentencias que parecen estar controladas por una cláusula como `if`, `else`, `for`, `switch` o `while`, en las que, tras expandirse la macro, en realidad solo está controlada la primera sentencia.

Por ejemplo:

~~~c
#define DOIT x++; y++
if (c)
  DOIT;
~~~

incrementará `y` incondicionalmente, no solo cuando se cumpla `c`.
Esto normalmente se puede corregir envolviendo la macro en un bucle do-while:

~~~c
#define DOIT do { x++; y++; } while (0)
if (c)
  DOIT;
~~~

Esta advertencia está habilitada por `-Wall` en C y C++.

<!-- @opindex Wparentheses
@opindex Wno-parentheses -->

### -Wparentheses

Advierte si se omiten los paréntesis en determinados contextos, como cuando hay una asignación en un contexto en el que se espera un valor de verdad, o cuando se anidan operadores cuya precedencia se confunde a menudo.

También advierte si aparece una comparación como `x<=y<=z`; esto equivale a `(x<=y ? 1 : 0) <= z`, que tiene una interpretación distinta de la notación matemática ordinaria.

También advierte sobre usos peligrosos de la extensión GNU de `?:` con omisión del operando intermedio. Cuando la condición del operador `?:` es una expresión booleana, el valor omitido es siempre 1. A menudo los programadores esperan que sea, en cambio, un valor calculado dentro de la expresión condicional.

Para C++, esto también advierte sobre algunos casos de paréntesis innecesarios en declaraciones, que pueden indicar un intento de llamar a una función en lugar de realizar una declaración:

~~~cpp
{
  // Declares a local variable called mymutex.
  std::unique_lock<std::mutex> (mymutex);
  // User meant std::unique_lock<std::mutex> lock (mymutex);
}
~~~

Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wself-move
@opindex Wno-self-move -->

### -Wno-self-move (solo C++ y Objective-C++)

Esta advertencia se emite cuando un valor se mueve a sí mismo con `std::move`.
Tal `std::move` normalmente no tiene efecto.

~~~cpp
struct T {
...
};
void fn()
{
  T t;
  ...
  t = std::move (t);
}
~~~

Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wsequence-point
@opindex Wno-sequence-point -->

### -Wsequence-point

Advierte sobre código que puede tener una semántica indefinida debido a infracciones de las reglas de los puntos de secuencia de los estándares de C y C++.

Los estándares de C y C++ definen el orden en que se evalúan las expresiones de un programa C/C++ en términos de *puntos de secuencia*, que representan un orden parcial entre la ejecución de partes del programa: las que se ejecutan antes del punto de secuencia y las que se ejecutan después de él. Estos puntos se producen después de la evaluación de una expresión completa (una que no forma parte de una expresión mayor), después de la evaluación del primer operando de un operador `&&`, `||`, `? :` o `,` (coma), antes de llamar a una función (pero después de evaluar sus argumentos y la expresión que designa la función llamada), y en determinados otros lugares.
Salvo lo expresado por las reglas de los puntos de secuencia, el orden de evaluación de las subexpresiones de una expresión no está especificado. Todas estas reglas describen únicamente un orden parcial y no un orden total, ya que, por ejemplo, si se llama a dos funciones dentro de una expresión sin un punto de secuencia entre ellas, no se especifica el orden en que se llama a las funciones. Sin embargo, el comité de estándares ha determinado que las llamadas a funciones no se solapan.

No se especifica en qué momento entre los puntos de secuencia surten efecto las modificaciones de los valores de los objetos. Los programas cuyo comportamiento depende de esto tienen un comportamiento indefinido; los estándares de C y C++ especifican que «entre el punto de secuencia anterior y el siguiente, el valor almacenado de un objeto debe modificarse como máximo una vez mediante la evaluación de una expresión. Además, el valor anterior solo debe leerse para determinar el valor que se va a almacenar». Si un programa incumple estas reglas, los resultados en cualquier implementación concreta son totalmente impredecibles.

Ejemplos de código con comportamiento indefinido son `a = a++;`, `a[n] = b[n++]` y `a[i++] = i;`. Algunos casos más complicados no son diagnosticados por esta opción, y esta puede producir ocasionalmente un resultado falso positivo, pero en general se ha comprobado que es bastante eficaz para detectar esta clase de problema en los programas.

El estándar C++17 definirá el orden de evaluación de los operandos en más casos: en particular, requiere que el lado derecho de una asignación se evalúe antes que el izquierdo, de modo que los ejemplos anteriores ya no son indefinidos. Pero esta opción seguirá advirtiendo sobre ellos para ayudar a evitar la escritura de código que es indefinido en C y en revisiones anteriores de C++.


La redacción del estándar es confusa, por lo que existe cierto debate acerca del significado preciso de las reglas de los puntos de secuencia en casos sutiles. En la página de lecturas de GCC, en <https://gcc.gnu.org/readings.html>, pueden encontrarse enlaces a debates sobre el problema, incluidas propuestas de definiciones formales.

Esta advertencia está habilitada por `-Wall` para C y C++.

<!-- @opindex Wno-return-local-addr
@opindex Wreturn-local-addr -->

### -Wno-return-local-addr

No advierte cuando se devuelve un puntero (o, en C++, una referencia) a una variable que sale del ámbito después de que la función retorna.

<!-- @opindex Wreturn-mismatch
@opindex Wno-return-mismatch -->

### -Wreturn-mismatch

Advierte sobre sentencias return sin expresión en funciones que no devuelven `void`. También advierte sobre una sentencia `return` con una expresión en una función cuyo tipo de retorno es `void`, salvo que el tipo de la expresión también sea `void`. Como extensión GNU, este último caso se acepta sin advertencia a menos que se utilice `-Wpedantic`.

Intentar utilizar el valor de retorno de una función no `void` distinta de `main` cuya ejecución alcanza el final al llegar a la llave de cierre que termina la función constituye un comportamiento indefinido.

Esta advertencia es específica de C y está habilitada de manera predeterminada. En C99 y dialectos posteriores del lenguaje se trata como un error. Puede rebajarse a advertencia mediante `-fpermissive` (junto con otras advertencias) o, solo para esta advertencia, mediante `-Wno-error=return-mismatch`.

<!-- @opindex Wreturn-type
@opindex Wno-return-type -->

### -Wreturn-type

Advierte siempre que se define una función con un tipo de retorno que es `int` de manera predeterminada (a menos que esté activa `-Wimplicit-int`, que tiene prioridad). También advierte si la ejecución puede llegar al final del cuerpo de la función o si esta no contiene ninguna sentencia return.

Intentar utilizar el valor de retorno de una función no `void` distinta de `main` cuya ejecución alcanza el final al llegar a la llave de cierre que termina la función constituye un comportamiento indefinido.

A diferencia de C, en C++ llegar al final de una función no `void` distinta de `main` da lugar a un comportamiento indefinido incluso cuando no se utiliza el valor de la función.

Esta advertencia está habilitada de manera predeterminada en C++ y, en los demás casos, mediante `-Wall`.

<!-- @opindex Wshift-count-negative
@opindex Wno-shift-count-negative -->

### -Wno-shift-count-negative

Controla las advertencias cuando el número de posiciones de un desplazamiento es negativo.
Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wshift-count-overflow
@opindex Wno-shift-count-overflow -->

### -Wno-shift-count-overflow

Controla las advertencias cuando el número de posiciones de un desplazamiento es mayor o igual que la anchura en bits del tipo. Esta advertencia está habilitada de manera predeterminada.

<!-- @opindex Wshift-negative-value
@opindex Wno-shift-negative-value -->

### -Wshift-negative-value

Advierte si se desplaza a la izquierda un valor negativo. Esta advertencia está habilitada por `-Wextra` en los modos C99 (y posteriores) y C++11 a C++17.

<!-- @opindex Wshift-overflow
@opindex Wno-shift-overflow -->

### -Wno-shift-overflow / -Wshift-overflow=n

Estas opciones controlan las advertencias sobre desbordamientos de desplazamiento a la izquierda.

#### -Wshift-overflow=1

Este es el nivel de advertencia de `-Wshift-overflow` y está habilitado de manera predeterminada en los modos C99 y C++11 (y posteriores). Este nivel de advertencia no advierte cuando se desplaza 1 a la izquierda hasta el bit de signo. (Sin embargo, en C, dicho desbordamiento se sigue rechazando en contextos en los que se requiere una expresión constante entera). No se emite ninguna advertencia en el modo C++20 (y posteriores), ya que los desplazamientos a la izquierda de valores con signo siempre producen un resultado con ajuste modular (*wrap*).

#### -Wshift-overflow=2

Este nivel de advertencia también advierte sobre el desplazamiento de 1 a la izquierda hasta el bit de signo, a menos que esté activo el modo C++14 (o posterior).

<!-- @opindex Wswitch
@opindex Wno-switch -->

### -Wswitch

Advierte siempre que una sentencia `switch` tiene un índice de tipo enumerado y carece de un `case` para uno o más de los códigos con nombre de esa enumeración. (La presencia de una etiqueta `default` impide esta advertencia). Las etiquetas `case` que no corresponden a enumeradores también provocan advertencias cuando se utiliza esta opción, a menos que la enumeración esté marcada con el atributo `flag_enum`.
Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wswitch-default
@opindex Wno-switch-default -->

### -Wswitch-default

Advierte siempre que una sentencia `switch` no tiene un caso `default`.

<!-- @opindex Wswitch-enum
@opindex Wno-switch-enum -->

### -Wswitch-enum

Advierte siempre que una sentencia `switch` tiene un índice de tipo enumerado y carece de un `case` para uno o más de los códigos con nombre de esa enumeración. Las etiquetas `case` que no corresponden a enumeradores también provocan advertencias cuando se utiliza esta opción, a menos que la enumeración esté marcada con el atributo `flag_enum`. La única diferencia entre `-Wswitch` y esta opción es que esta opción emite una advertencia sobre un código omitido de la enumeración incluso si existe una etiqueta `default`.

<!-- @opindex Wswitch-bool
@opindex Wno-switch-bool -->

### -Wno-switch-bool

No advierte cuando una sentencia `switch` tiene un índice de tipo booleano y los valores de los casos están fuera del intervalo de un tipo booleano.
Es posible suprimir esta advertencia convirtiendo explícitamente la expresión de control a un tipo distinto de `bool`. Por ejemplo:

~~~c
switch ((int) (a == 4))
  {
  ...
  }
~~~

Esta advertencia está habilitada de manera predeterminada para los programas C y C++.

<!-- @opindex Wswitch-outside-range
@opindex Wno-switch-outside-range -->

### -Wno-switch-outside-range

Esta opción controla las advertencias cuando un caso de `switch` tiene un valor que está fuera del intervalo de su tipo respectivo. Esta advertencia está habilitada de manera predeterminada para los programas C y C++.

<!-- @opindex Wswitch-unreachable
@opindex Wno-switch-unreachable -->

### -Wno-switch-unreachable

No advierte cuando una sentencia `switch` contiene sentencias entre la expresión de control y la primera etiqueta de caso, que nunca se ejecutarán. Por ejemplo:

~~~c
switch (cond)
  {
   i = 15;
  ...
   case 5:
  ...
  }
~~~

`-Wswitch-unreachable` no advierte si la sentencia entre la expresión de control y la primera etiqueta de caso es únicamente una declaración:

~~~c
switch (cond)
  {
   int i;
  ...
   case 5:
   i = 5;
  ...
  }
~~~

Esta advertencia está habilitada de manera predeterminada para los programas C y C++.

<!-- @opindex Wsync-nand
@opindex Wno-sync-nand -->

### -Wsync-nand (solo C y C++)

Advierte cuando se utilizan las funciones incorporadas `__sync_fetch_and_nand` y `__sync_nand_and_fetch`. Estas funciones cambiaron de semántica en GCC 4.4.

<!-- @opindex Wtrivial-auto-var-init
@opindex Wno-trivial-auto-var-init -->

### -Wtrivial-auto-var-init

Advierte cuando `-ftrivial-auto-var-init` no puede inicializar la variable automática. Una situación habitual es una variable automática que se declara entre la expresión de control y la primera etiqueta de caso de una sentencia `switch`.

<!-- @opindex Wunused-but-set-parameter
@opindex Wno-unused-but-set-parameter -->

### -Wunused-but-set-parameter

`-Wunused-but-set-parameter` equivale a `-Wunused-but-set-parameter=3` y `-Wno-unused-but-set-parameter` equivale a `-Wunused-but-set-parameter=0`.

<!-- @opindex Wunused-but-set-parameter= -->

### -Wunused-but-set-parameter=n

Advierte siempre que se asigna un valor a un parámetro de función, pero por lo demás no se utiliza (aparte de su declaración).

Para suprimir esta advertencia, utilícese el atributo `unused` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

`-Wunused-but-set-parameter=0` deshabilita la advertencia.
Con `-Wunused-but-set-parameter=1` todos los usos, excepto la inicialización y el lado izquierdo de una asignación cuyo resultado no se utiliza posteriormente, deshabilitan la advertencia.
Con `-Wunused-but-set-parameter=2`, adicionalmente, los usos del parámetro en los operadores `++` y `--` no cuentan como usos.
Y, finalmente, con `-Wunused-but-set-parameter=3`, adicionalmente, los usos en *parm* `@=` *rhs* fuera de *rhs* no cuentan como usos. Véase la opción `-Wunused-but-set-variable=n` para consultar ejemplos.

Esta advertencia `-Wunused-but-set-parameter=3` también está habilitada por `-Wunused` junto con `-Wextra`.

<!-- @opindex Wunused-but-set-variable
@opindex Wno-unused-but-set-variable -->

### -Wunused-but-set-variable

`-Wunused-but-set-variable` equivale a `-Wunused-but-set-variable=3` y `-Wno-unused-but-set-variable` equivale a `-Wunused-but-set-variable=0`.

<!-- @opindex Wunused-but-set-variable= -->


### -Wunused-but-set-variable=n

Advierte siempre que se asigna un valor a una variable local, pero por lo demás no se utiliza (aparte de su declaración).
Esta advertencia `-Wunused-but-set-variable=3` está habilitada por `-Wall`.

Para suprimir esta advertencia, utilícese el atributo `unused` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

`-Wunused-but-set-variable=0` deshabilita la advertencia.
Con `-Wunused-but-set-variable=1` todos los usos, excepto la inicialización y el lado izquierdo de una asignación cuyo resultado no se utiliza posteriormente, deshabilitan la advertencia.
Con `-Wunused-but-set-variable=2`, adicionalmente, los usos de la variable en los operadores `++` y `--` no cuentan como usos.
Y, finalmente, con `-Wunused-but-set-variable=3`, adicionalmente, los usos en *parm* `@=` *rhs* fuera de *rhs* no cuentan como usos.

Esta advertencia `-Wunused-but-set-variable=3` también está habilitada por `-Wunused`, que está habilitada por `-Wall`.

~~~c
void foo (void)
{
  int a = 1; // -Wunused-variable warning
  int b = 0; // Warning for n >= 1
  b = 1; b = 2;
  int c = 0; // Warning for n >= 2
  ++c; c--; --c; c++;
  int d = 0; // Warning for n >= 3
  d += 4;
  int e = 0; // No warning, cast to void
  (void) e;
  int f = 0; // No warning, f used
  int g = f = 5;
  (void) g;
  int h = 0; // No warning, preincrement used
  int i = ++h;
  (void) i;
  int j = 0; // No warning, postdecrement used
  int k = j--;
  (void) k;
  int l = 0; // No warning, l used
  int m = l |= 2;
  (void) m;
}
~~~

<!-- @opindex Wunused-function
@opindex Wno-unused-function -->

### -Wunused-function

Advierte siempre que una función estática se declara pero no se define, o que no se utiliza una función estática no inline.
Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wunused-label
@opindex Wno-unused-label -->

### -Wunused-label

Advierte siempre que una etiqueta se declara pero no se utiliza.
Esta advertencia está habilitada por `-Wall`.

Para suprimir esta advertencia, utilícese el atributo `unused` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

<!-- @opindex Wunused-local-typedefs
@opindex Wno-unused-local-typedefs -->

### -Wunused-local-typedefs (solo C, Objective-C, C++ y Objective-C++)

Advierte cuando no se utiliza un typedef definido localmente en una función.
Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wunused-parameter
@opindex Wno-unused-parameter -->

### -Wunused-parameter

Advierte siempre que un parámetro de función no se utiliza aparte de su declaración.
Esta opción no está habilitada por `-Wunused` a menos que también se especifique `-Wextra`.

Para suprimir esta advertencia, utilícese el atributo `unused` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

<!-- @opindex Wunused-result
@opindex Wno-unused-result -->

### -Wno-unused-result

No advierte si quien llama a una función marcada con el atributo `warn_unused_result` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)) no utiliza su valor de retorno. El valor predeterminado es `-Wunused-result`.

<!-- @opindex Wunused-variable
@opindex Wno-unused-variable -->

### -Wunused-variable

Advierte siempre que una variable local o estática no se utiliza aparte de su declaración. Esta opción implica `-Wunused-const-variable=1` para C, pero no para C++. Esta advertencia está habilitada por `-Wall`.

Para suprimir esta advertencia, utilícese el atributo `unused` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

<!-- @opindex Wunused-const-variable
@opindex Wno-unused-const-variable -->

### -Wunused-const-variable / -Wunused-const-variable=n

Advierte siempre que una variable estática constante no se utiliza aparte de su declaración.

Para suprimir esta advertencia, utilícese el atributo `unused` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

#### -Wunused-const-variable=1

Advierte sobre variables const estáticas no utilizadas definidas en la unidad de compilación principal, pero no sobre variables const estáticas declaradas en ninguna de las cabeceras incluidas.

`-Wunused-const-variable=1` está habilitada por `-Wunused-variable` o `-Wunused` para C, pero no para C++. En C esto declara almacenamiento de variables, pero en C++ esto no es un error, puesto que las variables const ocupan el lugar de las directivas `#define`.

#### -Wunused-const-variable=2

Este nivel de advertencia también advierte sobre variables estáticas constantes no utilizadas en cabeceras (excluidas las cabeceras del sistema). Equivale a la forma corta `-Wunused-const-variable`. Este nivel debe solicitarse explícitamente tanto en C como en C++, porque podría resultar difícil limpiar todas las cabeceras incluidas.

<!-- @opindex Wunused-value
@opindex Wno-unused-value -->

### -Wunused-value

Advierte siempre que una sentencia calcula un resultado que explícitamente no se utiliza. Para suprimir esta advertencia, convierta explícitamente la expresión no utilizada a `void`. Esto incluye una sentencia de expresión o el lado izquierdo de una expresión con coma que no contiene efectos secundarios. Por ejemplo, una expresión como `x[i,j]` provoca una advertencia, mientras que `x[(void)i,j]` no lo hace.

Esta advertencia está habilitada por `-Wall`.

<!-- @opindex Wunused
@opindex Wno-unused -->

### -Wunused

Combina todas las opciones `-Wunused` anteriores, excepto aquellas para las que se documenta que deben especificarse explícitamente.

Para obtener una advertencia sobre un parámetro de función no utilizado, debe especificar `-Wextra -Wunused` (téngase en cuenta que `-Wall` implica `-Wunused`), o especificar por separado `-Wunused-parameter` y/o `-Wunused-but-set-parameter`.

`-Wunused` solo habilita `-Wunused-const-variable=1`, no `-Wunused-const-variable`, y únicamente para C, no para C++.

<!-- @opindex Wuse-after-free
@opindex Wno-use-after-free -->

### -Wuse-after-free / -Wuse-after-free=n (solo C, Objective-C, C++ y Objective-C++)

Advierte sobre usos de punteros a objetos asignados dinámicamente que han quedado indeterminados debido a una llamada a una función de desasignación.
La advertencia está habilitada en todos los niveles de optimización, pero puede producir resultados diferentes con optimización que sin ella.

#### -Wuse-after-free=1

En el nivel 1, la advertencia intenta diagnosticar únicamente usos incondicionales de punteros que han quedado indeterminados por una llamada de desasignación o una llamada a `realloc` que ha tenido éxito, independientemente de si la llamada ha producido o no una reasignación efectiva de memoria. Esto incluye tanto las llamadas dobles a `free` como los usos en expresiones aritméticas y relacionales. Aunque son indefinidos, los usos de punteros indeterminados en expresiones de igualdad (o desigualdad) no se diagnostican en este nivel.

#### -Wuse-after-free=2

En el nivel 2, además de los usos incondicionales, la advertencia también diagnostica usos condicionales de punteros que han quedado indeterminados por una llamada de desasignación.
Al igual que en el nivel 2, no se diagnostican los usos en expresiones de igualdad (o desigualdad). Por ejemplo, la segunda llamada a `free` de la siguiente función se diagnostica en este nivel:

~~~c
struct A { int refcount; void *data; };

void release (struct A *p)
{
  int refcount = --p->refcount;
  free (p);
  if (refcount == 0)
    free (p->data);   // warning: p may be used after free
}
~~~

#### -Wuse-after-free=3

En el nivel 3, la advertencia también diagnostica usos de punteros indeterminados en expresiones de igualdad. Todos los usos de punteros indeterminados son indefinidos, pero a veces aparecen pruebas de igualdad después de llamadas a `realloc` como intento de determinar si la llamada ha provocado la reubicación del objeto en una dirección diferente. Se diagnostican en un nivel separado para facilitar la transición gradual de código heredado hacia alternativas seguras. Por ejemplo, la prueba de igualdad de la función siguiente se diagnostica en este nivel:

~~~c
void adjust_pointers (int**, int);

void grow (int **p, int n)
{
  int **q = (int**)realloc (p, n *= 2);
  if (q == p)
    return;
  adjust_pointers ((int**)q, n);
}
~~~

Para evitar la advertencia en este nivel, almacene desplazamientos dentro de la memoria asignada en lugar de punteros. Este enfoque elimina la necesidad de ajustar los punteros almacenados después de una reasignación.

`-Wuse-after-free=2` está incluida en `-Wall`.

<!-- @opindex Wuseless-cast
@opindex Wno-useless-cast -->

### -Wuseless-cast (solo C, Objective-C, C++ y Objective-C++)

Advierte cuando una expresión se convierte explícitamente a su propio tipo. Esta advertencia no se produce cuando un objeto de clase se convierte a un tipo que no es de referencia, ya que esa es una forma de crear un objeto temporal:

~~~cpp
struct S { };
void g (S&&);
void f (S&& arg)
{
  g (S(arg)); // make arg prvalue so that it can bind to S&&
}
~~~

<!-- @opindex Wuninitialized
@opindex Wno-uninitialized -->

### -Wuninitialized

Advierte si un objeto con duración de almacenamiento automática o asignada se utiliza sin haber sido inicializado. En C++, también advierte si aparece una referencia no estática o un miembro `const` no estático en una clase sin constructores.

Además, esta advertencia también diagnostica el paso de un puntero (o, en C++, de una referencia) a un objeto no inicializado como argumento calificado con `const` de una función incorporada de la que se sabe que lee el objeto. (Para las funciones ordinarias se emite `-Wmaybe-uninitialized`).

Si se desea que se advierta sobre código que utiliza el valor no inicializado de una variable en su propio inicializador, utilícese la opción `-Winit-self`.

Estas advertencias se producen tanto para elementos individuales no inicializados de variables de tipo estructura, unión o array como para variables que no están inicializadas en su conjunto. No se producen para variables o elementos declarados `volatile`. Debido a que estas advertencias dependen de la optimización, las variables o elementos concretos para los que hay advertencias dependen de las opciones precisas de optimización y de la versión de GCC utilizada.

Téngase en cuenta que puede no haber una advertencia sobre una variable que se utiliza únicamente para calcular un valor que a su vez nunca se utiliza, porque dichos cálculos pueden eliminarse mediante el análisis del flujo de datos antes de que se impriman las advertencias.

En C++, esta advertencia también advierte sobre el uso de objetos no inicializados en listas de inicialización de miembros. Por ejemplo, GCC advierte de que `b` está sin inicializar en el siguiente fragmento:

~~~cpp
struct A {
  int a;
  int b;
  A() : a(b) { }
};
~~~

<!-- @opindex Winvalid-memory-model
@opindex Wno-invalid-memory-model -->

<!-- Marcas de índice del bloque 0029
@opindex Wmaybe-uninitialized
@opindex Wno-maybe-uninitialized
@cindex @code{longjmp} warnings
@opindex Wunknown-pragmas
@opindex Wno-unknown-pragmas
@cindex warning for unknown pragmas
@cindex unknown pragmas, warning
@cindex pragmas, warning of unknown
@opindex Wno-pragmas
@opindex Wpragmas
@opindex Wno-pragma-once-outside-header
@opindex Wpragma-once-outside-header
@opindex Wno-prio-ctor-dtor
@opindex Wprio-ctor-dtor
@opindex Wstrict-aliasing
@opindex Wno-strict-aliasing
@opindex Wstrict-overflow
@opindex Wno-strict-overflow
@opindex Wstring-compare
@opindex Wno-string-compare
@opindex Wstringop-overflow
@opindex Wno-stringop-overflow
-->

### -Wno-invalid-memory-model

Esta opción controla las advertencias sobre invocaciones de las [funciones incorporadas __atomic](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/_005f_005fatomic-Builtins.html), las [funciones incorporadas __sync](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/_005f_005fsync-Builtins.html) y las funciones atómicas genéricas de C11 con un argumento de consistencia de memoria que es inválido para la operación o está fuera del intervalo de valores de la enumeración `memory_order`. Por ejemplo, dado que las funciones incorporadas `__atomic_store` y `__atomic_store_n` solo están definidas para los órdenes de memoria relajado, de liberación y secuencialmente consistente, se diagnostica el código siguiente:

~~~c
void store (int *i)
{
  __atomic_store_n (i, 0, memory_order_consume);
}
~~~

`-Winvalid-memory-model` está habilitada de manera predeterminada.

### -Wmaybe-uninitialized

Para un objeto con duración de almacenamiento automática o asignada, si existe una ruta desde la entrada de la función hasta un uso del objeto en la que este está inicializado, pero existen otras rutas en las que no está inicializado, el compilador emite una advertencia si no puede demostrar que las rutas sin inicialización no se ejecutan en tiempo de ejecución.

Además, esta advertencia también diagnostica el paso de un puntero (o, en C++, una referencia) a un objeto no inicializado como argumento de función calificado con `const`. (Se emite `-Wuninitialized` para las funciones incorporadas de las que se sabe que leen el objeto). Anotar la función con el atributo `access (none)` indica que el argumento no se utiliza para acceder al objeto y evita la advertencia (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).

Estas advertencias solo son posibles en compilaciones con optimización, porque de lo contrario GCC no realiza un seguimiento del estado de las variables. Por otra parte, se sabe que `-Wmaybe-uninitialized` no advierte en muchas situaciones (falsos negativos), debido a optimizaciones que aprovechan el carácter indefinido de los usos sin inicializar, como la propagación de constantes.

Estas advertencias se hacen opcionales porque GCC puede no ser capaz de determinar cuándo el código es correcto a pesar de que parezca contener un error. He aquí un ejemplo de cómo puede ocurrir esto:

~~~c
{
  int x;
  switch (y)
    {
    case 1: x = 1;
      break;
    case 2: x = 4;
      break;
    case 3: x = 5;
    }
  foo (x);
}
~~~

Si el valor de `y` es siempre 1, 2 o 3, entonces `x` siempre está inicializada, pero GCC no lo sabe. Para suprimir la advertencia, debe proporcionar un caso predeterminado con assert(0) o código similar.

Esta opción también advierte cuando una variable automática no volátil podría cambiar debido a una llamada a `longjmp`. El compilador solo ve las llamadas a `setjmp`. No puede saber dónde se llamará a `longjmp`; de hecho, un manejador de señales podría llamarla en cualquier punto del código. En consecuencia, puede recibir una advertencia incluso cuando en realidad no hay ningún problema, porque `longjmp` no puede llamarse en el lugar que lo causaría.

Algunas advertencias espurias pueden evitarse si declara como `noreturn` todas las funciones que utiliza y que nunca retornan. Véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html).

Esta advertencia está habilitada por `-Wall` o `-Wextra`.

### -Wunknown-pragmas

Advierte cuando se encuentra una directiva `#pragma` que GCC no comprende. Si se utiliza esta opción de línea de órdenes, se emiten advertencias incluso para pragmas desconocidos en los archivos de cabecera del sistema. Esto no ocurre si las advertencias solo están habilitadas por la opción de línea de órdenes `-Wall`.

### -Wno-pragmas

No advierte sobre usos incorrectos de pragmas, como parámetros incorrectos, sintaxis inválida o conflictos entre pragmas. Véase también `-Wunknown-pragmas`.

### -Wno-pragma-once-outside-header

No advierte cuando `#pragma once` se utiliza en un archivo que no es de cabecera, como un archivo principal.

### -Wno-prio-ctor-dtor

No advierte si se utiliza una prioridad de 0 a 100 para un constructor o destructor. El uso de atributos de constructor y destructor permite asignar una prioridad al constructor/destructor para controlar su orden de ejecución antes de llamar a `main` o después de que esta retorne. Los valores de prioridad deben ser mayores que 100, ya que el compilador reserva los valores entre 0 y 100 para la implementación.

### -Wstrict-aliasing

Esta opción solo está activa cuando `-fstrict-aliasing` está activa. Advierte sobre código que podría infringir las reglas de aliasing estricto que utiliza el compilador para la optimización. La advertencia no detecta todos los casos, pero intenta detectar los problemas más comunes. Está incluida en `-Wall`. Equivale a `-Wstrict-aliasing=3`.

### -Wstrict-aliasing=n

Esta opción solo está activa cuando `-fstrict-aliasing` está activa. Advierte sobre código que podría infringir las reglas de aliasing estricto que utiliza el compilador para la optimización. Los niveles superiores corresponden a una mayor precisión (menos falsos positivos). Los niveles superiores también corresponden a un mayor esfuerzo, de modo semejante a `-O`. `-Wstrict-aliasing` equivale a `-Wstrict-aliasing=3`.

Nivel 1: el más agresivo, rápido y menos preciso. Puede resultar útil cuando los niveles superiores no advierten, pero `-fstrict-aliasing` sigue haciendo que el código falle, ya que presenta muy pocos falsos negativos. Sin embargo, presenta muchos falsos positivos. Advierte de todas las conversiones de punteros entre tipos posiblemente incompatibles, incluso si nunca se desreferencian. Solo se ejecuta en el frontal.

Nivel 2: agresivo, rápido, no demasiado preciso. Puede seguir presentando muchos falsos positivos (aunque no tantos como el nivel 1), y pocos falsos negativos (pero posiblemente más que el nivel 1). A diferencia del nivel 1, solo advierte cuando se toma una dirección. Advierte sobre tipos incompletos. Solo se ejecuta en el frontal.

Nivel 3 (predeterminado para `-Wstrict-aliasing`): debería presentar muy pocos falsos positivos y pocos falsos negativos. Es ligeramente más lento que los niveles 1 o 2 cuando está habilitada la optimización. En el frontal trata el patrón común de reinterpretación de tipo y desreferenciación: `*(int*)&some_float`. Si está habilitada la optimización, también se ejecuta en el backend, donde trata casos de varias sentencias utilizando información sensible al flujo sobre los objetos a los que apuntan los punteros. Solo advierte cuando el puntero convertido se desreferencia. No advierte sobre tipos incompletos.

### -Wstrict-overflow / -Wstrict-overflow=n

Esta opción solo está activa cuando el desbordamiento de enteros con signo es indefinido. Advierte sobre casos en los que el compilador optimiza basándose en la suposición de que no se produce desbordamiento con signo. Téngase en cuenta que no advierte sobre todos los casos en los que el código podría desbordarse: solo advierte cuando el compilador realiza alguna optimización. Por tanto, esta advertencia depende del nivel de optimización.

Una optimización que supone que no se produce desbordamiento con signo es perfectamente segura si los valores de las variables implicadas son tales que, de hecho, nunca se produce un desbordamiento. Por ello, esta advertencia puede dar fácilmente un falso positivo: una advertencia sobre código que en realidad no constituye un problema. Para ayudar a centrarse en las cuestiones importantes, se definen varios niveles de advertencia. No se emiten advertencias por el uso de desbordamiento con signo indefinido al estimar cuántas iteraciones requiere un bucle, en particular al determinar si el bucle se ejecutará siquiera.

#### -Wstrict-overflow=1

Advierte sobre casos que son a la vez cuestionables y fáciles de evitar. Por ejemplo, el compilador simplifica `x + 1 > x` a `1`. Este nivel de `-Wstrict-overflow` está habilitado por `-Wall`; los niveles superiores no lo están y deben solicitarse explícitamente.

#### -Wstrict-overflow=2

También advierte sobre otros casos en los que una comparación se simplifica a una constante. Por ejemplo: `abs (x) >= 0`. Esto solo puede simplificarse cuando el desbordamiento de enteros con signo es indefinido, porque `abs (INT_MIN)` se desborda a `INT_MIN`, que es menor que cero. `-Wstrict-overflow` (sin nivel) equivale a `-Wstrict-overflow=2`.

#### -Wstrict-overflow=3

También advierte sobre otros casos en los que se simplifica una comparación. Por ejemplo: `x + 1 > 1` se simplifica a `x > 0`.

#### -Wstrict-overflow=4

También advierte sobre otras simplificaciones no cubiertas por los casos anteriores. Por ejemplo: `(x * 10) / 5` se simplifica a `x * 2`.

#### -Wstrict-overflow=5

También advierte sobre casos en los que el compilador reduce la magnitud de una constante implicada en una comparación. Por ejemplo: `x + 2 > y` se simplifica a `x + 1 >= y`. Esto solo se informa en el nivel de advertencia más alto porque dicha simplificación se aplica a muchas comparaciones, por lo que este nivel produce un número muy elevado de falsos positivos.

### -Wstring-compare

Advierte sobre llamadas a `strcmp` y `strncmp` cuyo resultado se determina que es cero o distinto de cero en pruebas de dicha igualdad, debido a que la longitud de un argumento es mayor que el tamaño del array en el que se almacena el otro argumento (o el límite en el caso de `strncmp`). Estas llamadas podrían ser errores. Por ejemplo, se diagnostica la llamada a `strcmp` que aparece a continuación porque su resultado es necesariamente distinto de cero, independientemente del contenido del array `a`.

~~~c
extern char a[4];
void f (char *d)
{
  strcpy (d, "string");
  ...
  if (0 == strcmp (a, d))   // cannot be true
    puts ("a and d are the same");
}
~~~

`-Wstring-compare` está habilitada por `-Wextra`.

<!-- Marcas de índice del bloque 0030
@opindex Wstringop-overflow
@opindex Wno-stringop-overflow
@opindex Wstringop-overread
@opindex Wno-stringop-overread
@opindex Wstringop-truncation
@opindex Wno-stringop-truncation
@opindex Wstrict-flex-arrays
@opindex Wno-strict-flex-arrays
@opindex Wsuggest-attribute=
@opindex Wno-suggest-attribute=
@opindex Wsuggest-attribute=pure
@opindex Wno-suggest-attribute=pure
@opindex Wsuggest-attribute=const
@opindex Wno-suggest-attribute=const
@opindex Wsuggest-attribute=noreturn
@opindex Wno-suggest-attribute=noreturn
@opindex Wmissing-noreturn
@opindex Wno-missing-noreturn
@opindex Wsuggest-attribute=malloc
@opindex Wno-suggest-attribute=malloc
@opindex Wsuggest-attribute=returns_nonnull
@opindex Wno-suggest-attribute=returns_nonnull
@opindex Wsuggest-attribute=format
@opindex Wmissing-format-attribute
@opindex Wno-suggest-attribute=format
@opindex Wno-missing-format-attribute
@opindex Wformat
@opindex Wno-format
-->

### -Wno-stringop-overflow / -Wstringop-overflow / -Wstringop-overflow=type

Advierte sobre código del que puede determinarse estáticamente que provoca desbordamientos de búfer o accesos más allá de los límites de la memoria, como llamadas a `memcpy` y `strcpy` que desbordan el búfer de destino. El argumento opcional es uno más que el tipo de comprobación del tamaño de objetos (*Object Size Checking*) que se realiza para determinar el tamaño del destino. Véase [Object Size Checking](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Object-Size-Checking.html). El argumento solo tiene significado para funciones de cadenas que operan sobre arrays de caracteres; las funciones de memoria sin formato, como `memcpy`, siempre utilizan la comprobación de tamaño de objetos de tipo cero.

La opción también advierte sobre llamadas que especifican un tamaño superior al del mayor objeto posible o, como máximo, `SIZE_MAX / 2` bytes.

La opción produce los mejores resultados con la optimización habilitada, pero puede detectar un pequeño subconjunto de desbordamientos sencillos de búfer incluso sin optimización en llamadas a funciones incorporadas de GCC, como `__builtin_memcpy`, que corresponden a las funciones estándar. En cualquier caso, la opción solo advierte de un subconjunto de los desbordamientos de búfer detectados por las funciones incorporadas correspondientes de comprobación de desbordamiento, como `__builtin___memcpy_chk`, que pueden realizar comprobaciones en tiempo de ejecución si no puede identificarse el acceso como seguro en tiempo de compilación.

Por ejemplo, la opción emite una advertencia para la llamada a `strcpy` que aparece a continuación porque copia al menos 5 caracteres (la cadena `"blue"`, incluido el NUL final) en el búfer de tamaño 4.

~~~c
enum Color { blue, purple, yellow };
const char* f (enum Color clr)
{
  static char buf [4];
  const char *str;
  switch (clr)
    {
      case blue: str = "blue"; break;
      case purple: str = "purple"; break;
      case yellow: str = "yellow"; break;
    }

  return strcpy (buf, str);   // warning here
}
~~~

El efecto de esta opción no se limita a las funciones de manipulación de cadenas o memoria. En este ejemplo se emite una advertencia porque se pasa un array de un elemento a una función que requiere un argumento de array de al menos cuatro elementos:

~~~c
void f (int[static 4]);

void g (void)
{
  int *p = (int *) malloc (1 * sizeof(int));
  f (p);   // warning here
}
~~~

La opción `-Wstringop-overflow=2` está habilitada de manera predeterminada.

#### -Wstringop-overflow / -Wstringop-overflow=1

La opción `-Wstringop-overflow=1` utiliza la comprobación del tamaño de objetos de tipo cero para determinar los tamaños de los objetos de destino. Con este ajuste, la opción no advierte sobre escrituras más allá del extremo de subobjetos de objetos mayores a los que se accede mediante punteros, a menos que se conozca el tamaño del objeto circundante de mayor tamaño. Cuando el destino puede ser uno de varios objetos, se supone que es el mayor de ellos. En sistemas Linux, cuando está habilitada la optimización, con este ajuste la opción advierte sobre el mismo código que cuando se define la macro `_FORTIFY_SOURCE` con un valor distinto de cero.

#### -Wstringop-overflow=2

La opción `-Wstringop-overflow=2` utiliza la comprobación del tamaño de objetos de tipo uno para determinar los tamaños de los objetos de destino. Con este ajuste, la opción advierte sobre desbordamientos al escribir en miembros de los objetos completos de mayor tamaño cuyo tamaño exacto se conoce. Sin embargo, no advierte sobre escrituras excesivas en los mismos miembros de objetos desconocidos referenciados por punteros, ya que pueden apuntar a arrays que contengan un número desconocido de elementos. Este es el ajuste predeterminado de la opción.

#### -Wstringop-overflow=3

La opción `-Wstringop-overflow=3` utiliza la comprobación del tamaño de objetos de tipo dos para determinar los tamaños de los objetos de destino. Con este ajuste, la opción advierte sobre el desbordamiento del objeto o miembro de datos más pequeño. Este es el ajuste más restrictivo de la opción y puede producir advertencias sobre código seguro.

#### -Wstringop-overflow=4

La opción `-Wstringop-overflow=4` utiliza la comprobación del tamaño de objetos de tipo tres para determinar los tamaños de los objetos de destino. Con este ajuste, la opción advierte sobre el desbordamiento de cualquier miembro de datos y, cuando el destino es uno de varios objetos, utiliza el tamaño del mayor de ellos para decidir si emite una advertencia. Al igual que `-Wstringop-overflow=3`, este ajuste de la opción puede producir advertencias sobre código inocuo.

### -Wno-stringop-overread

Advierte sobre llamadas a funciones de manipulación de cadenas, como `memchr` o `strcpy`, de las que se determina que leen más allá del extremo de la secuencia de origen.

La opción `-Wstringop-overread` está habilitada de manera predeterminada.

### -Wno-stringop-truncation

No advierte sobre llamadas a funciones acotadas de manipulación de cadenas, como `strncat`, `strncpy` y `stpncpy`, que pueden truncar la cadena copiada o dejar el destino sin cambios.

En el ejemplo siguiente, la llamada a `strncat` especifica un límite inferior a la longitud de la cadena de origen. Como resultado, la copia del origen se truncará y, por ello, se diagnostica la llamada. Para evitar la advertencia utilícese `bufsize - strlen (buf) - 1)` como límite.

~~~c
void append (char *buf, size_t bufsize)
{
  strncat (buf, ".txt", 3);
}
~~~

Como otro ejemplo, la siguiente llamada a `strncpy` hace que solo se copien a `d` los caracteres que preceden al NUL final, sin añadir el NUL al final. Suponer que el resultado de `strncpy` es necesariamente una cadena terminada en NUL es un error común y, por ello, se diagnostica la llamada. Para evitar la advertencia cuando no se espera que el resultado esté terminado en NUL, llámese a `memcpy` en su lugar.

~~~c
void copy (char *d, const char *s)
{
  strncpy (d, s, strlen (s));
}
~~~

En el ejemplo siguiente, la llamada a `strncpy` especifica el tamaño del búfer de destino como límite. Si la longitud de la cadena de origen es igual o superior a este tamaño, el resultado de la copia no estará terminado en NUL. Por tanto, también se diagnostica la llamada. Para evitar la advertencia, especifíquese `sizeof buf - 1` como límite y establézcase el último elemento del búfer en `NUL`.

~~~c
void copy (const char *s)
{
  char buf[80];
  strncpy (buf, s, sizeof buf);
  ...
}
~~~

En situaciones en las que un array de caracteres está destinado a almacenar una secuencia de bytes sin `NUL` final, dicho array puede anotarse con el atributo `nonstring` para evitar esta advertencia. Sin embargo, tales arrays no son argumentos adecuados para funciones que esperan cadenas terminadas en `NUL`. Para ayudar a detectar usos incorrectos accidentales de dichos arrays, GCC emite advertencias a menos que pueda demostrar que el uso es seguro. Véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html).

### -Wstrict-flex-arrays (solo C y C++)

Advierte sobre usos incorrectos de miembros de array flexible según el *level* del atributo `strict_flex_array (level)` asociado al campo de array final de una estructura, si está disponible; en caso contrario, según el *level* de la opción `-fstrict-flex-arrays=level`. Véanse [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html) para más información sobre el atributo y [Opciones del dialecto C](03-04-dialecto-c.md) para más información sobre la opción. `-Wstrict-flex-arrays` solo es eficaz cuando *level* es mayor que 0.

Cuando *level*=1, se emiten advertencias para una referencia al array final de una estructura que tenga dos o más elementos si se hace referencia al array como miembro de array flexible.

Cuando *level*=2, además de *level*=1, se emiten advertencias adicionales para una referencia al array final de un elemento de una estructura si se hace referencia al array como miembro de array flexible.

Cuando *level*=3, además de *level*=2, se emiten advertencias adicionales para una referencia al array final de longitud cero de una estructura si se hace referencia al array como miembro de array flexible.

Esta opción es más eficaz cuando está activa `-ftree-vrp` (predeterminada para `-O2` y superiores), pero algunas advertencias pueden emitirse incluso sin optimización.

### -Wsuggest-attribute=attribute-name

Advierte sobre casos en los que añadir un atributo puede resultar beneficioso. Los valores de *attribute-name* admitidos actualmente se enumeran a continuación.

#### -Wsuggest-attribute=pure / -Wsuggest-attribute=const / -Wsuggest-attribute=noreturn / -Wmissing-noreturn / -Wsuggest-attribute=malloc / -Wsuggest-attribute=returns_nonnull

Advierte sobre funciones que podrían ser candidatas a los atributos `pure`, `const`, `noreturn`, `malloc` o `returns_nonnull`. El compilador solo advierte sobre funciones visibles en otras unidades de compilación o (en el caso de `pure` y `const`) si no puede demostrar que la función retorna normalmente. Una función retorna normalmente si no contiene un bucle infinito ni retorna de manera anómala lanzando una excepción, llamando a `abort` o provocando una trampa. Este análisis requiere la opción `-fipa-pure-const`, que está habilitada de manera predeterminada con `-O` y niveles superiores. Los niveles superiores de optimización mejoran la precisión del análisis.

<!-- Marcas de índice del bloque 0031
@opindex Wsuggest-attribute=cold
@opindex Wno-suggest-attribute=cold
@opindex Wno-alloc-size
@opindex Walloc-size
@opindex Wno-alloc-zero
@opindex Walloc-zero
@opindex Wcalloc-transposed-args
@opindex Wno-calloc-transposed-args
@opindex Walloc-size-larger-than=
@opindex Wno-alloc-size-larger-than
@opindex Wno-alloc-size-larger-than
@opindex Wno-alloca
@opindex Walloca
@opindex Wno-auto-profile
@opindex Wauto-profile
@opindex Wcannot-profile
@opindex Wno-cannot-profile
@opindex Walloca-larger-than=
@opindex Wno-alloca-larger-than
@opindex Wno-alloca-larger-than
@opindex Warith-conversion
@opindex Wno-arith-conversion
@opindex Wno-array-bounds
@opindex Warray-bounds
@opindex Wunterminated-string-initialization
@opindex Wno-unterminated-string-initialization
@opindex Warray-compare
@opindex Wno-array-compare
-->

#### -Wsuggest-attribute=format / -Wmissing-format-attribute

Advierte sobre punteros a funciones que podrían ser candidatos a atributos `format`. Téngase en cuenta que solo son posibles candidatos, no candidatos seguros. GCC supone que los punteros a funciones con atributos `format` que se utilizan en asignaciones, inicializaciones, paso de parámetros o sentencias de retorno deberían tener un atributo `format` correspondiente en el tipo resultante. Es decir, el lado izquierdo de la asignación o inicialización, el tipo de la variable parámetro o el tipo de retorno de la función que los contiene, respectivamente, también deberían tener un atributo `format` para evitar la advertencia.

GCC también advierte sobre definiciones de funciones que podrían ser candidatas a atributos `format`. De nuevo, solo son posibles candidatos. GCC supone que los atributos `format` podrían ser apropiados para cualquier función que llame a una función como `vprintf` o `vscanf`, pero esto no siempre es así, y puede que no se detecten algunas funciones para las que sean apropiados los atributos `format`.

#### -Wsuggest-attribute=cold

Advierte sobre funciones que podrían ser candidatas al atributo `cold`. Esto se basa en la detección estática y, por lo general, solo advierte sobre funciones que siempre conducen a una llamada a otra función `cold`, como las envolturas de `throw` de C++ o las funciones de notificación de errores fatales que conducen a `abort`.

### -Walloc-size

Advierte sobre llamadas a funciones de asignación decoradas con el atributo `alloc_size` que especifican un tamaño insuficiente para el tipo apuntado por el puntero al que se asigna el resultado, incluidas las llamadas a las formas incorporadas de las funciones `aligned_alloc`, `alloca`, `calloc`, `malloc` y `realloc`.

### -Walloc-zero

Advierte sobre llamadas a funciones de asignación decoradas con el atributo `alloc_size` que especifican cero bytes, incluidas las llamadas a las formas incorporadas de las funciones `aligned_alloc`, `alloca`, `calloc`, `malloc` y `realloc`. Debido a que el comportamiento de estas funciones al llamarlas con tamaño cero difiere entre implementaciones (y, en el caso de `realloc`, ha quedado obsoleto), depender de él puede provocar errores sutiles de portabilidad y debe evitarse.

### -Wcalloc-transposed-args

Advierte sobre llamadas a funciones de asignación decoradas con el atributo `alloc_size` con dos argumentos, que utilizan el operador `sizeof` en el primer argumento de tamaño y no lo utilizan en el segundo. Esta es una advertencia de estilo de codificación. El primer argumento de `calloc` está documentado como el número de elementos del array, mientras que el segundo es el tamaño de cada elemento, por lo que se prefiere `calloc (n, sizeof (int))` a `calloc (sizeof (int), n)`. Si el uso de `sizeof` en el primer argumento y no en el segundo es intencionado, la advertencia puede suprimirse utilizando `calloc (sizeof (struct S) + 0, n)` o `calloc (1 * sizeof (struct S), 4)`, o utilizando también `sizeof` en el segundo argumento.

### -Walloc-size-larger-than=byte-size

Advierte sobre llamadas a funciones decoradas con el atributo `alloc_size` que intentan asignar objetos mayores que el número de bytes especificado, o cuando el resultado del cálculo del tamaño en un tipo entero de precisión infinita superaríal valor de `PTRDIFF_MAX` en el objetivo. `-Walloc-size-larger-than=PTRDIFF_MAX` está habilitada de manera predeterminada. Las advertencias controladas por la opción pueden deshabilitarse especificando un *byte-size* de `SIZE_MAX` o superior, o mediante `-Wno-alloc-size-larger-than`. Véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html).

### -Wno-alloc-size-larger-than

Deshabilita las advertencias de `-Walloc-size-larger-than=`. La opción equivale a `-Walloc-size-larger-than=SIZE_MAX` o superior.

### -Walloca

Esta opción advierte sobre todos los usos de `alloca` en el código fuente.

### -Wauto-profile

Emite advertencias sobre incoherencias de auto-profile.

### -Wcannot-profile

Advierte cuando se solicitó instrumentación para la generación de perfiles, pero no pudo aplicarse a una función determinada.

### -Walloca-larger-than=byte-size

Esta opción advierte sobre llamadas a `alloca` con un argumento entero cuyo valor es cero o que no está acotado por un predicado de control que limite su valor como máximo a *byte-size*. También advierte sobre llamadas a `alloca` en las que se desconoce el valor del límite. Los argumentos de tipos no enteros se consideran no acotados, aunque parezcan estar restringidos al intervalo esperado.

Por ejemplo, un caso acotado de `alloca` podría ser:

~~~c
void func (size_t n)
{
  void *p;
  if (n <= 1000)
    p = alloca (n);
  else
    p = malloc (n);
  f (p);
}
~~~

En el ejemplo anterior, pasar `-Walloca-larger-than=1000` no emitiría una advertencia porque se sabe que la llamada a `alloca` es de 1000 bytes como máximo. Sin embargo, si se pasara `-Walloca-larger-than=500`, el compilador emitiría una advertencia.

Por otra parte, los usos no acotados son usos de `alloca` sin un predicado de control que restrinja su argumento entero. Por ejemplo:

~~~c
void func ()
{
  void *p = alloca (n);
  f (p);
}
~~~

Si se pasara `-Walloca-larger-than=500`, lo anterior provocaría una advertencia, pero esta vez debido a la falta de comprobación de límites.

Téngase en cuenta que incluso código aparentemente correcto que utilice enteros con signo podría provocar una advertencia:

~~~c
void func (signed int n)
{
  if (n < 500)
    {
      p = alloca (n);
      f (p);
    }
}
~~~

En el ejemplo anterior, *n* podría ser negativo, lo que haría que se convirtiera implícitamente un argumento mayor de lo esperado en la llamada a `alloca`.

Esta opción también advierte cuando `alloca` se utiliza en un bucle.

`-Walloca-larger-than=PTRDIFF_MAX` está habilitada de manera predeterminada, pero por lo general solo es eficaz cuando `-ftree-vrp` está activa (predeterminada para `-O2` y superiores).

Véase también `-Wvla-larger-than=byte-size`.

### -Wno-alloca-larger-than

Deshabilita las advertencias de `-Walloca-larger-than=`. La opción equivale a `-Walloca-larger-than=SIZE_MAX` o superior.

### -Warith-conversion

Advierte sobre conversiones implícitas procedentes de operaciones aritméticas incluso cuando la conversión de los operandos al mismo tipo no puede cambiar sus valores. Esto afecta a las advertencias de `-Wconversion`, `-Wfloat-conversion` y `-Wsign-conversion`.

~~~c
void f (char c, int i)
{
  c = c + i; // warns with -Wconversion
  c = c + 1; // only warns with -Warith-conversion
}
~~~

### -Warray-bounds / -Warray-bounds=n

Advierte sobre subíndices o desplazamientos fuera de los límites de los arrays. Esta advertencia está habilitada por `-Wall`. Es más eficaz cuando `-ftree-vrp` está activa (predeterminada para `-O2` y superiores), pero se emite un subconjunto de casos incluso sin optimización.

De manera predeterminada, el array final de una estructura se tratará como miembro de array flexible por `-Warray-bounds` o `-Warray-bounds=n` si se declara como miembro de array flexible según el estándar C99 en adelante (`[]`), extensión de GCC de array de longitud cero (`[0]`) o array de un elemento (`[1]`). Como resultado, no se advierte de manera predeterminada sobre subíndices o desplazamientos fuera de los límites de arrays de longitud cero o de un elemento.

Se puede añadir la opción `-fstrict-flex-arrays` o `-fstrict-flex-arrays=level` para controlar cómo esta opción trata el array final de una estructura como miembro de array flexible:

- Cuando *level* <= 1, no cambia el comportamiento predeterminado.
- Cuando *level*=2, se emitirán advertencias adicionales sobre subíndices o desplazamientos fuera de los límites de arrays de un elemento.
- Cuando *level*=3, además de *level*=2, se emitirán advertencias adicionales sobre subíndices o desplazamientos fuera de los límites de arrays de longitud cero.

#### -Warray-bounds=1

Este es el nivel de advertencia predeterminado de `-Warray-bounds` y está habilitado por `-Wall`; los niveles superiores no lo están y deben solicitarse explícitamente.

#### -Warray-bounds=2

Este nivel de advertencia también advierte sobre los resultados intermedios de la aritmética de punteros que pueden producir valores fuera de los límites. Este nivel puede producir un mayor número de falsos positivos y está desactivado de manera predeterminada.

### -Wunterminated-string-initialization (solo C y Objective-C)

Advierte sobre arrays de caracteres inicializados como secuencias de caracteres sin terminación mediante un literal de cadena, a menos que la declaración que se está inicializando tenga el atributo `nonstring`. Por ejemplo:

~~~c
char arr[3] = "foo"; /* Warning.  */
char arr2[3] __attribute__((nonstring)) = "bar"; /* No warning.  */
~~~

Esta advertencia está habilitada por `-Wextra`. Si está habilitada `-Wc++-compat`, la advertencia tiene una redacción ligeramente diferente y advierte incluso si la declaración que se está inicializando tiene la advertencia `nonstring`, ya que en C++ tales inicializaciones son un error.

<!-- Marcas de índice del bloque 0032
@opindex Wno-array-parameter
@opindex Warray-parameter
@opindex Wattribute-alias
@opindex Wno-attribute-alias
@opindex Wbidi-chars=
@opindex Wbidi-chars
@opindex Wno-bidi-chars
@opindex Wno-bool-compare
@opindex Wbool-compare
@opindex Wno-bool-operation
@opindex Wbool-operation
@opindex Wno-duplicated-branches
@opindex Wduplicated-branches
@opindex Wno-duplicated-cond
@opindex Wduplicated-cond
@opindex Wno-frame-address
@opindex Wframe-address
@opindex Wno-discarded-qualifiers
@opindex Wdiscarded-qualifiers
@opindex Wno-discarded-array-qualifiers
@opindex Wdiscarded-array-qualifiers
@opindex Wno-incompatible-pointer-types
@opindex Wincompatible-pointer-types
@opindex Wno-int-conversion
@opindex Wint-conversion
@opindex Wzero-as-null-pointer-constant
@opindex Wno-zero-as-null-pointer-constant
@opindex Wzero-length-bounds
@opindex Wno-zero-length-bounds
-->

### -Warray-compare

Advierte sobre comparaciones de igualdad y relacionales entre dos operandos de tipo array. Esta comparación quedó obsoleta en C++20. Por ejemplo:

~~~c
int arr1[5];
int arr2[5];
bool same = arr1 == arr2;
~~~

`-Warray-compare` está habilitada por `-Wall`.

### -Warray-parameter / -Warray-parameter=n

Advierte sobre redeclaraciones de funciones que implican parámetros de tipos array o puntero de clases o formas incoherentes, y permite detectar accesos fuera de los límites de dichos parámetros mediante advertencias como `-Warray-bounds`.

Si la primera declaración de la función utiliza la forma de array para declarar un parámetro, se supone que el límite especificado en el array es el número mínimo de elementos que se espera proporcionar en las llamadas a la función y el número máximo de elementos a los que esta accede. No proporcionar argumentos de tamaño suficiente o acceder a más elementos que el máximo puede diagnosticarse mediante advertencias como `-Warray-bounds` o `-Wstringop-overflow`. En el nivel 1, la advertencia diagnostica incoherencias que implican parámetros de array declarados mediante la forma `T[static N]`.

Por ejemplo, la advertencia se activa para la segunda declaración de `f` porque la primera, con la palabra clave `static`, especifica que el argumento de array debe tener al menos cuatro elementos, mientras que la segunda permite pasar a `f` un array de cualquier tamaño.

~~~c
void f (int[static 4]);
void f (int[]);           // warning (inconsistent array form)

void g (void)
{
  int *p = (int *)malloc (1 * sizeof (int));
  f (p);                  // warning (array too small)
  ...
}
~~~

En el nivel 2, la advertencia también se activa para redeclaraciones que implican cualquier otra incoherencia en las formas de argumentos de array o puntero que denotan tamaños de arrays. Los punteros y arrays de límite no especificado se consideran equivalentes y no provocan una advertencia.

~~~c
void g (int*);
void g (int[]);     // no warning
void g (int[8]);    // warning (inconsistent array bound)
~~~

`-Warray-parameter=2` está incluida en `-Wall`. La opción `-Wvla-parameter` activa advertencias sobre incoherencias similares que implican argumentos de arrays de longitud variable.

La forma abreviada de la opción `-Warray-parameter` equivale a `-Warray-parameter=2`. La forma negativa `-Wno-array-parameter` equivale a `-Warray-parameter=0`.

### -Wattribute-alias=n / -Wno-attribute-alias

Advierte sobre declaraciones que utilizan `alias` y atributos similares cuyo destino es incompatible con el tipo del alias. Véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html).

#### -Wattribute-alias=1

El nivel de advertencia predeterminado de la opción `-Wattribute-alias` diagnostica incompatibilidades entre el tipo de la declaración del alias y el de su destino. Tales incompatibilidades suelen indicar errores.

#### -Wattribute-alias=2

En este nivel, `-Wattribute-alias` también diagnostica casos en los que los atributos de la declaración del alias son más restrictivos que los atributos aplicados a su destino. Estas discrepancias pueden dar lugar a una generación incorrecta de código. En otros casos pueden ser inocuas y podrían resolverse simplemente añadiendo el atributo que falta al destino. Como comparación, véase la opción `-Wmissing-attributes`, que controla los diagnósticos cuando la declaración del alias es menos restrictiva que el destino, en lugar de más restrictiva.

Entre los atributos considerados se incluyen `alloc_align`, `alloc_size`, `cold`, `const`, `hot`, `leaf`, `malloc`, `nonnull`, `noreturn`, `nothrow`, `pure`, `returns_nonnull` y `returns_twice`.

`-Wattribute-alias` equivale a `-Wattribute-alias=1`. Este es el valor predeterminado. Se pueden deshabilitarse estas advertencias mediante `-Wno-attribute-alias` o `-Wattribute-alias=0`.

### -Wbidi-chars=[none|unpaired|any|ucn]

Advierte sobre caracteres de control bidireccional UTF-8 potencialmente engañosos en comentarios, literales de cadena, constantes de carácter e identificadores. Tales caracteres pueden cambiar la dirección de escritura de izquierda a derecha a derecha a izquierda (y viceversa), lo que puede provocar confusión entre el orden lógico y el orden visual. Esto puede ser peligroso; por ejemplo, puede parecer que un fragmento de código no está comentado cuando en realidad sí lo está.

GCC admite tres niveles de advertencia. El predeterminado es `-Wbidi-chars=unpaired`, que advierte sobre contextos bidireccionales terminados incorrectamente. `-Wbidi-chars=none` desactiva la advertencia. `-Wbidi-chars=any` advierte sobre cualquier uso de caracteres de control bidireccional.

De manera predeterminada, esta advertencia no advierte sobre UCN (nombres universales de caracteres). Sin embargo, es posible activar dicha comprobación mediante `-Wbidi-chars=unpaired,ucn` o `-Wbidi-chars=any,ucn`. Utilizar `-Wbidi-chars=ucn` es válido y equivale a `-Wbidi-chars=unpaired,ucn` si no se ha especificado previamente `-Wbidi-chars=any`.

### -Wbool-compare

Advierte sobre una expresión booleana comparada con un valor entero distinto de `true`/`false`. Por ejemplo, la siguiente comparación siempre es falsa:

~~~c
int n = 5;
...
if ((n > 1) == 2) { ... }
~~~

Esta advertencia está habilitada por `-Wall`.

### -Wbool-operation

Advierte sobre operaciones sospechosas en expresiones de tipo booleano. Por ejemplo, la negación bit a bit de un booleano es muy probablemente un error en el programa. Para C, esta advertencia también advierte sobre el incremento o decremento de un booleano, lo que rara vez tiene sentido. (En C++, decrementar un booleano siempre es inválido. Incrementar un booleano es inválido en C++17 y está obsoleto en los demás casos).

Esta advertencia está habilitada por `-Wall`.

### -Wduplicated-branches

Advierte cuando un if-else tiene ramas idénticas. Esta advertencia detecta casos como:

~~~c
if (p != NULL)
  return 0;
else
  return 0;
~~~

No advierte cuando ambas ramas contienen únicamente una sentencia nula. Esta advertencia también advierte sobre operadores condicionales:

~~~c
  int i = x ? *p : *p;
~~~

### -Wduplicated-cond

Advierte sobre condiciones duplicadas en una cadena if-else-if. Por ejemplo, advierte sobre el código siguiente:

~~~c
if (p->q != NULL) { ... }
else if (p->q != NULL) { ... }
~~~

### -Wframe-address

Advierte cuando se llama a `__builtin_frame_address` o `__builtin_return_address` con un argumento mayor que 0. Tales llamadas pueden devolver valores indeterminados o provocar la terminación anómala del programa. La advertencia está incluida en `-Wall`.

### -Wno-discarded-qualifiers (solo C y Objective-C)

No advierte si se descartan calificadores de tipo en punteros. Normalmente, el compilador advierte si una variable `const char *` se pasa a una función que acepta un parámetro `char *`. Esta opción puede utilizarse para suprimir dicha advertencia.

### -Wno-discarded-array-qualifiers (solo C y Objective-C)

No advierte si se descartan calificadores de tipo de arrays que son destinos de punteros. Normalmente, el compilador advierte si una variable `const int (*)[]` se pasa a una función que acepta un parámetro `int (*)[]`. Esta opción puede utilizarse para suprimir dicha advertencia.

### -Wno-incompatible-pointer-types (solo C y Objective-C)

No advierte cuando existe una conversión entre punteros que tienen tipos incompatibles. Esta advertencia es para casos no cubiertos por `-Wno-pointer-sign`, que advierte sobre el paso o la asignación de argumentos de puntero con diferente carácter con o sin signo.

De manera predeterminada, en C99 y dialectos posteriores de C, GCC trata esta cuestión como un error. El error puede rebajarse a advertencia mediante `-fpermissive` (junto con determinados otros errores), o solo para este error mediante `-Wno-error=incompatible-pointer-types`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wno-int-conversion (solo C y Objective-C)

No advierte sobre conversiones incompatibles de entero a puntero y de puntero a entero. Esta advertencia se refiere a conversiones implícitas; para conversiones explícitas pueden utilizarse las advertencias `-Wno-int-to-pointer-cast` y `-Wno-pointer-to-int-cast`.

De manera predeterminada, en C99 y dialectos posteriores de C, GCC trata esta cuestión como un error. El error puede rebajarse a advertencia mediante `-fpermissive` (junto con determinados otros errores), o solo para este error mediante `-Wno-error=int-conversion`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wzero-as-null-pointer-constant

Advierte cuando se utiliza un literal `0` como constante de puntero nulo.

<!-- Marcas de índice del bloque 0033
@opindex Wno-div-by-zero
@opindex Wdiv-by-zero
@opindex Wsystem-headers
@opindex Wno-system-headers
@cindex warnings from system headers
@cindex system headers, warnings from
@opindex Wtautological-compare
@opindex Wno-tautological-compare
@opindex Wtrailing-whitespace
@opindex Wno-trailing-whitespace
@opindex Wtrailing-whitespace=
@opindex Wleading-whitespace=
@opindex Wtrampolines
@opindex Wno-trampolines
@opindex Wfloat-equal
@opindex Wno-float-equal
@opindex Wtraditional
@opindex Wno-traditional
@opindex Wtraditional-conversion
@opindex Wno-traditional-conversion
@opindex Wdeclaration-after-statement
@opindex Wno-declaration-after-statement
-->

### -Wzero-length-bounds

Advierte sobre accesos a elementos de miembros de array de longitud cero que podrían solaparse con otros miembros del mismo objeto. Se desaconseja declarar arrays interiores de longitud cero porque los accesos a ellos tienen comportamiento indefinido. Véase [Arrays de longitud cero](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Zero-Length.html).

Por ejemplo, las dos primeras escrituras de la función `bad` se diagnostican porque los elementos del array se solapan con los miembros posteriores `b` y `c`. La tercera escritura se diagnostica mediante `-Warray-bounds` porque está fuera de los límites del objeto que contiene el array.

~~~c
struct X { int a[0]; int b, c; };
struct X x;

void bad (void)
{
  x.a[0] = 0;   // -Wzero-length-bounds
  x.a[1] = 1;   // -Wzero-length-bounds
  x.a[2] = 2;   // -Warray-bounds
}
~~~

La opción `-Wzero-length-bounds` está habilitada por `-Warray-bounds`.

### -Wno-div-by-zero

No advierte sobre la división entera por cero en tiempo de compilación. No se advierte sobre la división en coma flotante por cero, ya que puede ser una forma legítima de obtener infinitos y NaN.

### -Wsystem-headers

Emite mensajes de advertencia sobre construcciones que se encuentran en los archivos de cabecera del sistema. Normalmente se suprimen las advertencias de las cabeceras del sistema, suponiendo que por lo general no indican problemas reales y solo dificultarían la lectura de la salida del compilador. El uso de esta opción de línea de órdenes indica a GCC que emita advertencias de las cabeceras del sistema como si se produjeran en código del usuario. Sin embargo, téngase en cuenta que utilizar `-Wall` junto con esta opción *no* produce advertencias sobre pragmas desconocidos en las cabeceras del sistema: para ello también debe utilizarse `-Wunknown-pragmas`.

### -Wtautological-compare

Advierte si una comparación consigo mismo siempre se evalúa como verdadera o falsa. Esta advertencia detecta diversos errores, como:

~~~c
int i = 1;
...
if (i > i) { ... }
~~~

Esta advertencia también advierte sobre comparaciones bit a bit que siempre se evalúan como verdaderas o falsas; por ejemplo:

~~~c
if ((a & 16) == 10) { ... }
~~~

siempre será falsa.

Esta advertencia está habilitada por `-Wall`.

### -Wtrailing-whitespace / -Wtrailing-whitespace=kind

Advierte sobre espacios en blanco al final de las líneas, incluso dentro de comentarios, pero excluye los espacios en blanco finales de los literales de cadena sin procesar. `-Wtrailing-whitespace` equivale a `-Wtrailing-whitespace=blanks` y solo advierte sobre caracteres de espacio y tabulación horizontal al final. `-Wtrailing-whitespace=any` advierte sobre esos caracteres o sobre caracteres de avance de página o tabulación vertical al final.

`-Wno-trailing-whitespace` o `-Wtrailing-whitespace=none` deshabilita la advertencia, que es el valor predeterminado.

Esta es una advertencia de estilo de codificación.

### -Wleading-whitespace=kind

Advierte sobre cuestiones de estilo en los espacios en blanco iniciales, pero no sobre la cantidad de sangrado. Algunos proyectos utilizan estilos de codificación en los que solo se usan espacios para el sangrado; otros solo utilizan tabulaciones; otros utilizan cero o más tabulaciones (para múltiplos de `-ftabstop=n`), seguidas de cero o menos de *n* espacios. No se emiten advertencias en líneas que contienen únicamente espacios en blanco (aunque podría emitirse una advertencia de `-Wtrailing-whitespace=`), ni dentro de literales de cadena sin procesar. También se emiten advertencias sobre espacios en blanco iniciales dentro de comentarios de varias líneas.

`-Wleading-whitespace=spaces` advierte sobre espacios en blanco iniciales distintos del espacio, para proyectos que desean sangrar únicamente con espacios.

`-Wleading-whitespace=tabs` advierte sobre espacios en blanco iniciales distintos de las tabulaciones horizontales, para proyectos que desean sangrar únicamente con tabulaciones horizontales.

`-Wleading-whitespace=blanks` advierte sobre espacios en blanco iniciales distintos de espacios y tabulaciones horizontales, o sobre una tabulación horizontal después de un espacio en los espacios en blanco iniciales, o sobre *n* o más espacios consecutivos en los espacios en blanco iniciales (donde *n* es el argumento de `-ftabstop=n`, 8 de manera predeterminada).

`-Wleading-whitespace=none` deshabilita la advertencia, que es el valor predeterminado.

Esta es una advertencia de estilo de codificación.

### -Wtrampolines

Advierte sobre trampolines generados para punteros a funciones anidadas. Un trampolín es una pequeña pieza de datos o código que se crea en tiempo de ejecución en la pila cuando se toma la dirección de una función anidada, y que se utiliza para llamar indirectamente a dicha función. Para algunos objetivos está constituido únicamente por datos y, por tanto, no requiere tratamiento especial. Pero, para la mayoría de los objetivos, está constituido por código y, por tanto, requiere que la pila sea ejecutable para que el programa funcione correctamente.

### -Wfloat-equal

Advierte si se utilizan valores en coma flotante en comparaciones de igualdad.

La idea subyacente es que a veces resulta conveniente (para el programador) considerar los valores en coma flotante como aproximaciones de números reales de precisión infinita. En ese caso, es necesario calcular (analizando el código o de alguna otra manera) el error máximo o el máximo probable que introduce el cálculo, y tenerlo en cuenta al realizar comparaciones (y al producir resultados de salida, pero eso es un problema distinto). En particular, en lugar de comprobar la igualdad, debería comprobar si los intervalos de los dos valores se solapan; esto se realiza con los operadores relacionales, por lo que las comparaciones de igualdad probablemente sean erróneas.

### -Wtraditional (solo C y Objective-C)

Advierte sobre determinadas construcciones que se comportan de manera diferente en C tradicional y en ISO C. También advierte sobre construcciones de ISO C que no tienen equivalente en C tradicional y/o sobre construcciones problemáticas que deberían evitarse.

- Parámetros de macro que aparecen dentro de literales de cadena en el cuerpo de la macro. En C tradicional, la sustitución de macros tiene lugar dentro de los literales de cadena, pero en ISO C no.
- En C tradicional no existían algunas directivas del preprocesador. Los preprocesadores tradicionales solo consideraban que una línea era una directiva si el carácter `#` aparecía en la columna 1. Por tanto, `-Wtraditional` advierte sobre directivas que C tradicional entiende pero ignora porque `#` no aparece como primer carácter de la línea. También sugiere ocultar mediante sangrado directivas que C tradicional no entiende, como `#pragma`. Algunas implementaciones tradicionales no reconocen `#elif`, por lo que esta opción sugiere evitarlo por completo.
- Una macro de tipo función que aparece sin argumentos.
- El operador más unario.
- El sufijo `U` de constantes enteras, o los sufijos `F` o `L` de constantes en coma flotante. (C tradicional sí admite el sufijo `L` en constantes enteras). Téngase en cuenta que estos sufijos aparecen en macros definidas en las cabeceras del sistema de la mayoría de los sistemas modernos, por ejemplo, las macros `_MIN`/`_MAX` de `<limits.h>`. El uso de estas macros en código del usuario normalmente podría producir advertencias espurias, pero el preprocesador integrado de GCC dispone de suficiente contexto para evitar advertir en estos casos.
- Una función declarada externa en un bloque y utilizada después de que termine el bloque.
- Una sentencia `switch` tiene un operando de tipo `long`.
- Una declaración de función que no es `static` sigue a una que sí es `static`. Algunos compiladores de C tradicional no aceptan esta construcción.
- El tipo ISO de una constante entera tiene una anchura o signo diferentes de los de su tipo tradicional. Esta advertencia solo se emite si la base de la constante es diez. Es decir, no se advierte sobre valores hexadecimales u octales, que típicamente representan patrones de bits.
- Se detecta el uso de concatenación de cadenas ISO.
- Inicialización de agregados automáticos.
- Conflictos de identificadores con etiquetas. C tradicional carece de un espacio de nombres separado para las etiquetas.
- Inicialización de uniones. Si el inicializador es cero, se omite la advertencia. Esto se hace suponiendo que el inicializador cero del código del usuario aparece condicionado, por ejemplo, a `__STDC__` para evitar advertencias de inicializador ausente, y se confía en la inicialización predeterminada a cero en el caso de C tradicional.
- Conversiones mediante prototipos entre valores de coma fija y coma flotante y viceversa. La ausencia de estos prototipos al compilar con C tradicional causa problemas graves. Este es un subconjunto de las advertencias de conversión posibles; para el conjunto completo utilícese `-Wtraditional-conversion`.
- Uso de definiciones de funciones al estilo ISO C. Esta advertencia intencionadamente *no* se emite para declaraciones de prototipos ni funciones variádicas, porque estas características de ISO C aparecen en el código cuando se utilizan las macros de compatibilidad con C tradicional de libiberty, `PARAMS` y `VPARAMS`. Esta advertencia tampoco se emite para funciones anidadas porque esa característica ya es una extensión de GCC y, por tanto, no resulta pertinente para la compatibilidad con C tradicional.

### -Wtraditional-conversion (solo C y Objective-C)

Advierte si un prototipo provoca una conversión de tipo distinta de la que se produciría para el mismo argumento en ausencia de un prototipo. Esto incluye conversiones de coma fija a coma flotante y viceversa, y conversiones que cambian la anchura o el signo de un argumento de coma fija, excepto cuando coinciden con la promoción predeterminada.

<!-- Marcas de índice del bloque 0034
@opindex Wshadow
@opindex Wno-shadow
@opindex Wno-shadow-ivar
@opindex Wshadow-ivar
@opindex Wshadow=global
@opindex Wno-shadow=global
@opindex Wshadow=local
@opindex Wno-shadow=local
@opindex Wshadow=compatible-local
@opindex Wno-shadow=compatible-local
@opindex Wlarger-than=
@opindex Wlarger-than-@var{byte-size}
@opindex Wno-larger-than
@opindex Wframe-larger-than=
@opindex Wno-frame-larger-than
@opindex Wno-frame-larger-than
@opindex Wfree-nonheap-object
@opindex Wno-free-nonheap-object
@opindex Wstack-usage
@opindex Wno-stack-usage
@opindex Wno-stack-usage
@opindex Wunsafe-loop-optimizations
@opindex Wno-unsafe-loop-optimizations
@opindex Wno-pedantic-ms-format
@opindex Wpedantic-ms-format
@opindex Wpointer-arith
@opindex Wno-pointer-arith
@opindex Wpointer-compare
@opindex Wno-pointer-compare
@opindex Wtsan
@opindex Wno-tsan
@opindex Wtype-limits
@opindex Wno-type-limits
@opindex Wabsolute-value
@opindex Wno-absolute-value
-->

### -Wdeclaration-after-statement (solo C y Objective-C)

Advierte cuando se encuentra una declaración después de una sentencia en un bloque. Esta construcción, conocida de C++, se introdujo con ISO C99 y GCC la permite de manera predeterminada. ISO C90 no la admite. Véase [Etiquetas y declaraciones mezcladas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Mixed-Labels-and-Declarations.html).

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wshadow

Advierte siempre que una variable local o una declaración de tipo oculta otra variable, parámetro, tipo, miembro de clase (en C++) o variable de instancia (en Objective-C), o cuando se oculta una función incorporada. Téngase en cuenta que, en C++, el compilador advierte si una variable local oculta un typedef explícito, pero no si oculta un struct, class o enum.

Si esta advertencia está habilitada, también incluye todos los casos de ocultación local. Esto significa que `-Wno-shadow=local` y `-Wno-shadow=compatible-local` se ignoran cuando se utiliza `-Wshadow`.
Equivale a `-Wshadow=global`.

### -Wno-shadow-ivar (solo Objective-C)

No advierte cuando una variable local oculta una variable de instancia en un método de Objective-C.

### -Wshadow=global

Advierte sobre cualquier ocultación.
Equivale a `-Wshadow`.

### -Wshadow=local

Advierte cuando una variable local oculta otra variable local o parámetro.

### -Wshadow=compatible-local

Advierte cuando una variable local oculta otra variable local o parámetro cuyo tipo es compatible con el de la variable que lo oculta. En C++, la compatibilidad de tipos significa aquí que el tipo de la variable que oculta puede convertirse al de la variable ocultada. La creación de este indicador (además de `-Wshadow=local`) se basa en la idea de que, cuando una variable local oculta otra de tipo incompatible, lo más probable es que sea intencionado, y no un error de programación o tipográfico, como se muestra en el siguiente ejemplo:

~~~cpp
for (SomeIterator i = SomeObj.begin(); i != SomeObj.end(); ++i)
{
  for (int i = 0; i < N; ++i)
  {
    ...
  }
  ...
}
~~~

Dado que las dos variables `i` del ejemplo anterior tienen tipos incompatibles, habilitar únicamente `-Wshadow=compatible-local` no emite una advertencia. Como sus tipos son incompatibles, si un programador utiliza accidentalmente una en lugar de la otra, se espera que la comprobación de tipos lo detecte y emita un error o una advertencia. Utilizar este indicador en lugar de `-Wshadow=local` puede reducir el número de advertencias provocadas por ocultaciones intencionadas.
Téngase en cuenta que esto también significa que ocultar `const char *i` mediante `char *i` no emite una advertencia.

Esta advertencia también está habilitada por `-Wshadow=local`.

### -Wlarger-than=byte-size

Advierte siempre que se define un objeto cuyo tamaño supera *byte-size*.
`-Wlarger-than=PTRDIFF_MAX` está habilitada de manera predeterminada.
Las advertencias controladas por esta opción pueden deshabilitarse especificando un *byte-size* de `SIZE_MAX` o superior, o mediante `-Wno-larger-than`.

También advierte sobre llamadas a funciones acotadas como `memchr` o `strnlen` que especifican un límite superior al mayor objeto posible, que de manera predeterminada es de `PTRDIFF_MAX` bytes. Estas advertencias solo pueden deshabilitarse mediante `-Wno-larger-than`.

### -Wno-larger-than

Deshabilita las advertencias de `-Wlarger-than=`. La opción equivale a `-Wlarger-than=SIZE_MAX` o superior.

### -Wframe-larger-than=byte-size

Advierte si el tamaño del marco de pila de una función supera *byte-size*.
El cálculo realizado para determinar el tamaño del marco de pila es aproximado y no conservador.
Los requisitos reales pueden ser algo superiores a *byte-size* incluso si no recibe una advertencia. Además, el compilador no incluye el espacio asignado mediante `alloca`, arrays de longitud variable o construcciones relacionadas al determinar si debe emitir una advertencia.
`-Wframe-larger-than=PTRDIFF_MAX` está habilitada de manera predeterminada.
Las advertencias controladas por la opción pueden deshabilitarse especificando un *byte-size* de `SIZE_MAX` o superior, o mediante `-Wno-frame-larger-than`.

### -Wno-frame-larger-than

Deshabilita las advertencias de `-Wframe-larger-than=`. La opción equivale a `-Wframe-larger-than=SIZE_MAX` o superior.

### -Wfree-nonheap-object

Advierte cuando se intenta liberar un objeto que no se asignó en el montón (heap), o cuando se utiliza un puntero que no fue devuelto por una llamada previa a la función de asignación correspondiente. Por ejemplo, dado que la llamada a `stpcpy` devuelve un puntero al carácter nulo final y no al comienzo del objeto, se diagnostica la llamada a `free` que aparece a continuación.

~~~c
void f (char *p)
{
  p = stpcpy (p, "abc");
  // ...
  free (p);   // warning
}
~~~

`-Wfree-nonheap-object` está incluida en `-Wall`.

### -Wstack-usage=byte-size

Advierte si el uso de pila de una función podría superar *byte-size*.
El cálculo realizado para determinar el uso de pila es conservador.
El compilador incluye todo espacio asignado mediante `alloca`, arrays de longitud variable o construcciones relacionadas al determinar si debe emitir una advertencia.

El mensaje concuerda con la salida de `-fstack-usage`.

- Si el uso de pila es totalmente estático, pero supera la cantidad especificada, el mensaje es:

~~~text
  warning: stack usage is 1120 bytes
~~~

- Si el uso de pila es (parcialmente) dinámico, pero está acotado, el mensaje es:

~~~text
  warning: stack usage might be 1648 bytes
~~~

- Si el uso de pila es (parcialmente) dinámico y no está acotado, el mensaje es:

~~~text
  warning: stack usage might be unbounded
~~~

`-Wstack-usage=PTRDIFF_MAX` está habilitada de manera predeterminada.
Las advertencias controladas por la opción pueden deshabilitarse especificando un *byte-size* de `SIZE_MAX` o superior, o mediante `-Wno-stack-usage`.

### -Wno-stack-usage

Deshabilita las advertencias de `-Wstack-usage=`. La opción equivale a `-Wstack-usage=SIZE_MAX` o superior.

### -Wunsafe-loop-optimizations

Advierte si el bucle no puede optimizarse porque el compilador no puede suponer nada sobre los límites de los índices del bucle. Con `-funsafe-loop-optimizations`, advierte si el compilador realiza tales suposiciones.

### -Wno-pedantic-ms-format (solo objetivos MinGW)

Cuando se utiliza en combinación con `-Wformat` y `-pedantic` sin extensiones GNU, esta opción deshabilita las advertencias relativas a los especificadores de anchura de formato no ISO de `printf` / `scanf`, `I32`, `I64` e `I`, utilizados en objetivos Windows, que dependen del entorno de ejecución de MS.

### -Wpointer-arith

Advierte sobre todo aquello que depende del «tamaño» de un tipo de función o de `void`. GNU C asigna a estos tipos un tamaño de 1, por conveniencia en los cálculos con punteros `void *` y punteros a funciones. En C++, advierte también cuando una operación aritmética implica `NULL`. Esta advertencia también está habilitada por `-Wpedantic`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wno-pointer-compare

No advierte si se compara un puntero con una constante de carácter cero. Esto suele significar que se pretendía desreferenciar el puntero. Por ejemplo:

~~~c
const char *p = foo ();
if (p == '\0')
  return 42;
~~~

Téngase en cuenta que el código anterior no es válido en C++11.

Esta advertencia está habilitada de manera predeterminada.

### -Wno-tsan

Deshabilita las advertencias sobre características no admitidas por ThreadSanitizer.

ThreadSanitizer no admite `std::atomic_thread_fence` y puede informar de falsos positivos.

### -Wtype-limits

Advierte si una comparación siempre es verdadera o siempre falsa debido al intervalo limitado del tipo de datos, pero no advierte para expresiones constantes. Por ejemplo, advierte si una variable sin signo se compara con cero mediante `<` o `>=`. Esta advertencia también está habilitada por `-Wextra`.

### -Wabsolute-value (solo C y Objective-C)

Advierte sobre llamadas a funciones estándar que calculan el valor absoluto de un argumento cuando existe una función estándar más apropiada.
Por ejemplo, llamar a `abs(3.14)` activa la advertencia porque la función apropiada para calcular el valor absoluto de un argumento double es `fabs`. La opción también activa advertencias cuando el argumento de una llamada a una función de este tipo tiene un tipo sin signo. Esta advertencia puede suprimirse mediante una conversión explícita de tipo y también está habilitada por `-Wextra`.

<!-- @include cppwarnopts.texi: se desarrolla a continuación en el bloque 0035. -->

<!-- Marcas de índice del bloque 0035
@opindex Wcomment
@opindex Wno-comment
@opindex Wcomments
@opindex Wno-comments
@opindex Wtrigraphs
@opindex Wno-trigraphs
@opindex Wundef
@opindex Wno-undef
@opindex Wexpansion-to-defined
@opindex Wno-expansion-to-defined
@opindex Wunused-macros
@opindex Wno-unused-macros
@opindex Wno-endif-labels
@opindex Wendif-labels
-->

<!-- Fuente incluida: gcc/doc/cppwarnopts.texi, líneas 1–87, blob 354336c5b9091ec7ddc45ac928b7ad3b0070e3bc.
Copyright (C) 1999-2026 Free Software Foundation, Inc.
Forma parte de los manuales de CPP y GCC. Para las condiciones de copia, véase gcc.texi.
Opciones que afectan a las advertencias del preprocesador.
Si se incluye este archivo con el indicador cppmanual activado, se formatea para el manual de CPP; en caso contrario, para el manual principal de GCC.
-->

### -Wcomment / -Wcomments

Advierte cuando aparece una secuencia de inicio de comentario `/*` dentro de un comentario `/*`, o cuando aparece una barra invertida seguida de un salto de línea dentro de un comentario `//`.
Esta advertencia está habilitada por `-Wall`.

<!-- @anchor{Wtrigraphs} -->

### -Wtrigraphs

Advierte si se encuentran trígrafos que podrían cambiar el significado del programa. No se advierte sobre los trígrafos dentro de comentarios, salvo aquellos que formarían saltos de línea escapados.

Esta opción está implícita en `-Wall`. Si no se especifica `-Wall`, esta opción sigue habilitada a menos que estén habilitados los trígrafos. Para obtener la conversión de trígrafos sin advertencias, pero mantener las demás advertencias de `-Wall`, utilícese `-trigraphs -Wall -Wno-trigraphs`.

### -Wundef

Advierte si se evalúa un identificador no definido en una directiva `#if`.
Dichos identificadores se sustituyen por cero.

### -Wexpansion-to-defined

Advierte siempre que se encuentra `defined` en la expansión de una macro (incluido el caso en que la macro se expande mediante una directiva `#if`).
Este uso no es portable.
Esta advertencia también está habilitada por `-Wpedantic` y `-Wextra`.

### -Wunused-macros

Advierte sobre macros definidas en el archivo principal que no se utilizan. Una macro se considera *utilizada* si se expande o se comprueba su existencia al menos una vez.
El preprocesador también advierte si la macro no se ha utilizado en el momento en que se redefine o se elimina su definición.

No se advierte sobre las macros incorporadas, las macros definidas en la línea de órdenes ni las macros definidas en archivos incluidos.

*Nota:* si una macro se utiliza realmente, pero solo en bloques condicionales omitidos, el preprocesador informa de que no se utiliza. Para evitar la advertencia en tal caso, podría mejorar el ámbito de la definición de la macro, por ejemplo, trasladándola al primer bloque omitido.
Como alternativa, podría introducir un uso ficticio con algo como:

~~~c
#if defined the_macro_causing_the_warning
#endif
~~~

### -Wno-endif-labels

No advierte cuando un `#else` o un `#endif` van seguidos de texto.
Esto ocurre a veces en programas antiguos con código de la forma:

~~~c
#if FOO
...
#else FOO
...
#endif FOO
~~~

El segundo y el tercer `FOO` deberían estar en comentarios.
Esta advertencia está habilitada de manera predeterminada.

<!-- Fin de la inclusión cppwarnopts.texi; se retoma invoke.texi en el bloque 0036. -->

<!-- Marcas de índice del bloque 0036
@opindex Wbad-function-cast
@opindex Wno-bad-function-cast
@opindex Wc90-c99-compat
@opindex Wno-c90-c99-compat
@opindex Wc99-c11-compat
@opindex Wno-c99-c11-compat
@opindex Wc11-c23-compat
@opindex Wno-c11-c23-compat
@opindex Wc11-c2x-compat
@opindex Wno-c11-c2x-compat
@opindex Wc23-c2y-compat
@opindex Wno-c23-c2y-compat
@opindex Wc++-compat
@opindex Wno-c++-compat
@opindex Wc++11-compat
@opindex Wno-c++11-compat
@opindex Wc++14-compat
@opindex Wno-c++14-compat
@opindex Wc++17-compat
@opindex Wno-c++17-compat
@opindex Wc++20-compat
@opindex Wno-c++20-compat
@opindex Wc++26-compat
@opindex Wno-c++26-compat
@opindex Wc++11-extensions
@opindex Wno-c++11-extensions
@opindex Wc++14-extensions
@opindex Wno-c++14-extensions
@opindex Wc++17-extensions
@opindex Wno-c++17-extensions
@opindex Wc++20-extensions
@opindex Wno-c++20-extensions
@opindex Wc++23-extensions
@opindex Wno-c++23-extensions
@opindex Wc++26-extensions
@opindex Wno-c++26-extensions
@opindex Wcast-qual
@opindex Wno-cast-qual
@opindex Wcast-align
@opindex Wno-cast-align
@opindex Wcast-align=strict
@opindex Wno-cast-align=strict
@opindex Wcast-function-type
@opindex Wno-cast-function-type
@opindex Wcast-user-defined
@opindex Wno-cast-user-defined
@opindex Wwrite-strings
@opindex Wno-write-strings
@opindex Wclobbered
@opindex Wno-clobbered
@opindex Wcomplain-wrong-lang
@opindex Wno-complain-wrong-lang
-->

### -Wbad-function-cast (solo C y Objective-C)

Advierte cuando se convierte una llamada a función a un tipo que no coincide.
Por ejemplo, advierte si una llamada a una función que devuelve un tipo entero se convierte a un tipo puntero.

### -Wc90-c99-compat (solo C y Objective-C)

Advierte sobre características no presentes en ISO C90, pero presentes en ISO C99.
Por ejemplo, advierte sobre el uso de arrays de longitud variable, el tipo `long long`, el tipo `bool`, literales compuestos, inicializadores designados, etc. Esta opción es independiente del modo de estándar. Las advertencias se deshabilitan en la expresión que sigue a `__extension__`.

### -Wc99-c11-compat (solo C y Objective-C)

Advierte sobre características no presentes en ISO C99, pero presentes en ISO C11.
Por ejemplo, advierte sobre el uso de estructuras y uniones anónimas, el calificador de tipo `_Atomic`, el especificador de clase de almacenamiento `_Thread_local`, el especificador `_Alignas`, el operador `Alignof`, la palabra clave `_Generic`, etc. Esta opción es independiente del modo de estándar. Las advertencias se deshabilitan en la expresión que sigue a `__extension__`.

### -Wc11-c23-compat / -Wc11-c2x-compat (solo C y Objective-C)

Advierte sobre características no presentes en ISO C11, pero presentes en ISO C23.
Por ejemplo, advierte sobre la omisión de la cadena en `_Static_assert`, el uso de la sintaxis `[[]]` para atributos, el uso de tipos de coma flotante decimal, etc. Esta opción es independiente del modo de estándar.
Las advertencias se deshabilitan en la expresión que sigue a `__extension__`. El nombre `-Wc11-c2x-compat` está obsoleto.

Cuando no se compila en modo C23, estas advertencias se convierten en errores mediante `-pedantic-errors`.

### -Wc23-c2y-compat (solo C y Objective-C)

Advierte sobre características no presentes en ISO C23, pero presentes en ISO C2Y.
Por ejemplo, advierte sobre la selección mediante `_Generic` con un nombre de tipo en lugar de una expresión. Esta opción es independiente del modo de estándar.
Las advertencias se deshabilitan en la expresión que sigue a `__extension__`.

Cuando no se compila en modo C2Y, estas advertencias se convierten en errores mediante `-pedantic-errors`.

### -Wc++-compat (solo C y Objective-C)

Advierte sobre construcciones de ISO C que quedan fuera del subconjunto común de ISO C e ISO C++, por ejemplo, la solicitud de conversión implícita de `void *` a un puntero a un tipo distinto de `void`.

### -Wc++11-compat (solo C++ y Objective-C++)

Advierte sobre construcciones de C++ cuyo significado difiere entre ISO C++ 1998 e ISO C++ 2011; por ejemplo, identificadores de ISO C++ 1998 que son palabras clave en ISO C++ 2011. Esta advertencia activa `-Wnarrowing` y está habilitada por `-Wall`.

### -Wc++14-compat (solo C++ y Objective-C++)

Advierte sobre construcciones de C++ cuyo significado difiere entre ISO C++ 2011 e ISO C++ 2014. Esta advertencia está habilitada por `-Wall`.

### -Wc++17-compat (solo C++ y Objective-C++)

Advierte sobre construcciones de C++ cuyo significado difiere entre ISO C++ 2014 e ISO C++ 2017. Esta advertencia está habilitada por `-Wall`.

### -Wc++20-compat (solo C++ y Objective-C++)

Advierte sobre construcciones de C++ cuyo significado difiere entre ISO C++ 2017 e ISO C++ 2020. Esta advertencia está habilitada por `-Wall`.

### -Wc++26-compat (solo C++ y Objective-C++)

Advierte sobre construcciones de C++ cuyo significado difiere entre ISO C++ 2023 y el próximo ISO C++ 2026. Esta advertencia está habilitada por `-Wall`.

### -Wno-c++11-extensions (solo C++ y Objective-C++)

No advierte sobre construcciones de C++11 en código que se está compilando con un estándar de C++ anterior. Incluso sin esta opción, algunas construcciones de C++11 solo se diagnosticarán si se utiliza `-Wpedantic`.

### -Wno-c++14-extensions (solo C++ y Objective-C++)

No advierte sobre construcciones de C++14 en código que se está compilando con un estándar de C++ anterior. Incluso sin esta opción, algunas construcciones de C++14 solo se diagnosticarán si se utiliza `-Wpedantic`.

### -Wno-c++17-extensions (solo C++ y Objective-C++)

No advierte sobre construcciones de C++17 en código que se está compilando con un estándar de C++ anterior. Incluso sin esta opción, algunas construcciones de C++17 solo se diagnosticarán si se utiliza `-Wpedantic`.

### -Wno-c++20-extensions (solo C++ y Objective-C++)

No advierte sobre construcciones de C++20 en código que se está compilando con un estándar de C++ anterior. Incluso sin esta opción, algunas construcciones de C++20 solo se diagnosticarán si se utiliza `-Wpedantic`.

### -Wno-c++23-extensions (solo C++ y Objective-C++)

No advierte sobre construcciones de C++23 en código que se está compilando con un estándar de C++ anterior. Incluso sin esta opción, algunas construcciones de C++23 solo se diagnosticarán si se utiliza `-Wpedantic`.

### -Wno-c++26-extensions (solo C++ y Objective-C++)

No advierte sobre construcciones de C++26 en código que se está compilando con un estándar de C++ anterior. Incluso sin esta opción, algunas construcciones de C++26 solo se diagnosticarán si se utiliza `-Wpedantic`.

### -Wcast-qual

Advierte siempre que se convierte un puntero de modo que se elimina un calificador de tipo del tipo apuntado. Por ejemplo, advierte si un `const char *` se convierte a un `char *` ordinario.

También advierte al realizar una conversión que introduce un calificador de tipo de manera insegura. Por ejemplo, convertir `char **` a `const char **` es inseguro, como en este ejemplo:

~~~c
  /* p is char ** value.  */
  const char **q = (const char **) p;
  /* Assignment of readonly string to const char * is OK.  */
  *q = "string";
  /* Now char** pointer points to read-only memory.  */
  **p = 'b';
~~~

### -Wcast-align

Advierte siempre que se convierte un puntero de tal manera que aumenta la alineación requerida del tipo apuntado. Por ejemplo, advierte si un `char *` se convierte a `int *` en máquinas en las que solo se puede acceder a enteros en límites de dos o cuatro bytes.

### -Wcast-align=strict

Advierte siempre que se convierte un puntero de tal manera que aumenta la alineación requerida del tipo apuntado. Por ejemplo, advierte si un `char *` se convierte a `int *` independientemente de la máquina objetivo.

### -Wcast-function-type

Advierte cuando un puntero a función se convierte a un puntero a función incompatible.
En una conversión que implique tipos de función con una lista de argumentos variable, solo se consideran los tipos de los argumentos iniciales que se proporcionan.
Cualquier parámetro de tipo puntero coincide con cualquier otro de tipo puntero. Se ignoran las diferencias inocuas entre tipos enteros, como `int` frente a `long` en objetivos ILP32. Del mismo modo, se ignoran los calificadores de tipo. El tipo de función `void (*) (void)` es especial y coincide con todo, lo que puede utilizarse para suprimir esta advertencia.
En una conversión que implique tipos puntero a miembro, esta advertencia se emite siempre que la conversión cambia el tipo del puntero a miembro.
Esta advertencia está habilitada por `-Wextra`.

### -Wcast-user-defined

Advierte cuando una conversión a un tipo referencia no implica una conversión definida por el usuario que el programador podría esperar que se llamara.

~~~cpp
struct A { operator const int&(); } a;
auto r = (int&)a; // warning
~~~

Esta advertencia está habilitada de manera predeterminada.

### -Wwrite-strings

Al compilar C, asigna a las constantes de cadena el tipo `const char[length]` de modo que copiar la dirección de una de ellas a un puntero `char *` no `const` produzca una advertencia. Estas advertencias ayudan a encontrar en tiempo de compilación código que puede intentar escribir en una constante de cadena, pero solo si se ha tenido mucho cuidado al utilizar `const` en declaraciones y prototipos. De lo contrario, solo resulta una molestia. Por eso no hicimos que `-Wall` solicitara estas advertencias.

Al compilar C++, advierte sobre la conversión obsoleta de literales de cadena a `char *`. Esta advertencia está habilitada de manera predeterminada para los programas C++.

Esta advertencia se convierte en error mediante `-pedantic-errors` en modo C++11 o posterior.

### -Wclobbered

Advierte sobre variables que podrían ser modificadas por `longjmp` o `vfork`. Esta advertencia también está habilitada por `-Wextra`.

<!-- Marcas de índice del bloque 0037
@opindex Wcompare-distinct-pointer-types
@opindex Wno-compare-distinct-pointer-types
@opindex Wconversion
@opindex Wno-conversion
@opindex Wdangling-else
@opindex Wno-dangling-else
@opindex Wdangling-pointer
@opindex Wno-dangling-pointer
@opindex Wdate-time
@opindex Wno-date-time
@opindex Wempty-body
@opindex Wno-empty-body
@opindex Wendif-labels
@opindex Wno-endif-labels
@opindex Wenum-compare
@opindex Wno-enum-compare
@opindex Wenum-conversion
@opindex Wno-enum-conversion
@opindex Wenum-int-mismatch
@opindex Wno-enum-int-mismatch
@opindex Wjump-misses-init
@opindex Wno-jump-misses-init
@opindex Wsign-compare
@opindex Wno-sign-compare
@cindex warning for comparison of signed and unsigned values
@cindex comparison of signed and unsigned values, warning
@cindex signed and unsigned values, comparison warning
@opindex Wsign-conversion
@opindex Wno-sign-conversion
@opindex Wflex-array-member-not-at-end
@opindex Wno-flex-array-member-not-at-end
@opindex Wfloat-conversion
@opindex Wno-float-conversion
@opindex Wno-scalar-storage-order
@opindex Wscalar-storage-order
@opindex Wsizeof-array-div
@opindex Wno-sizeof-array-div
-->

### -Wno-complain-wrong-lang

De manera predeterminada, los frontales de los lenguajes emiten un diagnóstico cuando una opción de línea de órdenes es válida, pero no resulta aplicable a ese frontal.
Esto puede deshabilitarse con `-Wno-complain-wrong-lang`, lo cual resulta útil principalmente cuando se invoca un único controlador del compilador para varios archivos fuente escritos en distintos lenguajes, por ejemplo:

~~~text
$ g++ -fno-rtti a.cc b.f90
~~~

El controlador `g++` invoca el frontal de C++ para compilar `a.cc` y el frontal de Fortran para compilar `b.f90`.
Este último frontal emite el diagnóstico `f951: Warning: command-line option '-fno-rtti' is valid for C++/D/ObjC++ but not for Fortran`, que puede deshabilitarse con `-Wno-complain-wrong-lang`.

Esta opción también puede utilizarse para deshabilitar advertencias como `cc1plus: note: CTF debug info requested, but not supported for 'GNU C++20' frontend`, producidas por `-gctf` o `-gsctf` para lenguajes no admitidos.

### -Wcompare-distinct-pointer-types (solo C y Objective-C)

Advierte si se comparan punteros de tipos distintos sin una conversión explícita. Esta advertencia está habilitada de manera predeterminada.

### -Wconversion

Advierte sobre conversiones implícitas que pueden alterar un valor. Esto incluye conversiones entre reales y enteros, como `abs (x)` cuando `x` es `double`; conversiones entre tipos con signo y sin signo, como `unsigned ui = -1`; y conversiones a tipos más pequeños, como `sqrtf (M_PI)`. No advierte sobre conversiones explícitas como `abs ((int) x)` y `ui = (unsigned) -1`, ni si la conversión no modifica el valor, como en `abs (2.0)`. Las advertencias sobre conversiones entre enteros con signo y sin signo pueden deshabilitarse mediante `-Wno-sign-conversion`.

Para C++, advierte también sobre resoluciones de sobrecarga confusas para conversiones definidas por el usuario y sobre conversiones que nunca utilizan un operador de conversión de tipo: conversiones a `void`, al mismo tipo, a una clase base o a una referencia a ellos. Las advertencias sobre conversiones entre enteros con signo y sin signo están deshabilitadas de manera predeterminada en C++, salvo que se habilite explícitamente `-Wsign-conversion`.

Las advertencias sobre conversiones del resultado de operaciones aritméticas en un tipo pequeño de vuelta a ese tipo solo se emiten con `-Warith-conversion`.

### -Wdangling-else

Advierte sobre construcciones en las que puede existir confusión acerca de a qué sentencia `if` pertenece una rama `else`. He aquí un ejemplo:

~~~c
{
  if (a)
    if (b)
      foo ();
  else
    bar ();
}
~~~

En C/C++, cada rama `else` pertenece a la sentencia `if` más interna posible, que en este ejemplo es `if (b)`. A menudo esto no es lo que esperaba el programador, como ilustra el sangrado que eligió en el ejemplo anterior. Cuando existe la posibilidad de esta confusión, GCC emite una advertencia si se especifica este indicador. Para eliminarla, añádanse llaves explícitas alrededor de la sentencia `if` más interna, de modo que el `else` no pueda pertenecer al `if` que la contiene. El código resultante tiene este aspecto:

~~~c
{
  if (a)
    {
      if (b)
        foo ();
      else
        bar ();
    }
}
~~~

Esta advertencia está habilitada por `-Wparentheses`.

### -Wdangling-pointer / -Wdangling-pointer=n

Advierte sobre usos de punteros (o referencias de C++) a objetos con duración de almacenamiento automática después de que haya terminado su vida útil. Esto incluye variables locales declaradas en bloques anidados, literales compuestos y otros objetos temporales sin nombre. Además, advierte sobre el almacenamiento de la dirección de tales objetos en punteros que escapan de su ámbito. La advertencia está habilitada en todos los niveles de optimización, pero puede producir resultados diferentes con y sin optimización.

#### -Wdangling-pointer=1

En el nivel 1, la advertencia solo diagnostica usos incondicionales de punteros colgantes.

#### -Wdangling-pointer=2

En el nivel 2, además de usos incondicionales, la advertencia diagnostica también usos condicionales de punteros colgantes.

La forma abreviada `-Wdangling-pointer` equivale a `-Wdangling-pointer=2`, mientras que `-Wno-dangling-pointer` y `-Wdangling-pointer=0` tienen el mismo efecto de deshabilitar las advertencias.
`-Wdangling-pointer=2` está incluida en `-Wall`.

Este ejemplo activa la advertencia en el nivel 1; se hace referencia incondicionalmente a la dirección del objeto temporal sin nombre fuera de su ámbito.

~~~c
char f (char c1, char c2, char c3)
{
  char *p;
  {
    p = (char[]) { c1, c2, c3 };
  }
  // warning: using dangling pointer 'p' to an unnamed temporary
  return *p;
}
~~~

En la siguiente función, el almacenamiento de la dirección de la variable local `x` en el puntero escapado `*p` activa la advertencia en el nivel 1.

~~~c
void g (int **p)
{
  int x = 7;
  // warning: storing the address of local variable 'x' in '*p'
  *p = &x;
}
~~~

En este ejemplo, el array *a* está fuera de su ámbito cuando se utiliza el puntero *s*. Puesto que el código que establece `s` es condicional, la advertencia se activa en el nivel 2.

~~~c
extern void frob (const char *);
void h (char *s)
{
  if (!s)
    {
      char a[12] = "tmpname";
      s = a;
    }
  // warning: dangling pointer 's' to 'a' may be used
  frob (s);
}
~~~

### -Wdate-time

Advierte cuando se encuentran las macros `__TIME__`, `__DATE__` o `__TIMESTAMP__`, ya que podrían impedir compilaciones reproducibles idénticas bit a bit.

### -Wempty-body

Advierte si aparece un cuerpo vacío en una sentencia `if`, `else` o `do while`. Esta advertencia también está habilitada por `-Wextra`.

### -Wno-endif-labels

No advierte sobre tokens sobrantes después de `#else` y `#endif`.

### -Wenum-compare

Advierte sobre una comparación entre valores de distintos tipos enumerados.
En C++ también se diagnostican las discordancias de tipos enumerados en expresiones condicionales, y la advertencia está habilitada de manera predeterminada. En C, esta advertencia está habilitada por `-Wall`.

### -Wenum-conversion

Advierte cuando un valor de tipo enumerado se convierte implícitamente a otro tipo enumerado. Esta advertencia está habilitada por `-Wextra` en C.

### -Wenum-int-mismatch (solo C y Objective-C)

Advierte sobre discordancias entre un tipo enumerado y un tipo entero en declaraciones. Por ejemplo:

~~~c
enum E { l = -1, z = 0, g = 1 };
int foo(void);
enum E foo(void);
~~~

En C, un tipo enumerado es compatible con `char`, un tipo entero con signo o un tipo entero sin signo. Sin embargo, puesto que la elección del tipo subyacente de un tipo enumerado está definida por la implementación, tales discordancias pueden ocasionar problemas de portabilidad. En C++, tales discordancias constituyen un error. En C, esta advertencia está habilitada por `-Wall` y `-Wc++-compat`.

### -Wjump-misses-init (solo C y Objective-C)

Advierte si una sentencia `goto` o una sentencia `switch` salta hacia delante pasando por encima de la inicialización de una variable, o salta hacia atrás hasta una etiqueta situada después de que la variable haya sido inicializada. Solo advierte sobre variables que se inicializan cuando se declaran. Esta advertencia solo se admite para C y Objective-C; en C++ esta clase de salto constituye en cualquier caso un error.

`-Wjump-misses-init` está incluida en `-Wc++-compat`. Puede deshabilitarse con la opción `-Wno-jump-misses-init`.

### -Wsign-compare

Advierte cuando una comparación entre valores con signo y sin signo podría producir un resultado incorrecto al convertir el valor con signo a uno sin signo.
En C++, esta advertencia también está habilitada por `-Wall`. En C, también está habilitada por `-Wextra`.

### -Wsign-conversion

Advierte sobre conversiones implícitas que pueden cambiar el signo de un valor entero, como asignar una expresión de entero con signo a una variable de entero sin signo. Una conversión explícita silencia la advertencia. En C, esta opción también está habilitada por `-Wconversion`.

### -Wflex-array-member-not-at-end (solo C y C++)

Advierte cuando una estructura que contiene como último campo un miembro de array flexible de C99 no se encuentra al final de otra estructura.
Esta advertencia diagnostica, por ejemplo:

~~~c
struct flex  { int length; char data[]; };
struct mid_flex { int m; struct flex flex_data; int n; };
~~~

### -Wfloat-conversion

Advierte sobre conversiones implícitas que reducen la precisión de un valor real.
Esto incluye conversiones de reales a enteros y de valores reales de mayor precisión a valores reales de menor precisión. Esta opción también está habilitada por `-Wconversion`.

### -Wno-scalar-storage-order

No advierte sobre construcciones sospechosas que implican un orden de almacenamiento escalar inverso.

<!-- Marcas de índice del bloque 0038
@opindex Wsizeof-pointer-div
@opindex Wno-sizeof-pointer-div
@opindex Wsizeof-pointer-memaccess
@opindex Wno-sizeof-pointer-memaccess
@opindex Wsizeof-array-argument
@opindex Wno-sizeof-array-argument
@opindex Wmemset-elt-size
@opindex Wno-memset-elt-size
@opindex Wmemset-transposed-args
@opindex Wno-memset-transposed-args
@opindex Waddress
@opindex Wno-address
@opindex Waddress-of-packed-member
@opindex Wno-address-of-packed-member
@opindex Wlogical-op
@opindex Wno-logical-op
@opindex Wlogical-not-parentheses
@opindex Wno-logical-not-parentheses
@opindex Waggregate-return
@opindex Wno-aggregate-return
@opindex Wno-aggressive-loop-optimizations
@opindex Waggressive-loop-optimizations
@opindex Wno-attributes
@opindex Wattributes
@opindex Wno-builtin-declaration-mismatch
@opindex Wbuiltin-declaration-mismatch
@opindex Wno-builtin-macro-redefined
@opindex Wbuiltin-macro-redefined
@opindex Wkeyword-macro
@opindex Wno-keyword-macro
@opindex Wfree-labels
@opindex Wno-free-labels
@opindex Wheader-guard
@opindex Wno-header-guard
-->

### -Wsizeof-array-div

Advierte sobre divisiones de dos operadores `sizeof` cuando el primero se aplica a un array y el divisor no es igual al tamaño de un elemento del array. En tal caso, el cálculo no proporcionará el número de elementos del array, que es probablemente lo que pretendíal usuario. Esta advertencia se emite, por ejemplo, en:

~~~c
int fn ()
{
  int arr[10];
  return sizeof (arr) / sizeof (short);
}
~~~

Esta advertencia está habilitada por `-Wall`.

### -Wsizeof-pointer-div

Advierte sobre divisiones sospechosas de dos expresiones `sizeof` que dividen el tamaño del puntero por el tamaño del elemento, que es la forma habitual de calcular el número de elementos de un array, pero que no funciona correctamente con punteros. Esta advertencia se emite, por ejemplo, para `sizeof (ptr) / sizeof (ptr[0])` si `ptr` no es un array, sino un puntero. Esta advertencia está habilitada por `-Wall`.

### -Wsizeof-pointer-memaccess

Advierte sobre parámetros de longitud sospechosos de determinadas funciones incorporadas de cadenas y memoria cuando el argumento utiliza `sizeof`. Esta advertencia se activa, por ejemplo, para `memset (ptr, 0, sizeof (ptr));` si `ptr` no es un array, sino un puntero, y sugiere una posible corrección, o para `memcpy (&foo, ptr, sizeof (&foo));`. `-Wsizeof-pointer-memaccess` advierte también sobre llamadas a funciones de copia acotada de cadenas como `strncat` o `strncpy` que especifican como límite una expresión `sizeof` del array de origen. Por ejemplo, en la siguiente función la llamada a `strncat` especifica como límite el tamaño de la cadena de origen. Esto es casi con seguridad un error y, por ello, se diagnostica la llamada.

~~~c
void make_file (const char *name)
{
  char path[PATH_MAX];
  strncpy (path, name, sizeof path - 1);
  strncat (path, ".text", sizeof ".text");
  ...
}
~~~

La opción `-Wsizeof-pointer-memaccess` está habilitada por `-Wall`.

### -Wno-sizeof-array-argument

No advierte cuando el operador `sizeof` se aplica a un parámetro declarado como array en una definición de función. Esta advertencia está habilitada de manera predeterminada para los programas C y C++.

### -Wmemset-elt-size

Advierte sobre llamadas sospechosas a la función incorporada `memset` cuando el primer argumento hace referencia a un array y el tercer argumento es un número igual al número de elementos, pero no al tamaño del array en memoria. Esto indica que el usuario ha omitido una multiplicación por el tamaño del elemento. Esta advertencia está habilitada por `-Wall`.

### -Wmemset-transposed-args

Advierte sobre llamadas sospechosas a la función incorporada `memset` en las que el segundo argumento no es cero y el tercero es cero. Por ejemplo, se diagnostica la llamada `memset (buf, sizeof buf, 0)` porque se pretendía escribir `memset (buf, 0, sizeof buf)`. El diagnóstico solo se emite si el tercer argumento es un cero literal. De lo contrario, si es una expresión que se reduce a cero o una conversión de cero a algún tipo, es mucho menos probable que los argumentos se hayan intercambiado por error y no se emite ninguna advertencia. Esta advertencia está habilitada por `-Wall`.

### -Waddress

Advierte sobre usos sospechosos de expresiones de dirección. Entre ellos se incluye comparar la dirección de una función o de un objeto declarado con la constante de puntero nulo, como en:

~~~c
void f (void);
void g (void)
{
  if (!f)   // warning: expression evaluates to false
    abort ();
}
~~~

comparaciones de un puntero con un literal de cadena, como en:

~~~c
void f (const char *x)
{
  if (x == "abc")   // warning: expression evaluates to false
    puts ("equal");
}
~~~

y comprobaciones de igualdad con nulo de los resultados de la suma o resta de punteros, como en:

~~~c
void f (const int *p, int i)
{
  return p + i == NULL;
}
~~~

Estos usos suelen indicar un error del programador: la dirección de la mayoría de las funciones y objetos se evalúa necesariamente como verdadera (la excepción son los símbolos débiles), por lo que su uso en una condición podría indicar que faltan los paréntesis de una llamada a función o la desreferenciación de una expresión de array. El subconjunto de la advertencia relativo a punteros a objetos puede suprimirse convirtiendo el operando de tipo puntero a un tipo entero como `intptr_t` o `uintptr_t`.
Las comparaciones con literales de cadena producen un comportamiento no especificado, no son portables y sugieren que se pretendía llamar a `strcmp`.
La advertencia se suprime si la expresión sospechosa es resultado de la expansión de una macro.
La advertencia `-Waddress` está habilitada por `-Wall`.

### -Wno-address-of-packed-member

No advierte cuando se toma la dirección de un miembro empaquetado de una estructura o unión, lo que normalmente da lugar a un valor de puntero no alineado. Está habilitada de manera predeterminada.

### -Wlogical-op

Advierte sobre usos sospechosos de operadores lógicos en expresiones.
Esto incluye utilizar operadores lógicos en contextos en los que probablemente se esperaba un operador bit a bit. También advierte cuando los operandos de un operador lógico son iguales:

~~~c
extern int a;
if (a < 0 && a < 0) { ... }
~~~

### -Wlogical-not-parentheses

Advierte sobre la negación lógica utilizada en el operando del lado izquierdo de una comparación. Esta opción no advierte si el operando derecho se considera una expresión booleana. Su finalidad es detectar código sospechoso como el siguiente:

~~~c
int a;
...
if (!a > 1) { ... }
~~~

Es posible suprimir la advertencia encerrando entre paréntesis el lado izquierdo (LHS):

~~~c
if ((!a) > 1) { ... }
~~~

Esta advertencia está habilitada por `-Wall`.

### -Waggregate-return

Advierte si se define o se llama a alguna función que devuelve estructuras o uniones. (En los lenguajes en los que puede devolverse un array, esto también provoca una advertencia).

### -Wno-aggressive-loop-optimizations

No advierte si el compilador detecta comportamiento indefinido en un bucle con un número constante de iteraciones. `-Waggressive-loop-optimizations` está habilitada de manera predeterminada.

### -Wno-attributes

No advierte si se utiliza un `__attribute__` inesperado, como atributos no reconocidos, atributos de función aplicados a variables, etc. Esto no impide que se produzcan errores por el uso incorrecto de atributos admitidos.

Las advertencias sobre usos mal formados de atributos estándar se convierten en errores mediante `-pedantic-errors`.

Además, con `-Wno-attributes=` es posible suprimir advertencias sobre atributos con ámbito desconocidos (en C++11 y C23). Por ejemplo, `-Wno-attributes=vendor::attr` deshabilita la advertencia sobre la siguiente declaración:

~~~cpp
[[vendor::attr]] void f();
~~~

También es posible deshabilitar la advertencia sobre todos los atributos de un espacio de nombres mediante `-Wno-attributes=vendor::`, lo cual evita advertencias sobre ambas declaraciones:

~~~cpp
[[vendor::safe]] void f();
[[vendor::unsafe]] void f2();
~~~

Téngase en cuenta que `-Wno-attributes=` no implica `-Wno-attributes`.

### -Wno-builtin-declaration-mismatch

Advierte si una función incorporada se declara con una firma incompatible o como algo que no es una función, o cuando se llama a una función incorporada declarada con un tipo que no incluye un prototipo, con argumentos cuyos tipos promocionados no coinciden con los esperados por la función. Cuando se especifica `-Wextra`, advierte también si una función incorporada que recibe argumentos se declara sin prototipo. La advertencia `-Wbuiltin-declaration-mismatch` está habilitada de manera predeterminada. Para evitarla, inclúyase la cabecera apropiada para que los prototipos de las funciones incorporadas estén en el ámbito.

Por ejemplo, la llamada a `memset` de abajo recibe un diagnóstico de la advertencia porque la función espera un valor de tipo `size_t` como argumento, pero el tipo de `32` es `int`. Con `-Wextra`, también se diagnostica la declaración de la función.

~~~c
extern void* memset ();
void f (void *d)
{
  memset (d, '\0', 32);
}
~~~

### -Wno-builtin-macro-redefined

No advierte si se redefinen determinadas macros incorporadas. Esto suprime las advertencias por redefinir `__TIMESTAMP__`, `__TIME__`, `__DATE__`, `__FILE__` y `__BASE_FILE__`.

### -Wkeyword-macro

Advierte si se define una palabra clave como macro o se elimina su definición.
En C++ también se diagnostican identificadores con significado especial o identificadores de atributos estándar. Esta advertencia está habilitada de manera predeterminada para C++26 si se especifica `-Wpedantic`, y emite en ese caso un diagnóstico pedante (pedwarn).

### -Wfree-labels (solo C y Objective-C)

Advierte si una etiqueta se aplica a algo que no es una sentencia, o aparece al final de una sentencia compuesta. Tales etiquetas están permitidas en C23 y dialectos posteriores de C, y están disponibles como extensión de GCC en todos los demás dialectos.

Esta advertencia también está habilitada por `-Wc11-c23-compat`. Se convierte en error si se compila para una versión de C anterior a C23 mediante `-pedantic-errors`.

<!-- Marcas de índice del bloque 0039
@opindex Wstrict-prototypes
@opindex Wno-strict-prototypes
@opindex Wold-style-declaration
@opindex Wno-old-style-declaration
@opindex Wold-style-definition
@opindex Wno-old-style-definition
@opindex Wmultiple-parameter-fwd-decl-lists
@opindex Wno-multiple-parameter-fwd-decl-lists
@opindex Wdeprecated-non-prototype
@opindex Wno-deprecated-non-prototype
@opindex Wmissing-parameter-name
@opindex Wno-missing-parameter-name
@opindex Wmissing-parameter-type
@opindex Wno-missing-parameter-type
@opindex Wno-declaration-missing-parameter-type
@opindex Wdeclaration-missing-parameter-type
@opindex Wmissing-prototypes
@opindex Wno-missing-prototypes
@opindex Wmissing-variable-declarations
@opindex Wno-missing-variable-declarations
@opindex Wmissing-declarations
@opindex Wno-missing-declarations
@opindex Wmissing-field-initializers
@opindex Wno-missing-field-initializers
@opindex W
@opindex Wextra
@opindex Wno-extra
@opindex Wmissing-requires
@opindex Wno-missing-requires
@opindex Wmissing-template-keyword
@opindex Wno-missing-template-keyword
@opindex Wno-multichar
@opindex Wmultichar
@opindex Wnormalized=
@opindex Wnormalized
@opindex Wno-normalized
@cindex NFC
@cindex NFKC
@cindex character set, input normalization
-->

### -Wheader-guard

Advierte si una protección válida del preprocesador contra inclusiones múltiples de una cabecera tiene, inmediatamente después de la directiva `#ifndef` o `#if !defined` de dicha protección, una directiva `#define` que define una macro distinta de la macro de protección, con un nombre parecido; la macro de protección real no está definida en la directiva `#ifndef` correspondiente al final de la cabecera; y la directiva `#define` define una macro de tipo objeto con una definición vacía. En tal caso, a menudo se trata simplemente de un nombre de protección mal escrito, bien en la directiva `#ifndef` o `#if !defined`, bien en la directiva `#define` posterior. Esta advertencia está habilitada por `-Wall`.

### -Wstrict-prototypes (solo C y Objective-C)

Advierte si se declara o define una función sin especificar los tipos de los argumentos. (Se permite una definición de función al estilo antiguo sin advertencia si está precedida por una declaración que especifica los tipos de los argumentos).

### -Wold-style-declaration (solo C y Objective-C)

Advierte sobre usos obsolescentes, según el estándar de C, en una declaración. Por ejemplo, advierte si los especificadores de clase de almacenamiento, como `static`, no aparecen al principio de una declaración. Esta advertencia también está habilitada por `-Wextra`.

### -Wold-style-definition (solo C y Objective-C)

Advierte si se utiliza una definición de función al estilo antiguo. Se emite una advertencia incluso si existe un prototipo previo. Una definición que utiliza `()` no se considera de estilo antiguo en el modo C23, porque en ese caso equivale a `(void)`, pero sí se considera de estilo antiguo para los estándares anteriores.

### -Wmultiple-parameter-fwd-decl-lists (solo C y Objective-C)

Advierte si aparece más de una lista de declaraciones adelantadas de parámetros en un prototipo de función.
Esta advertencia también está habilitada por `-Wextra`.

### -Wdeprecated-non-prototype (solo C y Objective-C)

Advierte si se llama a una función declarada con una lista de parámetros vacía `()` con uno o más argumentos, o si después de una declaración de ese tipo se encuentra una definición de función con uno o más parámetros. Ambos casos constituyen errores en C23 y dialectos posteriores de C.

Esta advertencia también está habilitada por `-Wc11-c23-compat`.

### -Wmissing-parameter-name (solo C y Objective-C)

Advierte si una definición de función omite el nombre de un parámetro y solo especifica su tipo. Esto puede utilizarse para documentar que un parámetro no se usa en la definición. Forma parte de C23 y dialectos posteriores de C, y está disponible como extensión de GCC en todos los demás dialectos.

Esta advertencia también está habilitada por `-Wc11-c23-compat`. Se convierte en error si se compila para una versión de C anterior a C23 mediante `-pedantic-errors`.

### -Wmissing-parameter-type (solo C y Objective-C)

Se declara un parámetro de función sin especificador de tipo en funciones al estilo K&R:

~~~c
void foo(bar) { }
~~~

Esta advertencia también está habilitada por `-Wextra`.

### -Wno-declaration-missing-parameter-type (solo C y Objective-C)

No advierte si una declaración de función contiene el nombre de un parámetro sin su tipo. Tales declaraciones de función no proporcionan un prototipo e impiden la mayor parte de la comprobación de tipos en las llamadas a funciones.

Esta advertencia está habilitada de manera predeterminada. En C99 y dialectos posteriores de C, se trata como un error. El error puede rebajarse a advertencia mediante `-fpermissive` (junto con determinados otros errores), o, solo para este error, mediante `-Wno-error=declaration-missing-parameter-type`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wmissing-prototypes (solo C y Objective-C)

Advierte si se define una función global sin una declaración de prototipo previa. Esta advertencia se emite incluso si la propia definición proporciona un prototipo. Utilícese esta opción para detectar funciones globales que no tienen una declaración de prototipo correspondiente en un archivo de cabecera. Esta opción no es válida para C++ porque todas las declaraciones de funciones proporcionan prototipos y una declaración que no coincide declara una sobrecarga en lugar de entrar en conflicto con una declaración anterior.
Utilícese `-Wmissing-declarations` para detectar declaraciones ausentes en C++.

### -Wmissing-variable-declarations (solo C y Objective-C)

Advierte si se define una variable global sin una declaración previa.
Utilícese esta opción para detectar variables globales que no tienen una declaración `extern` correspondiente en un archivo de cabecera.

### -Wmissing-declarations

Advierte si se define una función global sin una declaración previa.
Lo hace incluso si la propia definición proporciona un prototipo.
Utilícese esta opción para detectar funciones globales que no están declaradas en archivos de cabecera. En C no se emiten advertencias para funciones con declaraciones previas sin prototipo; utilícese `-Wmissing-prototypes` para detectar prototipos ausentes. En C++ no se emiten advertencias para plantillas de funciones, funciones `inline` ni funciones de espacios de nombres anónimos.

### -Wmissing-field-initializers

Advierte si faltan algunos campos en el inicializador de una estructura. Por ejemplo, el siguiente código provoca tal advertencia porque `x.h` es implícitamente cero:

~~~c
struct s { int f, g, h; };
struct s x = { 3, 4 };
~~~

<!-- @c No está claro si este comportamiento es deseable. Véanse PR39589 y PR96868. -->

En C esta opción no advierte sobre inicializadores designados, por lo que la modificación siguiente no activa ninguna advertencia:

~~~c
struct s { int f, g, h; };
struct s x = { .f = 3, .g = 4 };
~~~

En C esta opción no advierte sobre el inicializador universal a cero `{ 0 }`:

~~~c
struct s { int f, g, h; };
struct s x = { 0 };
~~~

Del mismo modo, en C++ esta opción no advierte sobre el inicializador vacío `{ }`, por ejemplo:

~~~cpp
struct s { int f, g, h; };
s x = { };
~~~

Esta advertencia está incluida en `-Wextra`. Para obtener las demás advertencias de `-Wextra` sin esta, utilícese `-Wextra -Wno-missing-field-initializers`.

### -Wno-missing-requires

De manera predeterminada, el compilador advierte sobre un identificador de concepto (*concept-id*) que aparece como requisito simple de C++20:

~~~cpp
bool satisfied = requires { C<T> };
~~~

Aquí `satisfied` será verdadero si `C<T>` es una expresión válida, lo que ocurre para todo T. Presumiblemente, el usuario pretendía escribir:

~~~cpp
bool satisfied = requires { requires C<T> };
~~~

de modo que `satisfied` solo sea verdadero si el tipo `T` satisface el concepto `C`.

Esta advertencia puede deshabilitarse con `-Wno-missing-requires`.

### -Wno-missing-template-keyword

Los tokens de acceso a miembros `.`, `->` y `::` deben ir seguidos de la palabra clave `template` si el objeto del que dependen es dependiente y el miembro que se nombra es una plantilla.

~~~cpp
template <class X>
void DoStuff (X x)
{
  x.template DoSomeOtherStuff<X>(); // Good.
  x.DoMoreStuff<X>(); // Warning, x is dependent.
}
~~~

En casos poco frecuentes pueden producirse falsos positivos. Para silenciar la advertencia, encierre la expresión entre paréntesis. Por ejemplo, lo siguiente se interpreta como una plantilla, incluso cuando m y N son enteros:

~~~cpp
void NotATemplate (my_class t)
{
  int N = 5;

  bool test = t.m < N > (0); // Treated as a template.
  test = (t.m < N) > (0); // Same meaning, but not treated as a template.
}
~~~

Esta advertencia puede deshabilitarse con `-Wno-missing-template-keyword`.

### -Wno-multichar

No advierte si se utiliza una constante multicaracter (`'FOOF'`).
Normalmente indican un error tipográfico en el código del usuario, ya que tienen valores definidos por la implementación, y no deberían utilizarse en código portable.

<!-- Marcas de índice del bloque 0040
@opindex Wno-attribute-warning
@opindex Wattribute-warning
@opindex Wno-deprecated
@opindex Wdeprecated
@opindex Wno-deprecated-declarations
@opindex Wdeprecated-declarations
@opindex Wno-deprecated-openmp
@opindex Wdeprecated-openmp
@opindex Wno-overflow
@opindex Woverflow
@opindex Wno-odr
@opindex Wodr
@opindex Wopenacc-parallelism
@opindex Wno-openacc-parallelism
@cindex OpenACC accelerator programming
@opindex Wopenmp
@opindex Wno-openmp
@opindex Wopenmp-simd
@opindex Wno-openmp-simd
@opindex Woverride-init
@opindex Wno-override-init
@opindex W
@opindex Wextra
@opindex Wno-extra
@opindex Woverride-init-side-effects
@opindex Wno-override-init-side-effects
@opindex Wpacked
@opindex Wno-packed
@opindex Wpacked-bitfield-compat
@opindex Wno-packed-bitfield-compat
@opindex Wpacked-not-aligned
@opindex Wno-packed-not-aligned
@opindex Wpadded
@opindex Wno-padded
@opindex Wredundant-decls
@opindex Wno-redundant-decls
@opindex Wrestrict
@opindex Wno-restrict
@opindex Wnested-externs
@opindex Wno-nested-externs
@opindex Winline
@opindex Wno-inline
@opindex Winterference-size
@opindex Wno-interference-size
-->

### -Wnormalized=[none|id|nfc|nfkc]

En ISO C e ISO C++, dos identificadores son diferentes si son secuencias de caracteres diferentes. Sin embargo, a veces, cuando se utilizan caracteres ajenos al juego de caracteres ASCII básico, pueden existir dos secuencias diferentes de caracteres que tienen el mismo aspecto. Para evitar confusiones, la norma ISO 10646 establece algunas *reglas de normalización* que, al aplicarse, garantizan que dos secuencias que tienen el mismo aspecto se conviertan en la misma secuencia. GCC puede advertir si se utilizan identificadores que no se han normalizado; esta opción controla dicha advertencia.

GCC admite cuatro niveles de advertencia. El predeterminado es `-Wnormalized=nfc`, que advierte sobre cualquier identificador que no esté en la forma normalizada «C» de ISO 10646, *NFC*. NFC es la forma recomendada para la mayoría de los usos. Es equivalente a `-Wnormalized`.

Por desgracia, hay algunos caracteres permitidos en identificadores por ISO C e ISO C++ que, al convertirse a NFC, no están permitidos en los identificadores. Es decir, no hay forma de utilizar estos símbolos en ISO C o C++ portable y tener todos los identificadores en NFC.
`-Wnormalized=id` suprime la advertencia para estos caracteres.
Se espera que futuras versiones de las normas implicadas corrijan esto, razón por la que esta opción no es la predeterminada.

Se puede desactivar la advertencia para todos los caracteres escribiendo `-Wnormalized=none` o `-Wno-normalized`. Solo debería hacerse si se utiliza algún otro esquema de normalización (como «D»), porque, de lo contrario, puede crear fácilmente errores que son literalmente imposibles de ver.

Algunos caracteres de ISO 10646 tienen significados distintos, pero parecen idénticos en algunas fuentes tipográficas o métodos de presentación, especialmente una vez aplicado el formato. Por ejemplo, `\u207F`, «LETRA N MINÚSCULA LATINA EN SUPERÍNDICE», se muestra igual que una `n` ordinaria colocada en superíndice. ISO 10646 define el esquema de normalización *NFKC* para convertir también todos estos caracteres a una forma estándar, y GCC advierte si el código no está en NFKC cuando se utiliza `-Wnormalized=nfkc`. Esta advertencia es comparable a advertir sobre todo identificador que contenga la letra O porque podría confundirse con el dígito 0, por lo que no es la predeterminada, pero puede resultar útil como convención de codificación local si no se puede corregir el entorno de programación para que muestre estos caracteres de manera diferenciada.

### -Wno-attribute-warning

No advierte sobre el uso de funciones declaradas con el atributo `warning` (véase [Atributos comunes](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Common-Attributes.html)).
De manera predeterminada, esta advertencia está habilitada. `-Wno-attribute-warning` puede utilizarse para deshabilitarla, o `-Wno-error=attribute-warning` para deshabilitar el error cuando se compila con el indicador `-Werror`.

### -Wno-deprecated

No advierte sobre el uso de características obsoletas. Véase [Características obsoletas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Deprecated-Features.html).

En C++, especificar explícitamente `-Wdeprecated` también habilita advertencias sobre algunas características declaradas obsoletas en estándares posteriores del lenguaje, concretamente `-Wcomma-subscript`, `-Wvolatile`, `-Wdeprecated-enum-float-conversion`, `-Wdeprecated-enum-enum-conversion`, `-Wdeprecated-literal-operator` y `-Wdeprecated-variadic-comma-omission`.

### -Wno-deprecated-declarations

No advierte sobre usos de funciones, variables o tipos marcados como obsoletos mediante el atributo `deprecated`. Véase [Atributos](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Attributes.html).

### -Wno-deprecated-openmp

No advierte sobre código OpenMP obsoleto.

### -Wno-overflow

No advierte sobre desbordamientos en tiempo de compilación en expresiones constantes.

### -Wno-odr

Advierte sobre infracciones de la regla de definición única (*One Definition Rule*, ODR) durante la optimización en tiempo de enlace.
Habilitada de manera predeterminada.

### -Wopenacc-parallelism

Advierte sobre decisiones potencialmente subóptimas relacionadas con el paralelismo de OpenACC.

### -Wno-openmp

Advierte sobre código OpenMP sospechoso.

### -Wopenmp-simd

Advierte si el modelo de costes del vectorizador invalida la directiva `simd` de OpenMP establecida por el usuario. La opción `-fsimd-cost-model=unlimited` puede utilizarse para relajar el modelo de costes.

### -Woverride-init (solo C y Objective-C)

Advierte si se sustituye un campo inicializado sin efectos secundarios al utilizar inicializadores designados (véase [Inicializadores designados](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Designated-Inits.html)).

Esta advertencia está incluida en `-Wextra`. Para obtener las demás advertencias de `-Wextra` sin esta, utilícese `-Wextra -Wno-override-init`.

### -Wno-override-init-side-effects (solo C y Objective-C)

No advierte si se sustituye un campo inicializado con efectos secundarios al utilizar inicializadores designados (véase [Inicializadores designados](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Designated-Inits.html)). Esta advertencia está habilitada de manera predeterminada.

### -Wpacked

Advierte si se aplica a una estructura el atributo packed, pero el atributo packed no tiene ningún efecto sobre la disposición o el tamaño de la estructura.
Tales estructuras pueden quedar desalineadas con escaso beneficio. Por ejemplo, en este código, la variable `f.x` de `struct bar` está desalineada aunque `struct bar` no tenga por sí misma el atributo packed:

~~~c
struct foo {
  int x;
  char a, b, c, d;
} __attribute__((packed));
struct bar {
  char z;
  struct foo f;
};
~~~

### -Wnopacked-bitfield-compat

Las series 4.1, 4.2 y 4.3 de GCC ignoran el atributo `packed` en campos de bits de tipo `char`. Esto se corrigió en GCC 4.4, pero el cambio puede provocar diferencias en la disposición de la estructura. GCC informa cuando el desplazamiento de uno de esos campos ha cambiado en GCC 4.4. Por ejemplo, ya no hay un relleno de 4 bits entre el campo `a` y `b` en esta estructura:

~~~c
struct foo
{
  char a:4;
  char b:8;
} __attribute__ ((packed));
~~~

Esta advertencia está habilitada de manera predeterminada. Utilícese `-Wno-packed-bitfield-compat` para deshabilitarla.

### -Wpacked-not-aligned (solo C, C++, Objective-C y Objective-C++)

Advierte si un campo de estructura con alineación especificada explícitamente está desalineado dentro de una estructura o unión empaquetada. Por ejemplo, se emitirá una advertencia sobre `struct S`, como `warning: alignment 1 of 'struct S' is less than 8`, en este código:

~~~c
struct __attribute__ ((aligned (8))) S8 { char a[8]; };
struct __attribute__ ((packed)) S {
  struct S8 s8;
};
~~~

Esta advertencia está habilitada por `-Wall`.

### -Wpadded

Advierte si se incluye relleno en una estructura, bien para alinear un elemento de la estructura o bien para alinear la estructura completa. A veces, cuando esto ocurre, es posible reorganizar los campos de la estructura para reducir el relleno y, de ese modo, hacer que la estructura sea más pequeña.

### -Wredundant-decls

Advierte si algo se declara más de una vez en el mismo ámbito, incluso en los casos en que la declaración múltiple es válida y no cambia nada.

### -Wrestrict

Advierte cuando un objeto al que hace referencia un parámetro calificado con `restrict` (o, en C++, con `__restrict`) tiene otro alias en otro argumento, o cuando las copias entre tales objetos se solapan. Por ejemplo, la llamada a la función `strcpy` que aparece abajo intenta truncar la cadena sustituyendo sus caracteres iniciales por los cuatro últimos. Sin embargo, puesto que la llamada escribe el NUL final en `a[4]`, las copias se solapan y se diagnostica la llamada.

~~~c
void foo (void)
{
  char a[] = "abcd1234";
  strcpy (a, a + 4);
  ...
}
~~~

La opción `-Wrestrict` detecta algunos casos de solapamiento sencillo incluso sin optimización, pero funciona mejor con `-O2` y niveles superiores. Está incluida en `-Wall`.

### -Wnested-externs (solo C y Objective-C)

Advierte si se encuentra una declaración `extern` dentro de una función.

### -Winline

Advierte si una función declarada como inline no puede expandirse en línea.
Incluso con esta opción, el compilador no advierte sobre los casos en que no se pueden expandir en línea las funciones declaradas en cabeceras del sistema.

El compilador utiliza diversas heurísticas para determinar si expande o no una función en línea. Por ejemplo, el compilador tiene en cuenta el tamaño de la función que se va a expandir en línea y la cantidad de expansiones en línea ya realizadas en la función actual. Por tanto, cambios aparentemente insignificantes en el programa fuente pueden hacer que aparezcan o desaparezcan las advertencias producidas por `-Winline`.

### -Winterference-size / -Wno-interference-size


Advierte sobre usos cuestionables de las variables `constexpr` de C++17 `std::hardware_destructive_interference_size` y `std::hardware_constructive_interference_size`.

Estas variables están destinadas a controlar la disposición de las clases para evitar la compartición falsa (*false sharing*) en código concurrente:

~~~cpp
struct independent_fields {
  alignas(std::hardware_destructive_interference_size)
    std::atomic<int> one;
  alignas(std::hardware_destructive_interference_size)
    std::atomic<int> two;
};
~~~

En este caso, se pretende que `one` y `two` estén suficientemente separados para que las escrituras en uno no obliguen a recargar la línea de caché al acceder al otro.

De manera predeterminada, se asignan a estas variables valores basados en la opción `-mtune` vigente, normalmente el tamaño de línea de la caché L1 de la CPU objetivo concreta, y en ocasiones un intervalo si se optimiza para un objetivo genérico. Por tanto, todas las unidades de traducción que dependan de la compatibilidad ABI para el uso de estas variables deben compilarse con la misma opción `-mtune` (o `-mcpu`).

Si la estabilidad de la ABI es importante, por ejemplo, si se utilizan en una cabecera de una biblioteca, probablemente no se debería utilizar en absoluto las variables de tamaño de interferencia del hardware.

Estas advertencias están habilitadas de manera predeterminada.
Si tiene la certeza de que el uso que hace de estas variables no afecta a la ABI fuera de una única construcción del proyecto, puede desactivar la advertencia con `-Wno-interference-size`.

### -Wint-in-bool-context

Advierte sobre usos sospechosos de valores enteros donde se esperan valores booleanos, como expresiones condicionales (?:) que utilizan constantes enteras no booleanas en contexto booleano, por ejemplo, `if (a <= b ? 2 : 3)`. También sobre desplazamientos a la izquierda de enteros con signo en contexto booleano, como `for (a = 0; 1 << a; a++);`. De igual modo, advierte sobre todo tipo de multiplicaciones independientemente del tipo de datos.
Esta advertencia está habilitada por `-Wall`.

### -Wno-int-to-pointer-cast

Suprime advertencias de conversiones a un tipo puntero desde un entero de tamaño diferente. En C++, convertir a un tipo puntero de tamaño menor constituye un error. `Wint-to-pointer-cast` está habilitada de manera predeterminada.

### -Wno-pointer-to-int-cast (solo C y Objective-C)

Suprime advertencias de conversiones de un puntero a un tipo entero de tamaño diferente.

### -Winvalid-pch

Advierte si se encuentra una cabecera precompilada (véase [Cabeceras precompiladas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Precompiled-Headers.html)) en la ruta de búsqueda, pero no puede utilizarse.

### -Winvalid-utf8

Advierte si se encuentra un carácter UTF-8 no válido.
Esta advertencia está habilitada de manera predeterminada para C++23 si se utiliza `-finput-charset=UTF-8` y se convierte en error con `-pedantic-errors`.

### -Wno-unicode

No diagnostica formas no válidas de secuencias de escape delimitadas o con nombre que se tratan como tokens separados. `Wunicode` está habilitada de manera predeterminada.

### -Wlong-long

Advierte si se utiliza el tipo `long long`. Esta advertencia está habilitada por `-Wpedantic` o por `-Wtraditional` en los modos ISO C90 y C++98. Para inhibir los mensajes de advertencia, utilícese `-Wno-long-long`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wvariadic-macros

Advierte si se utilizan macros variádicas en modo ISO C90, o si se utiliza la sintaxis alternativa de GNU en modo ISO C99. Está habilitada por `-Wpedantic` o por `-Wtraditional`. Para inhibir los mensajes de advertencia, utilícese `-Wno-variadic-macros`.

### -Wno-varargs

No advierte sobre usos cuestionables de las macros utilizadas para manejar argumentos variables, como `va_start`. Estas advertencias están habilitadas de manera predeterminada.

### -Wvector-operation-performance

Advierte si una operación vectorial no se implementa mediante las capacidades SIMD de la arquitectura. Resulta útil principalmente para ajustar el rendimiento.
Una operación vectorial puede implementarse *por partes* (`piecewise`), lo que significa que la operación escalar se realiza en cada elemento del vector; *en paralelo* (`in parallel`), lo que significa que la operación vectorial se implementa utilizando escalares de un tipo más ancho, lo que normalmente resulta más eficiente en rendimiento; y *como un único escalar* (`as a single scalar`), lo que significa que el vector cabe en un tipo escalar.

### -Wvla

Advierte si se utiliza un array de longitud variable en el código.
`-Wno-vla` impide la advertencia de `-Wpedantic` sobre el array de longitud variable.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wvla-larger-than=byte-size

Si se utiliza esta opción, el compilador advierte sobre declaraciones de arrays de longitud variable cuyo tamaño no está acotado, o está acotado por un argumento que permite que el tamaño del array supere *byte-size* bytes. Esto es similar al funcionamiento de `-Walloca-larger-than=`*byte-size*, pero con arrays de longitud variable.

Téngase en cuenta que GCC puede optimizar arrays pequeños de longitud variable cuyo valor se conoce convirtiéndolos en arrays ordinarios, por lo que esta advertencia podría no activarse para tales arrays.

`-Wvla-larger-than=PTRDIFF_MAX` está habilitada de manera predeterminada, pero normalmente solo es eficaz cuando `-ftree-vrp` está activa (predeterminada para `-O2` y superiores).

Véase también `-Walloca-larger-than=byte-size`.

### -Wno-vla-larger-than

Deshabilita las advertencias de `-Wvla-larger-than=`. La opción equivale a `-Wvla-larger-than=SIZE_MAX` o superior.

### -Wvla-parameter

Advierte sobre redeclaraciones de funciones que implican argumentos de tipos array de longitud variable (VLA) de clases o formas incoherentes, y permite detectar accesos fuera de los límites de dichos parámetros mediante advertencias como `-Warray-bounds`.

Si la primera declaración de la función utiliza la forma VLA, se supone que el límite especificado en el array es el número mínimo de elementos que se espera proporcionar en las llamadas a la función y el número máximo de elementos a los que esta accede. No proporcionar argumentos de tamaño suficiente o acceder a más elementos que el máximo puede diagnosticarse.

Por ejemplo, la advertencia se activa para las siguientes redeclaraciones porque la primera permite pasar a `f` un array de cualquier tamaño, mientras que la segunda especifica que el argumento de array debe tener al menos `n` elementos. Además, llamar a `f` con el parámetro asociado al límite del VLA por encima del límite real del VLA también activa una advertencia.

~~~c
void f (int n, int[n]);
// warning: argument 2 previously declared as a VLA
void f (int, int[]);

void g (int n)
{
    if (n > 4)
      return;
    int a[n];
    // warning: access to a by f may be out of bounds
    f (sizeof a, a);
  ...
}
~~~

`-Wvla-parameter` está incluida en `-Wall`. La opción `-Warray-parameter` activa advertencias sobre problemas similares que implican argumentos de arrays ordinarios.

### -Wvolatile-register-var

Advierte si se declara como volatile una variable de registro. El modificador volatile no inhibe todas las optimizaciones que pueden eliminar lecturas y/o escrituras de variables de registro. Esta advertencia está habilitada por `-Wall`.

### -Wno-xor-used-as-pow (solo C, C++, Objective-C y Objective-C++)

Deshabilita las advertencias sobre usos de `^`, el operador OR exclusivo, cuando parece que el código pretendía realizar una exponenciación.
En concreto, la advertencia se produce cuando el lado izquierdo es la constante decimal 2 o 10 y el lado derecho es también una constante decimal.

En C y C++, `^` significa OR exclusivo, mientras que en otros lenguajes (por ejemplo, TeX y algunas versiones de BASIC) significa exponenciación.

Esta advertencia puede silenciarse convirtiendo uno de los operandos a hexadecimal, así como compilando con `-Wno-xor-used-as-pow`.

### -Wdisabled-optimization

Advierte si se deshabilita una pasada de optimización solicitada. Por lo general, esta advertencia no indica que haya algo incorrecto en el código; simplemente indica que los optimizadores de GCC no pueden manejar el código de manera eficaz. A menudo, el problema es que el código es demasiado grande o demasiado complejo; GCC se niega a optimizar programas cuando es probable que la propia optimización requiera una cantidad de tiempo desmesurada.

### -Wpointer-sign (solo C y Objective-C)

Advierte sobre el paso o la asignación de argumentos de tipo puntero con distinto signo del tipo apuntado.
Esta opción solo se admite para C y Objective-C. Está implícita en `-Wall` y en `-Wpedantic`, y puede deshabilitarse con `-Wno-pointer-sign`.

Esta advertencia se convierte en error mediante `-pedantic-errors`.

### -Wstack-protector

Esta opción solo está activa cuando `-fstack-protector` está activa. Advierte sobre funciones que no están protegidas contra la corrupción de la pila (*stack smashing*).

<!-- Marcas de índice del bloque 0041
@opindex Wint-in-bool-context
@opindex Wno-int-in-bool-context
@opindex Wno-int-to-pointer-cast
@opindex Wint-to-pointer-cast
@opindex Wno-pointer-to-int-cast
@opindex Wpointer-to-int-cast
@opindex Winvalid-pch
@opindex Wno-invalid-pch
@opindex Winvalid-utf8
@opindex Wno-invalid-utf8
@opindex Wunicode
@opindex Wno-unicode
@opindex Wlong-long
@opindex Wno-long-long
@opindex Wvariadic-macros
@opindex Wno-variadic-macros
@opindex Wvarargs
@opindex Wno-varargs
@opindex Wvector-operation-performance
@opindex Wno-vector-operation-performance
@opindex Wvla
@opindex Wno-vla
@opindex Wvla-larger-than=
@opindex Wno-vla-larger-than
@opindex Wno-vla-larger-than
@opindex Wvla-parameter
@opindex Wno-vla-parameter
@opindex Wvolatile-register-var
@opindex Wno-volatile-register-var
@opindex Wxor-used-as-pow
@opindex Wno-xor-used-as-pow
@opindex Wdisabled-optimization
@opindex Wno-disabled-optimization
@opindex Wpointer-sign
@opindex Wno-pointer-sign
@opindex Wstack-protector
@opindex Wno-stack-protector
@opindex Woverlength-strings
@opindex Wno-overlength-strings
-->

### -Woverlength-strings

Advierte sobre constantes de cadena más largas que la longitud «máxima mínima» especificada en el estándar de C. Los compiladores modernos generalmente permiten constantes de cadena mucho más largas que el límite mínimo del estándar, pero los programas muy portables deberían evitar utilizar cadenas más largas.

El límite se aplica *después* de concatenar las constantes de cadena y no cuenta el NUL final. En C90, el límite era de 509 caracteres; en C99 se elevó a 4095. C++98 no especifica un máximo mínimo normativo, por lo que no diagnosticamos cadenas de longitud excesiva en C++.

Esta opción está implícita en `-Wpedantic` y puede deshabilitarse con `-Wno-overlength-strings`.

### -Wunsuffixed-float-constants (solo C y Objective-C)

Emite una advertencia para cualquier constante en coma flotante que no tenga sufijo. Cuando se utiliza junto con `-Wsystem-headers`, advierte sobre tales constantes en los archivos de cabecera del sistema. Esto puede resultar útil al preparar código para utilizarlo con el pragma `FLOAT_CONST_DECIMAL64` de la extensión de coma flotante decimal de C99.

### -Wno-lto-type-mismatch

Durante la optimización en tiempo de enlace, no advierte sobre discordancias de tipos en declaraciones globales de distintas unidades de compilación.
Requiere que esté habilitada `-flto`. Habilitada de manera predeterminada.

### -Wno-designated-init (solo C y Objective-C)

Suprime advertencias cuando se utiliza un inicializador posicional para inicializar una estructura que ha sido marcada con el atributo `designated_init`.

<!-- @end table: fin de la sección 3.9. -->

<!-- Marcas de índice del bloque 0042
@opindex Wunsuffixed-float-constants
@opindex Wno-unsuffixed-float-constants
@opindex Wlto-type-mismatch
@opindex Wno-lto-type-mismatch
@opindex Wdesignated-init
@opindex Wno-designated-init
-->

---

**Nota editorial (fuera de la traducción):** En 0041–0042 se agrupan las formas positiva y negativa de -Winterference-size, se mantienen las grafías sin guion de Wint-to-pointer-cast y Wunicode y la redacción de -Wno-lto-type-mismatch del original. Se conserva la explicación de -Wvla-parameter aunque el orden de las declaraciones del ejemplo parezca contradecirla. Los dos archivos coinciden por SHA con la rama de exportación. La sección se cierra con @end table; su cobertura no implica revisión humana ni cotejo íntegro con HTML.  En 0037–0040 se conservan las entradas negativas cuya descripción se redacta en positivo en la fuente (por ejemplo, -Wno-odr y -Wno-openmp), la grafía -Wnopacked-bitfield-compat, la duplicación de -Wno-endif-labels y la redacción de -Wheader-guard. No se corrigen silenciosamente. Las marcas de índice se agrupan por bloque; los ejemplos se trasladan del Texinfo con sus escapes decodificados y comentarios en inglés. Los cuatro archivos coinciden por SHA de blob con la rama de exportación.  los bloques 0021–0042 cubren invoke.texi, líneas 6566–11528, con la inclusión de cppwarnopts.texi, líneas 1–87, en el punto indicado por @include. Los archivos 0033–0036 coinciden por SHA de blob con la rama de exportación. Se mantienen los índices agrupados por bloque y los ejemplos originales con los escapes Texinfo decodificados. En 0036 se reúne la entrada duplicada de -Wc23-c2y-compat bajo un único encabezado y se explicita el encabezado -Wcast-align=strict, que en la fuente aparece mediante marcas de índice sin @item. Se conserva Alignof y la referencia al próximo ISO C++ 2026 tal como se redactan en el original. Los archivos 0029–0032 coinciden por SHA de blob con la rama de exportación. Las marcas de índice de esta tanda se conservan agrupadas por bloque en comentarios Markdown; los ejemplos se han trasladado desde el Texinfo, decodificando sus escapes y manteniendo los comentarios en inglés. Se agrupa la entrada negativa -Wno-stringop-overflow al cierre de 0029 con las positivas del 0030. Se conserva la redacción del original para -Wno-stringop-overread, el paréntesis sobrante en el límite de strncat y la mención de «advertencia nonstring» al final de 0031; quedan para cotejo editorial. Los archivos 0025–0028 coinciden por SHA de blob con la rama de exportación. Se ha conservado la autorreferencia del texto de -Wuse-after-free=2 («As at level 2»), así como la notación @= con su variable de operador y el identificador parm en la explicación de -Wunused-but-set-variable=3. La referencia temporal al estándar C++17 en -Wsequence-point sigue la redacción del original. Se conservan las grafías `-Wc++17compat` y `-Wc++20compat`, las entradas repetidas de `-Wincompatible-pointer-types` y los ejemplos tal como aparecen en la fuente aportada, incluido `void n (S<N>) {2}` y los tamaños de búfer de 13 y 23 bytes. Los comentarios de código se conservan en inglés; las marcas Texinfo de índice quedan en comentarios Markdown, y las tablas anidadas se representan mediante encabezados de nivel inferior. No se han ejecutado ejemplos ni reconstruido índices generales. Pendientes revisión humana y cotejo completo con el HTML oficial.

**Continuación:** [3.10 — Opciones que controlan el análisis estático](03-10-analisis-estatico.md), iniciada con el bloque 0043.

[Anterior: 3.8](03-08-formato-diagnosticos.md) · [Índice](README.md) · [Siguiente: 3.10](03-10-analisis-estatico.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
