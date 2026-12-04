# 6. Extensiones de la familia del lenguaje C

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0176–0183. El corte está dentro del atributo `aligned` (apartado 6.4). Traducción no oficial asistida por IA, pendiente de revisión humana. [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C-Extensions.html).
**Original:** [extend.texi, líneas 1–2020](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/extend.texi#L1-L2020), blob `47e0865c676c76377e411543cf44cea5270b6176`.
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0176, extend.texi 1–212 -->

<!-- @c Copyright (C) 1988-2026 Free Software Foundation, Inc. -->

<!-- @c This is part of the GCC manual.
@c For copying conditions, see the file gcc.texi. -->

<!-- @node C Extensions
@chapter Extensions to the C Language Family
@cindex extensions, C language
@cindex C language extensions -->

<!-- @opindex pedantic -->

GNU C ofrece varias características que no forman parte del C de la norma ISO. La opción `-pedantic` hace que GCC emita una advertencia si se utiliza alguna de ellas. Para comprobar durante la compilación condicional si están disponibles, compruébese si está definida la macro predefinida `__GNUC__`, que GCC define siempre.

Estas extensiones están disponibles en C y Objective-C. La mayoría también están disponibles en C++. Véase [Extensiones del lenguaje C++](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Extensions.html) para las que se aplican *solo* a C++.

En los modos C90 y C++, GCC también admite como extensiones algunas características de ISO C99 que no pertenecen a C90 ni a C++.

<!-- @menu
* Additional Numeric Types::  Additional sizes and formats, plus complex numbers.
* Aggregate Types::	Extensions to arrays, structs, and unions.
* Named Address Spaces::Named address spaces.
* Attributes::          GCC supports both standard and legacy attribute syntax.
* Pragmas::             Pragmas accepted by GCC.
* Thread-Local::        Per-thread variables.
* OpenMP::              Multiprocessing extensions.
* OpenACC::             Extensions for offloading code to accelerator devices.
* Inline::              Defining inline functions (as fast as macros).
* Volatiles::           What constitutes an access to a volatile object.
* Using Assembly Language with C:: Instructions and extensions for interfacing C with assembler.
* Syntax Extensions::   Other extensions to C syntax.
* Semantic Extensions:: GNU C defines behavior for some non-standard constructs.
@end menu -->

- [6.1. Tipos numéricos adicionales](#61-tipos-numéricos-adicionales) — Tamaños y formatos adicionales, y números complejos.
- [6.2. Extensiones para arrays, uniones y estructuras](#62-extensiones-para-arrays-uniones-y-estructuras) — Extensiones para arrays, estructuras y uniones.
- [6.3. Espacios de direcciones con nombre](#63-espacios-de-direcciones-con-nombre) — Espacios de direcciones con nombre.
- [6.4. Atributos específicos de GCC](#64-atributos-específicos-de-gcc) — GCC admite la sintaxis de atributos estándar y la tradicional.
- Directivas pragma — Directivas pragma admitidas por GCC.
- Almacenamiento local de hilo — Variables por hilo.
- OpenMP — Extensiones para multiprocesamiento.
- OpenACC — Extensiones para descargar código en aceleradores.
- Funciones en línea — Definición de funciones en línea, tan rápidas como las macros.
- Objetos volátiles — Qué constituye un acceso a un objeto volátil.
- Uso de ensamblador con C — Instrucciones y extensiones para conectar C con el ensamblador.
- Extensiones sintácticas — Otras extensiones de la sintaxis de C.
- Extensiones semánticas — GNU C define el comportamiento de algunas construcciones no estándar.

<!-- @node Additional Numeric Types
@section Additional Numeric Types -->

## 6.1. Tipos numéricos adicionales

GCC admite tipos numéricos adicionales: enteros de mayor tamaño, tipos complejos de base entera o de coma flotante, tamaños y formatos adicionales de coma flotante, tipos de coma flotante decimal y tipos de punto fijo.

<!-- @menu
* __int128::		128-bit integers---@code{__int128}.
* Long Long::           Double-word integers---@code{long long int}.
* Complex::             Data types for complex numbers.
* Floating Types::      Additional Floating Types.
* Half-Precision::      Half-Precision Floating Point.
* Decimal Float::       Decimal Floating Types.
* Fixed-Point::         Fixed-Point Types.
@end menu -->

- [Enteros de 128 bits](#enteros-de-128-bits) — Enteros de 128 bits: `__int128`.
- [Enteros de doble palabra](#enteros-de-doble-palabra) — Enteros de doble palabra: `long long int`.
- [Números complejos](#números-complejos) — Tipos de datos para números complejos.
- [Tipos adicionales de coma flotante](#tipos-adicionales-de-coma-flotante) — Formatos de coma flotante adicionales.
- [Coma flotante de media precisión](#coma-flotante-de-media-precisión) — Coma flotante de 16 bits.
- [Tipos de coma flotante decimal](#tipos-de-coma-flotante-decimal) — Coma flotante de base diez.
- [Tipos de punto fijo](#tipos-de-punto-fijo) — Formatos de punto fijo.

<!-- @node __int128
@subsection 128-bit Integers
@cindex @code{__int128} data types -->

### Enteros de 128 bits

Como extensión, se admite el tipo escalar entero `__int128` en los objetivos con un modo entero lo bastante ancho para contener 128 bits. Utilícese `__int128` para un entero con signo de 128 bits o `unsigned __int128` para uno sin signo. GCC no admite expresar una constante entera de tipo `__int128` en los objetivos donde `long long` tiene menos de 128 bits.

<!-- @node Long Long
@subsection Double-Word Integers
@cindex @code{long long} data types
@cindex double-word arithmetic
@cindex multiprecision arithmetic
@cindex @code{LL} integer suffix
@cindex @code{ULL} integer suffix -->

### Enteros de doble palabra

ISO C99 e ISO C++11 admiten tipos de datos para enteros de al menos 64 bits, y GCC también los admite como extensión en los modos C90 y C++98. Utilícese `long long int` para los enteros con signo o `unsigned long long int` para los enteros sin signo. Para obtener una constante entera de tipo `long long int`, añádase el sufijo `LL`. Para una de tipo `unsigned long long int`, añádase `ULL`.

Estos tipos se pueden utilizar en operaciones aritméticas como cualquier otro tipo entero. La suma, la resta y las operaciones booleanas bit a bit se generan directamente en todas las máquinas. La multiplicación se genera directamente si la máquina dispone de una instrucción que multiplica palabras y entrega un resultado de doble palabra. La división y los desplazamientos solo se generan directamente en máquinas que ofrecen soporte específico. En los demás casos se utilizan rutinas especiales de biblioteca suministradas con GCC.

El uso de argumentos de tipo `long long` en funciones sin prototipo puede ocasionar problemas. Si una función espera un argumento de tipo `int` y se le pasa un `long long int`, el código llamante y la subrutina no coinciden en el número de bytes del argumento. Sucede lo mismo si la función espera `long long int` y se le pasa `int`. La mejor forma de evitar estos problemas es utilizar prototipos.

<!-- @node Complex
@subsection Complex Numbers
@cindex complex numbers
@cindex @code{_Complex} keyword
@cindex @code{__complex__} keyword -->

### Números complejos

ISO C99 admite tipos complejos de coma flotante; GCC también los admite como extensión en el modo C90 y en C++. GCC admite además tipos complejos enteros que no forman parte de ISO C99. Para declarar tipos complejos se puede utilizar la palabra clave `_Complex`. La palabra clave anterior de GNU, `__complex__`, también se admite como extensión.

Por ejemplo, `_Complex double x;` declara una variable `x` cuyas partes real e imaginaria son de tipo `double`. `_Complex short int y;` declara una variable `y` cuyas partes real e imaginaria son de tipo `short int`. Este último tipo probablemente no sea útil, pero demuestra que el conjunto de tipos complejos es completo.

Para escribir una constante de tipo complejo, utilícese cualquiera de los sufijos equivalentes `i`, `I`, `j` o `J`. Por ejemplo, `2.5fi` es de tipo `_Complex float` y `3i` de tipo `_Complex int`. Las constantes así escritas son imaginarias puras; se puede formar cualquier valor complejo sumándolas a una constante real. Esta sintaxis forma parte de ISO C2Y y es una extensión GNU en versiones anteriores. Cuando se utilice una versión anterior a ISO C2Y con una biblioteca de C conforme a ISO C99 (como la biblioteca de C de GNU), para construir constantes complejas de coma flotante debe incluirse `<complex.h>` y utilizarse la macro `I` o `_Complex_I`.

En C++, esta sintaxis también es una extensión GNU si se activa `-fext-numeric-literals`; si no, se trata como cualquier otro literal definido por el usuario en C++. La biblioteca ISO C++14 también define el sufijo `i`, por lo que el código C++14 que incluya `<complex>` no puede utilizar `i` para la extensión GNU. Los sufijos `I`, `j` y `J` conservan su significado GNU.

En las conversiones implícitas y explícitas entre tipos `_Complex` con distintos tipos escalares de base, GCC convierte tanto la parte real como la imaginaria al tipo de base del resultado. En las conversiones implícitas o explícitas de un tipo escalar a `_Complex`, GCC asigna cero a la parte imaginaria.

El analizador de C admite conversiones implícitas y explícitas de `_Complex` a un tipo escalar: utiliza el valor de la parte real e ignora la imaginaria. En C++, esta conversión no está bien formada y G++ informa de un error.

<!-- @cindex @code{__real__} keyword
@cindex @code{__imag__} keyword -->

GCC dispone de extensiones para extraer las partes real e imaginaria de una expresión de valor complejo. Estas expresiones son valores l si `exp` lo es. Sus operandos son de tipo complejo; un valor escalar puede promoverse antes a un tipo complejo. Por ejemplo, `__real__ (int)x` equivale a convertir el operando a `_Complex int` antes de aplicar `__real__`.

| Expresión | Descripción |
|---|---|
| `__real__ exp` | Extrae la parte real de `exp`. |
| `__imag__ exp` | Extrae la parte imaginaria de `exp`. |

Para los valores de coma flotante deben utilizarse las funciones de ISO C99 declaradas en `<complex.h>`, que GCC también proporciona como funciones incorporadas.

| Expresión | float | double | long double |
|---|---|---|---|
| `__real__ exp` | `crealf` | `creal` | `creall` |
| `__imag__ exp` | `cimagf` | `cimag` | `cimagl` |

<!-- @cindex complex conjugation -->

El operador `~` obtiene el conjugado de un valor complejo. Es una extensión GNU. Para los valores de coma flotante, utilícense las funciones de ISO C99 `conjf`, `conj` y `conjl`, declaradas en `<complex.h>` y también proporcionadas por GCC como funciones incorporadas. A diferencia de `__real__` y `__imag__`, este operador no convierte implícitamente al tipo complejo, porque `~` ya es un operador ordinario.

GCC puede asignar almacenamiento no contiguo a las variables automáticas complejas. Incluso puede colocar la parte real en un registro y la imaginaria en la pila, o viceversa. Solo el formato de información de depuración DWARF puede representarlo, por lo que se recomienda su uso. Con el formato stabs, GCC describe una variable compleja no contigua como si fueran dos variables independientes de tipo no complejo. Si la variable se llama `foo`, las dos variables ficticias se llaman `foo$real` y `foo$imag`. El depurador permite examinarlas y asignarles valores.

<!-- @defbuiltin{@var{type} __builtin_complex (@var{real}, @var{imag})} -->

**Función incorporada:** `type __builtin_complex (real, imag)`

La función incorporada `__builtin_complex` se proporciona para implementar las macros de ISO C11 `CMPLXF`, `CMPLX` y `CMPLXL`. `real` e `imag` deben tener el mismo tipo real de coma flotante binaria. El resultado tiene el tipo complejo correspondiente, con partes real e imaginaria `real` e `imag`. A diferencia de `real + I * imag`, funciona aunque intervengan infinitos, NaN y ceros negativos.

<!-- @enddefbuiltin -->

<!-- Bloque 0177, extend.texi 213–399 -->

<!-- @node Floating Types
@subsection Additional Floating Types
@cindex additional floating types
@cindex @code{_Float@var{n}} data types
@cindex @code{_Float@var{n}x} data types
@cindex @code{__float80} data type
@cindex @code{__float128} data type
@cindex @code{__ibm128} data type
@cindex @code{w} floating point suffix
@cindex @code{q} floating point suffix
@cindex @code{W} floating point suffix
@cindex @code{Q} floating point suffix -->

### Tipos adicionales de coma flotante

ISO/IEC TS 18661-3:2015 define para C los tipos de coma flotante adicionales `_Floatn` y `_Floatnx`. GCC admite estos nombres; los tipos disponibles dependen de la arquitectura objetivo. Las constantes de estos tipos utilizan los sufijos `fn` o `Fn` y `fnx` o `Fnx`. Estos nombres se pueden combinar con `_Complex` para declarar tipos complejos.

Como extensión, GNU C y GNU C++ admiten tipos de coma flotante adicionales que no están disponibles en todos los objetivos.

- `__float128` está disponible en i386, x86_64, IA-64, LoongArch y HP-UX en hppa, así como en objetivos PowerPC GNU/Linux con el juego de instrucciones vectoriales escalares (VSX) activado. Admite el tipo de coma flotante de 128 bits. En i386, x86_64, PowerPC, LoongArch e IA-64, salvo en HP-UX, `__float128` es un alias de `_Float128`. En hppa e IA-64 con HP-UX es un alias de `long double`.

- `__float80` está disponible en i386, x86_64 e IA-64 y admite el tipo de coma flotante de 80 bits (`XFmode`). En estos objetivos es un alias de `_Float64x`.

- `__ibm128` está disponible en PowerPC y permite utilizar el formato de doble precisión extendida de IBM, empleado actualmente para `long double`. Cuando `long double` pase a utilizar `__float128` en PowerPC, `__ibm128` se mantendrá para las conversiones entre ambos tipos.

Estos tipos admiten los operadores aritméticos de suma, resta, multiplicación y división; los operadores aritméticos unarios, relacionales y de igualdad; y las conversiones a y desde tipos enteros y otros tipos de coma flotante. Utilícese el sufijo `w` o `W` para una constante literal de tipo `__float80` o `__ibm128`, y `q` o `Q` para una de tipo `__float128`.

En sistemas Linux sobre PowerPC, es necesario utilizar `-mfloat128` para usar `_Float128`, `__float128` y `__ibm128`. Se espera que GCC habilite automáticamente `_Float128` y `__float128` en versiones futuras.

`_Float128` se admite en todos los sistemas con `__float128` o con `long double` en formato IEEE binary128. `_Float64x` se admite en todos los sistemas con `__float128`. `_Float32` se admite en todos los sistemas que admiten IEEE binary32; `_Float64` y `_Float32x`, en todos los que admiten IEEE binary64. `_Float16` se admite de forma predeterminada en AArch64, en ARM cuando se elige el formato IEEE de 16 bits con `-mfp16-format=ieee` y, tanto en C como en C++, en x86 con SSE2 activado. Actualmente GCC no admite `_Float128x` en ningún sistema.

En i386, x86_64, IA-64 y HP-UX se pueden declarar tipos complejos mediante el tipo complejo interno correspondiente: `XCmode` para `__float80` y `TCmode` para `__float128`:

```c
typedef _Complex float __attribute__((mode(TC))) _Complex128;
typedef _Complex float __attribute__((mode(XC))) _Complex80;
```

En los objetivos Linux PowerPC con VSX se pueden declarar tipos complejos mediante el tipo complejo interno correspondiente: `KCmode` para `__float128` y `ICmode` para `__ibm128`:

```c
typedef _Complex float __attribute__((mode(KC))) _Complex_float128;
typedef _Complex float __attribute__((mode(IC))) _Complex_ibm128;
```

<!-- @node Half-Precision
@subsection Half-Precision Floating Point
@cindex half-precision floating point
@cindex @code{_Float16} data type -->

### Coma flotante de media precisión

GCC admite coma flotante de media precisión (16 bits) en varios objetivos.

En el código portable se recomienda el tipo `_Float16` definido por ISO/IEC TS 18661-3:2015. Véase [Tipos adicionales de coma flotante](#tipos-adicionales-de-coma-flotante).

Algunos objetivos presentan las particularidades indicadas a continuación.

<!-- @cindex @code{__fp16} data type -->

En Arm y AArch64, GCC admite coma flotante de media precisión (16 bits) mediante `__fp16`, definido en las extensiones del lenguaje C de Arm (ACLE).

La disponibilidad de `__fp16` en el lenguaje no depende de que GCC genere instrucciones de coma flotante por hardware. Si no se indica soporte por hardware, GCC implementa las conversiones entre `__fp16` y otros tipos mediante llamadas a biblioteca.

Los objetivos Arm admiten dos formatos mutuamente incompatibles de coma flotante de media precisión:

- Un formato que implementa los tipos de coma flotante de 16 bits IEEE 754-2008 y se activa con la opción `-mfp16-format=ieee`. Puede representar valores normalizados de 2<sup>−14</sup> a 65504. La precisión del significando es de 11 bits, aproximadamente tres cifras decimales.

- Un formato alternativo que prescinde de NaN e infinitos, pero ofrece un intervalo de valores representables más amplio: de 2<sup>−14</sup> a 131008. Se activa con `-mfp16-format=alternative`.

Es necesario elegir un formato y utilizarlo de forma coherente en todo el programa.

GCC solo admite el formato `alternative` cuando el hardware lo admite; no hay funciones de biblioteca para convertir valores a ese formato o desde él. Tampoco se puede enlazar código compilado para un formato con código compilado para el otro. GCC admite `-mfp16-format=none`, que desactiva todo soporte de coma flotante de media precisión. El código compilado así puede enlazarse sin riesgo con código compilado para cualquiera de los formatos.

La extensión de la arquitectura Arm `FEAT_FP16`, activada por ejemplo con `-march=armv8.2-a+fp16` o `-march=armv8.1-m.main+mve.fp`, define instrucciones de procesamiento de datos que solo admiten el formato `ieee`. El compilador rechaza el formato `alternative` cuando esta extensión está habilitada.

ACLE ha desaconsejado el formato `alternative` y recomienda utilizar únicamente `ieee`.

De forma predeterminada se compila con `-mfp16-format=ieee`.

En C y C++ hay dos tipos de datos relacionados:

- `__fp16`, definido por las extensiones del lenguaje C de Arm (ACLE). Puede almacenar valores en cualquiera de los dos formatos.

- `_Float16`, definido en ISO/IEC TS 18661-3:2015. Solo está definido cuando se elige el formato `ieee`.

La versión de GCC para AArch64 solo admite el formato IEEE 754-2008 y no ofrece la opción `-mfp16-format`.

En los objetivos x86 con SSE2 activado, GCC admite coma flotante de media precisión (16 bits) mediante el tipo `_Float16`. En C++, x86 proporciona el tipo incorporado `_Float16`, con el mismo formato de datos que en C.

En x86 con SSE2 activado y sin `-mavx512fp16`, todas las operaciones se emulan mediante software e instrucciones de tipo `float`. El comportamiento predeterminado de `FLT_EVAL_METHOD` es conservar los resultados intermedios con 32 bits de precisión. Esto puede causar diferencias entre la emulación por software y las instrucciones AVX512-FP16. `-fexcess-precision=16` fuerza el redondeo a la precisión del tipo después de cada operación.

`-mavx512fp16` genera instrucciones AVX512-FP16 en lugar de emulación por software. El comportamiento predeterminado de `FLT_EVAL_METHOD` es redondear después de cada operación. Lo mismo ocurre con `-fexcess-precision=standard` y `-mfpmath=sse`. Sin `-mfpmath=sse`, `-fexcess-precision=standard` por sí sola mantiene el comportamiento previo. Es útil para código que no utiliza `_Float16` y se ejecuta en la FPU x87.

<!-- Bloque 0178, extend.texi 400–624 -->

<!-- @node Decimal Float
@subsection Decimal Floating Types
@cindex decimal floating types
@cindex @code{_Decimal32} data type
@cindex @code{_Decimal64} data type
@cindex @code{_Decimal128} data type
@cindex @code{df} floating point suffix
@cindex @code{dd} floating point suffix
@cindex @code{dl} floating point suffix
@cindex @code{DF} floating point suffix
@cindex @code{DD} floating point suffix
@cindex @code{DL} floating point suffix
@cindex @code{d} floating point suffix
@cindex @code{D} floating point suffix -->

### Tipos de coma flotante decimal

Como extensión, GNU C admite los tipos de coma flotante decimal definidos en el borrador N1312 de ISO/IEC WDTR24732. GCC todavía no implementa la especificación posterior de la coma flotante decimal de C23, principalmente por problemas de soporte en las bibliotecas. El soporte del borrador N1312 está disponible en todos los dialectos de C, pero no todos los objetivos admiten tipos de coma flotante decimal.

Los tipos de coma flotante decimal son `_Decimal32`, `_Decimal64` y `_Decimal128`. Su base es diez, a diferencia de `float`, `double` y `long double`, cuya base no está especificada por la norma de C, pero suele ser dos.

Los tipos de coma flotante decimal admiten los operadores aritméticos de suma, resta, multiplicación y división; los operadores aritméticos unarios, relacionales y de igualdad; y las conversiones a y desde tipos enteros y otros tipos de coma flotante. Utilícense los sufijos `df` o `DF` para constantes literales de tipo `_Decimal32`, `dd` o `DD` para `_Decimal64` y `dl` o `DL` para `_Decimal128`. El borrador del informe técnico también define `d` y `D` para `double`.

El soporte de GCC para la coma flotante decimal según el borrador del informe técnico es incompleto:

- Cuando un valor de tipo decimal de coma flotante no se puede representar en el tipo entero de destino, el resultado es indefinido en lugar de tener el valor especificado en el borrador del informe técnico.

- GCC no proporciona las funciones de la biblioteca de C asociadas a `math.h`, `fenv.h`, `stdio.h`, `stdlib.h` y `wchar.h`, que deben proceder de una implementación independiente de la biblioteca de C. Por ello, el compilador de GNU C no define `__STDC_DEC_FP__` para indicar conformidad con el informe técnico.

El formato de información de depuración DWARF admite `_Decimal32`, `_Decimal64` y `_Decimal128`.

<!-- @node Fixed-Point
@subsection Fixed-Point Types
@cindex fixed-point types
@cindex @code{_Fract} data type
@cindex @code{_Accum} data type
@cindex @code{_Sat} data type
@cindex @code{hr} fixed-suffix
@cindex @code{r} fixed-suffix
@cindex @code{lr} fixed-suffix
@cindex @code{llr} fixed-suffix
@cindex @code{uhr} fixed-suffix
@cindex @code{ur} fixed-suffix
@cindex @code{ulr} fixed-suffix
@cindex @code{ullr} fixed-suffix
@cindex @code{hk} fixed-suffix
@cindex @code{k} fixed-suffix
@cindex @code{lk} fixed-suffix
@cindex @code{llk} fixed-suffix
@cindex @code{uhk} fixed-suffix
@cindex @code{uk} fixed-suffix
@cindex @code{ulk} fixed-suffix
@cindex @code{ullk} fixed-suffix
@cindex @code{HR} fixed-suffix
@cindex @code{R} fixed-suffix
@cindex @code{LR} fixed-suffix
@cindex @code{LLR} fixed-suffix
@cindex @code{UHR} fixed-suffix
@cindex @code{UR} fixed-suffix
@cindex @code{ULR} fixed-suffix
@cindex @code{ULLR} fixed-suffix
@cindex @code{HK} fixed-suffix
@cindex @code{K} fixed-suffix
@cindex @code{LK} fixed-suffix
@cindex @code{LLK} fixed-suffix
@cindex @code{UHK} fixed-suffix
@cindex @code{UK} fixed-suffix
@cindex @code{ULK} fixed-suffix
@cindex @code{ULLK} fixed-suffix -->

### Tipos de punto fijo

Como extensión, GNU C admite los tipos de punto fijo definidos en el borrador N1169 de ISO/IEC DTR 18037. El soporte de GCC evolucionará al cambiar el borrador del informe técnico. También pueden cambiar las convenciones de llamada de cualquier objetivo. No todos los objetivos admiten tipos de punto fijo.

Los tipos de punto fijo son `short _Fract`, `_Fract`, `long _Fract`, `long long _Fract`, `unsigned short _Fract`, `unsigned _Fract`, `unsigned long _Fract`, `unsigned long long _Fract`, `_Sat short _Fract`, `_Sat _Fract`, `_Sat long _Fract`, `_Sat long long _Fract`, `_Sat unsigned short _Fract`, `_Sat unsigned _Fract`, `_Sat unsigned long _Fract`, `_Sat unsigned long long _Fract`, `short _Accum`, `_Accum`, `long _Accum`, `long long _Accum`, `unsigned short _Accum`, `unsigned _Accum`, `unsigned long _Accum`, `unsigned long long _Accum`, `_Sat short _Accum`, `_Sat _Accum`, `_Sat long _Accum`, `_Sat long long _Accum`, `_Sat unsigned short _Accum`, `_Sat unsigned _Accum`, `_Sat unsigned long _Accum`, `_Sat unsigned long long _Accum`.

Los valores de punto fijo contienen una parte fraccionaria y, opcionalmente, una parte entera. Su formato varía según la máquina objetivo.

El soporte para estos tipos incluye:

- Operadores de incremento y decremento prefijos y posfijos (`++`, `--`).
- Operadores aritméticos unarios (`+`, `-`, `!`).
- Operadores aritméticos binarios (`+`, `-`, `*`, `/`).
- Operadores binarios de desplazamiento (`<<`, `>>`).
- Operadores relacionales (`<`, `<=`, `>=`, `>`).
- Operadores de igualdad (`==`, `!=`).
- Operadores de asignación (`+=`, `-=`, `*=`, `/=`, `<<=`, `>>=`).
- Conversiones a y desde tipos enteros, de coma flotante y de punto fijo.

Para una constante literal de punto fijo, utilícese el sufijo correspondiente:

- `hr` o `HR` para `short _Fract` y `_Sat short _Fract`.
- `r` o `R` para `_Fract` y `_Sat _Fract`.
- `lr` o `LR` para `long _Fract` y `_Sat long _Fract`.
- `llr` o `LLR` para `long long _Fract` y `_Sat long long _Fract`.
- `uhr` o `UHR` para `unsigned short _Fract` y `_Sat unsigned short _Fract`.
- `ur` o `UR` para `unsigned _Fract` y `_Sat unsigned _Fract`.
- `ulr` o `ULR` para `unsigned long _Fract` y `_Sat unsigned long _Fract`.
- `ullr` o `ULLR` para `unsigned long long _Fract` y `_Sat unsigned long long _Fract`.
- `hk` o `HK` para `short _Accum` y `_Sat short _Accum`.
- `k` o `K` para `_Accum` y `_Sat _Accum`.
- `lk` o `LK` para `long _Accum` y `_Sat long _Accum`.
- `llk` o `LLK` para `long long _Accum` y `_Sat long long _Accum`.
- `uhk` o `UHK` para `unsigned short _Accum` y `_Sat unsigned short _Accum`.
- `uk` o `UK` para `unsigned _Accum` y `_Sat unsigned _Accum`.
- `ulk` o `ULK` para `unsigned long _Accum` y `_Sat unsigned long _Accum`.
- `ullk` o `ULLK` para `unsigned long long _Accum` y `_Sat unsigned long long _Accum`.

El soporte de GCC para los tipos de punto fijo según el borrador del informe técnico es incompleto:

- No están implementadas las directivas pragma para controlar el desbordamiento y el redondeo.

El formato de información de depuración DWARF admite los tipos de punto fijo.

<!-- @node Aggregate Types
@section Array, Union, and Struct Extensions -->

## 6.2. Extensiones para arrays, uniones y estructuras

GCC admite varias extensiones relacionadas con los tipos array, unión y estructura, entre ellas extensiones para los inicializadores de agregados de estos tipos.

<!-- @menu
* Variable Length::     Arrays whose length is computed at run time.
* Zero Length::         Zero-length arrays.
* Empty Structures::    Structures with no members.
* Flexible Array Members in Unions::  Unions with Flexible Array Members.
* Flexible Array Members alone in Structures::  Structures with only Flexible Array Members.
* Unnamed Fields::      Unnamed struct/union fields within structs/unions.
* Cast to Union::       Casting to union type from any member of the union.
* Subscripting::        Any array can be subscripted, even if not an lvalue.
* Initializers::        Non-constant initializers.
* Compound Literals::   Compound literals give structures, unions
                        or arrays as values.
* Designated Inits::    Labeling elements of initializers.
@end menu -->

- [Arrays de longitud variable](#arrays-de-longitud-variable) — La longitud se calcula en tiempo de ejecución.
- [Arrays de longitud cero](#arrays-de-longitud-cero) — Arrays de tamaño cero.
- [Estructuras sin miembros](#estructuras-sin-miembros) — Estructuras que carecen de miembros.
- [Uniones con miembros de array flexible](#uniones-con-miembros-de-array-flexible) — Miembros flexibles dentro de uniones.
- [Estructuras con solo miembros de array flexible](#estructuras-con-solo-miembros-de-array-flexible) — El miembro flexible es el único de la estructura.
- [Campos sin nombre de estructuras y uniones](#campos-sin-nombre-de-estructuras-y-uniones) — Campos sin nombre en estructuras o uniones.
- [Conversión explícita a un tipo unión](#conversión-explícita-a-un-tipo-unión) — Conversión a una unión desde cualquiera de sus miembros.
- [Indexación de arrays que no son valores l](#indexación-de-arrays-que-no-son-valores-l) — Se puede indexar cualquier array, aunque no sea un valor l.
- [Inicializadores no constantes](#inicializadores-no-constantes) — Inicializadores que no son constantes.
- [Literales compuestos](#literales-compuestos) — Producen valores de tipo estructura, unión o array.
- [Inicializadores designados](#inicializadores-designados) — Identificación de los elementos de un inicializador.

<!-- Bloque 0179, extend.texi 625–913 -->

<!-- @node Variable Length
@subsection Arrays of Variable Length
@cindex variable-length arrays
@cindex arrays of variable length
@cindex VLAs -->

### Arrays de longitud variable

ISO C99 admite arrays automáticos de longitud variable. GCC los acepta como extensión en C90 y C++. Se declaran como los demás arrays automáticos, pero con una longitud que no es una expresión constante. El almacenamiento se asigna en el punto de la declaración y se libera al salir del ámbito de bloque que la contiene. Por ejemplo:

```c
FILE *
concat_fopen (char *s1, char *s2, char *mode)
{
  char str[strlen (s1) + strlen (s2) + 1];
  strcpy (str, s1);
  strcat (str, s2);
  return fopen (str, mode);
}
```

<!-- @cindex scope of a variable length array
@cindex variable-length array scope
@cindex deallocating variable length arrays -->

Al saltar o salir del ámbito del nombre del array, se libera el almacenamiento. No se permite saltar hacia dentro de ese ámbito; hacerlo provoca un error.

<!-- @cindex variable-length array in a structure -->

Como extensión, GCC admite arrays de longitud variable como miembros de una estructura o unión. Por ejemplo:

```c
void
foo (int n)
{
  struct S { int x[n]; };
}
```

<!-- @cindex @code{alloca} vs variable-length arrays -->

La función `alloca` tiene un efecto parecido al de los arrays de longitud variable y está disponible en muchas otras implementaciones de C, aunque no en todas. Los arrays de longitud variable, por su parte, son una solución más elegante.

Hay otras diferencias. El espacio asignado con `alloca` existe hasta que retorna la *función* que la contiene. El espacio de un array de longitud variable se libera en cuanto termina el ámbito de su nombre, salvo que también se utilice `alloca` en ese ámbito.

También se pueden pasar arrays de longitud variable como argumentos a funciones:

```c
struct entry
tester (int len, char data[len][len])
{
  /* ... */
}
```

La longitud del array se calcula una sola vez, al asignar el almacenamiento, y se recuerda mientras dure el ámbito del array por si se consulta con `sizeof`.

Para pasar primero el array y después su longitud, se puede utilizar una declaración anticipada en la lista de parámetros, otra extensión GNU.

```c
struct entry
tester (int len; char data[len][len], int len)
{
  /* ... */
}
```

<!-- @cindex parameter forward declaration -->

El `int len` anterior al punto y coma es una *declaración anticipada de parámetro*. Hace que el nombre `len` sea conocido al analizar la declaración de `data`.

Las listas de declaraciones anticipadas de parámetros terminan con punto y coma, y las declaraciones dentro de cada lista se separan con comas, como en la lista ordinaria de declaraciones de parámetros.

Se puede escribir cualquier número de listas de declaraciones anticipadas de parámetros, aunque no es necesario utilizar más de una. Después del último punto y coma viene la lista de declaraciones de parámetros. Cada declaración anticipada debe coincidir con una declaración de parámetro, tanto en el nombre como en el tipo de datos. ISO C99 no admite estas declaraciones anticipadas.

<!-- @node Zero Length
@subsection Arrays of Length Zero
@cindex arrays of length zero
@cindex zero-length arrays
@cindex length-zero arrays
@cindex flexible array members -->

### Arrays de longitud cero

GNU C permite declarar arrays de longitud cero como extensión. Pueden resultar útiles como último elemento de una estructura que sirve de cabecera para un objeto de longitud variable:

```c
struct line {
  int length;
  char contents[0];
};

struct line *thisline = (struct line *)
  malloc (sizeof (struct line) + this_length);
thisline->length = this_length;
```

En el ejemplo, `thisline->contents` es un array de `char` que puede contener hasta `thisline->length` bytes.

Aunque un array de longitud cero tiene tamaño cero, un miembro de este tipo puede aumentar el tamaño del tipo que lo contiene por el relleno final. Su desplazamiento desde el comienzo de la estructura es el mismo que el de un array de uno o más elementos del mismo tipo. La alineación de un array de longitud cero es la misma que la de sus elementos.

Se desaconseja declarar arrays de longitud cero en otros contextos, por ejemplo, como miembros que no son los últimos en una estructura o como objetos que no son miembros. En esos contextos, el acceso a sus elementos es indefinido y puede dar lugar a un diagnóstico.

Sin la extensión, en ISO C90, el array `contents` del ejemplo normalmente se declararía con un solo elemento. A diferencia del array de longitud cero, que solo contribuye al tamaño de la estructura por motivos de alineación, un array de un elemento ocupa siempre al menos el espacio de un objeto de su tipo. Aunque se desaconseja ese uso, GCC trata el acceso a miembros finales de un elemento de forma análoga a los arrays de longitud cero.

Para declarar tipos de longitud variable como `struct line`, se prefiere el *miembro de array flexible* de ISO C99, cuya sintaxis y semántica difieren ligeramente:

- Los miembros de array flexible se escriben como `contents[]`, sin el `0`.

- Los miembros de array flexible tienen un tipo incompleto, por lo que no se les puede aplicar `sizeof`. En cambio, por una peculiaridad de la implementación original de los arrays de longitud cero, `sizeof` da cero para estos últimos.

- Un miembro de array flexible solo puede ser el último miembro de una `struct` que tenga al menos otro miembro.

- Una estructura que contiene un miembro de array flexible, o una unión que contiene dicha estructura, incluso de forma recursiva, no puede ser miembro de una estructura ni elemento de un array. GCC sí admite estos usos como extensiones; véanse los detalles a continuación.

La extensión de GCC permite que una estructura con un *miembro de array flexible* de ISO C99, o una unión que contiene dicha estructura, incluso de forma recursiva, sea miembro de otra estructura.

Hay dos casos:

1. La estructura con un miembro de array flexible de C99, o la unión que la contiene, es el último campo de otra estructura. Por ejemplo:

```c
struct flex  { int length; char data[]; };
union union_flex { int others; struct flex f; };

struct out_flex_struct { int m; struct flex flex_data; };
struct out_flex_union { int n; union union_flex flex_data; };
```

   En el ejemplo, `out_flex_struct.flex_data.data[]` y `out_flex_union.flex_data.f.data[]` también se consideran arrays flexibles.

2. La estructura con un miembro de array flexible de C99, o la unión que la contiene, no es el último campo de otra estructura. Por ejemplo:

```c
struct flex  { int length; char data[]; };

struct mid_flex { int m; struct flex flex_data; int n; };
```

   En el ejemplo, acceder a un elemento de `mid_flex.flex_data.data[]` puede tener un comportamiento indefinido. Los compiladores no tratan este caso de forma coherente. Es necesario modificar el código que dependa de este uso para garantizar que los miembros de array flexible solo estén al final de las estructuras.

   Utilícese `-Wflex-array-member-not-at-end` para encontrar y corregir estos casos en el código fuente. Esta extensión está en desuso.

La inicialización no vacía de un array de longitud cero se trata como cualquier inicialización con más elementos de los que caben en el array: se emite una advertencia de exceso de elementos y se ignoran los sobrantes, que en este caso son todos.

GCC permite inicializar estáticamente miembros de array flexible. Equivale a definir una nueva estructura que contiene la estructura original seguida de un array lo bastante grande para los datos. En el siguiente ejemplo, `f1` se construye como si estuviese declarada de la misma manera que `f2`.

```c
struct f1 {
  int x; int y[];
} f1 = { 1, { 2, 3, 4 } };

struct f2 {
  struct f1 f1; int data[3];
} f2 = { { 1 }, { 2, 3, 4 } };
```

Esta extensión resulta cómoda porque `f1` tiene el tipo deseado y no es necesario referirse en cada caso a `f2.f1`.

Es coherente con los arrays estáticos ordinarios, en los que los arrays de tamaño desconocido también se escriben con `[]`.

La extensión solo tiene sentido si los datos adicionales están al final de un objeto de nivel superior, pues de lo contrario se sobrescribirían datos situados en desplazamientos posteriores. Para evitar complicaciones al inicializar arrays muy anidados, no se permite ninguna inicialización no vacía salvo si la estructura es el objeto de nivel superior. Por ejemplo:

```c
struct foo { int x; int y[]; };
struct bar { struct foo z; };

struct foo a = { 1, { 2, 3, 4 } };        // Valid.
struct bar b = { { 1, { 2, 3, 4 } } };    // Invalid.
struct bar c = { { 1, { } } };            // Valid.
struct foo d[1] = { { 1, { 2, 3, 4 } } };  // Invalid.
```

<!-- @node Empty Structures
@subsection Structures with No Members
@cindex empty structures
@cindex zero-size structures -->

### Estructuras sin miembros

GCC permite estructuras sin miembros en C:

```c
struct empty {
};
```

La estructura tiene tamaño cero. En C++, las estructuras vacías forman parte del lenguaje. G++ las trata como si tuvieran un único miembro de tipo `char`.

<!-- @node Flexible Array Members in Unions
@subsection Unions with Flexible Array Members
@cindex unions with flexible array members
@cindex unions with FAMs -->

### Uniones con miembros de array flexible

GCC permite que una unión contenga un miembro de array flexible (FAM) de C99:

```c
union with_fam {
  int a;
  int b[];
};
```

Si todos los miembros de una unión son miembros de array flexible, el tamaño de la unión es cero.

<!-- Bloque 0180, extend.texi 914–1224 -->

<!-- @node Flexible Array Members alone in Structures
@subsection Structures with only Flexible Array Members
@cindex structures with only flexible array members
@cindex structures with only FAMs -->

### Estructuras con solo miembros de array flexible

GCC permite que un miembro de array flexible (FAM) de C99 sea el único miembro de una estructura:

```c
struct only_fam {
  int b[];
};
```

El tamaño de esa estructura es cero.

<!-- @node Unnamed Fields
@subsection Unnamed Structure and Union Fields
@cindex @code{struct}
@cindex @code{union} -->

### Campos sin nombre de estructuras y uniones

De acuerdo con lo que permite ISO C11, y por compatibilidad con otros compiladores, GCC admite estructuras o uniones con estructuras y uniones sin nombre como campos. Por ejemplo:

```c
struct {
  int a;
  union {
    int b;
    float c;
  };
  int d;
} foo;
```

En el ejemplo, se puede acceder a los miembros de la unión sin nombre con expresiones como `foo.b`. Solo se admiten estructuras y uniones sin nombre; no se puede tener, por ejemplo, un `int` sin nombre.

No se deben crear estructuras de este tipo que hagan ambiguas las definiciones de los campos. Por ejemplo:

```c
struct {
  int a;
  struct {
    int a;
  };
} foo;
```

No está claro a cuál de los dos miembros `a` se refiere `foo.a`. El compilador emite errores para estas construcciones.

<!-- @opindex fms-extensions -->

Salvo que se utilice `-fms-extensions`, el campo sin nombre debe ser una definición de estructura o unión sin etiqueta, por ejemplo `struct { int a; };`. Con `-fms-extensions` también se permite una definición con etiqueta, como `struct foo { int a; };`, una referencia a una estructura o unión previamente definida, como `struct foo;`, o una referencia a un nombre `typedef` de un tipo de estructura o unión definido anteriormente.

<!-- @opindex fplan9-extensions -->

`-fplan9-extensions` activa `-fms-extensions` y dos extensiones más. En primer lugar, en las asignaciones y llamadas a funciones, un puntero a una estructura se convierte automáticamente en un puntero a un campo anónimo. Por ejemplo:

```c
struct s1 { int a; };
struct s2 { struct s1; };
extern void f1 (struct s1 *);
void f2 (struct s2 *p) { f1 (p); }
```

En la llamada a `f1` desde `f2`, el puntero `p` se convierte en un puntero al campo anónimo.

En segundo lugar, cuando el tipo de un campo anónimo es un `typedef` de una `struct` o `union`, el código puede referirse al campo por el nombre del `typedef`.

```c
typedef struct { int a; } s1;
struct s2 { s1; };
s1 f1 (struct s2 *p) { return p->s1; }
```

Estos usos solo están permitidos si no son ambiguos.

<!-- @node Cast to Union
@subsection Cast to a Union Type
@cindex cast to a union
@cindex union, casting to a -->

### Conversión explícita a un tipo unión

La conversión explícita a un tipo unión es una extensión de C que no está disponible en C++. Tiene la misma forma que las conversiones ordinarias, salvo que el tipo indicado debe ser una unión. Se puede especificar mediante la palabra clave `union` o un nombre `typedef` que se refiera a una unión. El resultado es un valor derecho (rvalue) temporal de ese tipo, cuyo miembro de tipo coincidente con el operando se inicializa con el valor del operando. El efecto se parece al de un literal compuesto, salvo que, como las conversiones estándar, produce un valor derecho. Véase [Literales compuestos](#literales-compuestos).

Solo pueden convertirse a un tipo unión las expresiones cuyo tipo coincida con el de al menos uno de sus miembros. Dadas, por ejemplo, la siguiente unión y las siguientes variables:

```c
union foo { int i; double d; };
int x;
double y;
union foo z;
```

Tanto `x` como `y` se pueden convertir a `union foo`. Las siguientes asignaciones:

```c
  z = (union foo) x;
  z = (union foo) y;
```

son formas abreviadas equivalentes de estas:

```c
  z = (union foo) { .i = x };
  z = (union foo) { .d = y };
```

Sin embargo, `(union foo) FLT_MAX;` no es una conversión válida porque la unión no tiene ningún miembro de tipo `float`.

Utilizar la conversión como lado derecho de una asignación a una variable de tipo unión equivale a almacenar el valor en el miembro de la unión que tiene el mismo tipo:

```c
union foo u;
/* ... */
u = (union foo) x  ≡  u.i = x
u = (union foo) y  ≡  u.d = y
```

La conversión a unión se puede utilizar también como argumento de una función:

```c
void hack (union foo);
/* ... */
hack ((union foo) x);
```

<!-- @node Subscripting
@subsection Non-Lvalue Arrays May Have Subscripts
@cindex subscripting
@cindex arrays, non-lvalue -->

### Indexación de arrays que no son valores l

<!-- @cindex subscripting and function values -->

En ISO C99, los arrays que no son valores l también se convierten en punteros y se pueden indexar. No obstante, no pueden modificarse ni usarse después del siguiente punto de secuencia, ni se les puede aplicar el operador unario `&`. Como extensión, GNU C permite indexarlos en modo C90, aunque fuera del modo C99 no se convierten en punteros en otros casos. Por ejemplo, lo siguiente es válido en GNU C pero no en C90:

```c
struct foo {int a[4];};

struct foo f();

bar (int index)
{
  return f().a[index];
}
```

<!-- @node Initializers
@subsection Non-Constant Initializers
@cindex initializers, non-constant
@cindex non-constant initializers -->

### Inicializadores no constantes

Como en C++ estándar e ISO C99, en GNU C los elementos de un inicializador de agregado para una variable automática no tienen que ser expresiones constantes. Este ejemplo tiene elementos que varían en tiempo de ejecución:

```c
foo (float f, float g)
{
  float beat_freqs[2] = { f-g, f+g };
  /* ... */
}
```

<!-- @node Compound Literals
@subsection Compound Literals
@cindex constructor expressions
@cindex initializations in expressions
@cindex structures, constructor expression
@cindex expressions, constructor
@cindex compound literals
@c The GNU C name for what C99 calls compound literals was "constructor expressions". -->

### Literales compuestos

Un literal compuesto tiene el aspecto de una conversión explícita aplicada a una lista de inicialización de agregado entre llaves. Su valor es un objeto del tipo indicado en la conversión, con los elementos especificados en el inicializador. A diferencia del resultado de una conversión, un literal compuesto es un valor l. ISO C99 y las versiones posteriores los admiten. Como extensión, GCC también los admite en el modo C90 y en C++, aunque su semántica en C++ difiere, como se explica más abajo.

En general, el tipo de un literal compuesto es una estructura. Supóngase que `struct foo` y `structure` se declaran como se muestra:

```c
struct foo {int a; char b[2];} structure;
```

Por ejemplo, se puede construir una `struct foo` con un literal compuesto:

```c
structure = ((struct foo) {x + y, 'a', 0});
```

Esto equivale a lo siguiente:

```c
{
  struct foo temp = {x + y, 'a', 0};
  structure = temp;
}
```

También se puede construir un array, aunque en C++ es arriesgado, como se explica más abajo. Si todos los elementos del literal compuesto son expresiones constantes sencillas, o están formados por ellas, y se pueden usar para inicializar objetos con duración de almacenamiento estática, el literal puede convertirse en un puntero a su primer elemento y utilizarse en un inicializador de ese tipo:

```c
char **foo = (char *[]) { "x", "y", "z" };
```

Como extensión GNU, GCC permite literales compuestos de tamaño variable. En este caso, solo se permite la inicialización vacía.

```c
int n = 4;
char (*p)[n] = &(char[n]){ };
```

Se admiten literales compuestos de tipos escalares y unión. En el siguiente ejemplo, `i` se inicializa a `2`, el resultado de incrementar el objeto sin nombre creado por el literal compuesto.

```c
int i = ++(int) { 1 };
```

Como extensión GNU, GCC admite inicializar objetos con duración de almacenamiento estática mediante literales compuestos. ISO C99 no lo permite porque el inicializador no es una constante. Si el tipo del literal coincide con el del objeto, se procede como si solo se inicializara con la lista entre llaves. Los elementos del literal compuesto deben ser constantes. Si el objeto es de tipo array de tamaño desconocido, el tamaño se determina a partir del literal compuesto.

```c
static struct foo x = (struct foo) {1, 'a', 'b'};
static int y[] = (int []) {1, 2, 3};
static int z[] = (int [3]) {1};
```

Las líneas anteriores equivalen a:

```c
static struct foo x = {1, 'a', 'b'};
static int y[] = {1, 2, 3};
static int z[] = {1, 0, 0};
```

En C, un literal compuesto designa un objeto sin nombre con duración de almacenamiento estática o automática. En C++, designa un objeto temporal que solo existe hasta el final de la expresión completa a la que pertenece. Por tanto, código bien definido en C que toma la dirección de un subobjeto de un literal compuesto puede tener comportamiento indefinido en C++. Por eso G++ rechaza convertir un array temporal en puntero. Si el ejemplo anterior del literal compuesto de tipo array apareciera dentro de una función, cualquier uso posterior de `foo` en C++ tendría comportamiento indefinido: la duración del array termina después de la declaración de `foo`.

Como optimización, G++ a veces prolonga la duración de los literales compuestos de tipo array: si el array aparece fuera de una función o su tipo lleva el calificador `const`. Si `foo` y su inicializador tuvieran elementos de tipo `char *const` en lugar de `char *`, o si `foo` fuera una variable global, el array tendría duración de almacenamiento estática. Probablemente lo más seguro sea evitar estos literales en C++.

<!-- Bloque 0181, extend.texi 1225–1528 -->

<!-- @node Designated Inits
@subsection Designated Initializers
@cindex initializers with labeled elements
@cindex labeled elements in initializers
@cindex case labels in initializers
@cindex designated initializers -->

### Inicializadores designados

El estándar C90 exige que los elementos de un inicializador aparezcan en un orden fijo: el mismo que los elementos del array o la estructura que se inicializa.

ISO C99 permite indicar los elementos en cualquier orden, especificando a qué índices del array o campos de la estructura se aplican. GNU C también lo permite como extensión en C90. Esta extensión no está implementada en GNU C++.

Para indicar un índice del array, escríbase `[index] =` antes del valor del elemento. Por ejemplo:

```c
int a[6] = { [4] = 29, [2] = 15 };
```

equivale a:

```c
int a[6] = { 0, 0, 15, 0, 29, 0 };
```

Los índices deben ser expresiones constantes, incluso si se inicializa un array automático.

GCC sigue aceptando una sintaxis alternativa, obsoleta desde GCC 2.5: escribir `[index]` antes del valor, sin el signo `=`.

Para inicializar un intervalo de elementos con el mismo valor, escríbase `[first ... last] = value`. Es una extensión GNU. Por ejemplo:

```c
int widths[] = { [0 ... 9] = 1, [10 ... 99] = 2, [100] = 3 };
```

Si el valor tiene efectos secundarios, estos se producen una sola vez, no una vez por cada elemento inicializado mediante el intervalo.

La longitud del array es el índice más alto indicado más uno.

En un inicializador de estructura, indíquese el nombre del campo que se quiere inicializar mediante `.fieldname =` antes del valor del elemento. Dada, por ejemplo, la siguiente estructura:

```c
struct point { int x, y; };
```

la siguiente inicialización:

```c
struct point p = { .y = yvalue, .x = xvalue };
```

equivale a:

```c
struct point p = { xvalue, yvalue };
```

Otra sintaxis equivalente, obsoleta desde GCC 2.5, utiliza `fieldname:`, como se muestra aquí:

```c
struct point p = { y: yvalue, x: xvalue };
```

Los campos omitidos se inicializan implícitamente del mismo modo que en los objetos con duración de almacenamiento estática.

<!-- @cindex designators -->

`[index]` o `.fieldname` se denomina *designador*. Al inicializar una unión, también se puede utilizar un designador, o la sintaxis obsoleta con dos puntos, para especificar el miembro que se debe utilizar. Por ejemplo:

```c
union foo { int i; double d; };

union foo f = { .d = 4 };
```

Esto convierte el valor 4 a `double` para almacenarlo en el segundo miembro de la unión. En cambio, al convertir explícitamente 4 a `union foo` se almacena en el miembro entero `i`, ya que el valor original es entero. Véase [Conversión explícita a un tipo unión](#conversión-explícita-a-un-tipo-unión).

La designación de elementos se puede combinar con la inicialización ordinaria de elementos sucesivos de C. Cada elemento de un inicializador que no lleva designador se aplica al siguiente elemento consecutivo del array o la estructura. Por ejemplo:

```c
int a[6] = { [1] = v1, v2, [4] = v4 };
```

equivale a:

```c
int a[6] = { 0, v1, v2, 0, v4, 0 };
```

Etiquetar los elementos de un inicializador de array es especialmente útil cuando los índices son caracteres o pertenecen a un tipo `enum`. Por ejemplo:

```c
int whitespace[256]
  = { [' '] = 1, ['\t'] = 1, ['\h'] = 1,
      ['\f'] = 1, ['\n'] = 1, ['\r'] = 1 };
```

<!-- @cindex designator lists -->

También se puede escribir una serie de designadores `.fieldname` y `[index]` antes de `=` para especificar la inicialización de un subobjeto anidado. La lista se interpreta respecto del subobjeto que corresponde al par de llaves más cercano que la encierra. Por ejemplo, con la declaración anterior de `struct point`:

```c
struct point ptarray[10] = { [2].y = yv2, [2].x = xv2, [0].x = xv0 };
```

Si se inicializa varias veces el mismo campo, o si se inicializan campos de una unión que se superponen, se utiliza el valor de la última inicialización. Cuando un campo de una unión es a su vez una estructura, se utiliza la estructura completa del último campo inicializado. Si algún inicializador anterior tiene efectos secundarios, no se especifica si se producen o no. Actualmente, GCC descarta las expresiones de inicialización con efectos secundarios y emite una advertencia.

<!-- @node Named Address Spaces
@section Named Address Spaces
@cindex Named Address Spaces -->

## 6.3. Espacios de direcciones con nombre

Como extensión, GNU C admite los espacios de direcciones con nombre del borrador N1275 de ISO/IEC DTR 18037. El soporte de GCC evolucionará al cambiar el borrador del informe técnico. También pueden cambiar las convenciones de llamada de cualquier objetivo. Actualmente, solo AVR, M32C, PRU, RL78 y x86 admiten espacios de direcciones distintos del genérico.

Los identificadores de espacios de direcciones se pueden utilizar como cualquier otro calificador de tipo de C, por ejemplo `const` o `volatile`. Consúltese el documento N1275 para más detalles.

<!-- @anchor{AVR Named Address Spaces}
@subsection AVR Named Address Spaces -->

### Espacios de direcciones con nombre en AVR

En AVR se pueden utilizar varios espacios de direcciones para situar datos de solo lectura en la memoria flash y acceder a ellos con las instrucciones especiales `LPM` o `ELPM` que requiere la lectura de la flash.

Los dispositivos de las familias `avrtiny` y `avrxmega3` pueden acceder a la memoria flash mediante instrucciones `LD*` porque la flash está asignada al espacio de direcciones de la RAM. No hacen falta extensiones del lenguaje como `__flash` ni el atributo `progmem`. Los archivos de descripción predeterminados del enlazador para estos dispositivos tienen esto en cuenta y `.rodata` permanece en flash. El compilador genera instrucciones `LD*` y el guion de enlace suma a todos los símbolos `.rodata` los desplazamientos propios del núcleo del procesador: `0x4000` para `avrtiny` y `0x8000` para `avrxmega3`. Véanse las [opciones de AVR](03-20-objetivos.md) para una lista de los dispositivos correspondientes.

En los demás dispositivos, incluso los datos de solo lectura se sitúan en la RAM (el espacio de direcciones genérico), porque la flash no es visible desde ese espacio. Hacen falta espacios de direcciones especiales para situar los datos de solo lectura en flash y generar a la vez las instrucciones adecuadas para acceder a ellos sin recurrir a ensamblador, en línea o no.

<!-- @cindex @code{__flash} AVR Named Address Spaces -->

**`__flash`.** Este calificador sitúa los datos en la sección `.progmem.data`. Los datos se leen con la instrucción `LPM`. Los punteros a este espacio tienen 16 bits.

<!-- @cindex @code{__flash1} AVR Named Address Spaces
@cindex @code{__flash2} AVR Named Address Spaces
@cindex @code{__flash3} AVR Named Address Spaces
@cindex @code{__flash4} AVR Named Address Spaces
@cindex @code{__flash5} AVR Named Address Spaces
@itemx __flash2
@itemx __flash3
@itemx __flash4
@itemx __flash5 -->

**`__flash1`, `__flash2`, `__flash3`, `__flash4` y `__flash5`.** Son espacios de direcciones de 16 bits y sitúan los datos en la sección `.progmemN.data`, donde `N` corresponde al espacio `__flashN`. Antes de leer con la instrucción `ELPM`, el compilador configura el registro de segmento `RAMPZ`.

<!-- @cindex @code{__flashx} AVR Named Address Spaces -->

**`__flashx`.**

Espacio de direcciones de 24 bits de la flash, que sitúa los datos en la sección `.progmemx.data`. Antes de la lectura con `ELPM`, el compilador configura el registro de segmento `RAMPZ`.

<!-- @cindex @code{__memx} AVR Named Address Spaces -->

**`__memx`.** Espacio de direcciones de 24 bits que presenta la flash y la RAM como un espacio lineal. Si el bit superior de la dirección vale uno, se lee de la RAM utilizando como dirección los dos bytes inferiores. Si vale cero, se lee de la flash y se configura `RAMPZ` según el byte superior de la dirección. Véase [`__builtin_avr_flash_segment`](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/AVR-Built-in-Functions.html).

Los objetos de este espacio de direcciones se sitúan en `.progmemx.data`.

**Ejemplo**

```c
char my_read (const __flash char ** p)
{
    /* p is a pointer to RAM that points to a pointer to flash.
       The first indirection of p reads that flash pointer
       from RAM and the second indirection reads a char from this
       flash address.  */

    return **p;
}

/* Locate array[] in flash memory */
const __flash int array[] = { 3, 5, 7, 11, 13, 17, 19 };

int i = 1;

int main (void)
{
   /* Return 17 by reading from flash memory */
   return array[array[i]];
}
```

Por cada espacio de direcciones con nombre que admite avr-gcc se define una macro incorporada con el mismo nombre, pero en mayúsculas. Así es más fácil comprobar si está disponible:

```c
#ifdef __FLASH
const __flash int var = 1;

int read_var (void)
{
    return var;
}
#else
#include <avr/pgmspace.h> /* From AVR-LibC */

const int var PROGMEM = 1;

int read_var (void)
{
    return (int) pgm_read_word (&var);
}
#endif /* __FLASH */
```

El atributo `progmem` sitúa los datos en flash, pero los accesos a estos datos leen del espacio de direcciones genérico, es decir, de la RAM. Por eso se necesitan funciones de acceso especiales, como `pgm_read_byte` de [AVR-LibC](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/), junto con `progmem`.

**Limitaciones y precauciones**

- No se admite leer a través de un límite de sección de 64 KiB en `__flash` ni en `__flashN`. Los únicos espacios de direcciones que permiten leer a través de límites de segmento de 64 KiB en la flash son `__memx` y `__flashx`.

<!-- Bloque 0182, extend.texi 1529–1790 -->

- Si se utiliza un espacio `__flashN`, es necesario preparar el guion de enlace para situar las secciones `.progmemN.data` donde se necesiten. Véase un ejemplo en la [wiki de avr-gcc](https://gcc.gnu.org/wiki/avr-gcc#Address_Spaces).

- Los datos o punteros a espacios de direcciones no genéricos deben llevar el calificador `const`, es decir, deben ser de solo lectura. Esto también se aplica si los datos, como el número de versión del software o una tabla de calibración, han de cambiar después de la carga, por ejemplo mediante el cargador de arranque. En tal caso deben calificarse como `const volatile`: así el compilador no puede eliminar por optimización los valores conocidos ni insertarlos como operandos inmediatos de las instrucciones.

- El código siguiente inicializa una variable `pfoo` en almacenamiento estático con una dirección de 24 bits:

```c
extern const __memx char foo;
const __memx void *pfoo = &foo;
```

- En los dispositivos Tiny reducidos, como ATtiny40, no se admiten espacios de direcciones. Utilícese C o C++ sin extensiones, como se explicó antes. Se admite `progmem`, pero funciona de otra manera.

<!-- @end itemize -->

<!-- @subsection M32C Named Address Spaces
@cindex @code{__far} M32C Named Address Spaces -->

### Espacios de direcciones con nombre en M32C

En M32C, con las variantes de CPU R8C y M16C, se accede a las variables calificadas con `__far` mediante direcciones de 32 bits para alcanzar memoria más allá de los primeros 64 KiB. En las variantes M32CM y M32C, `__far` no tiene efecto.

<!-- @subsection PRU Named Address Spaces
@cindex @code{__regio_symbol} PRU Named Address Spaces -->

### Espacios de direcciones con nombre en PRU

En PRU, las variables calificadas con `__regio_symbol` son alias para acceder a los registros especiales de entrada y salida de la CPU. Deben declararse `extern` porque no se asigna memoria de datos para ellas. También deben calificarse como `volatile` y solo pueden tener tipos enteros de 32 bits. Solo se permiten los nombres `__R30` y `__R31`, que representan los registros especiales de entrada y salida `R30` y `R31`, respectivamente. Por tanto, el siguiente es el único uso válido de `__regio_symbol`:

```c
extern volatile __regio_symbol uint32_t __R30;
extern volatile __regio_symbol uint32_t __R31;
```

<!-- @subsection RL78 Named Address Spaces
@cindex @code{__far} RL78 Named Address Spaces -->

### Espacios de direcciones con nombre en RL78

En RL78, a las variables calificadas con `__far` se accede con punteros de 32 bits (direcciones de 20 bits) en vez de las direcciones predeterminadas de 16 bits. Se supone que las variables sin este calificador están en los 64 KiB superiores del espacio de direcciones.

<!-- @subsection x86 Named Address Spaces
@cindex x86 named address spaces -->

### Espacios de direcciones con nombre en x86

En x86 se pueden declarar variables relativas a los segmentos `%fs` o `%gs`.

<!-- @cindex @code{__seg_fs} x86 named address space
@cindex @code{__seg_gs} x86 named address space
@itemx __seg_gs -->

**`__seg_fs` y `__seg_gs`.** Se accede al objeto con el prefijo de sustitución de segmento correspondiente.

La base del segmento debe establecerse mediante un método específico del sistema operativo. Para evitar una llamada al sistema costosa para recuperar esa base, estos espacios no se consideran subespacios del espacio genérico (plano). Por ello, es necesario hacer una conversión explícita para convertir punteros entre esos espacios y el genérico. En la práctica, la aplicación debe convertir a `uintptr_t` y aplicar el desplazamiento de base de segmento que estableció previamente.

Cuando se admiten estos espacios de direcciones, quedan definidos los símbolos del preprocesador `__SEG_FS` y `__SEG_GS`.

<!-- @anchor{Function Attributes}
@anchor{Variable Attributes}
@anchor{Type Attributes}
@anchor{Label Attributes}
@anchor{Enumerator Attributes}
@anchor{Statement Attributes}
@node Attributes
@section Attributes Specific to GCC
@cindex attributes
@cindex declaring attributes
@cindex GNU attributes -->

## 6.4. Atributos específicos de GCC

Los atributos permiten declarar propiedades adicionales de funciones, variables, tipos y sentencias. Por ejemplo, se pueden utilizar para controlar la colocación de objetos en determinadas secciones de memoria o indicar propiedades que permiten al compilador generar mejor código o mejores diagnósticos, como declarar que una función nunca retorna. GCC admite numerosos atributos, documentados en esta sección.

GCC ofrece dos formas de especificar atributos: la sintaxis tradicional de GNU con anotaciones `__attribute__ ((...))` y la sintaxis más reciente de C y C++ estándar, con `[[...]]` y el prefijo de espacio de nombres `gnu::` para el nombre del atributo. Las dos se aceptan en todos los dialectos de C y C++ admitidos. Con `-Wpedantic` (véanse las [opciones de advertencias](03-09-advertencias.md)), GCC advierte si se utiliza la sintaxis estándar en dialectos anteriores a C23 o C++11, que no la incluían. Para suprimir las advertencias se puede anteponer al nombre del atributo la palabra clave `__extension__`; véase [Palabras clave alternativas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Alternate-Keywords.html).

La sintaxis tradicional se describe en detalle en [Sintaxis de los atributos](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Attribute-Syntax.html). Consúltense las normas de C o C++ para las reglas exactas de colocación de atributos estándar.

A continuación se muestran algunos ejemplos de uso de atributos.

Con cualquiera de las dos sintaxis, los atributos de una declaración de variables pueden colocarse al principio de la declaración, donde se aplican a todos sus declaradores, o después de un declarador concreto, donde solo se aplican a esa variable.

```c
[[gnu::aligned (16)]] int v1 = 0;
int v2 __attribute__ ((aligned (16))) = 0;
int v3 [[gnu::aligned (16)]] = 0;
int v4 __attribute__ ((aligned (16))) = 0;
```

<!-- @cindex function attributes
@cindex declaring attributes of functions -->

En la declaración o definición de funciones, los atributos pueden aparecer al principio con ambas sintaxis:

```c
[[gnu::section ("bar")]] extern void f1 (void);
__attribute__ ((section ("bar"))) extern void f2 (void);
```

Conviene prestar atención a la costumbre de colocar atributos después de la lista de argumentos en la sintaxis GNU. En la sintaxis estándar, los atributos en esa posición modifican el *tipo* de la función en vez de la función en sí o su nombre.

```c
extern void f3 (void) [[gnu::section ("bar")]];  /* Error!  */
extern void f4 (void) __attribute__ ((section ("bar")));
```

La declaración de `f3` produce un error porque `section` no puede aplicarse a tipos. Para aplicarlo correctamente a la función, colóquese al comienzo de la declaración o después del nombre de la función, así:

```c
extern void f3 [[gnu::section ("bar")]] (void);
```

Las declaraciones `typedef` siguen las mismas reglas de colocación de atributos que las demás. Todas estas declaraciones son válidas y tienen significados parecidos.

```c
[[gnu::unavailable]] typedef int *t1;
typedef int *t2 [[gnu::unavailable]];
__attribute__ ((unavailable)) typedef int *t3;
typedef int *t4 __attribute__ ((unavailable));
```

Los miembros de una estructura, una unión o una clase de C++ siguen reglas de colocación similares a otras declaraciones. Sin embargo, muchos atributos pensados para declaraciones de nivel superior, como los que especifican atributos de enlace de un símbolo, no tienen sentido en este contexto.

Los atributos aplicables a un tipo `struct`, `union`, `class` o `enum` en su conjunto se colocan entre la palabra clave y el nombre del tipo:

```c
struct [[gnu::aligned (8)]] s1 { short f[3]; };
struct __attribute__ ((aligned (8))) s2 { short f[3]; };
```

Solo unos pocos atributos se aplican a los enumeradores. Se colocan justo después del nombre del enumerador.

Los atributos de sentencia se colocan antes de una sentencia o una etiqueta. Un atributo situado antes de una sentencia vacía constituye un caso especial denominado *declaración de atributo*, cuya semántica depende del atributo concreto. En los demás casos, los atributos de sentencia suelen aplicarse a la sentencia o etiqueta que preceden.

Estas dos funciones son equivalentes:

```c
int foo1 (int x, int y)
{
  [[gnu::assume (x == 42)]];
  return x + y;
}

int foo2 (int x, int y)
{
  __attribute__((assume(x == 42)));
  return x + y;
}
```

Para especificar varios atributos en la misma entidad, ambas sintaxis permiten enumerarlos en un mismo especificador, separados por comas:

```c
[[gnu::section ("bar"), gnu::weak]]
void g1 (void) { f1 (); }

__attribute__ ((section ("bar"), weak))
void g2 (void) { f2 (); }
```

También se pueden usar varios especificadores de atributos:

```c
[[gnu::section ("bar")]] [[gnu::weak]]
void g3 (void) { f1 (); }

__attribute__ ((section ("bar"))) __attribute__ ((weak))
void g4 (void) { f2 (); }
```

En los apartados siguientes, los ejemplos pueden utilizar una o ambas sintaxis. Todos los atributos se pueden utilizar con ambas sintaxis, aunque los ejemplos de un atributo determinado solo utilicen una.

Las especificaciones compatibles de atributos en distintas declaraciones de una misma entidad se combinan. Si una especificación es incompatible con atributos ya aplicados a una declaración de esa entidad, se ignora y se emite una advertencia.

Cada atributo específico de GNU tiene un nombre alternativo precedido y seguido de dos guiones bajos. Por ejemplo, el de `weak` es `__weak__`. Estos nombres son útiles en las cabeceras de biblioteca por si se incluyen en archivos que han redefinido el nombre base del atributo como macro del preprocesador.

GCC también acepta `__attribute` como sinónimo de `__attribute__`.

<!-- Bloque 0183, extend.texi 1791–2020 -->

Algunos atributos de función toman uno o más argumentos que se refieren a los parámetros por su posición en la lista de parámetros de la función. Se denominan *argumentos posicionales*. Salvo indicación en contra, los argumentos posicionales que especifican propiedades de parámetros de tipo puntero también pueden especificar esas propiedades para el argumento implícito `this` de las funciones miembro no estáticas de C++ y para los parámetros de tipo referencia a puntero. En las funciones ordinarias, la posición uno corresponde al primer parámetro de la lista. En las funciones miembro no estáticas de C++ corresponde al puntero implícito `this`.

Se aplican las mismas restricciones y efectos a los atributos de función, tanto en las funciones ordinarias como en las funciones miembro de C++.

<!-- @menu
* Common Attributes::		Attributes supported on most targets.
* Target-Specific Attributes::  Attributes supported on particular targets.
* Attribute Syntax::            Formal syntax for traditional GNU attributes.
@end menu -->

- [Atributos comunes](#atributos-comunes) — Admitidos en la mayoría de los objetivos.
- Atributos específicos del objetivo — Admitidos en objetivos concretos.
- Sintaxis de los atributos — Sintaxis formal de los atributos GNU tradicionales.

<!-- @anchor{Common Function Attributes}
@anchor{Common Variable Attributes}
@anchor{Common Type Attributes}
@node Common Attributes
@subsection Common Attributes -->

### Atributos comunes

Los siguientes atributos específicos de GNU se admiten en la mayoría de los objetivos, tanto en C como en C++. Con la sintaxis estándar, es necesario anteponer `gnu::` al nombre, como en `gnu::section`.

Véase [Atributos de C++](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Attributes.html) para los atributos GNU adicionales específicos de C++.

Con `-fopenmp`, GCC reconoce además las directivas OpenMP con el prefijo `omp::`, mediante la sintaxis estándar `[[]]`. Véase [OpenMP](03-07-openmp-openacc.md).

<!-- @table @code
@c Keep this table alphabetized by attribute name.  Treat _ as space.
@c Every entry should start with a sentence that says where the attribute
@c may appear. -->

<!-- @atindex @code{access}
@cindex functions that restrict access to pointer arguments
@itemx access (@var{access-mode}, @var{ref-index}, @var{size-index}) -->

#### `access (access-mode, ref-index)`

#### `access (access-mode, ref-index, size-index)`

Este atributo se aplica a funciones.

`access` permite detectar accesos no válidos o inseguros efectuados por las funciones o por quienes las llaman, además de accesos de solo escritura a objetos que nunca se leen. Estos accesos pueden dar lugar a advertencias como `-Wstringop-overflow`, `-Wuninitialized` y `-Wunused`, entre otras.

`access` especifica que se accede a un argumento de tipo puntero o referencia conforme a `access-mode`, que debe ser `read_only`, `read_write`, `write_only` o `none`. A continuación se describe la semántica de cada modo.

El argumento al que se aplica el atributo se identifica mediante `ref-index`, una constante entera que representa su posición en la lista de argumentos. La numeración comienza en uno. Se pueden indicar varios atributos `access` para describir los modos de acceso a argumentos diferentes, pero no se admite más de un `access` para el mismo argumento.

El `size-index` opcional indica la posición de un argumento entero que especifica el tamaño máximo del acceso. El tamaño es el número de elementos del tipo al que se refiere `ref-index`, o el número de bytes cuando el tipo de puntero es `void*`. Si no se indica `size-index`, el puntero debe ser nulo o apuntar a un espacio adecuadamente alineado y con capacidad para al menos un objeto del tipo referenciado. Esto excluye un puntero justo después del final. El tamaño real del acceso puede ser menor, pero no mayor.

El modo `read_only` indica que el puntero se usa para leer el objeto referenciado, pero no para escribir en él. Salvo que el tamaño indicado por el argumento en la posición `size-index` sea cero, el objeto referenciado debe estar inicializado. Esto supone una garantía más fuerte que el calificador `const`: eliminarlo del puntero mediante una conversión no impide modificar el objeto apuntado. Ejemplos son el argumento de `puts` y el segundo argumento de `memcpy`.

```c
[[gnu::access (read_only, 1)]]
int puts (const char*);

[[gnu::access (read_only, 2, 3)]]
void* memcpy (void*, const void*, size_t);
```

El modo `read_write` se aplica a argumentos de tipo puntero sin el calificador `const`. Indica que el puntero se utiliza tanto para leer como para escribir el objeto referenciado. Salvo que el tamaño indicado por el argumento en la posición `size-index` sea cero, el objeto debe estar inicializado. Un ejemplo es el primer argumento de `strcat`.

```c
[[gnu::access (read_write, 1), gnu::access (read_only, 2)]]
char* strcat (char*, const char*);
```

El modo `write_only` se aplica a argumentos de tipo puntero sin el calificador `const`. Indica que el puntero se utiliza para escribir en el objeto referenciado sin leerlo. No es necesario que el objeto esté inicializado. Ejemplos son el primer argumento de `strcpy` y los dos primeros argumentos de `fgets`.

```c
__attribute__ ((access (write_only, 1), access (read_only, 2)))
char* strcpy (char*, const char*);

__attribute__ ((access (write_only, 1, 2), access (read_write, 3)))
int fgets (char*, int, FILE*);
```

El modo `none` indica que el argumento de tipo puntero no se utiliza para acceder al objeto referenciado. A menos que el puntero sea nulo, el objeto apuntado debe existir y tener al menos el tamaño indicado por `size-index`. Si se omite `size-index` para un argumento de tipo `void*`, se ignora el argumento de puntero en sí. No es necesario que el objeto esté inicializado. El modo ayuda a validar el tamaño esperado del objeto, por ejemplo, en funciones que llaman a `__builtin_object_size`. Véase [Comprobación del tamaño de objetos](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Object-Size-Checking.html).

`access` solo indica cómo puede accederse al objeto referenciado por el argumento de tipo puntero; no implica que el acceso *se produzca*. Tampoco implica los atributos `nonnull` ni `nonnull_if_nonzero`. Puede ser apropiado añadir ambos atributos al declarar una función que manipule incondicionalmente un búfer a través de un argumento de tipo puntero. Más adelante en esta sección se documentan `nonnull` y `nonnull_if_nonzero`, con más detalles y precauciones.

<!-- @atindex @code{alias} -->

#### `alias ("target")`

Este atributo se aplica a variables y funciones.

El atributo `alias` hace que se emita la declaración como alias de otro símbolo, denominado *destino del alias*.

Por ejemplo, el siguiente código:

```c
int var_target;
extern int var_alias [[gnu::alias ("var_target")]];
```

define `var_alias` como alias de la variable `var_target`, y el siguiente:

```c
void __f () { /* Do something. */; }
void f () __attribute__ ((weak, alias ("__f")));
```

define `f` como alias débil de `__f`.

Salvo por los calificadores de nivel superior, el destino del alias debe tener el mismo tipo que el alias. En las variables, también debe tener el mismo tamaño y alineación.

El destino se debe definir en la misma unidad de traducción que el alias. En C++ es necesario utilizar el nombre decorado del destino.

Sin este atributo, GCC supone que distintas declaraciones con enlace externo designan objetos diferentes. El uso del alias y su destino para acceder al mismo objeto tiene comportamiento indefinido en una unidad de traducción que no contiene una declaración del alias con el atributo.

El atributo requiere soporte del ensamblador y del formato de archivo objeto, y puede no estar disponible en todos los objetivos.

<!-- @atindex @code{aligned}
@cindex alignment of functions and data
@itemx aligned (@var{alignment}) -->

#### `aligned`

#### `aligned (alignment)`

Este atributo se aplica a funciones, variables, declaraciones `typedef`, estructuras y campos de estructuras.

`aligned` especifica una alineación mínima para la entidad a la que se aplica, medida en bytes. Cuando se indica `alignment`, debe ser una constante entera que sea potencia de dos.

Por ejemplo, la declaración:

```c
int x [[gnu::aligned (16)]] = 0;
```

hace que el compilador asigne la variable global `x` en un límite de 16 bytes.

Estas declaraciones:

```c
struct __attribute__ ((aligned (8))) S { short f[3]; };
typedef int more_aligned_int __attribute__ ((aligned (8)));
```

obligan al compilador a asignar y alinear, en la medida en que pueda, cada variable de tipo `struct S` o `more_aligned_int` en un límite de *al menos* ocho bytes.

Al aplicar el atributo a una función sin indicar `alignment`, se presupone la alineación ideal del objetivo. Para determinarla, se puede utilizar el operador `__alignof__`; véase [Alineación](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Alignment.html). El atributo no tiene efecto si no se proporciona la definición de la función en la misma unidad de traducción.

El atributo no se puede utilizar para reducir la alineación de una función declarada previamente con una alineación más restrictiva; solo permite aumentarla. Los intentos de reducirla producen un diagnóstico. Algunos objetivos especifican una alineación mínima predeterminada de las funciones superior a uno. En ellos, si se indica una alineación menos restrictiva, se ignora sin aviso. Para esta función, el atributo prevalece sobre la opción `-falign-functions` (véanse las [opciones de optimización](03-12-optimizacion.md)).

**Punto de continuación:** bloque `0184`, desde la línea 2021 de `extend.texi`, dentro de `aligned`.

---

[Anterior: capítulo 5, Comportamiento de C++ definido por la implementación](05-comportamiento-cpp.md) · [Índice](README.md)
