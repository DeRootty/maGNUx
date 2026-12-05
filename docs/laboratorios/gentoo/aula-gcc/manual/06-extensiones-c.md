# 6. Extensiones de la familia del lenguaje C

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloques 0176–0269 (apartados 6.1–6.13). Traducción no oficial asistida por IA, pendiente de revisión humana. [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C-Extensions.html).
**Original:** [extend.texi, líneas 1–14911](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/extend.texi#L1-L14911), blob `47e0865c676c76377e411543cf44cea5270b6176`, y [md.texi, líneas 1–4 y extractos para el manual de usuario hasta 4376](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/md.texi#L1235-L4376), blob `6af646e3e01e369c7e1fe13a0d183e854f225000`.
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
- [Directivas pragma](#65-directivas-pragma-admitidas-por-gcc) — Directivas pragma admitidas por GCC.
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

GCC ofrece dos formas de especificar atributos: la sintaxis tradicional de GNU con anotaciones `__attribute__ ((...))` y la sintaxis más reciente de C y C++ estándar, con `[[...]]` y el prefijo de espacio de nombres `gnu::` para el nombre del atributo. Las dos se aceptan en todos los dialectos de C y C++ admitidos. Con `-Wpedantic` (véanse las [opciones de advertencias](03-09-advertencias.md)), GCC advierte si se utiliza la sintaxis estándar en dialectos anteriores a C23 o C++11, que no la incluían. Para suprimir las advertencias se puede anteponer al nombre del atributo la palabra clave `__extension__`; véase [Palabras clave alternativas](#61223-palabras-clave-alternativas).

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
- [Atributos específicos del objetivo](#atributos-específicos-del-objetivo) — Admitidos en objetivos concretos.
- [Sintaxis de los atributos](#sintaxis-de-atributos-gnu) — Sintaxis formal de los atributos GNU tradicionales.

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

<!-- Bloque 0184, extend.texi 2021–2235 -->

En variables, tipos y campos de estructuras, aumentar la alineación con respecto a la predeterminada puede permitir que la copia de objetos utilice bloques mayores y que la aritmética de punteros y el direccionamiento de arrays sean más eficientes. Por ejemplo, algunas arquitecturas solo pueden cargar y almacenar valores de 64 bits si están alineados en límites de 8 bytes. Alinear explícitamente en un límite de 8 bytes una estructura con dos campos de 32 bits permite copiarla con un único par de instrucciones de carga y almacenamiento de 64 bits, en vez de dos pares de 32 bits.

Si se omite la alineación en el atributo, se usa la alineación máxima predeterminada de la arquitectura objetivo de la compilación. Basta para todos los tipos escalares, pero puede ser insuficiente para algunos tipos vectoriales en objetivos con operaciones vectoriales. La alineación predeterminada es fija para cada ABI objetivo.

GCC también proporciona la macro `__BIGGEST_ALIGNMENT__`, específica del objetivo, que representa la mayor alineación utilizada para cualquier tipo de datos en la máquina objetivo. Por ejemplo:

```c
short array[3] [[gnu::aligned (__BIGGEST_ALIGNMENT__)]];
```

Esto hace que el compilador establezca en `__BIGGEST_ALIGNMENT__` la alineación de `array`. El valor de `__BIGGEST_ALIGNMENT__` puede cambiar según las opciones de la línea de órdenes.

En una estructura o en uno de sus miembros, `aligned` solo permite incrementar la alineación. Para reducirla es necesario especificar también `packed`. En una declaración typedef, `aligned` puede aumentarla o reducirla, y especificar `packed` provoca una advertencia.

ISO C exige que la alineación de cualquier tipo `struct` o `union` sea como mínimo un múltiplo exacto del mínimo común múltiplo de las alineaciones de todos sus miembros. Por ello, es posible ajustar la alineación de un tipo `struct` o `union` aplicando `aligned` a uno solo de sus miembros. La notación del ejemplo anterior es una forma más clara, intuitiva y legible de pedir que se ajuste la alineación de todo el tipo `struct` o `union`.

El efecto de `aligned` puede estar restringido por las limitaciones del enlazador o del formato de archivo objeto, o de ambos. En algunos sistemas, el enlazador solo puede alinear funciones o datos hasta un límite máximo, que en algunos enlazadores puede ser muy pequeño. Consúltese la documentación del enlazador.

Las variables en la pila no están sujetas a las restricciones del enlazador. GCC las puede alinear correctamente en cualquier objetivo.

<!-- @atindex @code{alloc_align}
@cindex alignment of allocated data -->

<!-- @item alloc_align (@var{position}) -->

#### `alloc_align (position)`

`alloc_align` puede aplicarse a una función que devuelve un puntero y recibe al menos un argumento de tipo entero o enumerado.

Indica que el puntero devuelto se alinea en un límite dado por el argumento en la posición `position`. Las alineaciones significativas son potencias de dos mayores que uno. GCC usa esta información para mejorar el análisis de alineación de punteros.

El único argumento del atributo es una constante entera que identifica el número del parámetro que indica la alineación de la memoria asignada. La numeración comienza en uno.

Por ejemplo:

```c
void* my_memalign (size_t, size_t) __attribute__ ((alloc_align (1)));
```

Esto declara que `my_memalign` devuelve memoria con la alineación mínima indicada por el parámetro 1.

<!-- @atindex @code{alloc_size}
@cindex size of objects -->

<!-- @item alloc_size (@var{position})
@itemx alloc_size (@var{position-1}, @var{position-2}) -->

#### `alloc_size (position)`

#### `alloc_size (position-1, position-2)`

`alloc_size` se puede aplicar a una función que devuelve un puntero y recibe al menos un argumento de tipo entero o enumerado, a la declaración del tipo de esa función o a un tipo o variable de tipo puntero a dicha función.

Indica que el puntero devuelto apunta a memoria de tamaño dado por el argumento en `position-1` o por el producto de los argumentos en `position-1` y `position-2`. Los tamaños significativos son valores positivos menores que `PTRDIFF_MAX`. GCC utiliza esta información para mejorar los resultados de `__builtin_object_size`.

Uno o dos argumentos enteros del atributo identifican los parámetros de la función que indican el tamaño asignado. El tamaño es el valor del argumento indicado o el producto de los dos argumentos indicados. La numeración comienza en uno en las funciones ordinarias y en dos en las funciones miembro no estáticas de C++.

Por ejemplo:

```c
void* my_calloc (size_t, size_t) __attribute__ ((alloc_size (1, 2)));
void* my_realloc (void*, size_t) __attribute__ ((alloc_size (2)));
```

Esto declara que `my_calloc` devuelve memoria del tamaño dado por el producto de sus parámetros 1 y 2, y que `my_realloc` devuelve memoria del tamaño indicado por su parámetro 2.

De forma análoga, las siguientes declaraciones:

```c
typedef __attribute__ ((alloc_size (1, 2))) void*
  (*calloc_ptr) (size_t, size_t);
typedef __attribute__ ((alloc_size (1))) void*
  (*malloc_ptr) (size_t);
```

especifican que `calloc_ptr` es un puntero a una función que, como `calloc` en C estándar, devuelve un objeto cuyo tamaño es el producto de los argumentos 1 y 2, y que `malloc_ptr` es un puntero a una función que, como `malloc` en C estándar, devuelve un objeto cuyo tamaño viene dado por el argumento 1.

<!-- @atindex @code{always_inline}
@cindex inlining
@cindex function inlining -->

<!-- @item always_inline -->

#### `always_inline`

`always_inline` se aplica a funciones.

Por lo general, las funciones no se integran en línea si no se activa la optimización. Para las funciones declaradas `inline`, este atributo fuerza su integración en línea al margen de las restricciones habituales. Si no se logra, se emite un error. En una llamada indirecta, el compilador puede integrarla o no según el nivel de optimización; un fallo al integrarla puede diagnosticarse o no.

Para utilizar la función integrada en línea en varias unidades de traducción, colóquese `always_inline` en una definición que esté en una cabecera incluida en todas las unidades donde se use. La optimización durante el enlace permite integrar funciones entre unidades de traducción, pero solo si también se indica un nivel de optimización que normalmente habilita la integración en línea.

<!-- @atindex @code{artificial} -->

<!-- @item artificial -->

#### `artificial`

Este atributo se aplica a funciones.

`artificial` es útil para pequeñas funciones envoltorio integradas en línea que, si es posible, deben aparecer como una unidad durante la depuración. Según el formato de información de depuración, marca la función como artificial o atribuye todas las instrucciones del cuerpo integrado en línea a la ubicación de la llamada.

<!-- @atindex @code{assume} -->

<!-- @item assume -->

#### `assume`

Este atributo de sentencia solo puede aparecer como declaración de atributo.

`assume` con una sentencia vacía permite expresar una suposición de forma portable. Debe recibir un único argumento, una expresión condicional que no se evalúa. Si el argumento habría dado verdadero en ese punto, no tiene efecto; de lo contrario, el comportamiento es indefinido. Es la variante GNU del atributo estándar `assume` de ISO C++23, pero se puede usar en cualquier versión de C o C++.

```c
int
foo (int x, int y)
{
  [[gnu::assume(x == 42)]];
  [[gnu::assume(++y == 43)]];
  return x + y;
}
```

`y` no se incrementa realmente. El compilador puede reducir el código a `return 42 + 42;`, pero no está obligado a hacerlo.

<!-- @atindex @code{assume_aligned}
@cindex alignment of data -->

<!-- @item assume_aligned (@var{alignment})
@itemx assume_aligned (@var{alignment}, @var{offset}) -->

#### `assume_aligned (alignment)`

#### `assume_aligned (alignment, offset)`

`assume_aligned` se puede aplicar a una función que devuelve un puntero.

Indica que el puntero devuelto está alineado en un límite dado por `alignment`. Si el atributo recibe dos argumentos, el segundo indica el desplazamiento de desalineación, `offset`. Los valores significativos de `alignment` son potencias de dos mayores que uno; los de `offset` son mayores que cero y menores que `alignment`.

Por ejemplo:

```c
void* my_alloc1 (size_t) __attribute__((assume_aligned (16)));
void* my_alloc2 (size_t) __attribute__((assume_aligned (32, 8)));
```

Esto declara que `my_alloc1` devuelve punteros alineados a 16 bytes y que `my_alloc2` devuelve un puntero cuyo valor módulo 32 es igual a 8.

<!-- @atindex @code{btf_decl_tag} -->

<!-- Bloque 0185, extend.texi 2236–2442 -->

<!-- @item btf_decl_tag -->

#### `btf_decl_tag`

Este atributo se puede aplicar a funciones, variables, declaraciones de miembros de estructuras o uniones y declaraciones de parámetros de función.

`btf_decl_tag` asocia la entidad a la que se aplica con una cadena arbitraria. El compilador no interpreta estas cadenas y no afectan a la generación de código. Las cadenas proporcionadas se registran en DWARF (mediante las extensiones `DW_AT_GNU_annotation` y `DW_TAG_GNU_annotation`) y en BTF (mediante registros `BTF_KIND_DECL_TAG`), asociadas a la declaración que lleva el atributo. Si no se genera información DWARF ni BTF, el atributo no tiene efecto.

El argumento se trata como una secuencia terminada en nulo de cero o más bytes no nulos. No se admiten las cadenas de caracteres anchos.

El atributo se puede indicar varias veces para la misma declaración. Cada cadena de argumento distinta se registra en una entrada de información de depuración (DIE) o un registro BTF independiente asociado a la declaración. Si hay varios atributos `btf_decl_tag`, no se garantiza que el orden de las DIE `DW_TAG_GNU_annotation` reproduzca el orden de los atributos en el código fuente.

Por ejemplo:

```c
int *foo [[gnu::btf_decl_tag ("__percpu")]];
```

Al compilar con `-gbtf`, se emite un registro `BTF_KIND_DECL_TAG` adicional en la información BTF, que asocia la cadena `__percpu` con el registro `BTF_KIND_VAR` de la variable `foo`.

<!-- @atindex @code{btf_type_tag} -->

<!-- @item btf_type_tag (@var{argument}) -->

#### `btf_type_tag (argument)`

Este atributo se aplica a tipos.

`btf_type_tag` permite asociar tipos concretos con anotaciones de cadena arbitrarias, es decir, etiquetarlos. Los formatos de depuración admitidos registran estas anotaciones: actualmente DWARF, mediante `DW_AT_GNU_annotation` y `DW_TAG_GNU_annotation`, y BTF, mediante registros `BTF_KIND_TYPE_TAG`. El compilador no interpreta estas cadenas y no afectan a la generación de código. Si no se genera información DWARF ni BTF, el atributo no tiene efecto.

El argumento se trata como una secuencia terminada en nulo de cero o más bytes no nulos. No se admiten las cadenas de caracteres anchos.

El atributo se puede indicar varias veces para un mismo tipo. Cada cadena de argumento distinta se registra en una DIE o en un registro BTF independiente, asociado al tipo. Si hay varios atributos `btf_type_tag` para un tipo, no se garantiza que el orden de las DIE `DW_TAG_GNU_annotation` reproduzca el orden de los atributos en el código fuente.

Por ejemplo:

```c
int * [[gnu::btf_type_tag ("__user")]] foo;
```

Al compilar con `-gbtf`, se emite un registro `BTF_KIND_TYPE_TAG` adicional en la información BTF, que asocia `__user` con el registro ordinario `BTF_KIND_PTR` del tipo puntero a entero usado en la declaración.

Actualmente, BTF solo representa etiquetas de tipo asociadas a tipos puntero. Las etiquetas de tipos que no son punteros pueden omitirse sin aviso al generar BTF.

<!-- @atindex @code{cleanup}
@cindex cleanup functions -->

<!-- @item cleanup (@var{cleanup_function}) -->

#### `cleanup (cleanup_function)`

Este atributo se aplica a variables.

`cleanup` ejecuta una función cuando la variable sale de su ámbito. Solo se puede aplicar a variables automáticas locales a una función, no a parámetros ni a variables con duración de almacenamiento estática. La función debe aceptar un parámetro: un puntero a un tipo compatible con el de la variable. Se ignora el valor que devuelva la función, si lo hay.

Al salir de un ámbito con varias variables provistas de `cleanup`, se ejecutan sus funciones de limpieza en orden inverso al de definición: la última variable definida se limpia primero.

Con `-fexceptions` habilitado, se ejecuta `cleanup_function` durante el desenrollado de la pila al procesar una excepción. `cleanup` no permite capturar la excepción, solo realizar una acción. El comportamiento es indefinido si `cleanup_function` no retorna normalmente.

<!-- @atindex @code{cold}
@atindex @code{hot}
@cindex cold functions and code regions
@cindex hot functions and code regions -->

<!-- @item cold
@itemx hot -->

#### `cold`

#### `hot`

Estos atributos se pueden aplicar a funciones y etiquetas. En C++, también a clases, estructuras o uniones.

En una función, `cold` indica al compilador que es improbable que se ejecute. Se optimiza para reducir tamaño en vez de mejorar velocidad y, en muchos objetivos, se coloca en una subsección especial de la sección de código. Así, las funciones frías quedan juntas y mejora la localidad del código que no es frío. La predicción de saltos considera improbables las rutas que conducen a funciones frías. Conviene, por tanto, aplicar el atributo a funciones que gestionan condiciones infrecuentes, como `perror`, para mejorar la optimización de las funciones calientes que las llaman en contadas ocasiones.

En una función, `hot` indica que es un punto de ejecución frecuente. La función se optimiza más agresivamente y, en muchos objetivos, se coloca en una subsección especial de la sección de código junto a las demás funciones calientes para mejorar la localidad.

En C++, aplicar `cold` o `hot` a un tipo equivale a aplicarlo a todas sus funciones miembro, incluidas las funciones miembro especiales implícitas. Si una función miembro lleva el atributo opuesto `hot` o `cold`, este prevalece sobre el de la clase.

Si se dispone de datos de perfil mediante `-fprofile-use`, las funciones calientes y frías se detectan automáticamente y se ignora el atributo.

Como atributo de sentencia asociado a una etiqueta, `cold` indica que la ruta que sigue a la etiqueta es poco probable; `hot` indica que es más probable que las rutas sin esa anotación. Esto se utiliza cuando no se puede usar `__builtin_expect`, por ejemplo con un salto calculado o con `asm goto`.

<!-- @atindex @code{common}
@atindex @code{nocommon}
@cindex common storage
@opindex fcommon
@opindex fno-common -->

<!-- @item common
@itemx nocommon -->

#### `common`

#### `nocommon`

Estos atributos se aplican a variables.

`common` pide a GCC que coloque la variable en almacenamiento común. `nocommon` pide lo contrario: que le asigne espacio directamente.

Estos atributos prevalecen sobre el valor predeterminado elegido mediante `-fno-common` y `-fcommon`, respectivamente.

<!-- @atindex @code{const}
@cindex functions that have no side effects -->

<!-- @item const -->

#### `const`

Este atributo se aplica a funciones.

Las llamadas a funciones cuyo valor de retorno no se ve afectado por cambios en el estado observable del programa y que no tienen efectos observables aparte de devolver un valor pueden admitir optimizaciones como la eliminación de subexpresiones comunes. Si se declaran con `const`, GCC puede omitir algunas llamadas repetidas a la función con los mismos valores de argumento.

Por ejemplo:

```c
[[gnu::const]] int square (int);
```

Esto indica a GCC que las llamadas posteriores a `square` con el mismo argumento se pueden sustituir por el resultado de la primera, sean cuales sean las sentencias intermedias.

`const` prohíbe que la función lea objetos que puedan cambiar su valor de retorno entre llamadas sucesivas. Sí permite leer objetos que no lo modifican, como constantes no volátiles.

`const` impone más restricciones a la definición que el atributo similar `pure`. Declarar una función con ambos atributos da lugar a un diagnóstico. Como una función const no puede provocar efectos secundarios observables, no tiene sentido que devuelva `void`. Esa declaración también se diagnostica.

<!-- @cindex pointer arguments -->

No debe declararse `const` una función con argumentos de tipo puntero que examine los datos apuntados si estos pueden cambiar entre llamadas. Como en general la función no puede saber qué datos podrían cambiar, las funciones const no deben aceptar argumentos de tipo puntero o, en C++, de tipo referencia. Asimismo, una función que llama a una función no const normalmente no debe ser const.

<!-- @atindex @code{constructor}
@atindex @code{destructor}
@cindex functions that are called on program startup or exit -->

<!-- Bloque 0186, extend.texi 2443–2694 -->

<!-- @item constructor
@itemx destructor
@itemx constructor (@var{priority})
@itemx destructor (@var{priority}) -->

#### `constructor`

#### `destructor`

#### `constructor (priority)`

#### `destructor (priority)`

Estos atributos se aplican a funciones.

`constructor` hace que la función se llame automáticamente antes de entrar en `main ()`. De manera análoga, `destructor` hace que se llame automáticamente después de finalizar `main ()` o de invocar `exit ()`. Estas funciones sirven para inicializar datos que se utilizan implícitamente durante la ejecución del programa.

En la mayoría de los objetivos se admite un argumento entero de prioridad para controlar el orden de ejecución de los constructores y destructores. `priority` debe ser una expresión constante entera de 101 a 65535, inclusive; los valores de 0 a 100 se reservan al compilador y a sus bibliotecas de ejecución. Los constructores de menor prioridad numérica se ejecutan antes y los destructores en orden inverso. Por eso un constructor que asigna un recurso y el destructor que lo libera suelen tener la misma prioridad. Si no se indica el argumento, la prioridad equivale a 65535.

Normalmente no está especificado el orden relativo entre los constructores de objetos de C++ con duración de almacenamiento estática y las funciones marcadas con `constructor`. Para imponer un orden, se puede usar `init_priority` en declaraciones de objetos de C++ con ámbito de espacio de nombres; su argumento `priority` tiene el mismo efecto que el de `constructor`. Véase [Atributos de C++](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Attributes.html).

El compilador rechaza con un error la forma con argumento de los atributos `constructor` y `destructor` en objetivos que no la admiten. Solo unos pocos objetivos rechazan este uso, normalmente los que no usan ELF o el enlazador GNU.

Si se aplican varios atributos de este tipo, el último fija la prioridad.

<!-- @atindex @code{copy} -->

<!-- @item copy
@itemx copy (@var{name}) -->

#### `copy`

#### `copy (name)`

`copy` puede aparecer en declaraciones de funciones, variables y tipos.

Aplica a la declaración de la función, variable o tipo el conjunto de atributos con que se ha declarado `name`. Se diseñó para bibliotecas que definen alias o resolutores de funciones y necesitan especificar los mismos atributos que sus destinos. `copy` se puede usar en funciones, variables o tipos. Sin embargo, la clase de símbolo a la que se aplica (función o variable) debe coincidir con la clase de símbolo a la que se refiere su argumento. Solo se copian atributos sintácticos y semánticos, no los que afectan al enlace o la visibilidad de un símbolo, como `alias`, `visibility` o `weak`. Tampoco se copian `deprecated` ni `target_clones`.

Por ejemplo, la macro `StrongAlias` utiliza `alias` y `copy` para definir `alloc` como alias de la función `allocate`, declarada con `alloc_size`, `malloc` y `nothrow`. Gracias a `__typeof__`, el alias tiene el mismo tipo que la función de destino. Gracias a `copy` también comparte sus atributos.

```c
#define StrongAlias(TargetFunc, AliasDecl)  \
  extern __typeof__ (TargetFunc) AliasDecl  \
    __attribute__ ((alias (#TargetFunc), copy (TargetFunc)));

extern __attribute__ ((alloc_size (1), malloc, nothrow))
  void* allocate (size_t);
StrongAlias (allocate, alloc);
```

Supóngase, como segundo ejemplo, que una cabecera de una biblioteca de terceros define `struct A` con un requisito de alineación `N` y fuerza una advertencia cuando una variable de ese tipo no tiene esa alineación debido a `packed`. Aplicar `copy` a la definición de `struct B`, que no está relacionada con la anterior, copia a `struct B` los atributos pertinentes del tipo al que se refiere la expresión de puntero.

```c
struct __attribute__ ((aligned (N), warn_if_not_aligned (N)))
A { /* ... */ };
struct __attribute__ ((copy ( (struct A *)0)) B { /* ... */ };
```

<!-- @atindex @code{counted_by}
@cindex flexible array members -->

<!-- @item counted_by (@var{count}) -->

#### `counted_by (count)`

`counted_by` se puede aplicar a un miembro de array flexible de C99 o a un campo puntero de una estructura.

El atributo indica que el número de elementos del array contenido en el miembro flexible o apuntado por el campo puntero se obtiene del campo con identificador `count` en esa misma estructura.

Por ahora solo está disponible en C. En C++ se ignora.

GCC puede utilizar esta información para detectar mejor el tamaño del objeto y mejorar los diagnósticos durante la compilación, así como funciones en tiempo de ejecución como el sanitizador de límites de arrays o `__builtin_dynamic_object_size`.

Por ejemplo, el siguiente código:

```c
struct P {
  size_t count;
  char other;
  [[gnu::counted_by (count)]] char array[];
} *p;
```

especifica que `array` es un miembro de array flexible cuyo número de elementos se obtiene del campo `count` de la misma estructura.

```c
struct PP {
  size_t count2;
  char other1;
  [[gnu::counted_by (count2)]] char *array2;
  int other2;
} *pp;
```

Esto indica que `array2` es un array apuntado por un campo puntero y que su número de elementos se obtiene del campo `count2` de la misma estructura.

El campo que indica el número de elementos debe tener tipo entero. De lo contrario, se emite un error y se ignora el atributo.

Si se asigna a ese campo un entero negativo, el compilador lo trata como cero.

`counted_by` no se admite en punteros a funciones ni en punteros a estructuras o uniones con un miembro de array flexible. Sí se admite en punteros a un tipo incompleto de estructura o unión distinto de void, siempre que pueda completarse antes de la primera referencia al puntero.

El atributo se permite en punteros a `void`. No obstante, se emite una advertencia cuando se utiliza `-Wpointer-arith`. En estos casos se considera que el tamaño de cada elemento del array apuntado es uno.

Una anotación explícita `counted_by` establece una relación entre `p->array` y `p->count`, con estos requisitos:

- `p->count` se debe inicializar antes de la primera referencia a `p->array`.

- `p->array` debe tener disponibles en todo momento *al menos* `p->count` elementos. La relación debe mantenerse después de actualizar cualquiera de los objetos durante la ejecución.

Si y solo si `p->array` es un array apuntado por un campo puntero, hay un requisito adicional:

`p->array` y `p->count` solo se pueden cambiar modificando a la vez la estructura completa.

Es responsabilidad de quien programa que se satisfagan siempre estos requisitos. En otro caso, el compilador emite advertencias y quedan indefinidos los resultados del sanitizador de límites de arrays y de la función incorporada `__builtin_dynamic_object_size`.

Una propiedad importante del atributo es que, al referirse al miembro de array flexible, se utiliza el último valor asignado al campo que cuenta los elementos antes de esa referencia. Por ejemplo:

```c
  p->count = val1;
  p->array[20] = 0;  // ref1 to p->array
  p->count = val2;
  p->array[30] = 0;  // ref2 to p->array
```

En el ejemplo, `ref1` usa `val1` como número de elementos de `p->array` y `ref2` usa `val2`.

Esta propiedad no se aplica al campo puntero.

<!-- @atindex @code{deprecated}
@cindex deprecated entities -->

<!-- @item deprecated
@itemx deprecated (@var{msg}) -->

#### `deprecated`

#### `deprecated (msg)`

Este atributo puede aparecer en declaraciones de funciones, variables, tipos o enumeradores.

`deprecated` produce una advertencia si la entidad a la que se aplica se utiliza en cualquier parte del archivo fuente. Es útil para señalar funciones que se espera eliminar en una versión futura. La advertencia incluye la ubicación de la declaración en desuso, lo que facilita averiguar el motivo o la alternativa. Solo se advierte en los usos:

```c
int old_fn () __attribute__ ((deprecated));
int old_fn ();
int (*fn_ptr)() = old_fn;
```

Se emite una advertencia en la línea 3, pero no en la 2. Si se indica `msg`, que debe ser una cadena, se reproduce en la advertencia.

Cuando se aplica a un tipo, las advertencias solo se producen por su uso y solo si el tipo se aplica a un identificador cuya declaración no está también marcada como obsoleta.

```c
typedef int T1 __attribute__ ((deprecated));
T1 x;
typedef T1 T2;
T2 y;
typedef T1 T3 __attribute__ ((deprecated));
T3 z __attribute__ ((deprecated));
```

Se emiten advertencias en las líneas 2 y 3, pero no en las líneas 4, 5 y 6. No se advierte en la 4 porque `T2` no está marcado explícitamente como obsoleto. En la 5 no se advierte porque `T3` sí está marcado explícitamente como obsoleto. Lo mismo ocurre en la 6.

<!-- Bloque 0187, extend.texi 2695–2941 -->

Este ejemplo utiliza el atributo de enumerador `deprecated` para indicar que `oldval` está en desuso:

```c
enum E {
  oldval __attribute__((deprecated)),
  newval
};

int
fn (void)
{
  return oldval;
}
```

Si se indica `msg`, que debe ser una cadena, se muestra en la advertencia. La cadena `msg` está sujeta al ajuste `-fmessage-length`. Los caracteres de control se sustituyen por secuencias de escape; si `-fmessage-length` vale 0, su valor predeterminado, se ignoran los saltos de línea.

<!-- @atindex @code{designated_init} -->

<!-- @item designated_init -->

#### `designated_init`

Este atributo solo se puede aplicar a tipos de estructura.

Indica que cualquier inicialización de un objeto de ese tipo debe utilizar inicializadores designados en vez de posicionales. Permite indicar que la disposición de la estructura podría cambiar, de modo que depender de las posiciones puede hacer que el código deje de funcionar en el futuro.

GCC emite por defecto las advertencias de este atributo. Para suprimirlas, utilícese `-Wno-designated-init`.

<!-- @atindex @code{error}
@atindex @code{warning}
@cindex functions that are supposed to be optimized away -->

<!-- @item error ("@var{message}")
@itemx warning ("@var{message}") -->

#### `error ("message")`

#### `warning ("message")`

Estos atributos se aplican a funciones.

Si se usa `error` o `warning` en una declaración de función y una llamada a ella no se suprime mediante la eliminación de código muerto u otras optimizaciones, se emite respectivamente un error o una advertencia que incluye `message`. Esto resulta útil para comprobar condiciones en tiempo de compilación, en especial junto con `__builtin_constant_p` y funciones en línea cuyos argumentos no se pueden verificar con técnicas como `extern char [(condition) ? 1 : -1];`.

Se puede dejar la función sin definir para provocar un error de enlace, o definirla con un mensaje en una sección `.gnu.warning*`. Con estos atributos, se detecta el problema antes y se indica la ubicación exacta de la llamada, incluso con funciones en línea o cuando no se genera información de depuración.

<!-- @atindex @code{expected_throw}
@cindex functions that are expected to throw exceptions -->

<!-- @item expected_throw -->

#### `expected_throw`

Este atributo se aplica a funciones.

Indica que es más probable que la función lance o propague una excepción a que retorne, entre en un bucle infinito o finalice el programa.

El compilador normalmente ignora esta indicación. Solo tiene efecto en funciones `noreturn` cuando se activa `-fharden-control-flow-redundancy` y no se anula `-fhardcfr-check-noreturn-calls=not-always`.

<!-- @atindex @code{externally_visible} -->

<!-- @item externally_visible -->

#### `externally_visible`

Este atributo se aplica a variables globales y funciones.

Anula el efecto de `-fwhole-program`, de modo que el objeto sigue siendo visible fuera de la unidad de compilación actual.

Si se usa `-fwhole-program` junto con `-flto` y se utiliza `gold` como complemento del enlazador, `externally_visible` se añade automáticamente a las funciones a las que se accede desde fuera de los objetos LTO, según el archivo de resolución generado por `gold`. Todavía no se aplica a variables por un problema de `gold`. Con enlazadores que no generan ese archivo, aún es necesario añadir `externally_visible` de forma explícita.

<!-- @atindex @code{fallthrough}
@cindex fallthrough in switch statements
@cindex switch statement fallthrough -->

<!-- @item fallthrough -->

#### `fallthrough`

Este atributo de sentencia solo puede aparecer como declaración de atributo.

`fallthrough` sirve como sentencia de paso al caso siguiente. Indica al compilador que el paso de una sentencia a otra etiqueta `case` o definida por el usuario dentro de un switch es intencionado y que no se debe emitir `-Wimplicit-fallthrough`. Puede aparecer a lo sumo una vez en cada lista de atributos y no se puede combinar con otros atributos. Solo se admite en una sentencia switch, después de una sentencia y antes de la etiqueta case siguiente según el flujo lógico, o de una etiqueta definida por el usuario. En otro lugar, el compilador emite un error.

El ejemplo utiliza `fallthrough` para indicar que no se debe emitir `-Wimplicit-fallthrough`:

```c
switch (cond)
  {
  case 1:
    bar (1);
    __attribute__((fallthrough));
  case 2:
    ...
  }
```

<!-- @atindex @code{fd_arg}
@atindex @code{fd_arg_read}
@atindex @code{fd_arg_write}
@cindex functions that take file descriptor arguments -->

<!-- @item fd_arg (@var{N})
@itemx fd_arg_read (@var{N})
@itemx fd_arg_write (@var{N}) -->

#### `fd_arg (N)`

#### `fd_arg_read (N)`

#### `fd_arg_write (N)`

Estos atributos pueden aplicarse a funciones que reciben un descriptor de archivo abierto en el argumento indicado por `N`.

`fd_arg` indica que el descriptor de archivo pasado no debe haberse cerrado. Con el analizador activado mediante `-fanalyzer`, se puede emitir `-Wanalyzer-fd-use-after-close` si se detecta una ruta de código que llama a una función con este atributo pasando un descriptor cerrado.

También indica que se debe comprobar la validez del descriptor antes de utilizarlo. Por ello, el analizador puede emitir `-Wanalyzer-fd-use-without-check` si detecta una ruta que llama a una función con este atributo pasando un descriptor cuya validez no se ha comprobado.

`fd_arg_read` es igual que `fd_arg` salvo que la función puede leer del descriptor, por lo que este no se debe haber abierto para solo escritura.

El analizador puede emitir `-Wanalyzer-access-mode-mismatch` al detectar una ruta en la que se pasa a una función con este atributo un descriptor abierto con `O_WRONLY`.

De forma análoga, `fd_arg_write` es igual que `fd_arg` salvo que el analizador puede emitir `-Wanalyzer-access-mode-mismatch` si detecta una ruta en la que se pasa a una función con este atributo un descriptor abierto con `O_RDONLY`.

<!-- @cindex @code{flag_enum} type attribute -->

<!-- @item flag_enum -->

#### `flag_enum`

Este atributo se puede aplicar a un tipo enumerado.

Indica que sus enumeradores se usan en operaciones bit a bit. Así, por ejemplo, `-Wswitch` no debe advertir de un `case` que corresponda a una combinación bit a bit de enumeradores.

<!-- @atindex @code{flatten}
@cindex inlining
@cindex function inlining -->

<!-- @item flatten -->

#### `flatten`

Este atributo se aplica a funciones.

La integración de llamadas en el cuerpo de una función suele estar limitada. Con este atributo se integran en línea todas las llamadas que contiene la función, incluidas las introducidas por esa integración, siempre que sea posible. Esto no incluye las llamadas recursivas a la propia función. No se integran funciones declaradas `noinline` o similares. Que la función en sí se considere para integración en línea depende de su tamaño y de los parámetros de integración vigentes.

<!-- @atindex @code{format}
@cindex functions with @code{printf}, @code{scanf}, @code{strftime} or @code{strfmon} style arguments
@cindex functions that have format string arguments
@opindex Wformat -->

<!-- @item format (@var{archetype}, @var{string-index}, @var{first-to-check}) -->

#### `format (archetype, string-index, first-to-check)`

`format` se aplica a funciones.

Indica que la función recibe argumentos al estilo de `printf`, `scanf`, `strftime` o `strfmon`, cuyos tipos deben comprobarse frente a una cadena de formato. Por ejemplo:

```c
[[gnu::format (printf, 2, 3)]]
extern int
my_printf (void *my_object, const char *my_format, ...);
```

Esto hace que el compilador compruebe que los argumentos de las llamadas a `my_printf` concuerden con el argumento `my_format`, una cadena de formato al estilo de `printf`.

`archetype` determina cómo se interpreta la cadena de formato. Los arquetipos válidos incluyen `printf`, `scanf`, `strftime`, `gnu_printf`, `gnu_scanf`, `gnu_strftime` y `strfmon`. También pueden utilizarse `__printf__`, `__scanf__`, `__strftime__` y `__strfmon__`. Los valores como `printf` se refieren a los formatos admitidos por la biblioteca de ejecución de C del sistema; los precedidos de `gnu_` siempre se refieren a los de la biblioteca de C de GNU.

<!-- @anchor{Target Format Checks} -->

En objetivos MinGW y Microsoft Windows también están presentes `ms_printf`, `ms_scanf` y `ms_strftime`. El prefijo `ms_` indica los formatos aceptados por `msvcrt.dll`.

<!-- @anchor{Solaris Format Checks} -->

Los objetivos Solaris admiten también `cmn_err` (o `__cmn_err__`). `cmn_err` acepta un subconjunto de las conversiones estándar de `printf` y la conversión `%b`, de dos argumentos, para mostrar campos de bits. Consúltese la página de manual de Solaris de `cmn_err`.

<!-- @anchor{Darwin Format Checks} -->

Los objetivos Darwin admiten también `CFString` (o `__CFString__`) en el atributo `format`. Se comprueba que las declaraciones que usan el arquetipo tengan sintaxis y tipos de argumento correctos. Actualmente no se analiza la cadena de formato en sí ni se comprueban contra ella los argumentos de las llamadas a esas funciones.

En los dialectos Objective-C se reconoce también `NSString` (o `__NSString__`) en el mismo contexto. Se comprueba que las declaraciones que incluyen estos atributos de formato tengan una sintaxis correcta, pero el resultado de comprobar esas cadenas aún no se ha definido y esta versión del compilador no realiza dicha comprobación.

<!-- Bloque 0188, extend.texi 2942–3139 -->

`string-index` indica qué argumento contiene la cadena de formato (la numeración empieza en 1), mientras que `first-to-check` indica el primer argumento que debe comprobarse frente a la cadena de formato. Para funciones cuyos argumentos no están disponibles para comprobarlos (como `vprintf`), indíquese cero en el tercer parámetro. En ese caso, el compilador solo comprueba la coherencia de la cadena de formato. Para los formatos `strftime`, el tercer parámetro debe ser cero. Los métodos no estáticos de C++ tienen un argumento `this` implícito, por lo que, al indicar `string-index` y `first-to-check`, sus argumentos explícitos se cuentan desde dos, no desde uno.

En el ejemplo anterior, la cadena de formato (`my_format`) es el segundo argumento de `my_print` y los argumentos que se comprueban comienzan en el tercero, de modo que los parámetros correctos del atributo son 2 y 3.

<!-- @opindex ffreestanding
@opindex fno-builtin -->

`format` permite identificar las funciones propias que reciben cadenas de formato como argumentos para que GCC detecte errores en sus llamadas. Salvo que se utilice `-ffreestanding` o `-fno-builtin`, el compilador siempre comprueba los formatos de `printf`, `fprintf`, `sprintf`, `scanf`, `fscanf`, `sscanf`, `strftime`, `vprintf`, `vfprintf` y `vsprintf` de la biblioteca estándar cuando se solicitan estas advertencias mediante `-Wformat`. No hace falta modificar `stdio.h`. En el modo C99 se comprueban también `snprintf`, `vsnprintf`, `vscanf`, `vfscanf` y `vsscanf`. Salvo en los modos de conformidad estricta con el estándar de C, también se comprueban la función X/Open `strfmon` y `printf_unlocked` y `fprintf_unlocked`. Véanse las [opciones del dialecto C](03-04-dialecto-c.md).

<!-- @atindex @code{format_arg}
@cindex functions that have format string arguments
@opindex Wformat-nonliteral -->

<!-- @item format_arg (@var{string-index}) -->

#### `format_arg (string-index)`

`format_arg` se aplica a funciones.

Indica que la función toma una o más cadenas de formato destinadas a una función al estilo de `printf`, `scanf`, `strftime` o `strfmon` y las modifica, por ejemplo, para traducirlas a otro idioma. El resultado se puede pasar a una función de ese mismo estilo, con los demás argumentos que se habrían usado con la cadena sin modificar. Se pueden aplicar varios atributos `format_arg` a una misma función, cada uno de los cuales designa un parámetro distinto como cadena de formato. Por ejemplo:

```c
extern char *
my_dgettext (char *my_domain, const char *my_format)
      __attribute__ ((format_arg (2)));
```

Esto hace que se compruebe la coherencia de los argumentos en las llamadas a funciones del tipo `printf`, `scanf`, `strftime` o `strfmon` cuya cadena de formato procede de una llamada a `my_dgettext`, tomando como referencia la cadena `my_format`. Sin `format_arg`, el compilador solo sabría que la cadena no es constante. Eso generaría una advertencia con `-Wformat-nonliteral`, pero no permitiría comprobar las llamadas.

En las llamadas a una función declarada con varios atributos `format_arg`, cada uno con un argumento distinto, los argumentos efectivos correspondientes se comprueban frente a todas las cadenas de formato designadas. Esta función está pensada para las funciones GNU de la familia `ngettext`.

`string-index` identifica el argumento que contiene la cadena de formato (empezando en uno). Dado el argumento `this` implícito de los métodos no estáticos de C++, los argumentos explícitos de estos se cuentan desde dos.

`format_arg` permite identificar funciones propias que modifican cadenas de formato, de modo que GCC pueda comprobar las llamadas a funciones del tipo `printf`, `scanf`, `strftime` o `strfmon` cuyos operandos proceden de una de esas funciones. El compilador trata siempre `gettext`, `dgettext` y `dcgettext` de este modo, salvo que se solicite conformidad estricta con ISO C mediante `-ansi` o la opción `-std` apropiada, o se use `-ffreestanding` o `-fno-builtin`. Véanse las [opciones del dialecto C](03-04-dialecto-c.md).

En los dialectos Objective-C, `format_arg` puede referirse a una referencia `NSString` por compatibilidad con `format`.

En Darwin también se pueden usar `CFStringRefs`, definidos en las cabeceras `CoreFoundation`, como argumentos de formato. Es probable que esas cabeceras solo estén disponibles en instalaciones Darwin (OSX). En ellas, la documentación de XCode y del sistema describe `CFString`, `CFStringRefs` y sus funciones asociadas.

<!-- @atindex @code{gnu_inline}
@cindex inlining
@cindex function inlining -->

<!-- @item gnu_inline -->

#### `gnu_inline`

Este atributo se aplica a funciones.

Debe usarse en una función declarada también con `inline`. Indica a GCC que trate la función como si se hubiera definido en modo gnu90, incluso al compilar en modo C99 o gnu99.

Si la función está declarada `extern`, esta definición solo sirve para la integración en línea. No se compila nunca como función independiente, ni siquiera si se toma expresamente su dirección. Esa dirección se convierte en una referencia externa, como si la función se hubiera declarado pero no definido. El efecto se parece al de una macro. Para usarlo, colóquese en una cabecera una definición con el atributo y, en un archivo de biblioteca, otra copia de la función sin `extern`. La definición de la cabecera hace que la mayoría de las llamadas se integren en línea. Los usos que queden se refieren a la única copia de la biblioteca. Las dos definiciones no tienen que ser idénticas, aunque el programa puede comportarse de forma extraña si no tienen el mismo efecto.

En C, si la función no es `extern` ni `static`, además de integrarse en línea cuando sea posible, se compila como función independiente.

Así trataba tradicionalmente GCC las funciones declaradas `inline`. Como ISO C99 asigna a `inline` una semántica distinta, este atributo se ofrece como medida de transición y por su utilidad propia. Está disponible desde GCC 4.1.3. Puede usarse si está definida alguna de las macros del preprocesador `__GNUC_GNU_INLINE__` o `__GNUC_STDC_INLINE__`. Véanse las [funciones en línea](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Inline.html).

En C++, el atributo no depende en absoluto de `extern`, pero sigue haciendo falta `inline` para activar su comportamiento especial.

<!-- @atindex @code{hardbool}
@cindex hardened boolean types -->

<!-- @item hardbool
@itemx hardbool (@var{false_value})
@itemx hardbool (@var{false_value}, @var{true_value}) -->

#### `hardbool`

#### `hardbool (false_value)`

#### `hardbool (false_value, true_value)`

Este atributo se puede aplicar a tipos enteros en C.

`hardbool` introduce tipos booleanos reforzados. Convierte el tipo entero en uno de comportamiento booleano, con el mismo tamaño y precisión, que utiliza los valores indicados para representar `false` y `true`. Internamente es un tipo enumerado. Su comportamiento observable es como el de `_Bool`, salvo por sus representaciones internas estrictas, comprobadas en tiempo de ejecución.

Si se omite `true_value`, se usa la negación bit a bit de `false_value`. Si se omite `false_value`, se usa cero. Los dos valores de representación indicados deben ser distintos al convertirlos al tipo entero original. Se rechazan los campos de bits más estrechos si ya no permiten distinguir las representaciones.

Estos valores se convierten automáticamente a `_Bool`, momento en que las representaciones elegidas se corresponden con los valores de `_Bool`. Si no se puede determinar durante la compilación si el valor representado es `false_value` o `true_value`, la verificación en tiempo de ejecución llama a `__builtin_trap` cuando no es ninguno de los dos. Esto es lo que convierte estos tipos en booleanos reforzados.

Convertir explícita o implícitamente un tipo escalar a uno de estos tipos equivale a convertir primero a `_Bool` y después asignar a `false` y `true` sus representaciones `false_value` y `true_value`, respectivamente.

```c
typedef char __attribute__ ((__hardbool__ (0x5a))) hbool;
hbool first = 0;       /* False, stored as (char)0x5a.  */
hbool second = !first; /* True, stored as ~(char)0x5a.  */

static hbool zeroinit; /* False, stored as (char)0x5a.  */
auto hbool uninit;     /* Undefined, may trap.  */
```

Al inicializar a cero una variable o campo booleano reforzado (normalmente en almacenamiento estático), el cero implícito se convierte a `_Bool` y después al tipo booleano reforzado. El valor inicial es, por tanto, la representación reforzada de `false`, y su uso está bien definido. Esto no ocurre con variables y campos sin inicializar (normalmente en almacenamiento automático o dinámico): tienen valores indeterminados y usarlos provoca comportamiento indefinido. Pueden provocar o no una trampa, según los bits del almacenamiento (re)utilizado, si los hay, y las optimizaciones que el compilador puede efectuar al considerar indefinido el uso de valores sin inicializar.

<!-- Bloque 0189, extend.texi 3140–3370 -->

Con `-ftrivial-auto-var-init`, los patrones de bits usados como inicializadores *no* se convierten a tipos `hardbool`. Así, utilizar una variable `hardbool` inicializada implícitamente por `-ftrivial-auto-var-init` puede provocar una trampa si las representaciones elegidas para `false` y `true` no coinciden con el inicializador.

Como la extensión solo está disponible en C, la interoperabilidad con otros lenguajes puede ser difícil. Debería interoperar con booleanos de Ada del mismo tamaño y con cláusulas de representación equivalentes, y con enumeraciones o tipos enteros de otros lenguajes que correspondan al tipo entero elegido en C.

<!-- @atindex @code{ifunc}
@cindex indirect functions
@cindex functions that are dynamically resolved -->

<!-- @item ifunc ("@var{resolver}") -->

#### `ifunc ("resolver")`

Este atributo se aplica a funciones.

`ifunc` marca una función como indirecta por medio de `STT_GNU_IFUNC`, un tipo de símbolo que amplía el estándar ELF. Permite resolver dinámicamente el valor del símbolo durante la carga y elegir una versión optimizada de la rutina según el procesador u otras características del sistema conocidas entonces. Para utilizar el atributo, defínanse primero las funciones de implementación disponibles y un resolutor que devuelva un puntero a la implementación seleccionada. Las declaraciones de las implementaciones deben coincidir con la API de la función que implementan. El resolutor debe declararse como una función sin argumentos que devuelve un puntero a una función del mismo tipo que la implementación. Por ejemplo:

```c
void *my_memcpy (void *dst, const void *src, size_t len)
{
  ...
  return dst;
}

static void * (*resolve_memcpy (void))(void *, const void *, size_t)
{
  return my_memcpy; // we will just always select this routine
}
```

La cabecera exportada que declara la función que llama el usuario contendría:

```c
extern void *memcpy (void *, const void *, size_t);
```

Así se puede llamar a `memcpy` como a cualquier otra función, sin conocer su implementación. Por último, la función indirecta debe definirse en la misma unidad de traducción que el resolutor:

```c
void *memcpy (void *, const void *, size_t)
     __attribute__ ((ifunc ("resolve_memcpy")));
```

En C++, `ifunc` recibe una cadena con el nombre decorado del resolutor. Un resolutor de una función miembro no estática de una clase `C` debe declararse como una función que devuelve un puntero a una función no miembro. Esta toma un puntero a `C` como primer argumento, seguido de los argumentos de la función de implementación. G++ comprueba las signaturas y emite `-Wattribute-alias` si no coinciden. Para suprimir la advertencia de la conversión necesaria de puntero a función miembro de implementación a puntero a la función no miembro correspondiente, utilícese `-Wno-pmf-conversions`. Por ejemplo:

```c
class S
{
private:
  int debug_impl (int);
  int optimized_impl (int);

  typedef int Func (S*, int);

  static Func* resolver ();
public:

  int interface (int);
};

int S::debug_impl (int) { /* ... */ }
int S::optimized_impl (int) { /* ... */ }

S::Func* S::resolver ()
{
  int (S::*pimpl) (int)
    = getenv ("DEBUG") ? &S::debug_impl : &S::optimized_impl;

  // Cast triggers -Wno-pmf-conversions.
  return reinterpret_cast<Func*>(pimpl);
}

int S::interface (int) __attribute__ ((ifunc ("_ZN1S8resolverEv")));
```

Las funciones indirectas no pueden ser débiles. Esta función requiere Binutils 2.20.1 o posterior y la versión 2.11.1 de la biblioteca de C de GNU.

<!-- @atindex @code{interrupt_handler}
@atindex @code{interrupt}
@cindex interrupt handlers
@cindex functions that handle interrupts -->

<!-- @item interrupt
@itemx interrupt_handler -->

#### `interrupt`

#### `interrupt_handler`

Estos atributos se aplican a funciones.

Muchos generadores de código de GCC admiten atributos que marcan una función como manejador de interrupciones. Indican al compilador que genere secuencias de entrada y salida distintas de las de las funciones ordinarias. La sintaxis y el comportamiento exactos dependen del objetivo; véanse los apartados siguientes para más detalles.

<!-- @atindex @code{leaf} -->

<!-- @item leaf -->

#### `leaf`

Este atributo se aplica a funciones.

Las llamadas a funciones externas `leaf` solo pueden volver a la unidad de compilación actual mediante un retorno o el manejo de excepciones. En particular, una función hoja no puede invocar funciones de retrollamada que se le hayan pasado desde la unidad, llamar directamente a funciones que la unidad exporte ni saltar a ella mediante `longjmp`. Sí puede llamar a funciones de otras unidades de compilación, por lo que no es necesariamente hoja en el sentido de no contener ninguna llamada.

El atributo está pensado para mejorar el análisis del flujo de datos de funciones de biblioteca. Indica al compilador que la función hoja no puede utilizar ni modificar los datos que no escapan de la unidad de compilación actual. Por ejemplo, `sin` es hoja, pero `qsort` no.

Una función hoja puede ejecutar indirectamente un manejador de señales definido en la unidad de compilación actual que use variables estáticas. Asimismo, con resolución diferida de símbolos, puede invocar una función indirecta cuyo resolutor o implementación esté en la unidad actual y use variables estáticas. No hay una forma conforme al estándar de escribir ese manejador, resolutor o implementación. Lo mejor es eliminar `leaf` o marcar `volatile` todas esas variables estáticas. Por último, en sistemas ELF que permiten la interposición de símbolos, debe evitarse que las funciones definidas en la unidad actual se interpongan inesperadamente sobre otros símbolos según el modo de conformidad y las macros de selección de características: se introduciría una retrollamada inadvertida.

El atributo no afecta a las funciones definidas en la unidad actual. Así resulta sencillo unir varias unidades de compilación, por ejemplo mediante optimización durante el enlace. Por ese motivo no se admite en tipos para anotar llamadas indirectas.

<!-- @atindex @code{malloc}
@cindex functions that behave like malloc -->

<!-- @item malloc
@itemx malloc (@var{deallocator})
@itemx malloc (@var{deallocator}, @var{ptr-index}) -->

#### `malloc`

#### `malloc (deallocator)`

#### `malloc (deallocator, ptr-index)`

Este atributo se aplica a funciones.

`malloc` indica que la función se comporta como `malloc`: el puntero `P` que devuelve no puede ser alias de ningún otro puntero válido al retornar la función, y el almacenamiento al que apunta no contiene punteros a objetos válidos. Además, GCC predice que la función devuelve un puntero no nulo en la mayoría de los casos.

De manera independiente, la forma con uno o dos argumentos asocia `deallocator` como función adecuada para liberar los punteros devueltos por la función de tipo `malloc`. `ptr-index` identifica la posición del argumento al que se pasa el puntero en una llamada a `deallocator` para liberarlo.

La forma sin argumentos está pensada para mejorar la optimización al aprovechar la propiedad de ausencia de alias. Funciones como `malloc` y `calloc` la tienen porque devuelven un puntero a almacenamiento recién obtenido, sin inicializar o puesto a cero. No es el caso de `realloc`, que puede devolver punteros a almacenamiento que contiene punteros a objetos ya existentes. Como además se supone que estas funciones rara vez devuelven nulo, sus llamantes se pueden optimizar sobre esa base.

Asociar un `deallocator` permite diagnosticar con opciones como `-Wmismatched-dealloc` llamadas a funciones de asignación y liberación que no hacen pareja. También permite detectar intentos de liberar objetos no asignados dinámicamente mediante `-Wfree-nonheap-object`. Para indicar ambas propiedades (ausencia de alias y asignación con función de liberación asociada) se necesitan la forma simple del atributo y la forma con el argumento `deallocator`. Una función puede asignar y liberar. Como integrar en línea una de las funciones asociadas y no la otra podría aparentar un desajuste, esta forma de `malloc` no se admite en funciones declaradas en línea e impide integrar en línea tanto la función de asignación como la de liberación.

Por ejemplo, además de indicar que las funciones devuelven punteros que no son alias de otros, las declaraciones siguientes establecen que `fclose` puede liberar los punteros devueltos por todas las funciones excepto `popen`, y que `pclose` es la única función adecuada para liberar los devueltos por `popen`. Las funciones de liberación deben declararse antes de mencionarlas en el atributo.

```c
int fclose (FILE*);
int pclose (FILE*);

[[gnu::malloc, gnu::malloc (fclose, 1)]]
  FILE* fdopen (int, const char*);
[[gnu::malloc, gnu::malloc (fclose, 1)]]
  FILE* fopen (const char*, const char*);
[[gnu::malloc, gnu::malloc (fclose, 1)]]
  FILE* fmemopen(void *, size_t, const char *);
[[gnu::malloc, gnu::malloc (fclose, 1)]]
  FILE* popen (const char*, const char*);
[[gnu::malloc, gnu::malloc (fclose, 1)]]
  FILE* tmpfile (void);
```

Las advertencias de `-fanalyzer` tienen en cuenta las parejas de asignación y liberación marcadas con `malloc`. En particular:

<!-- @itemize @bullet -->

<!-- Bloque 0190, extend.texi 3371–3648 -->

- El analizador emite `-Wanalyzer-mismatching-deallocation` si hay una ruta de ejecución que pasa el resultado de una llamada de asignación a una función de liberación que no le corresponde.

- El analizador emite `-Wanalyzer-double-free` si hay una ruta de ejecución que pasa el mismo valor más de una vez a una llamada de liberación.

- El analizador considera que una asignación puede fallar y devolver nulo. Si hay rutas que desreferencian el resultado sin comprobarlo o lo pasan a una función que requiere un argumento no nulo, emite respectivamente `-Wanalyzer-possible-null-dereference` o `-Wanalyzer-possible-null-argument`. Si la función de asignación nunca devuelve nulo, se pueden suprimir esas advertencias con `__attribute__ ((returns_nonnull))`. Por ejemplo:

  ```c
  char *xstrdup (const char *)
    __attribute__((malloc (free), returns_nonnull));
  ```

- El analizador emite `-Wanalyzer-use-after-free` si hay una ruta que utiliza la memoria después de liberarla mediante una llamada a la que se pasa su puntero.

- El analizador emite `-Wanalyzer-malloc-leak` si hay una ruta en la que se pierde el resultado de una asignación sin pasarlo a la función de liberación.

- El analizador emite `-Wanalyzer-free-of-non-heap` si se usa una función de liberación sobre una variable global o de la pila.

<!-- @end itemize -->

El analizador supone que las funciones de liberación aceptan el puntero nulo sin problemas. De no ser así, se puede marcar la función con `__attribute__((nonnull))` para que `-fanalyzer` emita `-Wanalyzer-possible-null-argument` en las rutas que la llamen con un argumento nulo.

<!-- @atindex @code{may_alias}
@cindex pointer aliasing -->

<!-- @item may_alias -->

#### `may_alias`

`may_alias` se aplica a declaraciones de tipos puntero.

Los accesos a través de punteros a tipos con este atributo no están sujetos al análisis de alias basado en tipos. Se supone, en cambio, que pueden ser alias de objetos de cualquier otro tipo. En el contexto de C99 6.5, párrafo 7, se trata un valor l que desreferencia uno de estos punteros como si tuviera un tipo carácter. Véase `-fstrict-aliasing` para más información. La extensión sirve para algunas API vectoriales en las que los punteros a un tipo vectorial pueden ser alias de punteros a otro.

Un objeto de un tipo con este atributo no tiene una semántica especial.

Ejemplo de uso:

```c
typedef short __attribute__ ((__may_alias__)) short_a;

int
main (void)
{
  int a = 0x12345678;
  short_a *b = (short_a *) &a;

  b[1] = 0;

  if (a == 0x12345678)
    abort();

  exit(0);
}
```

Si se sustituye `short_a` por `short` en la declaración de la variable, el programa abortará al compilarlo con `-fstrict-aliasing`, opción activada de forma predeterminada con `-O2` o superior.

<!-- @atindex @code{mode} -->

<!-- @item mode (@var{mode}) -->

#### `mode (mode)`

Este atributo puede aplicarse a declaraciones de variables o tipos.

Especifica el tipo de la declaración: el que corresponda a `mode`. Esto permite solicitar un tipo entero o de coma flotante según su anchura.

Véase [Modos de máquina](https://gcc.gnu.org/onlinedocs/gccint/Machine-Modes.html) para las palabras clave disponibles para `mode`. También se puede indicar `byte` o `__byte__` para el modo de entero de un byte, `word` o `__word__` para el de entero de una palabra, y `pointer` o `__pointer__` para el modo de representación de punteros.

<!-- @atindex @code{musttail}
@cindex tail recursion
@cindex functions that return via tail call -->

<!-- @item musttail -->

#### `musttail`

Este atributo se puede aplicar a una sentencia `return` cuya expresión de valor devuelto sea una llamada a función.

Afirma que la llamada debe ser una llamada de cola sin asignación adicional de espacio en la pila. Así se puede usar recursión de cola para implementar bucles de larga duración sin acumular espacio de pila.

```c
[[gnu::musttail]] return foo();
```

```c
__attribute__((musttail)) return bar();
```

Si el compilador no puede generar una llamada de cola `musttail`, informa de un error. Algunos objetivos pueden no admitir llamadas de cola en absoluto. `musttail` afirma que la duración de las variables automáticas, los parámetros de función y los temporales puede terminar antes de la instrucción de llamada, salvo si requieren destrucción no trivial. Acceder a ellos desde la función llamada tiene comportamiento indefinido. Activar `-O1` o `-O2` puede favorecer la generación de llamadas de cola.

```c
int foo (int *);
void bar (int *);
struct S { S (); ~S (); int s; };

int
baz (int *x)
{
  if (*x == 1)
    {
      int a = 42;
      /* The call is a tail call (would not be without the
         attribute).  Dereferencing the pointer in the callee is
         undefined behavior, and there is a warning emitted
         for this by default (-Wmusttail-local-addr).  */
      [[gnu::musttail]] return foo (&a);
    }
  else if (*x == 2)
    {
      int a = 42;
      bar (&a);
      /* The call is a tail call (would not be without the
         attribute).  If bar stores the pointer anywhere, dereferencing
         it in foo is undefined behavior.  There is a warning
         emitted for this with -Wextra, which implies
         -Wmaybe-musttail-local-addr.  */
      [[gnu::musttail]] return foo (nullptr);
    }
  else
    {
      S s;
      /* The s variable requires non-trivial destruction which ought
         to be performed after the foo call returns, so this is
         rejected.  */
      [[gnu::musttail]] return foo (&s.s);
    }
}
```

Para evitar `-Wmaybe-musttail-local-addr` en el caso `*x == 2` y en casos similares, si es posible, conviene definir las variables que puedan escapar en un ámbito separado que termine antes de la sentencia return. Así queda claro que la variable ya no existe durante la llamada:

```c
  else if (*x == 2)
    {
      {
        int a = 42;
        bar (&a);
      }
      /* The call is a tail call (would not be without the
         attribute).  If bar stores the pointer anywhere, dereferencing
         it in foo is undefined behavior even without tail call
         optimization, and there is no warning.  */
      [[gnu::musttail]] return foo (nullptr);
    }
```

No se puede evitar la advertencia de esta forma si la variable que puede escapar es un argumento de la función, pues su ámbito abarca toda la función.

<!-- @atindex @code{naked}
@cindex naked functions
@cindex functions that do not have prologue/epilogue code -->

<!-- @item naked -->

#### `naked`

Este atributo se aplica a funciones.

Permite que el compilador construya la declaración necesaria mientras que el cuerpo de la función se escribe en ensamblador. El compilador no genera prólogo ni epílogo para la función. Solo se pueden utilizar con seguridad sentencias `asm` básicas en funciones `naked`. Véase [Ensamblador básico](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Basic-Asm.html). Puede parecer que funcionan las sentencias `asm` extendidas o una mezcla de `asm` básico y C, pero no funcionan de manera fiable y no se admiten.

No todos los objetivos admiten el atributo. Entre los que sí lo admiten figuran ARC, ARM, AVR, BPF, C-SKY, MCORE, MSP430, NDS32, RISC-V, RL78, RX y x86.

<!-- @atindex @code{no_icf} -->

<!-- @item no_icf -->

#### `no_icf`

Este atributo se puede aplicar a funciones o variables.

Impide combinar la entidad con otra función o variable semánticamente equivalente.

<!-- @atindex @code{no_instrument_function}
@cindex functions that should not be instrumented
@cindex function instrumentation
@opindex finstrument-functions
@opindex p
@opindex pg -->

<!-- @item no_instrument_function -->

#### `no_instrument_function`

Este atributo se aplica a funciones.

Con `-finstrument-functions`, `-p` o `-pg` se generan llamadas a funciones de perfilado a la entrada y la salida de la mayoría de las funciones compiladas. Las funciones a las que se aplica este atributo no se instrumentan de ese modo.

<!-- @cindex @code{no_profile_instrument_function} function attribute -->

<!-- @item no_profile_instrument_function -->

#### `no_profile_instrument_function`

Este atributo se aplica a funciones.

`no_profile_instrument_function` indica al compilador que no instrumente el código para la optimización guiada por perfiles.

<!-- @atindex @code{no_reorder} -->

<!-- @item no_reorder -->

#### `no_reorder`

Este atributo se aplica a funciones o variables.

Las funciones y variables marcadas `no_reorder` no se reordenan entre sí ni respecto de sentencias de ensamblador de nivel superior en el ejecutable. El orden efectivo depende de la línea de órdenes del enlazador. Su efecto se parece al de `-fno-toplevel-reorder`, pero solo se aplica a los símbolos marcados.

<!-- @cindex @code{no_sanitize} function attribute
@cindex functions that should not be sanitized -->

<!-- @item no_sanitize ("@var{sanitize_option}") -->

#### `no_sanitize ("sanitize_option")`

Este atributo se aplica a funciones.

`no_sanitize` indica al compilador que no aplique la instrumentación de comprobación de las opciones mencionadas en `sanitize_option`. Se puede proporcionar una lista de valores aceptados por `-fsanitize`.

```c
void __attribute__ ((no_sanitize ("alignment", "object-size")))
f () { /* Do something. */; }
void __attribute__ ((no_sanitize ("alignment,object-size")))
g () { /* Do something. */; }
```

<!-- @atindex @code{no_sanitize_address}
@cindex functions that should not be sanitized -->

<!-- Bloque 0191, extend.texi 3649–3887 -->

<!-- @item no_sanitize_address
@itemx no_address_safety_analysis -->

#### `no_sanitize_address`

#### `no_address_safety_analysis`

Estos atributos se aplican a funciones.

`no_sanitize_address` indica que, al compilar con `-fsanitize=address`, no deben instrumentarse los accesos a memoria de la función.

`no_address_safety_analysis` es un alias en desuso de `no_sanitize_address`. El código nuevo debe utilizar `no_sanitize_address`.

<!-- @cindex @code{no_sanitize_coverage} function attribute
@cindex functions that should not be sanitized -->

<!-- @item no_sanitize_coverage -->

#### `no_sanitize_coverage`

Este atributo se aplica a funciones.

`no_sanitize_coverage` indica que no se debe instrumentar el código para el fuzzing guiado por cobertura (`-fsanitize-coverage`).

<!-- @atindex @code{no_sanitize_thread}
@cindex functions that should not be sanitized -->

<!-- @item no_sanitize_thread -->

#### `no_sanitize_thread`

Este atributo se aplica a funciones.

`no_sanitize_thread` indica que no se deben instrumentar los accesos a memoria de la función al compilar con `-fsanitize=thread`.

<!-- @atindex @code{no_sanitize_undefined}
@cindex functions that should not be sanitized -->

<!-- @item no_sanitize_undefined -->

#### `no_sanitize_undefined`

Este atributo se aplica a funciones.

`no_sanitize_undefined` indica que no se debe comprobar el comportamiento indefinido de la función al compilar con `-fsanitize=undefined`.

<!-- @atindex @code{no_split_stack}
@opindex fsplit-stack -->

<!-- @item no_split_stack -->

#### `no_split_stack`

Este atributo se aplica a funciones.

Con `-fsplit-stack` las funciones tienen un pequeño prólogo que decide si se divide la pila. Las funciones con `no_split_stack` no tienen ese prólogo, por lo que pueden ejecutarse con poco espacio de pila disponible.

<!-- @atindex @code{no_stack_limit}
@cindex stack protection
@cindex functions that should not have stack limit checking -->

<!-- @item no_stack_limit -->

#### `no_stack_limit`

Este atributo se aplica a funciones.

Anula localmente `-fstack-limit-register` y `-fstack-limit-symbol`. Desactiva la comprobación del límite de pila en la función a la que se aplica.

<!-- @atindex @code{no_stack_protector}
@cindex stack protection
@cindex functions that should not have stack protection -->

<!-- @item no_stack_protector -->

#### `no_stack_protector`

Este atributo se aplica a funciones.

Impide que GCC genere código de protección de la pila para la función.

<!-- @atindex @code{noclone} -->

<!-- @item noclone -->

#### `noclone`

Este atributo se aplica a funciones.

Impide que la función sea candidata a clonación, un mecanismo para producir copias especializadas de funciones que actualmente se aplica mediante la propagación interprocedimental de constantes.

<!-- @atindex @code{noinit}
@cindex variables that should not be initialized -->

<!-- @item noinit -->

#### `noinit`

Este atributo se aplica a variables.

Las variables marcadas `noinit` no se inicializan en el código de arranque del entorno de ejecución de C ni en el cargador del programa. Omitir esta inicialización puede reducir el tiempo de arranque del programa.

El atributo es específico de objetivos ELF y depende de que el guion de enlace coloque correctamente las secciones con prefijo `.noinit`.

<!-- @atindex @code{noinline}
@cindex inlining, suppressing
@cindex function inlining, suppressing
@cindex suppressing inlining -->

<!-- @item noinline -->

#### `noinline`

Este atributo se aplica a funciones.

Hace que no se considere la función para integración en línea. También desactiva algunas otras optimizaciones interprocedimentales. Para ese propósito es preferible `noipa`, que tiene un alcance mayor.

<!-- @c Don't enumerate the optimizations by name here; we try to be
@c future-compatible with this mechanism. -->

Aunque una función esté declarada `noinline`, otras optimizaciones pueden eliminar las llamadas que no tienen efectos secundarios, incluso si se llega a ejecutar la llamada. Para evitar que se eliminen, colóquese:

```c
asm ("");
```

en la función llamada, como efecto secundario especial. Véase [Ensamblador extendido](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Extended-Asm.html).

<!-- @atindex @code{noipa} -->

<!-- @item noipa -->

#### `noipa`

Este atributo se aplica a funciones.

Desactiva las optimizaciones interprocedimentales entre la función marcada y sus llamantes. Es como si no estuviera disponible el cuerpo al optimizar los llamantes ni estos al optimizar el cuerpo. Implica `noinline`, `noclone` y `no_icf`. No equivale, sin embargo, a una combinación de esos atributos: su fin es suprimir las optimizaciones interprocedimentales presentes y futuras, incluidas las que no tienen un atributo adecuado para desactivarlas por separado.

<!-- @atindex @code{nonnull}
@cindex functions that have non-null pointer arguments -->

<!-- @item nonnull
@itemx nonnull (@var{arg-index}, @dots{}) -->

#### `nonnull`

#### `nonnull (arg-index, ...)`

`nonnull` se puede aplicar a una función que recibe al menos un argumento de tipo puntero.

Indica que los argumentos señalados deben ser punteros no nulos. Por ejemplo:

```c
extern void *
my_memcpy (void *dest, const void *src, size_t len)
        __attribute__((nonnull (1, 2)));
```

Esto indica al compilador que, al llamar a `my_memcpy`, los argumentos `dest` y `src` deben ser no nulos.

El atributo afecta tanto a las llamadas como a las definiciones de funciones.

<!-- @itemize @bullet
@end itemize -->

En las llamadas a funciones:

- Si el compilador determina que se pasa un puntero nulo en una posición marcada como no nula y `-Wnonnull` está activada, emite una advertencia. Véanse las [opciones de advertencias](03-09-advertencias.md).
- Se puede indicar `-fisolate-erroneous-paths-attribute` para que GCC convierta en trampas las llamadas que pasan nulo en posiciones que exigen un puntero no nulo. Véanse las [opciones de optimización](03-12-optimizacion.md).
- El compilador también puede optimizar basándose en que ciertos argumentos no pueden ser nulos. `-fno-delete-null-pointer-checks` desactiva estas optimizaciones. Véanse las [opciones de optimización](03-12-optimizacion.md).

<!-- @itemize @bullet
@end itemize -->

En las definiciones de funciones:

- Si el compilador determina que un parámetro marcado `nonnull` se compara con nulo y `-Wnonnull-compare` está activada, emite una advertencia. Véanse las [opciones de advertencias](03-09-advertencias.md).
- El compilador también puede optimizar basándose en que los parámetros `nonnull` no pueden ser nulos. Actualmente, solo se puede evitar eliminando el atributo `nonnull`.

Si no se indica `arg-index`, `nonnull` marca todos los argumentos de tipo puntero como no nulos. Por ejemplo, la siguiente declaración equivale a la anterior:

```c
extern void *
my_memcpy (void *dest, const void *src, size_t len)
        __attribute__((nonnull));
```

<!-- @atindex @code{nonnull_if_nonzero}
@cindex functions that have non-null pointer arguments -->

<!-- @item nonnull_if_nonzero (@var{arg-index}, @var{arg2-index})
@itemx nonnull_if_nonzero (@var{arg-index}, @var{arg2-index}, @var{arg3-index}) -->

#### `nonnull_if_nonzero (arg-index, arg2-index)`

#### `nonnull_if_nonzero (arg-index, arg2-index, arg3-index)`

Este atributo se puede aplicar a funciones que toman al menos un argumento de tipo puntero.

`nonnull_if_nonzero` es una versión condicional de `nonnull`. Admite dos o tres argumentos. El primero es el índice de un argumento puntero que en algunos casos debe ser no nulo. El segundo es el índice de un argumento entero que no sea booleano. Si el entero es cero, el puntero puede ser nulo; si no es cero, el puntero debe ser no nulo. Si se indican tres argumentos, el tercero es el índice de otro argumento entero no booleano: el puntero puede ser nulo si uno u otro entero es cero; si ambos son distintos de cero, el puntero debe ser no nulo.

```c
[[gnu::nonnull (1, 2)]]
extern void *
my_memcpy (void *dest, const void *src, size_t len);

[[gnu::nonnull_if_nonzero (1, 3),
  gnu::nonnull_if_nonzero (2, 3)]]
extern void *
my_memcpy2 (void *dest, const void *src, size_t len);

[[gnu::nonnull (4),
  gnu::nonnull_if_nonzero (1, 2, 3)]]
extern size_t
my_fread (void *buf, size_t size, size_t count, FILE *stream);
```

Con estas declaraciones no son válidas las llamadas `my_memcpy (NULL, NULL, 0);`, `my_memcpy2 (NULL, NULL, 4);`, `my_fread(buf, 0, 0, NULL);` ni `my_fread(NULL, 1, 1, stream);`. En cambio, son válidas `my_memcpy2 (NULL, NULL, 0);`, `my_fread(NULL, 0, 0, stream);`, `my_fread(NULL, 0, 1, stream);` y `my_fread(NULL, 1, 0, stream);`. Este atributo debe usarse en declaraciones que contemplan una excepción, por ejemplo, cuando los tamaños son cero y se puede pasar nulo.

<!-- @atindex @code{nonstring}
@cindex nonstring character arrays
@cindex character arrays, non-null-terminated -->

<!-- Bloque 0192, extend.texi 3888–4143 -->

<!-- @item nonstring -->

#### `nonstring`

Este atributo se aplica a variables y miembros de estructuras, uniones o clases cuyo tipo sea un array de `char`, `signed char` o `unsigned char`, o un puntero a uno de esos tipos.

`nonstring` indica que el objeto o miembro está destinado a almacenar arrays de caracteres que no tienen por qué terminar en `NUL`. Es útil para detectar que se pasan esos arrays o punteros a funciones que esperan cadenas terminadas en `NUL`, y para evitar advertencias al pasarlos a funciones de manipulación de cadenas con límite, como `strncpy`. Sin el atributo, GCC advierte de la llamada a `strncpy` del ejemplo porque puede truncar la copia sin añadir el `NUL` final. Con él, se puede suprimir la advertencia. En cambio, al declarar el array con el atributo se diagnostica la llamada a `strlen`, ya que el comportamiento de la llamada es indefinido si no hay una cadena terminada en `NUL`. Para copiar, comparar o buscar en arrays de caracteres que no son cadenas, utilícense `memcpy`, `memcmp`, `memchr` u otras funciones que operen sobre arrays de bytes. Es seguro llamar a `strnlen` y `strndup` con estos arrays si se proporciona un límite adecuado; esas llamadas no se diagnostican.

```c
struct Data
{
  char name [32] __attribute__ ((nonstring));
};

int f (struct Data *pd, const char *s)
{
  strncpy (pd->name, s, sizeof pd->name);
  ...
  return strlen (pd->name);   // unsafe, gets a warning
}
```

<!-- @atindex @code{noplt} -->

<!-- @item noplt -->

#### `noplt`

Este atributo se aplica a funciones.

`noplt` es el equivalente de la opción `-fno-plt`. Las llamadas a funciones marcadas con él no utilizan la tabla de enlace de procedimientos (PLT) en código independiente de posición.

```c
/* Externally defined function foo.  */
[[gnu::noplt]] int foo ();

int
main (/* ... */)
{
  /* ... */
  foo ();
  /* ... */
}
```

`noplt` indica al compilador que suponga que `foo` está definida externamente y que una llamada a `foo` en código independiente de posición no debe utilizar la PLT.

En unos pocos objetivos, también se convierten las llamadas marcadas de ese modo en código dependiente de posición para que utilicen la tabla de desplazamientos globales (GOT).

<!-- @atindex @code{noreturn}
@cindex functions that never return -->

<!-- @item noreturn -->

#### `noreturn`

Este atributo se aplica a funciones.

Algunas funciones de la biblioteca estándar, como `abort` y `exit`, no pueden retornar. GCC lo sabe automáticamente. Algunos programas definen sus propias funciones que nunca retornan; declárense `noreturn` para informar al compilador. Por ejemplo:

```c
void fatal () __attribute__ ((noreturn));

void
fatal (/* ... */)
{
  /* ... */ /* Print error message. */ /* ... */
  exit (1);
}
```

`noreturn` indica al compilador que suponga que `fatal` no puede retornar. Puede entonces optimizar sin tener en cuenta qué sucedería si retornara. Esto mejora ligeramente el código y, sobre todo, ayuda a evitar advertencias espurias de variables sin inicializar.

`noreturn` no afecta a la ruta excepcional cuando existe: una función así marcada puede devolver el control a su llamante lanzando una excepción o llamando a `longjmp`.

Para conservar las trazas de pila, GCC nunca convierte en llamadas de cola las llamadas a funciones `noreturn`.

No se debe suponer que los registros guardados por la función llamante se restauran antes de llamar a una función `noreturn`.

No tiene sentido que una función `noreturn` tenga un tipo de retorno que no sea `void`.

<!-- @atindex @code{nothrow}
@cindex functions that do not throw exceptions -->

<!-- @item nothrow -->

#### `nothrow`

Este atributo se aplica a funciones.

`nothrow` indica al compilador que una función no puede lanzar excepciones. Por ejemplo, se puede garantizar que la mayoría de las funciones de la biblioteca estándar de C no las lanzan; `qsort` y `bsearch` son excepciones destacadas porque reciben punteros a funciones.

<!-- @atindex @code{null_terminated_string_arg}
@cindex character arrays, null-terminated -->

<!-- @item null_terminated_string_arg
@itemx null_terminated_string_arg (@var{N}) -->

#### `null_terminated_string_arg`

#### `null_terminated_string_arg (N)`

`null_terminated_string_arg` puede aplicarse a una función cuyo argumento `N` sea de tipo `char *` o `const char *`.

Indica que el argumento debe ser una cadena de estilo C terminada en nulo. En concreto, si el puntero no es nulo, la función puede recorrer el búfer referenciado buscando el primer byte cero.

Con el analizador activado mediante `-fanalyzer` y un puntero no nulo, se simula la búsqueda del primer byte cero en el búfer. Si este no está correctamente terminado, puede emitirse `-Wanalyzer-use-of-uninitialized-value` o `-Wanalyzer-out-of-bounds`.

Por ejemplo:

```c
char *example_1 (const char *p)
  __attribute__((null_terminated_string_arg (1)));
```

El analizador comprueba que las cadenas a las que apuntan los punteros no nulos pasados a la función estén correctamente terminadas.

Si el parámetro no puede ser nulo, conviene combinar este atributo con `nonnull`, por ejemplo:

```c
extern char *example_2 (const char *p)
  __attribute__((null_terminated_string_arg (1),
                 nonnull (1)));
```

Véase `nonnull` para más detalles y precauciones.

Si un atributo `access` de la función también hace referencia al argumento puntero, el modo `access-mode` es `read_only` o `read_write` y el argumento opcional `size-index` remite a un argumento de tamaño, este indica el tamaño máximo del acceso. Por ejemplo:

```c
[[gnu::null_terminated_string_arg (1),
  gnu::access (read_only, 1, 2),
  gnu::nonnull (1)]]
extern char *example_fn (const char *p, size_t n);
```

El analizador exige que el primer parámetro sea no nulo y que la cadena esté correctamente terminada en nulo o se pueda leer válidamente hasta el tamaño que indica el segundo parámetro.

<!-- @atindex @code{objc_nullability} -->

<!-- @item objc_nullability (@var{nullability kind}) @r{(Objective-C and Objective-C++ only)} -->

#### `objc_nullability (nullability kind)` (solo Objective-C y Objective-C++)

Este atributo se aplica solo a variables de tipo puntero.

Permite marcar el puntero con uno de cuatro valores que describen en qué condiciones puede valer `nil`. En general, sirve como representación interna de la admisión de nulos en propiedades y métodos, que se indica mediante palabras clave del lenguaje. No se recomienda usarlo directamente.

Si `nullability kind` es `"unspecified"` o `0`, no se conocen las condiciones en las que el puntero puede ser `nil`. Distinguir de forma explícita este estado evita falsos positivos en los diagnósticos.

Si `nullability kind` es `"nonnull"` o `1`, el puntero carece de significado si vale `nil` y el compilador puede emitir un diagnóstico si determina que tendrá ese valor.

Si `nullability kind` es `"nullable"` o `2`, el puntero puede valer `nil` y ese valor tiene significado.

`"resettable"` o `3` solo se utiliza en listas de atributos de propiedades. Indica que el método de escritura de la propiedad puede aceptar `nil`, lo que quizá restablezca la propiedad a un valor predeterminado, pero su método de lectura nunca puede devolver `nil` válidamente.

<!-- @atindex @code{objc_root_class} -->

<!-- @item objc_root_class @r{(Objective-C and Objective-C++ only)} -->

#### `objc_root_class` (solo Objective-C y Objective-C++)

Este atributo se aplica a clases de Objective-C y Objective-C++.

Marca la clase como clase raíz. El compilador puede omitir advertencias por falta de superclase y hacer comprobaciones adicionales de métodos obligatorios cuando proceda.

<!-- @atindex @code{optimize}
@cindex optimization, per-function
@cindex functions that are compiled with specific optimizations -->

<!-- @item optimize (@var{level}, @dots{})
@item optimize (@var{string}, @dots{}) -->

#### `optimize (level, ...)`

#### `optimize (string, ...)`

Este atributo se aplica a funciones.

`optimize` permite compilar la función con opciones de optimización distintas de las de la línea de órdenes. Los argumentos del atributo se comportan como si se añadieran al final de esa línea.

Los argumentos válidos son enteros constantes no negativos y cadenas. Cada argumento numérico indica un nivel `level` de optimización. Cada argumento `string` consta de uno o más segmentos separados por comas. Si un segmento comienza por `O`, se refiere a una opción como `-O0` o `-Os`. En caso contrario, se añade al prefijo `-f` para formar el nombre de una opción. Véanse las [opciones de optimización](03-12-optimizacion.md).

`#pragma GCC optimize` permite establecer las opciones de optimización de varias funciones. Véanse las [directivas pragma de opciones específicas de funciones](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Specific-Option-Pragmas.html).

Pasar varias cadenas separadas por comas equivale a separar los sufijos de las opciones con una coma (`,`) dentro de una sola cadena. No se permiten espacios dentro de las cadenas.

No todas las opciones de optimización con prefijo `-f` especificadas en el atributo tienen necesariamente efecto sobre la función. `optimize` debe usarse solo para depuración. No es adecuado para código de producción.

<!-- @atindex @code{packed}
@cindex packed data
@cindex alignment of structure fields -->

<!-- Bloque 0193, extend.texi 4144–4376 -->

<!-- @item packed -->

#### `packed`

Este atributo se puede aplicar a una definición de `struct`, `union` o `class` de C++, a uno de sus miembros, o a una definición de `enum`.

En un miembro de estructura, `packed` indica que debe tener la menor alineación posible: un bit para un campo de bits y un byte en los demás casos, salvo que se indique un valor mayor con `aligned`. No se aplica a objetos que no sean miembros.

En la estructura siguiente, el array miembro `x` queda empaquetado inmediatamente después de `a`, sin relleno intermedio:

```c
struct foo
{
  char a;
  int x[2] __attribute__ ((packed));
};
```

*Nota:* las series 4.1, 4.2 y 4.3 de GCC ignoraban `packed` en campos de bits de tipo `char`. Se corrigió en GCC 4.4, pero el cambio puede afectar a la disposición de la estructura. Véase `-Wpacked-bitfield-compat` para más información.

Aplicado a una definición completa de `struct`, `union` o `class` de C++, hace que se coloque cada miembro, excepto los campos de bits de anchura cero, de modo que se minimice la memoria necesaria. Equivale a aplicar `packed` a cada miembro.

En el ejemplo, los miembros de `struct my_packed_struct` están empaquetados entre sí, pero no la disposición interna del miembro `s`. Para empaquetarlo también, es necesario aplicar el atributo a `struct my_unpacked_struct`.

```c
struct my_unpacked_struct
{
  char c;
  int i;
};

struct [[gnu::__packed__]] my_packed_struct
{
  char c;
  int  i;
  struct my_unpacked_struct s;
  };
```

<!-- @opindex fshort-enums -->

Aplicado a un `enum`, indica que se debe usar el tipo entero más pequeño para representarlo. Especificar `-fshort-enums` en la línea de órdenes equivale a aplicar `packed` a todas las definiciones de `enum`.

Solo se puede especificar `packed` en la definición de un `enum`, `struct`, `union` o `class`, no en un `typedef` que no defina también el tipo correspondiente.

<!-- @atindex @code{patchable_function_entry}
@cindex extra NOP instructions at the function entry point
@cindex functions that have patchable entries -->

<!-- @item patchable_function_entry -->

#### `patchable_function_entry`

Este atributo se aplica a funciones.

Si el segmento de código del objetivo se puede hacer escribible en tiempo de ejecución, rellenar la entrada de la función con instrucciones NOP proporciona un mecanismo de instrumentación de uso general.

`patchable_function_entry` permite ajustar el número de NOP. La sintaxis de dos valores coincide con la opción `-fpatchable-function-entry=N,M`. Se generan `N` NOP y el punto de entrada se coloca antes de la instrucción NOP de índice `M`. Si se omite `M`, vale 0: el punto de entrada queda antes del primer NOP.

Si se activan globalmente las entradas modificables con `-fpatchable-function-entry=N,M`, se debe desactivar la instrumentación de todas las funciones del propio sistema de instrumentación mediante `patchable_function_entry (0)` para evitar recursión.

<!-- @atindex @code{persistent}
@cindex persistent data -->

<!-- @item persistent -->

#### `persistent`

Este atributo se aplica a variables.

Las variables marcadas `persistent` no son inicializadas por el código de arranque del entorno de ejecución de C, sino por el cargador del programa. Esto permite que su valor persista entre reinicios del procesador.

Este atributo es específico de objetivos ELF y depende de que el guion de enlace coloque correctamente las secciones con prefijo `.persistent`. En concreto, hace falta memoria no volátil que permita escritura.

<!-- @atindex @code{pure}
@cindex functions that have no side effects -->

<!-- @item pure -->

#### `pure`

Este atributo se aplica a funciones.

Las llamadas a funciones cuyo único efecto observable sobre el estado del programa es devolver un valor pueden admitir optimizaciones como la eliminación de subexpresiones comunes. Si se declaran con `pure`, GCC puede omitir algunas llamadas repetidas con los mismos valores de argumento.

`pure` impide que la función modifique el estado del programa que sea observable por medios distintos de examinar el valor de retorno. Sí permite leer objetos no volátiles y modificar valores de objetos si la modificación no afecta al valor de retorno ni al estado observable.

Por ejemplo:

```c
int hash (char *) __attribute__ ((pure));
```

Esto indica a GCC que las llamadas posteriores a `hash` con la misma cadena se pueden sustituir por el resultado de la primera, siempre que entre llamadas no cambie el estado observable por `hash`, incluido el contenido del array. Aunque `hash` tome un puntero no const, no puede modificar el array al que apunta ni ningún otro objeto de cuyo valor dependa el resto del programa. El llamante sí puede modificar el contenido del array entre llamadas sucesivas, lo que impide la optimización. Esta restricción se aplica también a objetos miembro referenciados por `this` en funciones miembro no estáticas de C++.

Ejemplos comunes de funciones puras son `strlen` y `memcmp`. Entre las no puras se encuentran las que tienen bucles infinitos o dependen de memoria volátil u otros recursos del sistema cuyo estado puede cambiar entre llamadas, como `feof` de C estándar en un entorno con varios hilos.

`pure` impone restricciones similares, pero menos estrictas que `const`: permite leer cualquier memoria no volátil, aunque cambie entre llamadas sucesivas. Se diagnostica la declaración de una función con ambos atributos. Como una función pura no puede tener efectos secundarios observables, no tiene sentido que devuelva `void`; esto también se diagnostica.

<!-- @atindex @code{reproducible}
@cindex functions that have no side effects -->

<!-- @item reproducible -->

#### `reproducible`

Este atributo se aplica a tipos de función.

Es el equivalente GNU del atributo `[[reproducible]]` de C23, que especifica punteros a funciones sin efectos e idempotentes según la definición de C23.

A diferencia del atributo estándar de C23, también puede especificarse entre los atributos de una declaración de función. En ese caso también se aplica al tipo de la función.

Las funciones reproducibles sin argumentos puntero o referencia, o que no modifican los objetos referenciados mediante esos argumentos, son similares a las funciones `pure`, salvo que `pure` también exige que la ejecución sea finita. Ambos tipos de funciones admiten la eliminación de subexpresiones comunes si no se modifica el estado global ni lo que es accesible por sus argumentos de tipo puntero o referencia. Solo una función `pure` admite la eliminación como código muerto cuando no se usa el resultado o solo se usa en código muerto. Se diagnostican las funciones reproducibles que devuelven `void` y que no tienen argumentos puntero o referencia, porque no pueden almacenar resultados ni provocar otros efectos secundarios observables.

Las funciones reproducibles con argumentos de tipo puntero o referencia pueden almacenar resultados adicionales mediante esos punteros, referencias o referencias a punteros.

<!-- @atindex @code{retain}
@cindex linker garbage collection -->

<!-- @item retain -->

#### `retain`

Este atributo se aplica a funciones y variables.

En objetivos ELF que admiten las OSABI GNU o FreeBSD, protege a la función o variable de la eliminación de secciones no utilizadas por el enlazador. Para ello, las funciones y variables que no se han colocado en secciones específicas, por ejemplo con `section`, `-ffunction-sections` o `-fdata-sections`, se colocan en secciones nuevas y únicas.

Esta función adicional requiere Binutils 2.36 o posterior.

<!-- @atindex @code{returns_nonnull} -->

<!-- @item returns_nonnull -->

#### `returns_nonnull`

Este atributo se aplica a funciones que devuelven un puntero.

`returns_nonnull` indica que la función debe devolver un puntero no nulo. Por ejemplo:

```c
[[gnu::returns_nonnull]]
extern void *mymalloc (size_t len);
```

Esto permite optimizar los llamantes sabiendo que el valor devuelto nunca será nulo.

<!-- @atindex @code{returns_twice}
@cindex functions that return more than once -->

<!-- @item returns_twice -->

#### `returns_twice`

Este atributo se aplica a funciones.

`returns_twice` indica que la función puede retornar más de una vez. Antes de llamarla, el compilador se asegura de que no haya ningún valor vivo en los registros, y advierte sobre las variables que podrían quedar alteradas tras el segundo retorno. Ejemplos: `setjmp` y `vfork`. La función complementaria al estilo de `longjmp`, si existe, puede necesitar el atributo `noreturn`.

<!-- @atindex @code{scalar_storage_order}
@cindex endianness
@cindex byte order -->

<!-- Bloque 0194, extend.texi 4377–4584 -->

<!-- @item scalar_storage_order ("@var{endianness}") -->

#### `scalar_storage_order ("endianness")`

Este atributo se aplica a una `union` o `struct`.

Establece el orden de almacenamiento de los campos escalares y de los campos array con elementos escalares. Se admiten `big-endian` y `little-endian`. No afecta a campos que sean una `union`, una `struct` o un array de `union` o `struct`. Esos campos pueden tener un orden de almacenamiento escalar distinto del tipo que los contiene.

A estos efectos, los campos puntero y vectorial no se consideran escalares, por lo que el atributo no los afecta.

Solo se admite en objetivos cuyo orden de almacenamiento escalar predeterminado sea uniforme: todos los escalares se almacenan en big-endian o todos en little-endian. Es el caso de la mayoría.

Los tipos cuyo orden de almacenamiento escalar sea inverso al del objetivo tienen restricciones adicionales:

- No se permite tomar la dirección de un campo escalar de una `union` o `struct` con orden inverso; hacerlo produce un error.
- Se permite tomar la dirección de un campo array de elementos escalares de una `union` o `struct` con orden inverso, pero se emite una advertencia, salvo con `-Wno-scalar-storage-order`.
- Se permite tomar la dirección de una `union` o `struct` con orden inverso.

El atributo se pierde al tomar la dirección de un escalar o de un array de elementos escalares, por lo que normalmente no funciona escribir de forma indirecta mediante esa dirección. El segundo caso se admite para poder copiar un bloque hacia el array o desde él.

Tampoco se admite usar la reinterpretación de tipos o los alias para alternar el orden de almacenamiento. Si se puede acceder a un objeto escalar mediante dos tipos que le asignan órdenes distintos, el comportamiento es indefinido.

<!-- @atindex @code{section}
@cindex functions in arbitrary sections
@cindex variables in arbitrary sections
@cindex program sections -->

<!-- @item section ("@var{section-name}") -->

#### `section ("section-name")`

Este atributo se aplica a funciones y variables.

Normalmente, el compilador coloca el código en la sección `text` y las variables en `data` o `bss`. A veces hacen falta más secciones, o se necesita colocar ciertas funciones o variables en secciones especiales. `section` especifica la sección en la que se coloca la función o variable. Por ejemplo:

```c
extern void foobar (void) __attribute__ ((section ("bar")));
```

Esto sitúa la función `foobar` en la sección `bar`.

Un ejemplo más complejo:

```c
struct duart a __attribute__ ((section ("DUART_A"))) = { 0 };
struct duart b __attribute__ ((section ("DUART_B"))) = { 0 };
char stack[10000] __attribute__ ((section ("STACK"))) = { 0 };
int init_data __attribute__ ((section ("INITDATA")));

main()
{
  /* Initialize stack pointer */
  init_sp (stack + sizeof (stack));

  /* Initialize initialized data */
  memcpy (&init_data, &data, &edata - &data);

  /* Turn on the serial ports */
  init_duart (&a);
  init_duart (&b);
}
```

Utilícese `section` con variables *globales*, no *locales*, como en el ejemplo.

Se puede usar `section` con variables globales inicializadas o no inicializadas. El enlazador exige que cada objeto se defina una sola vez, salvo las variables no inicializadas que se colocan provisionalmente en `common` (o `bss`) y pueden estar «definidas» varias veces. `section` cambia la sección de destino, y el enlazador puede dar un error si una variable no inicializada tiene varias definiciones. Se puede forzar su inicialización con `-fno-common` o `nocommon`.

Algunos formatos de archivo no admiten secciones arbitrarias, por lo que `section` no está disponible en todas las plataformas. Para colocar todo el contenido de un módulo en una sección concreta, conviene considerar los mecanismos del enlazador.

<!-- @atindex @code{sentinel}
@cindex variadic function sentinel
@cindex functions that have a null-terminated argument list -->

<!-- @item sentinel
@itemx sentinel (@var{position}) -->

#### `sentinel`

#### `sentinel (position)`

Este atributo se aplica a funciones.

Indica que se espera un `NULL` explícito como argumento de una llamada. Solo es válido en funciones variádicas. Por defecto, se espera el centinela como último argumento. Si se indica `position`, se ubica en esa posición contando hacia atrás desde el final de la lista de argumentos.

`[[gnu::sentinel]]` equivale a `[[gnu::sentinel(0)]]`.

En las funciones incorporadas `execl` y `execlp` se establece automáticamente con posición 0. En `execle`, la posición es 1.

En este contexto, un `NULL` válido es cero con cualquier tipo de puntero a objeto. Si el sistema define la macro `NULL` con un tipo entero, hace falta una conversión explícita. Al instalarse, GCC sustituye la cabecera del sistema `<stddef.h>` por una copia que redefine NULL de forma apropiada.

`-Wformat` activa las advertencias por centinelas incorrectos o ausentes.

<!-- @atindex @code{simd}
@cindex SIMD function cloning
@cindex functions that have SIMD clones -->

<!-- @item simd
@itemx simd("@var{mask}") -->

#### `simd`

#### `simd("mask")`

Este atributo se aplica a funciones.

Permite crear una o más versiones de la función que procesen varios argumentos con instrucciones SIMD en una sola invocación. Indica al compilador que puede suponer que esas versiones están disponibles durante el enlace, en la misma unidad de traducción o en otra. Las versiones dependen del objetivo y se describen en su documento Vector ABI. Véase [Vector ABI de x86_64](https://sourceware.org/glibc/wiki/libmvec?action=AttachFile&do=view&target=VectorABI.txt).

El argumento opcional `mask` puede valer `notinbranch` o `inbranch`; indica si se generan clones sin máscara o con máscara, respectivamente. Por defecto se generan todos.

El atributo se ignora si se especifica junto a una declaración que ya lleva `#pragma omp declare simd` y se utiliza `-fopenmp` o `-fopenmp-simd`.

<!-- @atindex @code{stack_protect}
@cindex stack protection
@cindex functions that should have stack protection -->

<!-- @item stack_protect -->

#### `stack_protect`

Este atributo se aplica a funciones.

Añade código de protección de la pila a la función si se ha especificado `-fstack-protector`, `-fstack-protector-strong` o `-fstack-protector-explicit`.

<!-- @atindex @code{strict_flex_array}
@cindex flexible array members -->

<!-- @item strict_flex_array (@var{level}) -->

#### `strict_flex_array (level)`

`strict_flex_array` puede aplicarse al campo final de tipo array de una estructura.

Determina cuándo tratar ese campo como miembro de array flexible al acceder a sus elementos. `level` debe ser un entero de 0 a 3.

`level` = 0 es el nivel menos estricto: todos los arrays finales de las estructuras se tratan como miembros de array flexible. `level` = 3 es el más estricto: solo se trata así un array final declarado como miembro de array flexible según C99 o posterior (`[]`).

Los dos niveles intermedios permiten código antiguo que usa la extensión de GCC para arrays de longitud cero (`[0]`) o arrays de un elemento (`[1]`) como miembros flexibles. Con `level` = 1 se tratan como flexibles `[]`, `[0]` y `[1]`; con `level` = 2, solo `[]` y `[0]`.

Se puede utilizar con o sin la opción `-fstrict-flex-arrays`. Si están presentes tanto la opción como el atributo, el atributo determina el nivel para ese campo final.

`strict_flex_array` interactúa con `-Wstrict-flex-arrays`. Véanse las [opciones de advertencias](03-09-advertencias.md).

<!-- @atindex @code{strub}
@cindex stack scrubbing -->

<!-- Bloque 0195, extend.texi 4585–4826 -->

<!-- @item strub -->

#### `strub`

Este atributo se aplica a tipos y también puede aparecer en declaraciones de variables y funciones.

`strub` define propiedades de borrado de pila para funciones y variables. Ello permite sobrescribir con ceros los marcos de pila de funciones que acceden a datos sensibles cuando retornan o propagan una excepción. Se puede activar de forma explícita, seleccionando un modo `strub` para la función, o implícita, mediante variables `strub`.

Al ser un atributo de tipo, se asocia a los tipos incluso cuando se especifica en declaraciones de funciones y variables. Aplicado a un tipo de función, acepta un argumento de cadena opcional. Aplicado a un tipo puntero a función, el argumento opcional se propaga al tipo de función si se indica.

```c
/* A strub variable.  */
int __attribute__ ((strub)) var;
/* A strub variable that happens to be a pointer.  */
__attribute__ ((strub)) int *strub_ptr_to_int;
/* A pointer type that may point to a strub variable.  */
typedef int __attribute__ ((strub)) *ptr_to_strub_int_type;

/* A declaration of a strub function.  */
extern int __attribute__ ((strub)) foo (void);
/* A pointer to that strub function.  */
int __attribute__ ((strub ("at-calls"))) (*ptr_to_strub_fn)(void) = foo;
```

Una función asociada al modo `at-calls` (`strub("at-calls")` o simplemente `strub`) cambia de interfaz. Sus llamantes se adaptan al cambio y sobrescriben con ceros el espacio de pila usado por la función llamada después de que esta retorne. El cambio hace que el tipo de la función sea incompatible con otro tipo equivalente sin el atributo. Por ello, *todas* las declaraciones y todos los tipos que se puedan usar para llamarla deben asociarse a ese modo strub.

Una función asociada a `internal` (`strub("internal")`) conserva su interfaz y la compatibilidad de tipos, pero puede convertirse en una función envoltorio que llama al cuerpo con una interfaz personalizada. El envoltorio borra el espacio de pila utilizado por el cuerpo, pero no el suyo propio. Los argumentos y valores de retorno pueden quedar sin borrar, incluso si se llama a la función desde otra que habilita `strub`. Por ello, al compilar con `-fstrub=strict`, un contexto `strub` no puede llamar a funciones `internal`.

```c
/* A declaration of an internal-strub function.  */
extern int __attribute__ ((strub ("internal"))) bar (void);

int __attribute__ ((strub))
baz (void)
{
  /* Ok, foo was declared above as an at-calls strub function.  */
  foo ();
  /* Not allowed in strict mode, otherwise allowed.  */
  bar ();
}
```

Una variable de asignación automática marcada `strub` hace que se habilite `strub` en la función inmediatamente envolvente.

Una variable de asignación estática marcada `strub` hace que se habilite `strub` en las funciones que la *leen* mediante su tipo de datos `strub`. Leer desreferenciando un puntero a un tipo `strub` tiene el mismo efecto. El atributo no se propaga de un tipo compuesto a los tipos de sus componentes, por lo que puede no conseguirse el efecto previsto con tipos no escalares.

Para seleccionar un modo habilitado cuando la función no tiene uno explícito y lo adquiere por variables o punteros a datos `strub`, la función debe satisfacer los requisitos de viabilidad del modo `internal` descritos más abajo, incluso si `at-calls` también es viable y se elige por ser más eficiente.

```c
/* zapme is implicitly strub-enabled because of strub variables.
   Optimization may change its strub mode, but not the requirements.  */
static int
zapme (int i)
{
  /* A local strub variable enables strub.  */
  int __attribute__ ((strub)) lvar;
  /* Reading strub data through a pointer-to-strub enables strub.  */
  lvar = * (ptr_to_strub_int_type) &i;
  /* Writing to a global strub variable does not enable strub.  */
  var = lvar;
  /* Reading from a global strub variable enables strub.  */
  return var;
}
```

Un contexto `strub` es el cuerpo, no la interfaz, de una función con `strub` habilitado, explícitamente mediante `at-calls` o `internal`, o implícitamente por variables `strub` u opciones de línea de órdenes.

El espacio de pila de una función cuyo tipo está asociado al modo `disabled` (`strub("disabled")`) no se borra. Estas funciones *no* se pueden llamar desde contextos `strub`.

Para que una función se pueda llamar desde contextos `strub` sin que se borre su espacio de pila, asóciese al modo `callable` (`strub("callable")`).

Si no se asigna a una función ningún modo `strub`, explícita ni implícitamente, el modo por defecto es `callable`. Con `-fstrub=strict` el valor por defecto es `disabled`.

```c
[[gnu::strub("callable")]] extern int bac (void);
[[gnu::strub("disabled")]] extern int bad (void);
 /* Implicitly disabled with -fstrub=strict, otherwise callable.  */
extern int bah (void);

[[gnu::strub]]
int
bal (void)
{
  /* Not allowed, bad is not strub-callable.  */
  bad ();
  /* Ok, bac is strub-callable.  */
  bac ();
  /* Not allowed with -fstrub=strict, otherwise allowed.  */
  bah ();
}
```

Los tipos de función marcados `callable` y `disabled` no son compatibles entre sí, pero sus interfaces subyacentes sí. Por tanto, es seguro convertir punteros entre esos tipos y usarlos, o usar declaraciones alternativas, para llamarlas. Las interfaces también son intercambiables con `internal`, pero no con `at-calls`. Añadir `internal` a un tipo puntero no hace que la función apuntada borre su pila.

```c
void __attribute__ ((strub))
bap (void)
{
  /* Assign a callable function to pointer-to-disabled.
     Flagged as not quite compatible with -Wpedantic.  */
  int __attribute__ ((strub ("disabled"))) (*d_p) (void) = bac;
  /* Not allowed: calls disabled type in a strub context.  */
  d_p ();

  /* Assign a disabled function to pointer-to-callable.
     Flagged as not quite compatible with -Wpedantic.  */
  int __attribute__ ((strub ("callable"))) (*c_p) (void) = bad;
  /* Ok, safe.  */
  c_p ();

  /* Assign an internal function to pointer-to-callable.
     Flagged as not quite compatible with -Wpedantic.  */
  c_p = bar;
  /* Ok, safe.  */
  c_p ();

  /* Assign an at-calls function to pointer-to-callable.
     Flaggged as incompatible.  */
  c_p = bal;
  /* The call through an interface-incompatible type will not use the
     modified interface expected by the at-calls function, so it is
     likely to misbehave at runtime.  */
  c_p ();
}
```

Los contextos `strub` nunca se integran en línea en contextos que no sean `strub`. Si se divide una función `internal`, a menudo se puede integrar en línea el envoltorio, pero nunca el cuerpo envuelto. Una función `always_inline` no se envuelve, aunque se le haya asignado explícitamente `internal`; el cuerpo se integra en línea como exige el atributo.

```c
inline int __attribute__ ((strub ("at-calls")))
inl_atc (void)
{
  /* This body may get inlined into strub contexts.  */
}

inline int __attribute__ ((strub ("internal")))
inl_int (void)
{
  /* This body NEVER gets inlined, though its wrapper may.  */
}

inline int __attribute__ ((strub ("internal"), always_inline))
inl_int_ali (void)
{
  /* No internal wrapper, so this body ALWAYS gets inlined,
     but it cannot be called from non-strub contexts.  */
}

void __attribute__ ((strub ("disabled")))
bat (void)
{
  /* Not allowed, cannot inline into a non-strub context.  */
  inl_int_ali ();
}
```

<!-- @cindex strub eligibility and viability -->

Algunas opciones `-fstrub=*` habilitan modos `strub` implícitamente cuando son viables. Un modo solo es viable para una función si esta es apta para él y se satisfacen las demás condiciones detalladas a continuación. Si la función no es apta, cualquier intento de asociarla explícitamente al modo se rechaza con un error. Si es apta, puede asignársele explícitamente mediante el atributo, pero la asignación implícita mediante opciones puede exigir requisitos adicionales.

Una función no es apta para el modo `at-calls` si se solicita explícitamente otro modo `strub`, si lleva `noipa` o si llama a `__builtin_apply_args`. Si no se solicita mediante el tipo de la función, `at-calls` solo es viable para una función apta si no es visible desde otras unidades de traducción, no se toma su dirección y nunca se la llama sustituyendo su tipo de función.

```c
/* bar is eligible for at-calls strub mode,
   but not viable for that mode because it is visible to other units.
   It is eligible and viable for internal strub mode.  */
void bav () {}

/* setp is eligible for at-calls strub mode,
   but not viable for that mode because its address is taken.
   It is eligible and viable for internal strub mode.  */
void setp (void) { static void (*p)(void); = setp; }
```

<!-- Bloque 0196, extend.texi 4827–5060 -->

Una función no es apta para el modo `internal` de `strub` si se solicita explícitamente otro modo `strub` o si lleva `noipa`. Para una función `always_inline` basta con esos requisitos. Salvo si es `always_inline`, no es apta si lleva `noclone`, usa extensiones como etiquetas no locales, saltos calculados, interfaces alternativas de paso de argumentos variables, `__builtin_next_arg` o `__builtin_return_address`, o recibe demasiados argumentos (unos 64 Ki). En el modo `internal` son viables todas las funciones aptas.

```c
/* flop is not eligible, thus not viable, for at-calls strub mode.
   Likewise for internal strub mode.  */
__attribute__ ((noipa)) void flop (void) {}

/* flip is eligible and viable for at-calls strub mode.
   It would be ineligible for internal strub mode, because of noclone,
   if it weren't for always_inline.  With always_inline, noclone is not
   an obstacle, so it is also eligible and viable for internal strub
   mode.  */
inline __attribute__ ((noclone, always_inline)) void flip (void) {}
```

<!-- @atindex @code{symver}
@cindex symbol versioning -->

<!-- @item symver ("@var{name2}@@@var{nodename}") -->

#### `symver ("name2@nodename")`

Este atributo se aplica a funciones.

En objetivos ELF crea una versión de un símbolo. `name2` es el nombre real por el que se hará referencia al símbolo desde el exterior. `nodename` debe ser el nombre de un nodo del guion de versiones que se proporciona al enlazador al construir una biblioteca compartida. El símbolo versionado debe estar definido y exportarse con visibilidad predeterminada.

El ejemplo produce la directiva `.symver foo_v1, foo@VERS_1` en la salida de ensamblador:

```c
[[gnu::__symver__ ("foo@VERS_1")]] int
foo_v1 (void)
{
}
```

También se pueden definir varias versiones de un símbolo, a partir de Binutils 2.35:

```c
[[gnu::__symver__ ("foo@VERS_2"), gnu::__symver__ ("foo@VERS_3")]]
int symver_foo_v1 (void)
{
}
```

El ejemplo crea `symver_foo_v1`, que será tanto la versión `VERS_2` como la `VERS_3` de `foo`.

Con una versión anterior de Binutils es necesario utilizar un alias:

```c
__attribute__ ((__symver__ ("foo@VERS_2")))
int foo_v1 (void)
{
  return 0;
}

__attribute__ ((__symver__ ("foo@VERS_3")))
__attribute__ ((alias ("foo_v1")))
int symver_foo_v1 (void);
```

Por último, con el parámetro `"name2@@nodename"`, además de crear una versión del símbolo como con `"name2@nodename"`, el enlazador utiliza esa versión para resolver `name2`.

<!-- @atindex @code{tainted_args}
@cindex tainted arguments
@cindex functions that have tainted arguments -->

<!-- @item tainted_args -->

#### `tainted_args`

Este atributo se aplica a funciones.

`tainted_args` indica que la función se llama de un modo que exige validar sus argumentos, por ejemplo, en una llamada al sistema de un kernel. Puede considerarse parte de la superficie de ataque del programa. El atributo se puede usar tanto en declaraciones de funciones como en declaraciones de campos que contienen punteros a funciones. En este último caso, se considera que cualquier función usada como inicializador del campo recibe argumentos de origen no fiable.

Con `-fanalyzer`, el analizador presta especial atención a estas funciones y puede emitir las advertencias controladas por `-Wanalyzer-tainted-allocation-size`, `-Wanalyzer-tainted-array-index`, `-Wanalyzer-tainted-divisor`, `-Wanalyzer-tainted-offset` y `-Wanalyzer-tainted-size`.

<!-- @atindex @code{target}
@cindex target-specific code generation attributes -->

<!-- @item target (@var{string}, @dots{}) -->

#### `target (string, ...)`

Este atributo se aplica a funciones.

Varios generadores de código admiten `target` para compilar una función con opciones de objetivo distintas de las indicadas en la línea de órdenes. Se ignoran las opciones de objetivo originales. Se pueden proporcionar una o más cadenas como argumentos. Cada cadena consta de uno o más sufijos separados por comas que, añadidos al prefijo `-m`, forman una opción dependiente de la máquina. Véanse las [opciones específicas del objetivo](03-20-objetivos.md).

`target` permite, por ejemplo, compilar una función para un juego de instrucciones (ISA) distinto del predeterminado. `#pragma GCC target` permite especificar opciones de objetivo para varias funciones. Véanse las [directivas pragma de opciones específicas de funciones](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Specific-Option-Pragmas.html).

En x86, por ejemplo, se puede declarar una función con `target("sse4.1,arch=core2")` y otra con `target("sse4a,arch=amdfam10")`. Equivale a compilar la primera con `-msse4.1` y `-march=core2` y la segunda con `-msse4a` y `-march=amdfam10`. Es responsabilidad de quien programa que la función solo se invoque en máquinas compatibles con el juego de instrucciones elegido, por ejemplo mediante `cpuid` en x86 para determinar los bits de características y la familia de arquitectura.

```c
int core2_func (void) __attribute__ ((__target__ ("arch=core2")));
int sse3_func (void) __attribute__ ((__target__ ("sse3")));
```

Pasar varias cadenas separadas por comas equivale a separar los sufijos de las opciones con una coma (`,`) dentro de una sola cadena. No se permiten espacios dentro de las cadenas.

Las opciones admitidas dependen del objetivo. Véanse los atributos de [x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Attributes.html), [PowerPC](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/PowerPC-Attributes.html), [ARM](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/ARM-Attributes.html), [AArch64](#atributos-de-aarch64), [LoongArch](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/LoongArch-Attributes.html) y [S/390](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/S_002f390-Attributes.html).

En los objetivos que admiten varias versiones de función mediante `target` (x86), C++ permite declarar varias funciones con la misma firma y distintos valores de `target`, y el enlazador dinámico elige la versión correcta. En el siguiente ejemplo se generan dos versiones con nombres decorados distintos y un resolutor ifunc que selecciona la versión que se asignará al símbolo `func`.

```c
int func (void) __attribute__ ((target ("arch=core2"))) { return 1; }
int func (void) __attribute__ ((target ("sse3"))) { return 2; }
```

En una misma definición de función con varias versiones no se pueden combinar declaraciones marcadas con `target` y declaraciones marcadas con `target_clones`.

Véase [Varias versiones de una función](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Multiversioning.html).

<!-- @atindex @code{target_version}
@cindex function multiversioning -->

<!-- @item target_version (@var{option}) -->

#### `target_version (option)`

Este atributo se aplica a funciones.

En los objetivos que admiten varias versiones mediante `target_version` (AArch64, LoongArch y RISC-V), en C o C++ se pueden declarar varias funciones con `target_version` o `target_clones` para definir un conjunto de versiones de una función.

Véase [Varias versiones de una función](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Multiversioning.html).

<!-- @atindex @code{target_clones}
@cindex function multiversioning -->

<!-- @item target_clones (@var{options}) -->

#### `target_clones (options)`

Este atributo se aplica a funciones.

`target_clones` especifica que se deben crear varias versiones de una función, compiladas con opciones de objetivo distintas de las de la línea de órdenes.

En x86 y PowerPC, las opciones admitidas y las restricciones son las mismas que para `target`. Para LoongArch, véase la sintaxis en [Atributos de LoongArch](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/LoongArch-Attributes.html).

En x86, por ejemplo, se puede compilar una función con `target_clones("sse4.1,avx")`. GCC crea dos clones, uno compilado con `-msse4.1` y otro con `-mavx`.

En PowerPC, se puede compilar una función con `target_clones("cpu=power9,default")`. GCC crea dos clones, uno compilado con `-mcpu=power9` y otro con las opciones predeterminadas. GCC debe estar configurado para utilizar GLIBC 2.23 o posterior.

`target_clones` se comporta de modo parecido en los objetivos con `target_version` (AArch64, LoongArch y RISC-V). Acepta varios argumentos y genera un clon versionado por cada uno. Una función marcada con `target_clones` equivale a duplicar la función para cada cadena de versión válida y marcar cada versión con `target_version`. Por ello, se pueden combinar definiciones con `target_clones` con definiciones con `target_version` y con otras definiciones con `target_clones`.

En estos objetivos, las opciones admitidas y las restricciones son las mismas que para `target_version`.

Véase [Varias versiones de una función](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Multiversioning.html).

<!-- @atindex @code{tls_model} -->

<!-- @item tls_model ("@var{tls_model}") -->

#### `tls_model ("tls_model")`

Este atributo se aplica a variables.

`tls_model` determina el modelo de [almacenamiento local de hilo](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Thread-Local.html) de una variable `__thread` y prevalece sobre `-ftls-model=` para esa variable. El argumento `tls_model` debe ser `global-dynamic`, `local-dynamic`, `initial-exec` o `local-exec`.

No todos los objetivos admiten este atributo.

<!-- @atindex @code{transparent_union}
@cindex transparent unions -->

<!-- Bloque 0197, extend.texi 5061–5313 -->

<!-- @item transparent_union -->

#### `transparent_union`

Este atributo se aplica a definiciones de tipos `union`.

Si un parámetro de función tiene ese tipo unión, las llamadas a la función se tratan de forma especial.

En primer lugar, el argumento correspondiente a una unión transparente puede ser de cualquier tipo presente en la unión, sin conversión explícita. Si la unión contiene un puntero, el argumento también puede ser una constante de puntero nulo o una expresión de tipo puntero a void. Si contiene un tipo puntero a void, se admite cualquier expresión de tipo puntero. Si el miembro es puntero, se deben respetar calificadores como `const` sobre el tipo apuntado, como en las conversiones de punteros ordinarias.

En segundo lugar, el argumento se pasa según la convención de llamada del primer miembro de la unión transparente y no según la de la unión. Para que funcione, todos los miembros deben tener la misma representación en la máquina.

Las uniones transparentes se diseñaron para funciones de biblioteca con varias interfaces por razones de compatibilidad. Supóngase que `wait` debe admitir `int *` para ajustarse a POSIX y `union wait *` para ajustarse a 4.1BSD. Si el parámetro de `wait` fuera `void *`, aceptaría ambos argumentos, pero también punteros de cualquier otro tipo, y la comprobación de tipos sería menos útil. En su lugar, `<sys/wait.h>` podría definir la interfaz de la siguiente forma:

```c
typedef union __attribute__ ((__transparent_union__))
  {
    int *__ip;
    union wait *__up;
  } wait_status_ptr_t;

pid_t wait (wait_status_ptr_t);
```

Esta interfaz acepta argumentos de tipo `int *` o `union wait *` y utiliza la convención de llamada de `int *`. El programa puede llamar a `wait` con argumentos de cualquiera de los dos tipos:

```c
int w1 () { int w; return wait (&w); }
int w2 () { union wait w; return wait (&w); }
```

Con esta interfaz, la implementación de `wait` podría ser la siguiente:

```c
pid_t wait (wait_status_ptr_t p)
{
  return waitpid (-1, p.__ip, 0);
}
```

<!-- @atindex @code{unavailable} -->

<!-- @item unavailable
@itemx unavailable (@var{msg}) -->

#### `unavailable`

#### `unavailable (msg)`

`unavailable` se puede aplicar a funciones, variables, tipos o enumeradores.

Emite un error si la entidad a la que se aplica se utiliza en cualquier parte del archivo fuente. Es útil para señalar entidades retiradas de una variante concreta de la interfaz. Salvo que emite un error en vez de una advertencia, se comporta como `deprecated`.

<!-- @atindex @code{uninitialized} -->

<!-- @item uninitialized -->

#### `uninitialized`

Este atributo se aplica a variables con almacenamiento automático.

Indica que el compilador no debe inicializar automáticamente la variable si se utiliza `-ftrivial-auto-var-init`.

Con `-ftrivial-auto-var-init`, el compilador inicializa todas las variables automáticas sin inicializador explícito. Estas inicializaciones adicionales pueden aumentar el coste en tiempo de ejecución, en ocasiones de forma considerable. El atributo permite excluir variables concretas de esa inicialización para reducir ese coste.

El atributo no tiene efecto sin `-ftrivial-auto-var-init`.

<!-- @atindex @code{unsequenced}
@cindex functions that have no side effects -->

<!-- @item unsequenced -->

#### `unsequenced`

Este atributo de tipo puede aparecer tanto en declaraciones de funciones como en declaraciones de tipos de función.

Es el equivalente GNU de `[[unsequenced]]` de C23. Especifica punteros a funciones sin efectos, idempotentes, sin estado e independientes según C23.

A diferencia del atributo estándar de C23, también se puede especificar entre los atributos de declaraciones de funciones, y se aplica a sus tipos incluso entonces.

Las funciones `unsequenced` que no tienen argumentos puntero o referencia se parecen a las funciones `const`, salvo que `const` también exige que la ejecución sea finita. Ambos tipos de funciones admiten la eliminación de subexpresiones comunes, pero solo las `const` admiten la eliminación como código muerto si no se usa el resultado o solo se usa en código muerto. Se diagnostican las funciones `unsequenced` que devuelven `void` y que no tienen argumentos puntero o referencia: no pueden almacenar resultados ni provocar otros efectos secundarios observables.

Las funciones `unsequenced` con argumentos puntero o referencia pueden examinar objetos o almacenar resultados adicionales mediante los punteros, las referencias o las referencias a punteros que se les pasen.

`unsequenced` impone más restricciones que `reproducible` y menos que `const`. Por eso, durante la optimización, `const` prevalece sobre `unsequenced`, que a su vez prevalece sobre `reproducible`.

<!-- @atindex @code{unused}
@cindex unused entities -->

<!-- @item unused -->

#### `unused`

Este atributo se puede aplicar a funciones, variables, campos de estructuras, declaraciones de tipos o etiquetas.

Aplicado a una función, variable, campo o etiqueta, indica que puede no utilizarse. Suprime las advertencias normales de GCC sobre entidades que no se utilizan.

Aplicado a un tipo, incluida una `union` o `struct`, indica que las variables de ese tipo pueden no utilizarse. GCC no advierte sobre estas variables, aunque parezcan no hacer nada. Es frecuente en clases de bloqueo o de hilos, que se suelen definir sin referenciarlas después, pero cuyos constructores y destructores realizan operaciones de gestión no triviales.

`unused` en etiquetas está pensado para código generado por un programa que puede contener etiquetas no utilizadas y compilarse con `-Wall`. Normalmente no es apropiado en código escrito a mano, aunque puede ser útil si el código que salta a la etiqueta está dentro de un condicional `#ifdef`.

<!-- @atindex @code{used}
@cindex used entities -->

<!-- @item used -->

#### `used`

`used` se aplica a funciones y variables.

Aplicado a una función, exige emitir su código aunque parezca que no se hace referencia a ella. Esto es útil, por ejemplo, si solo se la referencia desde ensamblador en línea.

En una función miembro de una plantilla de clase C++, también hace que se instancie la función cuando se instancia la clase.

En una variable de almacenamiento estático, exige que se emita la variable aunque parezca que no se hace referencia a ella.

En un miembro de datos estático de una plantilla de clase C++, también hace que se instancie el miembro cuando se instancia la clase.

<!-- @atindex @code{vector_size}
@cindex vector types -->

<!-- @item vector_size (@var{bytes}) -->

#### `vector_size (bytes)`

`vector_size` se puede aplicar a declaraciones de tipos, variables y funciones.

En una declaración de variable se aplica al tipo de la variable; en una declaración de función, al tipo devuelto.

Indica el tamaño del vector en bytes. El tipo al que se aplica se denomina *tipo base*. El argumento `bytes` debe ser un múltiplo del tamaño del tipo base, y dicho factor debe ser una potencia positiva de dos. Por ejemplo, las siguientes declaraciones con la sintaxis tradicional:

```c
typedef __attribute__ ((vector_size (32))) int int_vec32_t ;
typedef __attribute__ ((vector_size (32))) int* int_vec32_ptr_t;
typedef __attribute__ ((vector_size (32))) int int_vec32_arr3_t[3];
```

o estas declaraciones con la sintaxis estándar:

```c
typedef int int_vec32_t [[gnu::vector_size (32)]];
typedef int * int_vec32_ptr_t [[gnu::vector_size (32)]];
typedef int int_vec32_arr3_t[3] [[gnu::vector_size (32)]];
```

definen `int_vec32_t` como un tipo vectorial de 32 bytes compuesto por unidades del tamaño de `int`. Si `int` ocupa 4 bytes, el vector tiene ocho unidades de cuatro bytes. El modo de las variables de tipo `int_vec32_t` es `V8SI`. `int_vec32_ptr_t` se define como puntero a un vector de ese tipo e `int_vec32_arr3_t` como array de tres vectores de ese tipo.

Ejemplo con una declaración de función:

```c
__attribute__ ((vector_size (16))) float get_flt_vec16 (void);
```

El código declara `get_flt_vec16` como una función que devuelve un vector de 16 bytes con tipo base `float`.

En este ejemplo:

```c
int foo [[gnu::vector_size (16)]];
```

el compilador establece para `foo` un modo de 16 bytes dividido en unidades del tamaño de `int`. Si `int` tiene 32 bits, `foo` es un vector de cuatro unidades de cuatro bytes y su modo es `V4SI`.

El atributo solo se aplica a tipos base escalares enteros o de coma flotante, aunque con esta construcción se permiten arrays, punteros y valores de retorno de funciones.

No se admite aplicar el atributo a agregados, aunque tengan el mismo tamaño que el escalar correspondiente. Por ejemplo, esta declaración:

```c
struct S { int a; };
struct S  __attribute__ ((vector_size (16))) foo;
```

no es válida aunque la estructura y `int` tengan el mismo tamaño.

<!-- Bloque 0198, extend.texi 5314–5581 -->

Véanse las [extensiones vectoriales](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Vector-Extensions.html) para más detalles sobre la manipulación de objetos de tipo vectorial.

<!-- @atindex @code{visibility}
@cindex visibility of symbols
@cindex linker visibility -->

<!-- @item visibility ("@var{visibility_type}") -->

#### `visibility ("visibility_type")`

Este atributo se puede aplicar a funciones, variables y tipos.

Afecta al enlace de la declaración en la que aparece. `visibility_type` admite cuatro valores: `default`, `hidden`, `protected` e `internal`.

```c
[[gnu::visibility ("protected")]]
void f () { /* Do something. */; }

int i [[gnu::visibility ("hidden")]];
```

Los valores de `visibility_type` corresponden a los ajustes de visibilidad de la ABI genérica de ELF.

<!-- @c keep this list of visibilities in alphabetical order. -->

<!-- @item default -->

##### `default`

La visibilidad predeterminada es la normal para el formato de archivo objeto. Con este valor, el atributo puede prevalecer sobre otras opciones que cambien la visibilidad que se presupone para una entidad.

En ELF, la visibilidad predeterminada hace que la declaración se pueda ver desde otros módulos. En bibliotecas compartidas, también permite reemplazar la entidad declarada.

En Darwin, la visibilidad predeterminada indica que la declaración es visible desde otros módulos.

La visibilidad predeterminada corresponde al «enlace externo» en el lenguaje.

<!-- @item hidden -->

##### `hidden`

La visibilidad oculta indica una forma de enlace denominada «enlace oculto». Dos declaraciones con enlace oculto se refieren al mismo objeto si pertenecen al mismo objeto compartido.

<!-- @item internal -->

##### `internal`

La visibilidad interna se parece a la oculta, pero añade semántica específica del procesador. Salvo que la psABI indique otra cosa, en GCC significa que una función *nunca* se llama desde otro módulo. Una función oculta no se puede referenciar directamente desde otro módulo, pero sí indirectamente mediante un puntero. Al saber que una función no se llama desde fuera del módulo, GCC puede omitir, por ejemplo, la carga de un registro PIC porque la función llamante ya ha cargado el valor correcto.

<!-- @item protected -->

##### `protected`

La visibilidad protegida se parece a la predeterminada, salvo que las referencias en el módulo que define la entidad se resuelven a su propia definición. Otro módulo no puede reemplazar la entidad declarada.

Muchos objetivos ELF, pero no todos, admiten las cuatro visibilidades: deben disponer de la pseudoinstrucción `.visibility` en el ensamblador. La visibilidad predeterminada se admite en todos. En Darwin se admite la visibilidad oculta.

El atributo debe aplicarse solo a declaraciones que, sin él, tendrían enlace externo. Se debe usar de manera coherente: una entidad no debe declararse con valores distintos de visibilidad.

Como los tipos en C++ tienen enlace, el atributo se aplica a tipos, funciones y objetos. Una clase no puede tener mayor visibilidad que los tipos de sus miembros de datos no estáticos ni que sus clases base. La visibilidad predeterminada de los miembros es la de la clase. Una declaración sin visibilidad explícita está limitada por la visibilidad de su tipo.

En C++ se puede aplicar el atributo a funciones miembro y variables miembro estáticas. Si se sabe que un método o una variable estática solo se debe utilizar desde un objeto compartido, se le puede asignar visibilidad oculta y dejar el resto de la clase con la visibilidad predeterminada. Se debe respetar la regla de definición única. Por ejemplo, normalmente no es útil ocultar un método en línea sin ocultar toda la clase.

En C++ también se puede aplicar a una declaración de espacio de nombres.

```c
namespace nspace1 __attribute__ ((visibility ("protected")))
{ /* Do something. */; }
```

En ese caso, solo afecta a ese cuerpo del espacio de nombres, no a las demás definiciones del mismo espacio. Equivale a utilizar `#pragma GCC visibility` antes y después de definirlo. Véanse las [directivas pragma de visibilidad](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Visibility-Pragmas.html).

En C++, si un argumento de plantilla tiene una visibilidad limitada, esta restricción se propaga implícitamente a la instanciación. En caso contrario, las instanciaciones y especializaciones heredan la visibilidad de su plantilla.

Si se especifica la visibilidad tanto de la plantilla como de la clase que la contiene, se utiliza la de la plantilla.

En C++ también se puede aplicar a tipos class, struct, union y enum. A diferencia de otros atributos de tipo, se debe colocar entre la palabra clave inicial y el nombre del tipo, no después del cuerpo.

La visibilidad del tipo se aplica a entidades asociadas a la clase con enlace vago, como la tabla virtual y el nodo typeinfo. En particular, si se lanza una clase como excepción en un objeto compartido y se captura en otro, debe tener la visibilidad predeterminada. De lo contrario, ambos objetos no pueden usar el mismo nodo typeinfo y falla el manejo de excepciones.

<!-- @cindex @code{warn_if_not_aligned} attribute
@cindex alignment of structure fields -->

<!-- @item warn_if_not_aligned (@var{alignment}) -->

#### `warn_if_not_aligned (alignment)`

Este atributo se aplica a campos de estructuras.

Establece un umbral de alineación en bytes. Si la alineación del campo es inferior, se emite una advertencia.

Por ejemplo:

```c
struct foo
{
  int i1;
  int i2;
  unsigned long long x __attribute__ ((warn_if_not_aligned (16)));
};
```

Esto hace que se emita una advertencia para `struct foo`, como `warning: alignment 8 of 'struct foo' is less than 16`. También se emite una advertencia como `warning: 'x' offset 8 in 'struct foo' isn't aligned to 16` si el desplazamiento del campo no está alineado:

```c
struct __attribute__ ((aligned (16))) foo
{
  int i1;
  int i2;
  unsigned long long x __attribute__ ((warn_if_not_aligned (16)));
};
```

El atributo también se puede aplicar a una declaración typedef, en cuyo caso afecta a todos los campos de estructura de ese tipo.

Por ejemplo:

```c
typedef unsigned long long __u64
  [[gnu::aligned (4), gnu::warn_if_not_aligned (8)]];

struct foo
{
  int i1;
  int i2;
  __u64 x;
};
```

Este código se comporta de manera similar al primer ejemplo.

Se puede desactivar la advertencia con `-Wno-if-not-aligned`.

<!-- @atindex @code{warn_unused_result}
@cindex unused function result
@cindex functions whose return value must be used -->

<!-- @item warn_unused_result -->

#### `warn_unused_result`

Este atributo se aplica a funciones.

`warn_unused_result` emite una advertencia si quien llama a la función no utiliza el valor devuelto. Resulta útil para funciones en las que no comprobar el valor devuelto supone un problema de seguridad o es siempre un error, como `realloc`.

```c
[[gnu::warn_unused_result]] int fn (void);
int foo (void)
{
  if (fn () < 0) return -1;
  fn ();
  return 0;
}
```

Esto emite una advertencia en la línea 5.

<!-- @atindex @code{weak}
@cindex weak symbols -->

<!-- @item weak -->

#### `weak`

Este atributo se aplica a declaraciones de funciones y variables.

`weak` hace que se emita la declaración de un símbolo externo como símbolo débil en vez de global. Sirve principalmente para definir funciones de biblioteca que el código del usuario puede reemplazar, aunque también se puede usar en declaraciones de otras entidades. El símbolo que lo reemplaza debe tener el mismo tipo y, si designa una variable, el mismo tamaño y alineación. Se admiten símbolos débiles en objetivos ELF y en objetivos a.out cuando se utilizan el ensamblador y el enlazador GNU.

<!-- @atindex @code{weakref}
@cindex weak symbols -->

<!-- @item weakref
@itemx weakref ("@var{target}") -->

#### `weakref`

#### `weakref ("target")`

Este atributo se aplica a declaraciones de funciones o variables.

`weakref` marca una declaración como referencia débil. Sin argumentos, debe acompañarse de un atributo `alias` que indique el símbolo de destino. También se puede dar `target` como argumento a `weakref` para identificar la definición de destino. El destino debe tener el mismo tipo que la declaración y, si designa una variable, también el mismo tamaño y alineación. Con ambas formas, `weakref` marca implícitamente el símbolo declarado como `weak`. Si ni `weakref` ni `alias` reciben `target` como argumento, `weakref` equivale a `weak`, y la declaración puede ser `extern`.

```c
/* Given the declaration: */
extern int y (void);

/* the following... */
static int x (void) __attribute__ ((weakref ("y")));

/* is equivalent to... */
static int x (void) __attribute__ ((weakref, alias ("y")));

/* or, alternatively, to... */
static int x (void) __attribute__ ((weakref));
static int x (void) __attribute__ ((alias ("y")));
```

Una referencia débil es un alias que por sí solo no exige una definición del símbolo de destino. Si solo se accede al destino mediante referencias débiles, se convierte en un símbolo `weak` indefinido. Si se lo referencia directamente, prevalecen las referencias fuertes y se necesita una definición, aunque no esté en la misma unidad de traducción.

Equivale a mover todas las referencias al alias a una unidad de traducción separada, cambiar el nombre del alias por el del símbolo al que hace referencia, declararlo débil, compilar las dos unidades separadas y enlazarlas con salida reubicable, es decir, con `ld -r`.

Una declaración marcada `weakref` y asociada a un `target` con nombre debe ser `static`.

<!-- @atindex @code{zero_call_used_regs} -->

<!-- Bloque 0199, extend.texi 5582–5875 -->

<!-- @item zero_call_used_regs ("@var{choice}") -->

#### `zero_call_used_regs ("choice")`

Este atributo se aplica a funciones.

`zero_call_used_regs` hace que el compilador ponga a cero, al retornar de la función, un subconjunto de los registros que la llamada puede alterar.[^reg-call-used] Sirve para mejorar la seguridad del programa, ya sea mitigando los ataques de programación orientada al retorno (ROP) o evitando fugas de información a través de los registros.

Para atender distintas necesidades de seguridad y controlar el coste de ejecución, `choice` permite elegir el subconjunto de registros que se ponen a cero. Hay cuatro valores básicos:

- `skip`: no pone a cero ningún registro que la llamada pueda alterar.

- `used`: solo pone a cero los registros que la llamada puede alterar y que la función utiliza. Un registro se utiliza si la función ha establecido o consultado su contenido.

- `all`: pone a cero todos los registros que la llamada puede alterar.

- `leafy`: se comporta como `used` en funciones hoja y como `all` en las demás. Limita la puesta a cero en funciones hoja, cuyo conjunto de registros usados se conoce, lo que puede bastar en algunos casos.

Además de estas tres opciones básicas, `used`, `all` y `leafy` se pueden modificar de la siguiente forma:

- `-gpr` restringe la puesta a cero a los registros de propósito general.

- `-arg` la restringe a los registros que pueden servir para pasar argumentos de función. Incluye todos los registros de argumentos de la convención de llamada de la plataforma, con independencia de si la función los usa para ese fin.

Los modificadores se pueden usar por separado o juntos. Si se combinan, deben aparecer en ese orden.

La lista completa de valores para `choice` es:

<!-- @item skip -->

##### `skip`

No pone a cero ningún registro que la llamada pueda alterar.

<!-- @item used -->

##### `used`

Solo pone a cero los registros que la llamada puede alterar y que la función utiliza.

<!-- @item used-gpr -->

##### `used-gpr`

Solo pone a cero los registros de propósito general que la llamada puede alterar y que la función utiliza.

<!-- @item used-arg -->

##### `used-arg`

Solo pone a cero los registros que la llamada puede alterar, que la función utiliza y que sirven para pasar argumentos.

<!-- @item used-gpr-arg -->

##### `used-gpr-arg`

Solo pone a cero los registros de propósito general que la llamada puede alterar, que la función utiliza y que sirven para pasar argumentos.

<!-- @item all -->

##### `all`

Pone a cero todos los registros que la llamada puede alterar.

<!-- @item all-gpr -->

##### `all-gpr`

Pone a cero todos los registros de propósito general que la llamada puede alterar.

<!-- @item all-arg -->

##### `all-arg`

Pone a cero todos los registros que la llamada puede alterar y que sirven para pasar argumentos.

<!-- @item all-gpr-arg -->

##### `all-gpr-arg`

Pone a cero todos los registros de propósito general que la llamada puede alterar y que sirven para pasar argumentos.

<!-- @item leafy -->

##### `leafy`

Equivale a `used` en una función hoja y a `all` en las demás.

<!-- @item leafy-gpr -->

##### `leafy-gpr`

Equivale a `used-gpr` en una función hoja y a `all-gpr` en las demás.

<!-- @item leafy-arg -->

##### `leafy-arg`

Equivale a `used-arg` en una función hoja y a `all-arg` en las demás.

<!-- @item leafy-gpr-arg -->

##### `leafy-gpr-arg`

Equivale a `used-gpr-arg` en una función hoja y a `all-gpr-arg` en las demás.

De esta lista, `used-arg`, `used-gpr-arg`, `all-arg`, `all-gpr-arg`, `leafy-arg` y `leafy-gpr-arg` se utilizan principalmente para mitigar ROP.

`-fzero-call-used-regs` controla el valor predeterminado del atributo.

<!-- @c This is the end of the target-independent attribute table -->

<!-- @node Target-Specific Attributes
@subsection Target-Specific Attributes -->

### Atributos específicos del objetivo

<!-- @menu
* AArch64 Attributes::
* AMD GCN Attributes::
* ARC Attributes::
* ARM Attributes::
* AVR Attributes::
* Blackfin Attributes::
* BPF Attributes::
* C-SKY Attributes::
* Epiphany Attributes::
* H8/300 Attributes::
* IA-64 Attributes::
* LoongArch Attributes::
* M32C Attributes::
* M32R/D Attributes::
* m68k Attributes::
* MicroBlaze Attributes::
* Microsoft Windows Attributes::
* MIPS Attributes::
* MSP430 Attributes::
* NDS32 Attributes::
* Nvidia PTX Attributes::
* PowerPC Attributes::
* RISC-V Attributes::
* RL78 Attributes::
* RX Attributes::
* S/390 Attributes::
* SH Attributes::
* Symbian OS Attributes::
* V850 Attributes::
* Visium Attributes::
* x86 Attributes::
* Xstormy16 Attributes::
@end menu -->

- [AArch64](#atributos-de-aarch64)
- [AMD GCN](#atributos-de-amd-gcn)
- [ARC](#atributos-de-arc)
- [ARM](#atributos-de-arm)
- [AVR](#atributos-de-avr)
- [Blackfin](#atributos-de-blackfin)
- [BPF](#atributos-de-bpf)
- [C-SKY](#atributos-de-c-sky)
- [Epiphany](#atributos-de-epiphany)
- [H8/300](#atributos-de-h8300)
- [IA-64](#atributos-de-ia-64)
- [LoongArch](#atributos-de-loongarch)
- [M32C](#atributos-de-m32c)
- [M32R/D](#atributos-de-m32rd)
- [m68k](#atributos-de-m68k)
- [MicroBlaze](#atributos-de-microblaze)
- [Microsoft Windows](#atributos-de-microsoft-windows)
- [MIPS](#atributos-de-mips)
- [MSP430](#atributos-de-msp430)
- [NDS32](#atributos-de-nds32)
- [Nvidia PTX](#atributos-de-nvidia-ptx)
- [PowerPC](#atributos-de-powerpc)
- [RISC-V](#atributos-de-risc-v)
- [RL78](#atributos-de-rl78)
- [RX](#atributos-de-rx)
- [S/390](#atributos-de-s390)
- [SH](#atributos-de-sh)
- [Symbian OS](#atributos-de-symbian-os)
- [V850](#atributos-de-v850)
- [Visium](#atributos-de-visium)
- [x86](#atributos-de-x86)
- [Xstormy16](#atributos-de-xstormy16)

<!-- @anchor{AArch64 Function Attributes}
@node AArch64 Attributes
@subsubsection AArch64 Attributes -->

#### Atributos de AArch64

Están disponibles los siguientes atributos de función específicos de AArch64.

<!-- @atindex @code{target}, AArch64
@cindex AArch64 code generation attributes -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como se explica en [Atributos comunes](#atributos-comunes), `target` permite especificar opciones de compilación dependientes del objetivo para cada función. En su mayoría, siguen el comportamiento de las opciones equivalentes de la línea de órdenes. Véanse las [opciones de AArch64](03-20-objetivos.md).

El atributo se puede especificar así:

```c
__attribute__((target("attr-string")))
int
f (int a)
{
  return a + 5;
}
```

`attr-string` es una de las cadenas de opción indicadas a continuación.

También se puede especificar solo la cadena de extensiones de arquitectura. Permite activar o desactivar extensiones concretas sin tener que indicar una versión de arquitectura ni un núcleo. Por ejemplo:

```c
__attribute__((target("+crc+nocrypto")))
int
foo (int a)
{
  return a + 5;
}
```

`target("+crc+nocrypto")` activa la extensión `crc` y desactiva `crypto` para `foo` sin modificar una opción `-march=` o `-mcpu` existente.

Se pueden especificar varias opciones en el mismo atributo separándolas por comas. Por ejemplo:

```c
__attribute__((target("arch=armv8-a+crc+crypto,tune=cortex-a53")))
int
foo (int a)
{
  return a + 5;
}
```

Es válido: compila `foo` para ARMv8-A con `crc` y `crypto` y ajusta el resultado para `cortex-a53`.

Se permiten las siguientes opciones:

<!-- @atindex @code{target("general-regs-only")}, AArch64 -->

<!-- @item general-regs-only -->

##### `general-regs-only`

Indica que no deben usarse registros de coma flotante ni Advanced SIMD al generar el código de la función. Si la función usa explícitamente código de coma flotante, el compilador emite un error. Equivale a `-mgeneral-regs-only`.

<!-- @atindex @code{target("fix-cortex-a53-835769")}, AArch64 -->

<!-- @item fix-cortex-a53-835769 -->

##### `fix-cortex-a53-835769`

Aplica a la función la solución al defecto 835769 de Cortex-A53. Para desactivarla explícitamente, indíquese `no-fix-cortex-a53-835769`. Equivale a usar `-mfix-cortex-a53-835769` o `-mno-fix-cortex-a53-835769`, respectivamente.

<!-- @atindex @code{target("cmodel=")}, AArch64 -->

<!-- @item cmodel= -->

##### `cmodel=`

Indica que se debe generar el código de la función para un modelo de código concreto. Tiene el mismo comportamiento y admite los mismos argumentos que `-mcmodel=`.

<!-- @atindex @code{target("strict-align")}, AArch64 -->

<!-- @item strict-align
@itemx no-strict-align -->

##### `strict-align`

##### `no-strict-align`

`strict-align` indica que el compilador no debe suponer que el sistema resuelve los accesos a memoria desalineados. Para permitir que el compilador suponga que el sistema resuelve los accesos a memoria alineados, se puede indicar `no-strict-align`. El comportamiento es el mismo que con `-mstrict-align` y `-mno-strict-align`.

<!-- @atindex @code{target("omit-leaf-frame-pointer")}, AArch64 -->

<!-- @item omit-leaf-frame-pointer -->

##### `omit-leaf-frame-pointer`

Omite el puntero de marco en llamadas a funciones hoja. Para conservarlo, se puede especificar `no-omit-leaf-frame-pointer`. Equivale a `-momit-leaf-frame-pointer` y `-mno-omit-leaf-frame-pointer`, respectivamente.

<!-- @atindex @code{target("tls-dialect=")}, AArch64 -->

<!-- @item tls-dialect= -->

##### `tls-dialect=`

Indica el dialecto TLS para la función. Tiene el mismo comportamiento y admite los mismos argumentos que `-mtls-dialect=`.

<!-- @atindex @code{target("arch=")}, AArch64 -->

<!-- @item arch= -->

##### `arch=`

Especifica la versión de arquitectura y las extensiones que se utilizarán en la función. El comportamiento y los argumentos válidos son los mismos que con `-march=`.

<!-- @atindex @code{target("tune=")}, AArch64 -->

<!-- @item tune= -->

##### `tune=`

Indica el núcleo para el que se ajusta el rendimiento de la función. El comportamiento y los argumentos válidos son los mismos que con `-mtune=`.

<!-- @atindex @code{target("cpu=")}, AArch64 -->

<!-- @item cpu= -->

##### `cpu=`

Especifica para qué núcleo se ajusta el rendimiento y qué características de arquitectura se utilizan. El comportamiento y los argumentos válidos son los mismos que con `-mcpu=`.

<!-- @atindex @code{target("sign-return-address")}, AArch64 -->

<!-- @item sign-return-address -->

##### `sign-return-address`

Selecciona en qué funciones se aplica la firma de la dirección de retorno. El comportamiento y los argumentos válidos son los mismos que con `-msign-return-address=`. El valor predeterminado es `none`. Este atributo está en desuso; debe utilizarse `branch-protection`.

<!-- @atindex @code{target("branch-protection")}, AArch64 -->

[^reg-call-used]: Una llamada a una función puede cambiar el contenido de estos registros. El llamante no puede suponer que, tras el retorno, conserven el valor anterior. También se denominan call-clobbered, caller-saved o volátiles.

<!-- Bloque 0200, extend.texi 5876–6135 -->

<!-- @item branch-protection -->

##### `branch-protection`

Selecciona en qué funciones se aplicará la protección de saltos. El comportamiento y los argumentos válidos son los mismos que con `-mbranch-protection=`. El valor predeterminado es `none`.

<!-- @atindex @code{target("outline-atomics")}, AArch64 -->

<!-- @item outline-atomics
@itemx no-outline-atomics -->

##### `outline-atomics`

##### `no-outline-atomics`

Activa o desactiva las llamadas a rutinas auxiliares fuera de línea para implementar operaciones atómicas. Equivale a las opciones `-moutline-atomics` y `-mno-outline-atomics`.

<!-- @atindex @code{target("max-vectorization")}, AArch64 -->

<!-- @item max-vectorization
@itemx no-max-vectorization -->

##### `max-vectorization`

##### `no-max-vectorization`

`max-vectorization` indica al vectorizador de GCC que, al optimizar la función, considere todos los bucles vectoriales más rentables que sus bucles escalares originales. `no-max-vectorization` desactiva este comportamiento. Equivale a `-mmax-vectorization` y `-mno-max-vectorization`.

<!-- @atindex @code{target("indirect_return")}, AArch64 -->

<!-- @item indirect_return -->

##### `indirect_return`

`indirect_return` puede aplicarse a un tipo de función para indicar que la función puede retornar mediante un salto indirecto en lugar de una instrucción normal de retorno. Puede ocurrir, por ejemplo, en funciones de conmutación manual de contexto entre hilos de espacio de usuario, como `swapcontext` de POSIX. El atributo añade una instrucción `BTI J` cuando BTI está activado, por ejemplo, mediante `-mbranch-protection`.

<!-- @atindex @code{target("preserve_none")}, AArch64 -->

<!-- @item preserve_none -->

##### `preserve_none`

Cambia la convención de llamada de la función indicada a la variante preserve-none.

Esta variante modifica AAPCS para que no haya registros que deba preservar la función llamada, ni siquiera de SIMD o coma flotante. Excepto el registro de pila, el registro de enlace (r30) y el puntero de marco (r29), todos pasan a ser responsabilidad de la función llamante y pueden ser usados como registros temporales por la función llamada.

Para pasar argumentos se utilizan, en este orden, r20–r28, r0–r7, r10–r14, r9 y r15. En los objetivos Microsoft Windows no se usa r15 para pasar argumentos.

En ambos casos, se siguen usando r0 y r1 para los valores de retorno.

Los demás detalles coinciden con la ABI AAPCS.

Esta ABI aún no se ha estabilizado y podría cambiar en versiones futuras.

Especificar atributos `target` en funciones individuales u optimizar en tiempo de enlace unidades de traducción compiladas con distintas opciones de objetivo puede afectar a las reglas de integración en línea.

Una función llamante solo puede integrar en línea a otra si las características de arquitectura que tiene disponibles la función llamada son un subconjunto de las de la llamante. Por ejemplo, `foo` compilada con `-march=armv8-a+crc`, o con el atributo equivalente `arch=armv8-a+crc`, puede integrar a `bar` compilada con `-march=armv8-a+nocrc`, porque `foo` dispone de todas las características que requiere `bar`. En cambio, `bar` no puede integrar a `foo`.

Tampoco se permite integrar en línea una función compilada con `-mstrict-align` en otra compilada sin `-mstrict-align`. Sí se permite a la inversa.

Las opciones de ajuste de CPU y atributos como `-mcpu=` y `-mtune=` no impiden la integración en línea, salvo que la CPU seleccionada por `-mcpu=` o `cpu=` entre en conflicto con las reglas anteriores.

<!-- @anchor{AMD GCN Function Attributes}
@node AMD GCN Attributes
@subsubsection AMD GCN Attributes -->

#### Atributos de AMD GCN

El generador de código AMD GCN admite los siguientes atributos:

<!-- @atindex @code{amdgpu_hsa_kernel}, AMD GCN -->

<!-- @item amdgpu_hsa_kernel -->

##### `amdgpu_hsa_kernel`

Este atributo se aplica a funciones.

Indica que la función se debe compilar como una función kernel, es decir, un punto de entrada invocable desde el equipo anfitrión mediante la biblioteca de ejecución HSA. De forma predeterminada, solo se puede llamar a las funciones desde otras funciones GCN.

Se aplica implícitamente a cualquier función denominada `main`, con los parámetros predeterminados.

Las funciones kernel pueden devolver un entero, que se escribe en la ubicación convencional de la región «kernargs» de HSA.

Los parámetros del atributo controlan los valores que los controladores de GPU pasan a la función kernel mediante el estado inicial de los registros. Algunos los utiliza el compilador, por lo que están siempre activados. Habilitar otros puede invalidar suposiciones del compilador, de las bibliotecas de ejecución o de ambos.

<!-- @item private_segment_buffer -->

###### `private_segment_buffer`

Establece `enable_sgpr_private_segment_buffer`. Siempre activo: se necesita para localizar la pila.

<!-- @item dispatch_ptr -->

###### `dispatch_ptr`

Establece `enable_sgpr_dispatch_ptr`. Siempre activo: se necesita para localizar las dimensiones del lanzamiento.

<!-- @item queue_ptr -->

###### `queue_ptr`

Establece `enable_sgpr_queue_ptr`. Siempre activo: se necesita para convertir los espacios de direcciones.

<!-- @item kernarg_segment_ptr -->

###### `kernarg_segment_ptr`

Establece `enable_sgpr_kernarg_segment_ptr`. Siempre activo: se necesita para localizar los argumentos del kernel, «kernargs».

<!-- @item dispatch_id -->

###### `dispatch_id`

Establece `enable_sgpr_dispatch_id`.

<!-- @item flat_scratch_init -->

###### `flat_scratch_init`

Establece `enable_sgpr_flat_scratch_init`.

<!-- @item private_segment_size -->

###### `private_segment_size`

Establece `enable_sgpr_private_segment_size`.

<!-- @item grid_workgroup_count_X -->

###### `grid_workgroup_count_X`

Establece `enable_sgpr_grid_workgroup_count_x`. Siempre activo: requerido para usar OpenACC u OpenMP.

<!-- @item grid_workgroup_count_Y -->

###### `grid_workgroup_count_Y`

Establece `enable_sgpr_grid_workgroup_count_y`.

<!-- @item grid_workgroup_count_Z -->

###### `grid_workgroup_count_Z`

Establece `enable_sgpr_grid_workgroup_count_z`.

<!-- @item workgroup_id_X -->

###### `workgroup_id_X`

Establece `enable_sgpr_workgroup_id_x`.

<!-- @item workgroup_id_Y -->

###### `workgroup_id_Y`

Establece `enable_sgpr_workgroup_id_y`.

<!-- @item workgroup_id_Z -->

###### `workgroup_id_Z`

Establece `enable_sgpr_workgroup_id_z`.

<!-- @item workgroup_info -->

###### `workgroup_info`

Establece `enable_sgpr_workgroup_info`.

<!-- @item private_segment_wave_offset -->

###### `private_segment_wave_offset`

Establece `enable_sgpr_private_segment_wave_byte_offset`. Siempre activo: se necesita para localizar la pila.

<!-- @item work_item_id_X -->

###### `work_item_id_X`

Establece el parámetro `enable_vgpr_workitem_id`. Siempre activo: no se puede desactivar.

<!-- @item work_item_id_Y -->

###### `work_item_id_Y`

Establece el parámetro `enable_vgpr_workitem_id`. Siempre activo: se requiere para activar la vectorización.

<!-- @item work_item_id_Z -->

###### `work_item_id_Z`

Establece el parámetro `enable_vgpr_workitem_id`. Siempre activo: requerido para usar OpenACC u OpenMP.

<!-- @anchor{ARC Function Attributes}
@anchor{ARC Type Attributes}
@anchor{ARC Variable Attributes}
@node ARC Attributes
@subsubsection ARC Attributes -->

#### Atributos de ARC

El generador de código ARC admite los siguientes atributos:

<!-- @atindex @code{interrupt}, ARC -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera secuencias de entrada y salida adecuadas para un manejador de interrupciones.

En ARC es necesario indicar, como parámetro del atributo, la clase de interrupción que se va a atender. Por ejemplo:

```c
void f () __attribute__ ((interrupt ("ilink1")));
```

Se admiten `ilink1` e `ilink2` para ARCv1 e `ilink` y `firq` para ARCv2.

<!-- @atindex @code{long_call}, ARC
@atindex @code{medium_call}, ARC
@atindex @code{short_call}, ARC
@cindex indirect calls, ARC -->

<!-- @item long_call
@itemx medium_call
@itemx short_call -->

##### `long_call`

##### `medium_call`

##### `short_call`

Estos atributos se aplican a funciones.

Especifican cómo se llama a una función. Prevalecen sobre `-mlong-calls`, `-mmedium-calls` y los ajustes de `#pragma long_calls`. Véanse las [opciones de ARC](03-20-objetivos.md).

En ARC, una función marcada `long_call` siempre se invoca mediante instrucciones de salto y enlace indirectos por registro. Así puede situarse en cualquier lugar del espacio de direcciones de 32 bits. Con `medium_call`, estará lo bastante cerca para utilizar un salto y enlace incondicional, con desplazamiento de 25 bits desde el punto de llamada. Con `short_call`, estará lo bastante cerca para un salto y enlace condicional, con desplazamiento de 21 bits.

<!-- @atindex @code{jli_always}, ARC -->

<!-- @item jli_always -->

##### `jli_always`

Este atributo se aplica a funciones.

Fuerza a llamar a la función con una instrucción `jli`. Esta utiliza una tabla en la sección `.jlitab`, que contiene las ubicaciones de las funciones direccionadas de este modo.

<!-- @atindex @code{jli_fixed}, ARC -->

<!-- @item jli_fixed -->

##### `jli_fixed`

Este atributo se aplica a funciones.

Equivale a `jli_always`, salvo que se conoce la ubicación de la función en la tabla `jli` y se indica como parámetro del atributo.

<!-- @atindex @code{secure_call}, ARC -->

<!-- @item secure_call -->

##### `secure_call`

Este atributo se aplica a funciones.

Marca funciones de código seguro invocables desde el modo normal. Su ubicación en la tabla `sjli` debe pasarse como argumento.

<!-- @atindex @code{aux}, ARC -->

<!-- @item aux -->

##### `aux`

Este atributo se aplica a variables.

`aux` permite acceder desde C directamente al espacio de registros auxiliares de ARC. El argumento del atributo indica el número de registro auxiliar.

<!-- Bloque 0201, extend.texi 6136–6440 -->

<!-- @atindex @code{uncached}, ARC -->

<!-- @item uncached -->

##### `uncached`

Este atributo se aplica a tipos.

En objetos declarados con `uncached`, las cargas y los almacenamientos pueden excluir la caché de datos sin incorporar la semántica adicional de `volatile`. Se utiliza el sufijo de instrucción `.di` en todas las cargas y almacenamientos de datos declarados `uncached`.

<!-- @anchor{ARM Function Attributes}
@anchor{ARM Type Attributes}
@node ARM Attributes
@subsubsection ARM Attributes -->

#### Atributos de ARM

Los objetivos ARM admiten los siguientes atributos:

<!-- @atindex @code{general-regs-only}, ARM -->

<!-- @item general-regs-only -->

##### `general-regs-only`

Este atributo se aplica a funciones.

Indica que no deben usarse registros de coma flotante ni Advanced SIMD al generar el código de la función. Si la función utiliza explícitamente código de coma flotante, el compilador emite un error. Equivale a `-mgeneral-regs-only`.

<!-- @atindex @code{interrupt}, ARM -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera secuencias de entrada y salida adecuadas para dicho manejador.

Se puede indicar la clase de interrupción que se va a atender mediante un parámetro opcional de `interrupt`, por ejemplo:

```c
void f () __attribute__ ((interrupt ("IRQ")));
```

Los valores permitidos son `IRQ`, `FIQ`, `SWI`, `ABORT` y `UNDEF`.

En ARMv7-M se ignora la clase de interrupción; el atributo indica que se puede llamar a la función con un puntero de pila alineado a una palabra.

<!-- @atindex @code{isr}, ARM -->

<!-- @item isr -->

##### `isr`

Este atributo se aplica a funciones.

En ARM, se utiliza para escribir rutinas de servicio de interrupción. Es un alias de `interrupt`.

<!-- @atindex @code{long_call}, ARM
@atindex @code{short_call}, ARM
@cindex indirect calls, ARM -->

<!-- @item long_call
@itemx short_call -->

##### `long_call`

##### `short_call`

Estos atributos se aplican a funciones.

`long_call` y `short_call` especifican cómo se llama a una función. Prevalecen sobre `-mlong-calls` y los ajustes de `#pragma long_calls`. En ARM, `long_call` indica que la función puede estar lejos del punto de llamada y requerir una secuencia de llamada distinta y más costosa. `short_call` sitúa siempre directamente en la instrucción `BL` el desplazamiento del punto de llamada a la función. Véanse las [opciones de ARM](03-20-objetivos.md).

<!-- @atindex @code{pcs}, ARM -->

<!-- @item pcs -->

##### `pcs`

Este atributo se aplica a funciones.

`pcs` permite controlar la convención de llamada de una función en ARM. Su argumento especifica la convención que se va a utilizar.

Con la ABI AAPCS o una de sus variantes se admiten `"aapcs"` y `"aapcs-vfp"`. Para emplear una variante distinta de `"aapcs"`, el compilador debe poder utilizar los registros del coprocesador correspondiente. Por ejemplo, para `"aapcs-vfp"` deben estar disponibles los registros VFP:

```c
/* Argument passed in r0, and result returned in r0+r1.  */
double f2d (float) __attribute__((pcs("aapcs")));
```

Las funciones variádicas utilizan siempre la convención `"aapcs"`; el compilador rechaza los intentos de especificar otra.

<!-- @atindex @code{target}, ARM -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), permite especificar opciones de compilación propias del objetivo.

En ARM se permiten las siguientes opciones:

<!-- @atindex @code{target("thumb")}, ARM -->

<!-- @item thumb -->

###### `thumb`

Fuerza la generación de código para el juego de instrucciones Thumb (T16/T32), según el nivel de arquitectura.

<!-- @atindex @code{target("arm")}, ARM -->

<!-- @item arm -->

###### `arm`

Fuerza la generación de código para el juego de instrucciones ARM (A32).

Las funciones de distintos modos se pueden integrar en línea en el modo del llamante.

<!-- @atindex @code{target("fpu=")}, ARM -->

<!-- @item fpu= -->

###### `fpu=`

Especifica la FPU para la que se ajusta el rendimiento de la función. Equivale a `-mfpu=` en comportamiento y valores permitidos.

<!-- @atindex @code{arch=}, ARM -->

<!-- @item arch= -->

###### `arch=`

Especifica la versión y las extensiones de arquitectura que se usan en la función. Equivale a `-march=` en comportamiento y valores permitidos.

Los atributos de objetivo anteriores se pueden especificar de este modo:

```c
__attribute__((target("arch=armv8-a+crc")))
int
f (int a)
{
  return a + 5;
}
```

También se puede indicar solo la cadena de extensiones de arquitectura. Permite activar o desactivar extensiones concretas sin tener que especificar una versión de arquitectura o núcleo. Por ejemplo:

```c
__attribute__((target("+crc+nocrypto")))
int
foo (int a)
{
  return a + 5;
}
```

`target("+crc+nocrypto")` activa `crc` y desactiva `crypto` para `foo` sin modificar una opción `-march=` o `-mcpu` existente.

<!-- @atindex @code{notshared}, ARM -->

<!-- @item notshared -->

##### `notshared`

Este atributo se aplica a tipos clase.

En objetivos ARM con `dllimport`, como Symbian OS, `notshared` indica que no se deben exportar de una DLL la tabla virtual ni otros datos similares de una clase. Por ejemplo:

```c
class __declspec(notshared) C {
public:
  __declspec(dllimport) C();
  virtual void f();
}

__declspec(dllexport)
C::C() {}
```

En este código se exporta `C::C` desde la DLL actual, pero no la tabla virtual de `C`. Se puede usar `__attribute__` en lugar de `__declspec`, si se prefiere, aunque la mayoría del código de Symbian OS utiliza `__declspec`.

<!-- @anchor{AVR Function Attributes}
@anchor{AVR Variable Attributes}
@node AVR Attributes
@subsubsection AVR Attributes -->

#### Atributos de AVR

El generador de código AVR admite los siguientes atributos:

<!-- @atindex @code{signal}, AVR
@atindex @code{interrupt}, AVR -->

<!-- @item signal
@itemx interrupt -->

##### `signal`

##### `interrupt`

Estos atributos se aplican a funciones.

Indican que la función es una rutina de servicio de interrupción (ISR). El compilador genera secuencias de entrada y salida apropiadas cuando se utiliza cualquiera de los dos.

El hardware AVR desactiva globalmente las interrupciones al atender una.

- Las ISR con `signal` no vuelven a habilitar las interrupciones. Habilitarlas en un manejador `signal` es seguro en lo que respecta al código generado por el compilador, no a la organización de las IRQ, que es responsabilidad de la aplicación.

- Las ISR con `interrupt` vuelven a habilitar las interrupciones. La primera instrucción de la rutina es `SEI`, que las habilita globalmente.

Se recomienda utilizar estos atributos mediante la macro `ISR` de `avr/interrupt.h` en [AVR-LibC](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__avr__interrupts.html):

```c
#include <avr/interrupt.h>

ISR (INT0_vect) // Uses the "signal" attribute.
{
    // Code
}

ISR (ADC_vect, ISR_NOBLOCK) // Uses the "interrupt" attribute.
{
    // Code
}
```

Si se aplican `signal` e `interrupt` a la misma función, `signal` se ignora sin aviso.

<!-- @atindex @code{signal(@var{num})}, AVR
@atindex @code{interrupt(@var{num})}, AVR -->

<!-- @item signal(@var{num})
@itemx interrupt(@var{num}) -->

##### `signal(num)`

##### `interrupt(num)`

Estos atributos se aplican a funciones.

Son similares a `signal` e `interrupt` sin argumentos, respectivamente, pero el número de IRQ se indica mediante `num` en lugar de utilizar el nombre de la ISR como nombre de la función:

```c
__attribute__((signal(1)))
static void my_handler (void)
{
   // Code for __vector_1
}
```

La función manejadora no tiene por qué ser visible desde el exterior. Se recomienda utilizar estos atributos con la macro `ISR_N` de `avr/interrupt.h` en [AVR-LibC](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__avr__interrupts.html):

```c
#include <avr/interrupt.h>

ISR_N (PCINT0_vect_num)
static void my_pcint0_handler (void)
{
   // Code
}

ISR_N (ADC_vect_num, ISR_NOBLOCK)
static void my_adc_handler (void)
{
    // Code
}
```

`ISR_N` se puede especificar varias veces para hacer que varios vectores de interrupción apunten al mismo manejador. Es similar a la macro `ISR_ALIASOF` de AVR-LibC, pero sin su coste adicional.

<!-- @atindex @code{noblock}, AVR -->

<!-- @item noblock -->

##### `noblock`

Este atributo se aplica a funciones.

Puede usarse junto con `signal` para indicar que una ISR debe empezar con `SEI` y volver a habilitar globalmente las interrupciones. La combinación de `signal` y `noblock` equivale a `interrupt`. `noblock` no tiene efecto sin `signal`.

<!-- @atindex @code{no_gccisr}, AVR -->

<!-- Bloque 0202, extend.texi 6441–6720 -->

<!-- @item no_gccisr -->

##### `no_gccisr`

Este atributo se aplica a funciones.

<!-- @itemize @bullet
@end itemize -->

Indica que GCC no debe usar la [pseudoinstrucción](https://sourceware.org/binutils/docs/as/AVR-Pseudo-Instructions.html) `__gcc_isr` en una función con `interrupt` o `signal`, es decir, en una ISR. Utilícese este atributo cuando el comienzo del prólogo deba ser siempre:

```c
push  __zero_reg__
push  __tmp_reg__
in    __tmp_reg__, __SREG__
push  __tmp_reg__
clr   __zero_reg__
```

y de forma análoga para el final del epílogo, con independencia de que la ISR use o no esos registros. Puede resultar útil en los siguientes casos:

- Código que altera bits de `SREG` distintos del indicador `I` al escribir en la dirección de memoria de `SREG`.
- Código que usa ensamblador en línea para saltar a otra función que espera que esté presente todo el prólogo anterior o parte de él.

Para desactivar la generación de `__gcc_isr` en toda la unidad de compilación, utilícese `-mno-gas-isr-prologues`. Véanse las [opciones de AVR](03-20-objetivos.md).

<!-- @atindex @code{OS_main}, AVR
@atindex @code{OS_task}, AVR -->

<!-- @item OS_main
@itemx OS_task -->

##### `OS_main`

##### `OS_task`

Estos atributos se aplican a funciones.

En AVR, el prólogo y el epílogo de las funciones con `OS_main` u `OS_task` no guardan ni restauran los registros que normalmente preserva la función llamada.

`OS_main` puede usarse cuando se garantiza que, al entrar en la función, las interrupciones están desactivadas. Ahorra recursos si es necesario cambiar el puntero de pila para establecer un marco de variables locales.

`OS_task` se puede usar cuando no se garantiza que las interrupciones estén desactivadas al entrar en la función, como en tareas de un sistema operativo multihilo. En ese caso, el cambio del registro de puntero de pila se protege guardando, borrando y restaurando el indicador global de habilitación de interrupciones.

<!-- @itemize @bullet
@end itemize -->

Diferencias respecto a `naked`:

- Las funciones `naked` no tienen instrucción de retorno; las `OS_main` y `OS_task` incluyen `RET` o `RETI`.
- Las funciones `naked` no crean un marco para variables locales ni establecen un puntero de marco; las `OS_main` y `OS_task` lo hacen cuando es necesario.

<!-- @atindex @code{progmem}, AVR -->

<!-- @item progmem -->

##### `progmem`

Este atributo se aplica a variables.

En AVR, `progmem` sitúa los datos de solo lectura en la memoria no volátil de programa (flash). Para ello, coloca las variables en una sección cuyo nombre comienza por `.progmem`.

Se comporta de forma parecida a `section`, pero añade comprobaciones.

**Núcleos AVR ordinarios con 32 registros de propósito general.** `progmem` afecta a la ubicación de los datos, no a cómo se accede a ellos. Para leerlos hace falta ensamblador, que puede estar en línea:

```c
/* Use custom macros from AVR-LibC */
#include <avr/pgmspace.h>

/* Locate var in flash memory */
const int var[2] PROGMEM = { 1, 2 };

int read_var (int i)
{
    /* Access var[] by accessor macro from avr/pgmspace.h */
    return (int) pgm_read_word (& var[i]);
}
```

AVR es un procesador de arquitectura Harvard. Los datos, incluidos los de solo lectura, se sitúan normalmente en la memoria de datos (RAM).

Véanse los [espacios de direcciones con nombre en AVR](#espacios-de-direcciones-con-nombre-en-avr) para otra forma de ubicar datos en flash y acceder a ellos.

**Núcleos AVR con memoria flash visible en el espacio de direcciones de la RAM.** No necesitan `progmem` ni `__flash`; basta con C o C++ estándar. El compilador genera instrucciones `LD*`. Como la flash es visible en el espacio de la RAM y el guion de enlace predeterminado no coloca `.rodata` en RAM, no hacen falta extensiones para no gastar RAM en datos de solo lectura o para leer de la flash. Prescindir de `progmem` y `__flash` incluso puede mejorar ligeramente el rendimiento. Es el caso de las familias `avrtiny` y `avrxmega3`; véanse las [opciones de AVR](03-20-objetivos.md).

**Núcleos AVR Tiny reducidos, como ATtiny40.** El compilador suma `0x4000` a las direcciones de objetos y declaraciones `progmem` y coloca los objetos en flash, en la sección `.progmem.data`. Hace falta ese desplazamiento porque la flash es visible en el espacio de direcciones de la RAM a partir de `0x4000`.

A los datos `progmem` se puede acceder mediante C ordinario, sin funciones ni macros especiales.

```c
/* var is located in flash memory */
extern const int var[2] __attribute__((progmem));

int read_var (int i)
{
    return var[i];
}
```

En estos dispositivos no hace falta usar `progmem`.

<!-- @atindex @code{io}, AVR -->

<!-- @item io
@itemx io (@var{addr}) -->

##### `io`

##### `io (addr)`

Este atributo se aplica a variables.

Las variables `io` sirven para direccionar periféricos asignados a memoria en el espacio de E/S. No se asigna memoria. Si se indica una dirección, se asigna a la variable como dirección en el espacio de datos. Por ejemplo:

```c
volatile int porta __attribute__((io (__AVR_SFR_OFFSET__ + 0x2)));
```

En caso contrario no se asigna una dirección, pero el compilador sigue utilizando `in` y `out` cuando proceda, suponiendo que otro módulo asigna una dirección dentro del espacio de E/S. Por ejemplo:

```c
extern volatile int porta __attribute__((io));
```

<!-- @atindex @code{io_low}, AVR -->

<!-- @item io_low
@itemx io_low (@var{addr}) -->

##### `io_low`

##### `io_low (addr)`

`io_low` se aplica a variables.

Es como `io`, pero indica además que el objeto está en la mitad inferior del espacio de E/S, lo que permite utilizar `cbi`, `sbi`, `sbic` y `sbis`.

<!-- @atindex @code{address}, AVR -->

<!-- @item address (@var{addr}) -->

##### `address (addr)`

Este atributo se aplica a variables.

Las variables `address` pueden direccionar periféricos asignados a memoria, aunque estén fuera del espacio de E/S. Al igual que en `io` e `io_low`, no se asigna memoria.

```c
volatile int porta __attribute__((address (0x600)));
```

También permite definir en C o C++ símbolos que de otro modo requerirían ensamblador, un guion de enlace u opciones como `-Wl,--defsym,a_symbol=value`. Por ejemplo:

```c
int a_symbol __attribute__((weak, address (1234)));
```

se compila como:

```c
.weak a_symbol
a_symbol = 1234
```

<!-- @atindex @code{absdata}, AVR -->

<!-- @item absdata -->

##### `absdata`

Este atributo se aplica a variables.

Se puede acceder a variables de almacenamiento estático marcadas `absdata` mediante las instrucciones `LDS` y `STS`, que toman direcciones absolutas.

- Solo se admite en núcleos AVR Tiny reducidos, como ATtiny40.

- Los datos deben estar en el intervalo `0x40`…`0xbf`, accesible mediante `LDS` y `STS`. Una forma de conseguirlo es utilizar un guion de enlace adecuado.

- Si la ubicación queda fuera del intervalo que admiten `LDS` y `STS`, Binutils 2.26 solo emite una advertencia inespecífica como `module.cc:(.text+0x1c): warning: internal error: out of range error`.

<!-- @end itemize -->

Véase también la opción `-mabsdata` en [Opciones de AVR](03-20-objetivos.md).

<!-- @anchor{Blackfin Function Attributes}
@anchor{Blackfin Variable Attributes}
@node Blackfin Attributes
@subsubsection Blackfin Attributes -->

#### Atributos de Blackfin

El generador de código Blackfin admite los siguientes atributos:

<!-- @atindex @code{exception_handler}, Blackfin
@cindex exception handler functions, Blackfin -->

<!-- @item exception_handler -->

##### `exception_handler`

Este atributo se aplica a funciones.

En Blackfin, indica que la función es un manejador de excepciones. El compilador genera secuencias de entrada y salida adecuadas para este tipo de manejador.

<!-- @atindex @code{interrupt_handler}, Blackfin -->

<!-- @item interrupt_handler -->

##### `interrupt_handler`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida correspondientes.

<!-- @atindex @code{kspisusp}, Blackfin
@cindex User stack pointer in interrupts on the Blackfin -->

<!-- @item kspisusp -->

##### `kspisusp`

Este atributo se aplica a funciones.

Junto con `interrupt_handler`, `exception_handler` o `nmi_handler`, hace que el prólogo cargue el puntero de pila desde el registro USP.

<!-- @atindex @code{l1_text}, Blackfin -->

<!-- @item l1_text -->

##### `l1_text`

Este atributo se aplica a funciones.

Coloca la función en la SRAM L1 de instrucciones, en una sección denominada `.l1.text`. Con `-mfdpic`, las llamadas que tienen esa función como llamante o llamada usan una PLT integrada en línea.

<!-- @atindex @code{l2}, Blackfin -->

<!-- Bloque 0203, extend.texi 6721–7010 -->

<!-- @item l2 -->

##### `l2`

Este atributo se aplica a funciones y variables.

Indica que la entidad debe colocarse en la SRAM L2.

Las funciones se colocan en `.l2.text`. Con `-mfdpic`, sus llamantes usan una PLT integrada en línea.

Las variables con `l2` se colocan en `.l2.data`.

<!-- @cindex indirect calls, Blackfin
@atindex @code{longcall}, Blackfin
@atindex @code{shortcall}, Blackfin -->

<!-- @item longcall
@itemx shortcall -->

##### `longcall`

##### `shortcall`

Estos atributos se aplican a funciones.

`longcall` indica que la función puede estar lejos del punto de llamada y requerir una secuencia distinta y más costosa. `shortcall` indica que siempre está lo bastante cerca para utilizar la secuencia corta. Prevalecen sobre `-mlongcall`.

<!-- @atindex @code{nesting}, Blackfin
@cindex Allow nesting in an interrupt handler on the Blackfin processor -->

<!-- @item nesting -->

##### `nesting`

Este atributo se aplica a funciones.

Se usa junto con `interrupt_handler`, `exception_handler` o `nmi_handler` para que el código de entrada habilite interrupciones o excepciones anidadas.

<!-- @atindex @code{nmi_handler}, Blackfin
@cindex NMI handler functions on the Blackfin processor -->

<!-- @item nmi_handler -->

##### `nmi_handler`

Este atributo se aplica a funciones.

En Blackfin, indica que la función es un manejador de interrupciones no enmascarables (NMI). El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @atindex @code{saveall}, Blackfin
@cindex save all registers on the Blackfin -->

<!-- @item saveall -->

##### `saveall`

Este atributo se aplica a funciones.

Indica que el prólogo debe guardar todos los registros menos el puntero de pila, independientemente de que se utilicen.

<!-- @atindex @code{l1_data}, Blackfin
@atindex @code{l1_data_A}, Blackfin
@atindex @code{l1_data_B}, Blackfin -->

<!-- @item l1_data
@itemx l1_data_A
@itemx l1_data_B -->

##### `l1_data`

##### `l1_data_A`

##### `l1_data_B`

Estos atributos se aplican a declaraciones de variables.

En Blackfin, colocan la variable en la SRAM L1 de datos. `l1_data` sitúa la variable en `.l1.data`, `l1_data_A` en `.l1.data.A` y `l1_data_B` en `.l1.data.B`.

<!-- @anchor{BPF Function Attributes}
@anchor{BPF Type Attributes}
@node BPF Attributes
@subsubsection BPF Attributes -->

#### Atributos de BPF

El generador de código BPF admite los siguientes atributos:

<!-- @atindex @code{kernel helper}, BPF -->

<!-- @item kernel_helper -->

##### `kernel_helper`

Este atributo se aplica a funciones.

Indica que la función declarada es una función auxiliar del kernel. Se indica qué función auxiliar es mediante el argumento del atributo. Ejemplo:

```c
int bpf_probe_read (void *dst, int size, const void *unsafe_ptr)
  __attribute__ ((kernel_helper (4)));
```

<!-- @atindex @code{preserve_access_index}, BPF -->

<!-- @item preserve_access_index -->

##### `preserve_access_index`

Este atributo se aplica a tipos.

`preserve_access_index` implementa el soporte BPF CO-RE («compilar una vez, ejecutar en todas partes»). Aplicado a una definición de tipo `struct` o `union`, indica que se debe generar información de reubicación CO-RE para todos los accesos a una variable de ese tipo. Equivale a envolver manualmente cada acceso con `__builtin_preserve_access_index`.

<!-- @anchor{C-SKY Function Attributes}
@node C-SKY Attributes
@subsubsection C-SKY Attributes -->

#### Atributos de C-SKY

El generador de código C-SKY admite los siguientes atributos:

<!-- @atindex @code{interrupt}, C-SKY
@atindex @code{isr}, C-SKY -->

<!-- @item interrupt
@itemx isr -->

##### `interrupt`

##### `isr`

Estos atributos se aplican a funciones.

Indican que la función es un manejador de interrupciones. El compilador genera secuencias de entrada y salida adecuadas con cualquiera de los dos.

Requieren `-mistack`, que habilita las instrucciones necesarias de pila de interrupción. En otro caso, se ignoran y se emite una advertencia. Véanse las [opciones de C-SKY](03-20-objetivos.md).

<!-- @anchor{Epiphany Function Attributes}
@node Epiphany Attributes
@subsubsection Epiphany Attributes -->

#### Atributos de Epiphany

El generador de código Epiphany admite los siguientes atributos:

<!-- @atindex @code{disinterrupt}, Epiphany -->

<!-- @item disinterrupt -->

##### `disinterrupt`

Este atributo se aplica a funciones.

Hace que el compilador emita instrucciones para desactivar las interrupciones durante la ejecución de la función.

<!-- @atindex @code{forwarder_section}, Epiphany -->

<!-- @item forwarder_section -->

##### `forwarder_section`

Este atributo se aplica a funciones.

Modifica el comportamiento de un manejador de interrupciones. Si el manejador está en memoria externa fuera del alcance de una instrucción de salto, se genera un trampolín en memoria local para transferirle el control. El único argumento identifica la sección donde se coloca el trampolín.

<!-- @atindex @code{interrupt}, Epiphany -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida apropiadas. También puede generar una sección especial con código para inicializar la tabla de vectores de interrupción.

En Epiphany se pueden añadir uno o más parámetros opcionales, por ejemplo:

```c
void __attribute__ ((interrupt ("dma0, dma1"))) universal_dma_handler ();
```

Se admiten `reset`, `software_exception`, `page_miss`, `timer0`, `timer1`, `message`, `dma0`, `dma1`, `wand` y `swi`. Si se indican varios parámetros, se inicializan varias entradas de la tabla de vectores para la misma función: por cada `name`, se emite un salto a la función en la sección `ivt_entry_name`. Si se omiten todos los parámetros, no se genera ninguna entrada.

Las interrupciones permanecen habilitadas dentro de la función salvo que se especifique también `disinterrupt`.

Los siguientes ejemplos son usos válidos en Epiphany:

```c
void __attribute__ ((interrupt)) universal_handler ();
void __attribute__ ((interrupt ("dma1"))) dma1_handler ();
void __attribute__ ((interrupt ("dma0, dma1"))) 
  universal_dma_handler ();
void __attribute__ ((interrupt ("timer0"), disinterrupt))
  fast_timer_handler ();
void __attribute__ ((interrupt ("dma0, dma1"), 
                     forwarder_section ("tramp")))
  external_dma_handler ();
```

<!-- @atindex @code{long_call}, Epiphany
@atindex @code{short_call}, Epiphany
@cindex indirect calls, Epiphany -->

<!-- @item long_call
@itemx short_call -->

##### `long_call`

##### `short_call`

Estos atributos se aplican a funciones.

Indican cómo se llama a la función. Prevalecen sobre `-mlong-calls` y los ajustes de `#pragma long_calls`. Véanse las [opciones de Adapteva Epiphany](03-20-objetivos.md).

<!-- @anchor{H8/300 Function Attributes}
@anchor{H8/300 Variable Attributes}
@node H8/300 Attributes
@subsubsection H8/300 Attributes -->

#### Atributos de H8/300

Estos atributos están disponibles para objetivos H8/300:

<!-- @atindex @code{function_vector}, H8/300 -->

<!-- @item function_vector -->

##### `function_vector`

Este atributo se aplica a funciones.

En H8/300, H8/300H y H8S indica que se debe llamar a la función a través del vector de funciones. Esto reduce el tamaño del código, pero el vector tiene capacidad limitada (128 entradas en H8/300 y 64 en H8/300H y H8S) y comparte espacio con el vector de interrupciones.

<!-- @atindex @code{interrupt_handler}, H8/300 -->

<!-- @item interrupt_handler -->

##### `interrupt_handler`

Este atributo se aplica a funciones.

En H8/300, H8/300H y H8S indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @atindex @code{saveall}, H8/300
@cindex save all registers on the H8/300, H8/300H, and H8S -->

<!-- @item saveall -->

##### `saveall`

Este atributo se aplica a funciones.

En H8/300, H8/300H y H8S indica que se deben guardar en el prólogo todos los registros salvo el puntero de pila, tanto si se usan como si no.

<!-- @atindex @code{monitor}, H8/300 -->

<!-- @item monitor -->

##### `monitor`

Este atributo se aplica a funciones.

Indica una función monitora. GCC genera secuencias de entrada y salida que desactivan las interrupciones durante su ejecución.

<!-- @atindex @code{OS_Task}, H8/300 -->

<!-- @item OS_Task -->

##### `OS_Task`

Este atributo se aplica a funciones.

Desactiva las secuencias habituales de guardado y restauración de registros y de la pila a la entrada y salida de una función. El epílogo generado por GCC consta solo de una instrucción de retorno.

<!-- @atindex @code{eightbit_data}, H8/300
@cindex eight-bit data on the H8/300, H8/300H, and H8S -->

<!-- @item eightbit_data -->

##### `eightbit_data`

Este atributo se aplica a declaraciones de variables.

En H8/300, H8/300H y H8S coloca la variable en la sección de datos de ocho bits. El compilador puede generar código más eficiente para algunas operaciones sobre esos datos. Esta área está limitada a 256 bytes.

<!-- @atindex @code{tiny_data}, H8/300
@cindex tiny data section on the H8/300H and H8S -->

<!-- @item tiny_data -->

##### `tiny_data`

Este atributo se aplica a declaraciones de variables.

En H8/300H y H8S coloca la variable en la sección de datos pequeños. El compilador genera código de carga y almacenamiento más eficiente para esa sección, cuyo tamaño es algo inferior a 32 KB.

<!-- @anchor{IA-64 Function Attributes}
@anchor{IA-64 Variable Attributes} -->

<!-- Bloque 0204, extend.texi 7011–7323 -->

<!-- @node IA-64 Attributes
@subsubsection IA-64 Attributes -->

#### Atributos de IA-64

Estos atributos se admiten en objetivos IA-64:

<!-- @atindex @code{syscall_linkage}, IA-64 -->

<!-- @item syscall_linkage -->

##### `syscall_linkage`

Este atributo se aplica a funciones.

Modifica la convención de llamada de IA-64 marcando todos los registros de entrada como vivos en todas las salidas de la función. Así es posible reiniciar una llamada al sistema tras una interrupción sin guardar ni restaurar los registros de entrada. También evita que datos del kernel pasen al código de la aplicación.

<!-- @atindex @code{version_id}, IA-64 -->

<!-- @item version_id -->

##### `version_id`

Este atributo se aplica a funciones o variables globales.

En HP-UX sobre IA-64 renombra el símbolo para que incluya una cadena de versión, lo que permite versionar funciones por separado. Las cabeceras del sistema HP-UX pueden aplicar este mecanismo a algunas llamadas al sistema.

```c
extern int foo () __attribute__((version_id ("20040821")));
```

Las llamadas a `foo` se convierten en llamadas a `foo{20040821}`.

<!-- @atindex @code{model}, IA-64 -->

<!-- @item model (@var{model-name}) -->

##### `model (model-name)`

Este atributo se aplica a variables.

En IA-64 establece el modo de direccionar un objeto. Actualmente solo se admite `small` como `model-name`: indica direcciones «pequeñas» de 22 bits que se pueden cargar con `addl`. Este direccionamiento no es independiente de posición, por lo que el atributo no debe usarse en objetos definidos por bibliotecas compartidas.

<!-- @anchor{LoongArch Function Attributes}
@anchor{LoongArch Variable Attributes}
@node LoongArch Attributes
@subsubsection LoongArch Attributes -->

#### Atributos de LoongArch

El generador de código LoongArch admite los siguientes atributos:

<!-- @atindex @code{target}, LoongArch -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), `target` permite especificar opciones de compilación propias del objetivo para cada función. Se comportan como las opciones equivalentes de la línea de órdenes. Véanse las [opciones de LoongArch](03-20-objetivos.md).

Se pueden especificar varias `options` en el mismo atributo separándolas por comas. Por ejemplo:

```c
__attribute__((target("arch=la64v1.1,lasx")))
int
foo (int a)
{
  return a + 5;
}
```

Es válido y compila `foo` para LA64V1.1 con `lasx`.

Se permiten las siguientes opciones:

<!-- @atindex @code{target("strict-align")}, LoongArch -->

<!-- @item strict-align
@itemx no-strict-align -->

###### `strict-align`

###### `no-strict-align`

`strict-align` indica que el compilador no debe suponer que el sistema resuelve los accesos a memoria desalineados. Para permitir que suponga que el sistema resuelve los accesos a memoria alineados, puede especificarse `no-strict-align`. Equivale a utilizar `-mstrict-align` y `-mno-strict-align`, respectivamente.

<!-- @atindex @code{target("cmodel=")}, LoongArch -->

<!-- @item cmodel= -->

###### `cmodel=`

Indica el modelo de código para la función. Tiene el mismo comportamiento y admite los mismos argumentos que `-mcmodel=`.

<!-- @atindex @code{target("arch=")}, LoongArch -->

<!-- @item arch= -->

###### `arch=`

Especifica la versión y las extensiones de arquitectura que se usan en la función. Equivale a `-march=` en comportamiento y valores permitidos.

<!-- @atindex @code{target("tune=")}, LoongArch -->

<!-- @item tune= -->

###### `tune=`

Especifica el núcleo para el que se ajusta el rendimiento de la función. Equivale a `-mtune=` en comportamiento y valores permitidos.

<!-- @atindex @code{target("lsx")}, LoongArch -->

<!-- @item lsx
@itemx no-lsx -->

###### `lsx`

###### `no-lsx`

`lsx` permite generar instrucciones vectoriales al compilar la función; `no-lsx` no lo permite. Equivale a `-mlsx` y `-mno-lsx`, respectivamente.

<!-- @atindex @code{target("lasx")}, LoongArch -->

<!-- @item lasx
@itemx no-lasx -->

###### `lasx`

###### `no-lasx`

`lasx` permite generar instrucciones LASX al compilar la función; `no-lasx` no lo permite. El comportamiento difiere ligeramente del de `-mno-lasx` en la línea de órdenes. Por ejemplo:

```c
test.c:
typedef int v4i32
  __attribute__ ((vector_size(16),  aligned(16)));
v4i32 a, b, c;
#ifdef WITH_ATTR
__attribute__ ((target("no-lasx"))) void
#else
void
#endif
test ()
{
  c = a + b;
}
```

Al compilar con:

```c
$ gcc test.c -o test.s -O2 -mlasx -DWITH_ATTR
```

se puede vectorizar a 128 bits. En cambio, el método siguiente no permite vectorizar a 128 bits:

```c
$ gcc test.c -o test.s -O2 -mlasx -mno-lasx
```

<!-- @atindex @code{target("recipe")}, LoongArch -->

<!-- @item recipe
@itemx no-recipe -->

###### `recipe`

###### `no-recipe`

`recipe` permite generar instrucciones `frecipe.{s/d}` y `frsqrt.{s/d}` al compilar la función; `no-recipe` lo impide. Equivale a `-mrecipe` y `-mno-recipe`.

<!-- @atindex @code{target("div32")}, LoongArch -->

<!-- @item div32
@itemx no-div32 -->

###### `div32`

###### `no-div32`

`div32` determina si las instrucciones `div.w[u]` y `mod.w[u]` en máquinas de 64 bits se evalúan solo a partir de los 32 bits inferiores de los registros de entrada. Equivale a `-mdiv32` y `-mno-div32`.

<!-- @atindex @code{target("lam-bh")}, LoongArch -->

<!-- @item lam-bh
@itemx no-lam-bh -->

###### `lam-bh`

###### `no-lam-bh`

`lam-bh` permite generar instrucciones `am{swap/add}[_db].{b/h}` al compilar la función; `no-lam-bh` lo impide. Equivale a `-mlam-bh` y `-mno-lam-bh`.

<!-- @atindex @code{target("lamcas")}, LoongArch -->

<!-- @item lamcas
@itemx no-lamcas -->

###### `lamcas`

###### `no-lamcas`

`lamcas` permite generar instrucciones `amcas[_db].{b/h/w/d}` al compilar la función; `no-lamcas` lo impide. Equivale a `-mlamcas` y `-mno-lamcas`.

<!-- @atindex @code{target("scq")}, LoongArch -->

<!-- @item scq
@itemx no-scq -->

###### `scq`

###### `no-scq`

`scq` permite generar instrucciones `sc.q` al compilar la función; `no-scq` lo impide. Equivale a `-mscq` y `-mno-scq`.

<!-- @atindex @code{target("ld-seq-sa")}, LoongArch -->

<!-- @item ld-seq-sa
@itemx no-ld-seq-sa -->

###### `ld-seq-sa`

###### `no-ld-seq-sa`

`ld-seq-sa` indica que se necesitan barreras entre cargas de la misma dirección (`dbar 0x700`). Equivale a `-mld-seq-sa` y `-mno-ld-seq-sa`.

Especificar `target` en funciones individuales u optimizar en tiempo de enlace unidades de traducción compiladas con distintas opciones de objetivo puede afectar a las reglas de integración en línea.

En particular, solo se puede integrar en línea una función si sus características de arquitectura son un subconjunto de las disponibles para la función llamante.

Si la función llamada no lleva `always_inline`, no se integra en línea cuando el modelo de código de la función llamante difiere del suyo.

<!-- @atindex @code{target_clones}, LoongArch -->

<!-- @item target_clones (@var{options}) -->

##### `target_clones (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), `target_clones` compila copias de la función con cada una de las `options` proporcionadas. Véase [Varias versiones de una función](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Multiversioning.html).

`options` es una lista de cadenas separadas por comas. Se admiten las siguientes opciones, con un significado similar al que tienen en `target`:

- `default`
- `strict-align`
- `arch=`
- `lsx`
- `lasx`
- `frecipe`
- `div32`
- `lam-bh`
- `lamcas`
- `scq`
- `ld-seq-sa`

También se puede fijar la prioridad de las opciones, salvo la de `default`, en `target_clones`. Por ejemplo:

```c
__attribute__((target_clones ("default","arch=la64v1.1","lsx;priority=1")))
int
foo (int a)
{
  return a + 5;
}
```

<!-- @itemize @bullet
@end itemize -->

El orden predeterminado, de menor a mayor prioridad, es:

- `default`
- `arch=loongarch64`
- `strict-align`
- `frecipe`, `div32`, `lam-bh`, `lamcas`, `scq` y `ld-seq-sa`
- `lsx`
- `arch=la64v1.0`
- `arch=la64v1.1`
- `lasx`

Si se especifica la prioridad de una opción en `target_clones`, es superior a la de `lasx`.

Por ejemplo:

```c
__attribute__((target_clones ("default","arch=la64v1.1","lsx;priority=1")))
int
foo (int a)
{
  return a + 5;
}
```

En esta prueba, `lsx` tiene mayor prioridad que `arch=la64v1.1`.

Si a dos opciones se les asigna explícitamente la misma prioridad, se sigue aplicando el orden de la lista anterior.

Por ejemplo:

```c
__attribute__((target_clones ("default",
                              "arch=la64v1.1;priority=1",
                              "lsx;priority=1")))
int
foo (int a)
{
  return a + 5;
}
```

En esta prueba, `arch=la64v1.1;priority=1` tiene mayor prioridad que `lsx;priority=1`.

Los valores de las opciones de la línea de órdenes de GCC no se tienen en cuenta al calcular la prioridad.

<!-- @atindex @code{target_version}, LoongArch -->

<!-- Bloque 0205, extend.texi 7324–7576 -->

<!-- @item target_version (@var{option}) -->

##### `target_version (option)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), `target_version` crea una versión de la función que corresponde a la única cadena `option` proporcionada. Se puede aplicar el atributo a varias definiciones de la función con el mismo nombre que no tienen por qué ser idénticas. Véase [Varias versiones de una función](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Multiversioning.html).

Las opciones y prioridades admitidas en `option` son las mismas que para `target_clones`. El atributo necesita la biblioteca de C de GNU 2.38 o posterior, con soporte de HWCAP.

Por ejemplo, este código con `target_clones`:

```c
__attribute__((target_clones ("default",
			      "arch=la64v1.1",
			      "lsx;priority=1")))
int
foo (int a)
{
  return a + 5;
}
```

equivale a este con `target_version`:

```c
__attribute__((target_version ("default")))
int
foo (int a)
{
  return a + 5;
}
__attribute__((target_version ("arch=la64v1.1")))
int
foo (int a)
{
  return a + 5;
}
__attribute__((target_version ("lsx;priority=1")))
int
foo (int a)
{
  return a + 5;
}
```

<!-- @atindex @code{model}, LoongArch -->

<!-- @item model("@var{name}") -->

##### `model("name")`

Este atributo se aplica a variables.

En LoongArch permite direccionar la variable con un modelo de código distinto del indicado por la opción global `-mcmodel`. Es útil sobre todo si un atributo `section`, un guion de enlace o ambos sitúan el objeto en un lugar especial. Actualmente solo se admiten `normal` y `extreme` como valores de `name`.

<!-- @anchor{M32C Function Attributes}
@node M32C Attributes
@subsubsection M32C Attributes -->

#### Atributos de M32C

El generador de código M32C admite los siguientes atributos:

<!-- @atindex @code{bank_switch}, M32C -->

<!-- @item bank_switch -->

##### `bank_switch`

Este atributo se aplica a funciones.

En M32C, si se añade a un manejador de interrupciones, el prólogo y el epílogo usan conmutación de bancos para preservar los registros, en lugar de guardarlos en la pila.

<!-- @atindex @code{fast_interrupt}, M32C -->

<!-- @item fast_interrupt -->

##### `fast_interrupt`

Este atributo se aplica a funciones.

En M32C indica que la función es un manejador de interrupción rápida. Es como `interrupt`, salvo que se retorna con `freit` en lugar de `reit`.

<!-- @atindex @code{function_vector}, M16C/M32C -->

<!-- @item function_vector -->

##### `function_vector`

Este atributo se aplica a funciones.

En M16C/M32C, `function_vector` declara una función para llamadas a subrutinas de página especial. Reduce el tamaño del código en dos bytes por llamada. El argumento es el número de entrada en la tabla de vectores de página especial, que almacena los 16 bits inferiores de la dirección de entrada. Cada entrada tiene un número de página especial (de 18 a 255) que utilizan las instrucciones `jsrs`. Para generar las direcciones de salto, se añade 0x0F0000 en M16C o 0xFF0000 en M32C a las direcciones de dos bytes de la tabla de vectores. Por tanto, todas las rutinas deben quedar en 0x0F0000–0x0FFFFF en M16C o en 0xFF0000–0xFFFFFF en M32C.

En este ejemplo se ahorran dos bytes por llamada a `foo`:

```c
void foo (void) __attribute__((function_vector(0x18)));
void foo (void)
{
}

void bar (void)
{
    foo();
}
```

Si se define la función en un archivo y se llama desde otro, la declaración debe aparecer en ambos.

En el objetivo R8C se ignora este atributo.

<!-- @atindex @code{interrupt}, M32C -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @anchor{M32R/D Function Attributes}
@anchor{M32R/D Variable Attributes}
@node M32R/D Attributes
@subsubsection M32R/D Attributes -->

#### Atributos de M32R/D

El generador de código M32R/D admite los siguientes atributos:

<!-- @atindex @code{interrupt}, M32R/D -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @atindex @code{model}, M32R/D
@cindex function addressability on the M32R/D
@cindex variable addressability on the M32R/D -->

<!-- @item model (@var{model-name}) -->

##### `model (model-name)`

Este atributo se aplica a funciones y variables.

En M32R/D establece cómo direccionar un objeto y el código generado para una función. Los valores de `model-name` son `small`, `medium` o `large`, según el modelo de código.

Los objetos del modelo pequeño se sitúan en los 16 MB inferiores de memoria para poder cargar sus direcciones con `ld24`, y las funciones de ese modelo se pueden llamar con `bl`.

Los objetos del modelo mediano pueden situarse en cualquier lugar del espacio de 32 bits. Se generan instrucciones `seth/add3` para cargar sus direcciones y se puede llamar a sus funciones con `bl`.

Los objetos del modelo grande pueden situarse en cualquier lugar del espacio de 32 bits. Se usan instrucciones `seth/add3` para cargar sus direcciones. Puede que las funciones no estén al alcance de `bl`; el compilador genera la secuencia `seth/add3/jl`, mucho más lenta.

<!-- @anchor{m68k Function Attributes}
@node m68k Attributes
@subsubsection m68k Attributes -->

#### Atributos de m68k

El generador de código m68k admite los siguientes atributos:

<!-- @atindex @code{interrupt}, m68k
@atindex @code{interrupt_handler}, m68k -->

<!-- @item interrupt
@itemx interrupt_handler -->

##### `interrupt`

##### `interrupt_handler`

Estos atributos se aplican a funciones.

Indican que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas. Se puede utilizar cualquiera de los dos nombres.

<!-- @atindex @code{interrupt_thread}, fido -->

<!-- @item interrupt_thread -->

##### `interrupt_thread`

Este atributo se aplica a funciones.

En fido, una subarquitectura de m68k, indica que el manejador de interrupciones está diseñado para ejecutarse como hilo. El compilador omite prólogo y epílogo y sustituye la instrucción de retorno por `sleep`. Solo está disponible en fido.

<!-- @anchor{MicroBlaze Function Attributes}
@node MicroBlaze Attributes
@subsubsection MicroBlaze Attributes -->

#### Atributos de MicroBlaze

Estos atributos se admiten en objetivos MicroBlaze:

<!-- @atindex @code{save_volatiles}, MicroBlaze -->

<!-- @item save_volatiles -->

##### `save_volatiles`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El prólogo guarda todos los registros volátiles además de los no volátiles. Si es una función hoja, solo se guardan los volátiles que utiliza. Se genera un retorno de función normal en lugar de un retorno de interrupción.

<!-- @atindex @code{break_handler}, MicroBlaze
@cindex break handler functions -->

<!-- @item break_handler -->

##### `break_handler`

Este atributo se aplica a funciones.

Indica que la función es un manejador de ruptura. El compilador genera las secuencias de entrada y salida adecuadas. Se retorna de `break_handler` mediante `rtbd` en lugar de `rtsd`.

```c
void f () __attribute__ ((break_handler));
```

<!-- @atindex @code{interrupt_handler}, MicroBlaze
@atindex @code{fast_interrupt}, MicroBlaze -->

<!-- @item interrupt_handler
@itemx fast_interrupt -->

##### `interrupt_handler`

##### `fast_interrupt`

Estos atributos se aplican a funciones.

Indican que la función es un manejador de interrupciones. Utilícese `fast_interrupt` para manejadores de baja latencia e `interrupt_handler` para los demás. En ambos casos GCC genera el prólogo adecuado y retorna del manejador con `rtid` en lugar de `rtsd`.

<!-- @anchor{Microsoft Windows Function Attributes}
@anchor{Microsoft Windows Variable Attributes} -->

<!-- Bloque 0206, extend.texi 7577–7810 -->

<!-- @node Microsoft Windows Attributes
@subsubsection Microsoft Windows Attributes -->

#### Atributos de Microsoft Windows

<!-- @cindex @code{__declspec} -->

En Microsoft Windows y Symbian OS, GCC admite `__declspec` además de `__attribute__` y la sintaxis de atributos estándar de C o C++, por compatibilidad con otros compiladores. La sintaxis de `__declspec` admitida por GCC es limitada; úsese solo como se documenta expresamente en este apartado.

Los siguientes atributos están disponibles en Microsoft Windows y Symbian OS:

<!-- @atindex @code{dllexport}, Microsoft Windows -->

<!-- @item dllexport -->

##### `dllexport`

Este atributo se puede aplicar a funciones, variables y clases de C++.

En Microsoft Windows y Symbian OS, `dllexport` hace que el compilador proporcione un puntero global a un puntero en una DLL. Así se puede referenciar mediante `dllimport`. En Windows, el nombre del puntero se forma uniendo `_imp__` y el nombre de la función o variable.

Por compatibilidad con otros compiladores, `__declspec(dllexport)` puede usarse como sinónimo de `__attribute__ ((dllexport))`.

En sistemas que admiten `visibility`, el atributo también implica la visibilidad predeterminada. Es un error indicar explícitamente cualquier otra.

GCC emite por defecto todas las funciones en línea con `dllexport`. Esto puede aumentar el tamaño del archivo objeto. `-fno-keep-inline-dllexport` hace que GCC ignore el atributo para las funciones integradas en línea, salvo si se utiliza `-fkeep-inline-functions`.

El atributo se ignora en símbolos indefinidos.

En las clases de C++, marca como exportados los miembros de datos estáticos y las funciones miembro definidas no integradas en línea. Las constantes estáticas inicializadas dentro de la clase no se marcan, salvo si también se definen fuera de ella.

En Microsoft Windows existen otras formas de incluir el símbolo en la tabla de exportaciones de la DLL: un archivo `.def` con una sección `EXPORTS` o, con GNU ld, la opción de enlazador `--export-all`.

<!-- @atindex @code{dllimport}, Microsoft Windows -->

<!-- @item dllimport -->

##### `dllimport`

Este atributo se aplica a funciones, variables y clases de C++.

En Microsoft Windows y Symbian OS, `dllimport` hace que el compilador referencie una función o variable mediante un puntero global a un puntero configurado por la DLL que exporta el símbolo. Implica `extern`. En Windows, el nombre del puntero se forma uniendo `_imp__` y el nombre de la función o variable.

Por compatibilidad con otros compiladores, `__declspec(dllimport)` equivale a `__attribute__ ((dllimport))`.

En sistemas que admiten `visibility`, implica la visibilidad predeterminada. Es un error indicar explícitamente cualquier otra.

Actualmente se ignora en funciones integradas en línea. Aplicarlo a la *definición* de un símbolo produce un error. Si luego se define un símbolo declarado previamente `dllimport`, el atributo se ignora en las referencias posteriores y se emite una advertencia. Una declaración posterior con `dllexport` también prevalece sobre él.

En una clase C++ marca como importados los miembros de datos estáticos y las funciones miembro no integradas en línea. Se ignora en métodos virtuales para permitir generar tablas virtuales mediante rutinas intermediarias (thunks).

En Symbian OS sobre SH, `dllimport` también puede exportar la tabla virtual y la información de tipos en tiempo de ejecución. Esto ocurre si la clase tiene un constructor importado con dllimport o una función virtual no pura ni en línea y, en cualquiera de esos casos, tiene además un constructor o destructor en línea y una función clave definida en la unidad de traducción actual.

En Windows no es necesario usar `dllimport` con funciones, pero mejora ligeramente el rendimiento al eliminar un thunk de la DLL. Para variables importadas se puede prescindir de `dllimport` pasando `--enable-auto-import` al enlazador GNU. Si se usa el atributo en una variable, también se elimina un thunk de la DLL.

Un inconveniente es que un puntero a una *variable* `dllimport` no se puede utilizar como dirección constante. En cambio, un puntero a una *función* `dllimport` puede usarse como inicializador constante; en ese caso se referencia la dirección de una función auxiliar de la biblioteca de importación. En Windows, `-mnop-fun-dllimport` desactiva el atributo para funciones.

<!-- @atindex @code{selectany}, Microsoft Windows -->

<!-- @item selectany -->

##### `selectany`

Este atributo se aplica a variables.

`selectany` hace que una variable global inicializada se enlace una sola vez. Si el enlazador encuentra varias definiciones, elige la primera y descarta las demás. Como hace el compilador de Microsoft, se indica al enlazador que no advierta si las definiciones difieren en tamaño o contenido.

Aunque se usa principalmente con tipos POD, también se puede aplicar a objetos globales de C++ inicializados por un constructor. En tal caso se emite código de inicialización y destrucción estáticas en cada unidad de traducción que define el objeto, pero las llamadas al constructor y destructor quedan protegidas por una variable de guarda que se enlaza una sola vez.

`selectany` solo está disponible en objetivos Microsoft Windows. Por compatibilidad con otros compiladores, `__declspec (selectany)` se admite como sinónimo de `__attribute__ ((selectany))`.

<!-- @atindex @code{shared}, Microsoft Windows -->

<!-- @item shared -->

##### `shared`

Este atributo se aplica a variables.

En Windows, además de colocar definiciones de variables en una sección con nombre, se puede compartir esa sección entre todas las instancias en ejecución de un ejecutable o DLL. Este ejemplo define datos compartidos poniéndolos en la sección `shared` y marcándola como compartible:

```c
int foo __attribute__((section ("shared"), shared)) = 0;

int
main()
{
  /* Read and write foo.  All running
     copies see the same value.  */
  return 0;
}
```

Por cómo funciona el enlazador, `shared` solo se puede utilizar junto con `section` en una definición global completamente inicializada. Véase `section` para más información.

`shared` solo está disponible en Microsoft Windows.

<!-- @anchor{MIPS Function Attributes}
@node MIPS Attributes
@subsubsection MIPS Attributes -->

#### Atributos de MIPS

El generador de código MIPS admite los siguientes atributos:

<!-- @atindex @code{interrupt}, MIPS -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas. Un argumento opcional describe el modo de interrupción. GCC presupone el modo de controlador externo de interrupciones (EIC), que puede fijarse explícitamente con `eic`. Si no se enmascaran las interrupciones, se copia el nivel de prioridad solicitado (IPL) al IPL actual, de modo que solo se habilitan las de mayor prioridad. Para usar interrupciones vectorizadas, indíquese `vector=[sw0|sw1|hw0|hw1|hw2|hw3|hw4|hw5]`. Esto cambia el comportamiento de las interrupciones no enmascaradas: GCC enmascara todas desde sw0 hasta el vector indicado, inclusive.

<!-- @atindex @code{use_shadow_register_set}, MIPS -->

<!-- @item use_shadow_register_set -->

Los siguientes atributos permiten cambiar el comportamiento de un manejador de interrupciones:

###### `use_shadow_register_set`

Indica que el manejador usa un banco alternativo de registros en lugar de los registros de propósito general principales. El argumento opcional `intstack` indica que ese banco contiene un puntero de pila válido.

<!-- @atindex @code{keep_interrupts_masked}, MIPS -->

<!-- @item keep_interrupts_masked -->

###### `keep_interrupts_masked`

Este atributo se aplica a funciones.

Indica a GCC que mantenga enmascaradas las interrupciones en toda la función. Sin él, intenta volver a habilitarlas durante la mayor parte posible de la ejecución.

<!-- @atindex @code{use_debug_exception_return}, MIPS -->

<!-- @item use_debug_exception_return -->

###### `use_debug_exception_return`

Este atributo se aplica a funciones.

Indica a GCC que utilice `deret` para retornar. Los manejadores sin este atributo retornan con `eret`.

Los atributos se pueden combinar, como se muestra aquí:

```c
void __attribute__ ((interrupt)) v0 ();
void __attribute__ ((interrupt, use_shadow_register_set)) v1 ();
void __attribute__ ((interrupt, keep_interrupts_masked)) v2 ();
void __attribute__ ((interrupt, use_debug_exception_return)) v3 ();
void __attribute__ ((interrupt, use_shadow_register_set,
                     keep_interrupts_masked)) v4 ();
void __attribute__ ((interrupt, use_shadow_register_set,
                     use_debug_exception_return)) v5 ();
void __attribute__ ((interrupt, keep_interrupts_masked,
                     use_debug_exception_return)) v6 ();
void __attribute__ ((interrupt, use_shadow_register_set,
                     keep_interrupts_masked,
                     use_debug_exception_return)) v7 ();
void __attribute__ ((interrupt("eic"))) v8 ();
void __attribute__ ((interrupt("vector=hw3"))) v9 ();
```

<!-- @cindex indirect calls, MIPS
@atindex @code{long_call}, MIPS
@atindex @code{short_call}, MIPS
@atindex @code{near}, MIPS
@atindex @code{far}, MIPS -->

<!-- Bloque 0207, extend.texi 7811–8059 -->

<!-- @item long_call
@itemx short_call
@itemx near
@itemx far -->

##### `long_call`

##### `short_call`

##### `near`

##### `far`

Estos atributos se aplican a funciones.

Especifican cómo se llama a una función en MIPS y prevalecen sobre `-mlong-calls`; véanse las [opciones de MIPS](03-20-objetivos.md). `long_call` y `far` son sinónimos: el compilador carga siempre la dirección de la función en un registro y la llama usando ese registro. `short_call` y `near` son sinónimos con el efecto opuesto: las llamadas no PIC se deben efectuar con la instrucción `jal`, más eficiente.

<!-- @atindex @code{mips16}, MIPS
@atindex @code{nomips16}, MIPS -->

<!-- @item mips16
@itemx nomips16 -->

##### `mips16`

##### `nomips16`

Estos atributos se aplican a funciones.

En MIPS, `mips16` y `nomips16` activan o desactivan localmente la generación de código MIPS16. Se emite código MIPS16 para funciones marcadas `mips16` y no para las marcadas `nomips16`. Prevalecen sobre `-mips16` y `-mno-mips16` de la línea de órdenes. Véanse las [opciones de MIPS](03-20-objetivos.md).

Al compilar archivos con código MIPS16 y código que no lo es, `__mips16` refleja el ajuste de línea de órdenes y no el de cada función. La combinación puede llevarse mal con algunas extensiones de GCC, como `__builtin_apply`. Véase [Construcción de llamadas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Constructing-Calls.html).

<!-- @atindex @code{micromips}, MIPS
@atindex @code{nomicromips}, MIPS -->

<!-- @item micromips, MIPS
@itemx nomicromips, MIPS -->

##### `micromips`

##### `nomicromips`

Estos atributos se aplican a funciones.

En MIPS, `micromips` y `nomicromips` activan o desactivan localmente la generación de código microMIPS. Se emite código microMIPS para funciones marcadas `micromips` y no para las marcadas `nomicromips`. Prevalecen sobre `-mmicromips` y `-mno-micromips` de la línea de órdenes. Véanse las [opciones de MIPS](03-20-objetivos.md).

Al compilar archivos con código microMIPS y código que no lo es, `__mips_micromips` refleja el ajuste de línea de órdenes y no el de cada función. La combinación puede llevarse mal con extensiones como `__builtin_apply`. Véase [Construcción de llamadas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Constructing-Calls.html).

<!-- @atindex @code{nocompression}, MIPS -->

<!-- @item nocompression -->

##### `nocompression`

Este atributo se aplica a funciones.

En MIPS, `nocompression` desactiva localmente la generación de código MIPS16 y microMIPS. Prevalece sobre `-mips16` y `-mmicromips` de la línea de órdenes. Véanse las [opciones de MIPS](03-20-objetivos.md).

<!-- @atindex @code{use_hazard_barrier_return}, MIPS -->

<!-- @item use_hazard_barrier_return -->

##### `use_hazard_barrier_return`

Este atributo se aplica a funciones.

En lugar de una instrucción normal de retorno, indica al compilador que genere un retorno con barrera que resuelva todas las dependencias de ejecución e instrucciones pendientes durante el retorno.

<!-- @atindex @code{code_readable}, MIPS -->

<!-- @item code_readable -->

##### `code_readable`

Este atributo se aplica a funciones.

En objetivos MIPS con direccionamiento relativo al contador de programa, permite controlar el direccionamiento de un objeto. Acepta un argumento opcional:

<!-- @item no
@item yes
@item pcrel -->

- `no`: la función no debe leer el flujo de instrucciones como datos.
- `yes`: la función puede leer el flujo de instrucciones como datos.
- `pcrel`: la función puede leerlo en modo relativo al contador de programa.

Si no se indica el argumento, se utiliza `"yes"`.

<!-- @anchor{MSP430 Function Attributes}
@anchor{MSP430 Variable Attributes}
@node MSP430 Attributes
@subsubsection MSP430 Attributes -->

#### Atributos de MSP430

El generador de código MSP430 admite los siguientes atributos:

<!-- @atindex @code{critical}, MSP430 -->

<!-- @item critical -->

##### `critical`

Este atributo se aplica a funciones.

Las funciones críticas desactivan las interrupciones al entrar y restauran su estado previo al salir. No pueden llevar `naked`, `reentrant` ni `interrupt`.

El hardware MSP430 garantiza que las interrupciones se desactiven al entrar en funciones `interrupt` y que se restaure el estado anterior al salir. Por tanto, `critical` es redundante en ellas.

<!-- @atindex @code{interrupt}, MSP430 -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

El argumento opcional puede ser un nombre o un número. Un número indica la posición de la tabla de vectores (0–31) que se asigna al manejador. Un nombre se interpreta como nombre simbólico de la posición y debe corresponder a una entrada del guion de enlace. Por defecto, se reconocen `watchdog` para el vector 26, `nmi` para el 30 y `reset` para el 31.

<!-- @atindex @code{reentrant}, MSP430 -->

<!-- @item reentrant -->

##### `reentrant`

Este atributo se aplica a funciones.

Las funciones reentrantes desactivan las interrupciones al entrar y las habilitan al salir. No pueden llevar `naked` ni `critical`, pero sí `interrupt`.

<!-- @atindex @code{wakeup}, MSP430 -->

<!-- @item wakeup -->

##### `wakeup`

Solo se aplica a funciones de interrupción. Se ignora sin aviso en otras funciones.

Al salir, una función de interrupción con `wakeup` saca al procesador de cualquier estado de bajo consumo en el que se encuentre.

<!-- @atindex @code{lower}, MSP430
@atindex @code{upper}, MSP430
@atindex @code{either}, MSP430 -->

<!-- @item lower
@itemx upper
@itemx either -->

##### `lower`

##### `upper`

##### `either`

Estos atributos se aplican a funciones y variables.

En MSP430, indican si la función o variable debe situarse en memoria baja o alta, o si lo decide el enlazador. Solo tienen efecto al compilar para MSP430X con el modelo de memoria grande.

Se utilizan con un guion de enlace ampliado para indicar dónde colocar las secciones con prefijos `.lower` y `.upper`. Por ejemplo, además de situar `.data`, el guion sitúa `.lower.data` y `.upper.data`. Se pretende que las secciones `lower` vayan a una región pequeña pero de acceso más fácil, y las secciones superiores a una mayor pero de acceso más lento.

`either` indica al enlazador que coloque el objeto en la sección `lower` correspondiente si hay espacio. Si no lo hay, lo sitúa en `upper`. El algoritmo no busca una distribución óptima de las secciones `lower`: hace una sola pasada sobre los objetos. `-ffunction-sections` y `-fdata-sections` pueden facilitar la colocación al producir regiones más pequeñas.

`lower` tiene funciones adicionales cuando se aplica a variables.

Si se ha pasado `-mdata-region=` con `upper,either,none` o se ha aplicado `section` a una variable, el compilador genera instrucciones 430X para manejarla. Debe suponer que la variable podría estar en la región alta (por encima de 0xFFFF). `lower` indica que está en la memoria baja y que es seguro usar instrucciones 430. Si se aplica `section`, se utiliza el nombre de sección indicado, sin añadir el prefijo `.lower`.

<!-- @anchor{NDS32 Function Attributes}
@node NDS32 Attributes
@subsubsection NDS32 Attributes -->

#### Atributos de NDS32

El generador de código NDS32 admite los siguientes atributos:

<!-- @atindex @code{exception}, NDS32
@cindex exception handler functions, NDS32 -->

<!-- @item exception -->

##### `exception`

Este atributo se aplica a funciones.

En NDS32 indica que la función es un manejador de excepciones. El compilador genera las secciones correspondientes para este tipo de manejador.

<!-- @atindex @code{interrupt}, NDS32 -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

<!-- @atindex @code{nested}, NDS32
@atindex @code{not_nested}, NDS32
@atindex @code{nested_ready}, NDS32
@atindex @code{save_all}, NDS32
@atindex @code{partial_save}, NDS32 -->

<!-- @item nested
@item not_nested
@item nested_ready
@item save_all
@item partial_save -->

En NDS32 indica que la función es un manejador de interrupciones. El compilador genera las secciones correspondientes. Se pueden usar los siguientes atributos para cambiar su comportamiento:

- `nested`: la rutina de servicio de interrupción se puede interrumpir.
- `not_nested`: la rutina de servicio de interrupción no se puede interrumpir.
- `nested_ready`: la rutina se puede interrumpir después de activar `PSW.GIE` (habilitación global de interrupciones). Así puede ejecutar un fragmento crítico breve antes de habilitarlas.
- `save_all`: el sistema ayuda a guardar todos los registros en la pila antes de entrar al manejador.
- `partial_save`: el sistema ayuda a guardar en la pila los registros de la función llamante antes de entrar al manejador.

<!-- @atindex @code{reset}, NDS32
@cindex reset handler functions -->

<!-- Bloque 0208, extend.texi 8060–8338 -->

<!-- @item reset -->

##### `reset`

Este atributo se aplica a funciones.

<!-- @atindex @code{nmi}, NDS32
@atindex @code{warm}, NDS32 -->

<!-- @item nmi
@item warm -->

En NDS32 indica que la función es un manejador de reinicio. El compilador genera las secciones correspondientes. Se pueden usar los siguientes atributos para gestionar excepciones adicionales:

- `nmi`: especifica una función definida por el usuario para atender una interrupción no enmascarable (NMI).
- `warm`: especifica una función definida por el usuario para atender un reinicio en caliente.

<!-- @anchor{Nvidia PTX Function Attributes}
@anchor{Nvidia PTX Variable Attributes}
@node Nvidia PTX Attributes
@subsubsection Nvidia PTX Attributes -->

#### Atributos de Nvidia PTX

El generador de código Nvidia PTX admite los siguientes atributos:

<!-- @atindex @code{kernel}, Nvidia PTX -->

<!-- @item kernel -->

##### `kernel`

Este atributo se aplica a funciones.

La función se compila como una función kernel, es decir, se puede invocar desde el anfitrión mediante la biblioteca de ejecución de CUDA. De forma predeterminada, solo se puede llamar a funciones PTX desde otras funciones PTX.

Las funciones kernel deben devolver `void`.

<!-- @atindex @code{shared}, Nvidia PTX -->

<!-- @item shared -->

##### `shared`

Este atributo se aplica a variables.

Coloca una variable en el espacio de memoria `.shared`. Este espacio es privado de cada conjunto cooperativo de hilos: solo los hilos del mismo bloque comparten la misma instancia de la variable. El entorno de ejecución no inicializa las variables de este espacio.

<!-- @anchor{PowerPC Function Attributes}
@anchor{PowerPC Type Attributes}
@anchor{PowerPC Variable Attributes}
@node PowerPC Attributes
@subsubsection PowerPC Attributes -->

#### Atributos de PowerPC

El generador de código PowerPC admite los siguientes atributos:

<!-- @cindex indirect calls, PowerPC
@atindex @code{longcall}, PowerPC
@atindex @code{shortcall}, PowerPC -->

<!-- @item longcall
@itemx shortcall -->

##### `longcall`

##### `shortcall`

Estos atributos se aplican a funciones.

`longcall` indica que la función puede estar lejos del punto de llamada y requerir una secuencia de llamada distinta y más costosa. `shortcall` indica que siempre está lo bastante cerca para utilizar la secuencia corta. Ambos prevalecen sobre `-mlongcall` y el ajuste de `#pragma longcall`.

Véanse las [opciones de RS/6000 y PowerPC](03-20-objetivos.md) para determinar cuándo son necesarias las llamadas largas.

<!-- @atindex @code{target}, PowerPC -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), permite especificar opciones de compilación propias del objetivo.

En PowerPC se admiten las siguientes opciones:

<!-- @atindex @code{target("altivec")}, PowerPC -->

<!-- @item altivec
@itemx no-altivec -->

###### `altivec`

###### `no-altivec`

Permite o impide generar instrucciones AltiVec. En código de 32 bits no se pueden activar sin `-mabi=altivec` en la línea de órdenes.

<!-- @atindex @code{target("cmpb")}, PowerPC -->

<!-- @item cmpb
@itemx no-cmpb -->

###### `cmpb`

###### `no-cmpb`

Permite o impide generar la instrucción de comparación de bytes de POWER6 y otros procesadores que admiten PowerPC V2.05.

<!-- @atindex @code{target("dlmzb")}, PowerPC -->

<!-- @item dlmzb
@itemx no-dlmzb -->

###### `dlmzb`

###### `no-dlmzb`

Permite o impide generar la instrucción de búsqueda de cadenas `dlmzb` de IBM 405, 440, 464 y 476, que se genera de forma predeterminada en estos objetivos.

<!-- @atindex @code{target("fprnd")}, PowerPC -->

<!-- @item fprnd
@itemx no-fprnd -->

###### `fprnd`

###### `no-fprnd`

Permite o impide generar las instrucciones de redondeo de coma flotante a entero de POWER5+ y otros procesadores que admiten PowerPC V2.03.

<!-- @atindex @code{target("hard-dfp")}, PowerPC -->

<!-- @item hard-dfp
@itemx no-hard-dfp -->

###### `hard-dfp`

###### `no-hard-dfp`

Permite o impide generar las instrucciones de coma flotante decimal de determinados procesadores POWER.

<!-- @atindex @code{target("isel")}, PowerPC -->

<!-- @item isel
@itemx no-isel -->

###### `isel`

###### `no-isel`

Permite o impide generar la instrucción ISEL.

<!-- @atindex @code{target("mfcrf")}, PowerPC -->

<!-- @item mfcrf
@itemx no-mfcrf -->

###### `mfcrf`

###### `no-mfcrf`

Permite o impide generar la instrucción de traslado desde un campo del registro de condición de POWER4 y otros procesadores que admiten PowerPC V2.01.

<!-- @atindex @code{target("mulhw")}, PowerPC -->

<!-- @item mulhw
@itemx no-mulhw -->

###### `mulhw`

###### `no-mulhw`

Permite o impide generar instrucciones de multiplicación y multiplicación con acumulación de media palabra en IBM 405, 440, 464 y 476. Se generan de forma predeterminada para esos objetivos.

<!-- @atindex @code{target("multiple")}, PowerPC -->

<!-- @item multiple
@itemx no-multiple -->

###### `multiple`

###### `no-multiple`

Permite o impide generar instrucciones de carga y almacenamiento de varias palabras.

<!-- @atindex @code{target("update")}, PowerPC -->

<!-- @item update
@itemx no-update -->

###### `update`

###### `no-update`

Permite o impide generar instrucciones de carga o almacenamiento que actualizan el registro base a la dirección de memoria calculada.

<!-- @atindex @code{target("popcntb")}, PowerPC -->

<!-- @item popcntb
@itemx no-popcntb -->

###### `popcntb`

###### `no-popcntb`

Permite o impide generar las instrucciones de recuento de bits activos y estimación del recíproco en coma flotante de doble precisión de POWER5 y otros procesadores que admiten PowerPC V2.02.

<!-- @atindex @code{target("popcntd")}, PowerPC -->

<!-- @item popcntd
@itemx no-popcntd -->

###### `popcntd`

###### `no-popcntd`

Permite o impide generar la instrucción de recuento de bits activos de POWER7 y otros procesadores que admiten PowerPC V2.06.

<!-- @atindex @code{target("powerpc-gfxopt")}, PowerPC -->

<!-- @item powerpc-gfxopt
@itemx no-powerpc-gfxopt -->

###### `powerpc-gfxopt`

###### `no-powerpc-gfxopt`

Permite o impide generar las instrucciones opcionales del grupo gráfico de PowerPC, entre ellas la selección de coma flotante.

<!-- @atindex @code{target("powerpc-gpopt")}, PowerPC -->

<!-- @item powerpc-gpopt
@itemx no-powerpc-gpopt -->

###### `powerpc-gpopt`

###### `no-powerpc-gpopt`

Permite o impide generar las instrucciones opcionales del grupo de propósito general de PowerPC, entre ellas la raíz cuadrada de coma flotante.

<!-- @atindex @code{target("recip-precision")}, PowerPC -->

<!-- @item recip-precision
@itemx no-recip-precision -->

###### `recip-precision`

###### `no-recip-precision`

Se supone o se deja de suponer que las instrucciones de estimación del recíproco ofrecen mayor precisión que la exigida por la ABI de PowerPC.

<!-- @atindex @code{target("string")}, PowerPC -->

<!-- @item string
@itemx no-string -->

###### `string`

###### `no-string`

Permite o impide generar instrucciones de carga de cadenas y almacenamiento de palabras de cadena para guardar varios registros y mover bloques pequeños.

<!-- @atindex @code{target("vsx")}, PowerPC -->

<!-- @item vsx
@itemx no-vsx -->

###### `vsx`

###### `no-vsx`

Permite o impide generar instrucciones vectoriales y escalares (VSX) y habilita funciones incorporadas de acceso más directo a ese juego de instrucciones. En código de 32 bits no se pueden activar VSX ni AltiVec sin `-mabi=altivec` en la línea de órdenes.

<!-- @atindex @code{target("friz")}, PowerPC -->

<!-- @item friz
@itemx no-friz -->

###### `friz`

###### `no-friz`

Genera o no genera `friz` cuando `-funsafe-math-optimizations` optimiza el redondeo de un valor de coma flotante a un entero de 64 bits y su conversión de vuelta. `friz` no devuelve el mismo valor si el número es demasiado grande para representarse como entero.

<!-- @atindex @code{target("avoid-indexed-addresses")}, PowerPC -->

<!-- @item avoid-indexed-addresses
@itemx no-avoid-indexed-addresses -->

###### `avoid-indexed-addresses`

###### `no-avoid-indexed-addresses`

Hace que el código intente evitar o no la carga y el almacenamiento con direccionamiento indexado.

<!-- @atindex @code{target("paired")}, PowerPC -->

<!-- @item paired
@itemx no-paired -->

###### `paired`

###### `no-paired`

Permite o impide generar instrucciones SIMD PAIRED.

<!-- @atindex @code{target("longcall")}, PowerPC -->

<!-- @item longcall
@itemx no-longcall -->

###### `longcall`

###### `no-longcall`

Genera código suponiendo o no que todas las funciones están lejos y requieren una secuencia de llamada más larga y costosa.

<!-- @atindex @code{target("cpu=@var{CPU}")}, PowerPC -->

Indica la arquitectura para la que se genera el código de la función. Con `target("cpu=power7")`, para código de 32 bits no se generan instrucciones VSX ni AltiVec salvo que se utilice `-mabi=altivec`.

<!-- @atindex @code{target("tune=@var{TUNE}")}, PowerPC -->

Indica la arquitectura para la que se ajusta la función. Si se indica `target("cpu=CPU")` pero no `target("tune=TUNE")`, el compilador optimiza para `CPU`, no con el ajuste predeterminado de la línea de órdenes.

En PowerPC no se integra en línea una función con opciones de objetivo distintas de las de su llamante, salvo que las de la función llamada sean un subconjunto.

<!-- @atindex @code{ms_struct}, PowerPC
@atindex @code{gcc_struct}, PowerPC -->

<!-- @item ms_struct
@itemx gcc_struct -->

##### `ms_struct`

##### `gcc_struct`

Estos atributos pueden aplicarse a declaraciones de variables y estructuras.

Véase la documentación de estructuras en [Atributos de x86](#atributos-de-x86).

<!-- @atindex @code{altivec}, PowerPC -->

<!-- @item altivec -->

##### `altivec`

`altivec` se aplica a variables y tipos.

Permite declarar tipos vectoriales AltiVec documentados en el manual de la interfaz de programación de AltiVec. Requiere uno de tres argumentos: `vector__`, `pixel__` (siempre seguido de unsigned short) o `bool__` (siempre seguido de unsigned).

```c
__attribute__((altivec(vector__)))
__attribute__((altivec(pixel__))) unsigned short
__attribute__((altivec(bool__))) unsigned
```

Estos atributos sirven principalmente para implementar las palabras clave AltiVec `__vector`, `__pixel` y `__bool`.

<!-- @anchor{RISC-V Function Attributes} -->

<!-- Bloque 0209, extend.texi 8339–8639 -->

<!-- @node RISC-V Attributes
@subsubsection RISC-V Attributes -->

#### Atributos de RISC-V

El generador de código RISC-V admite los siguientes atributos:

<!-- @atindex @code{interrupt}, RISC-V -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

Se puede indicar la clase de interrupción mediante un parámetro opcional de `interrupt`, por ejemplo:

```c
void f (void) __attribute__ ((interrupt ("supervisor")));
```

Los valores permitidos son `supervisor`, `machine` y `rnmi`. Si no se indica el parámetro, se utiliza `machine`.

<!-- @atindex @code{riscv_vector_cc}, RISC-V -->

<!-- @item riscv_vector_cc -->

##### `riscv_vector_cc`

Este atributo se aplica a funciones.

Fuerza a la función a utilizar la variante vectorial de la convención de llamada.

```c
void foo() __attribute__((riscv_vector_cc));
[[riscv::vector_cc]] void foo(); // For C++11 and C23
```

<!-- @atindex @code{target}, RISC-V -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), permite especificar opciones de compilación propias del objetivo.

RISC-V admite las opciones siguientes. En general, se comportan como sus equivalentes de la línea de órdenes, pero se aplican a cada función. Véanse las [opciones de RISC-V](03-20-objetivos.md).

<!-- @atindex @code{target("arch=")}, RISC-V -->

<!-- @item arch= -->

###### `arch=`

Especifica la versión y las extensiones de arquitectura de la función. Tiene el mismo comportamiento y admite los mismos argumentos que `-march=`. Además, admite una lista de extensiones que se activan al anteponer `+` a su nombre. Por ejemplo, `arch=+zba` activa `zba`. Se pueden activar varias extensiones separándolas con comas, por ejemplo `arch=+zba,+zbb`.

<!-- @atindex @code{target("tune=")}, RISC-V -->

<!-- @item tune= -->

###### `tune=`

Especifica el núcleo para el que se ajusta el rendimiento de la función. Equivale a `-mtune=` en comportamiento y valores permitidos.

<!-- @atindex @code{target("cpu=")}, RISC-V -->

<!-- @item cpu= -->

###### `cpu=`

Especifica tanto el núcleo para el que se ajusta el rendimiento como las características de arquitectura que se usan. Equivale a `-mcpu=` en comportamiento y valores permitidos.

<!-- @atindex @code{target("max-vectorization")}, RISC-V -->

<!-- @item max-vectorization
@itemx no-max-vectorization -->

###### `max-vectorization`

###### `no-max-vectorization`

`max-vectorization` hace que el vectorizador considere todos los bucles vectoriales más rentables que sus bucles escalares originales al optimizar la función. `no-max-vectorization` desactiva ese comportamiento. Equivale a `-mmax-vectorization` y `-mno-max-vectorization`.

Los atributos de objetivo anteriores se pueden especificar así:

```c
__attribute__((target("attr-string")))
int
f (int a)
{
  return a + 5;
}
```

`attr-string` es una de las cadenas de atributos especificadas arriba.

Se pueden especificar varios atributos de objetivo de la función separándolos con punto y coma. Por ejemplo:

```c
__attribute__((target("arch=+zba,+zbb;tune=rocket")))
int
foo (int a)
{
  return a + 5;
}
```

Este ejemplo es válido: compila `foo` con `zba` y `zbb` y ajusta el resultado para `rocket`.

<!-- @anchor{RL78 Function Attributes}
@anchor{RL78 Variable Attributes}
@node RL78 Attributes
@subsubsection RL78 Attributes -->

#### Atributos de RL78

El generador de código RL78 admite los siguientes atributos:

<!-- @atindex @code{interrupt}, RL78
@atindex @code{brk_interrupt}, RL78 -->

<!-- @item interrupt
@itemx brk_interrupt -->

##### `interrupt`

##### `brk_interrupt`

Estos atributos se aplican a funciones.

Indican que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

Utilícese `brk_interrupt` en lugar de `interrupt` para los manejadores destinados al código de operación `BRK`, es decir, los que deben terminar en `RETB` y no en `RETI`.

<!-- @atindex @code{saddr}, RL78 -->

<!-- @item saddr -->

##### `saddr`

Este atributo se aplica a variables.

El generador de código RL78 admite `saddr` para colocar la variable en el área SADDR, que permite un acceso más eficiente que el de la región de memoria predeterminada.

<!-- @anchor{RX Function Attributes}
@node RX Attributes
@subsubsection RX Attributes -->

#### Atributos de RX

El generador de código RX admite los siguientes atributos:

<!-- @atindex @code{fast_interrupt}, RX -->

<!-- @item fast_interrupt -->

##### `fast_interrupt`

Este atributo se aplica a funciones.

En RX indica que la función es un manejador de interrupción rápida. Es como `interrupt`, pero retorna mediante `freit` en lugar de `reit`.

<!-- @atindex @code{interrupt}, RX -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

En RX y RL78 se pueden especificar uno o más números de vector como argumentos y designar una tabla alternativa por su nombre. Los parámetros se procesan en orden, de modo que un manejador puede asignarse a varias entradas de varias tablas. La cadena especial `"$default"` hace que la función se utilice para las posiciones vacías de la tabla actual.

El ejemplo asigna una función a un vector de la tabla predeterminada. Se pueden usar macros del preprocesador para los nombres simbólicos de vector propios de un chip.

```c
void __attribute__ ((interrupt (5))) txd1_handler ();
```

El ejemplo asigna una función a dos posiciones de la tabla predeterminada mediante macros definidas en otro lugar, y la convierte en el valor predeterminado de la tabla `dct`:

```c
void __attribute__ ((interrupt (RXD1_VECT,RXD2_VECT,"dct","$default")))
	txd1_handler ();
```

<!-- @atindex @code{vector}, RX -->

<!-- @item vector -->

##### `vector`

Este atributo se aplica a funciones.

En RX equivale a `interrupt`, incluidos sus parámetros, salvo que la función no se convierte en un manejador de interrupción y conserva la ABI normal de llamadas de C. Véase `interrupt` para la descripción de sus argumentos.

<!-- @anchor{S/390 Function Attributes}
@node S/390 Attributes
@subsubsection S/390 Attributes -->

#### Atributos de S/390

Estos atributos se admiten en S/390:

<!-- @atindex @code{hotpatch}, S/390 -->

<!-- @item hotpatch (@var{halfwords-before-function-label},@var{halfwords-after-function-label}) -->

##### `hotpatch (halfwords-before-function-label,halfwords-after-function-label)`

Este atributo se aplica a funciones.

En S/390 System z permite generar un prólogo que admite modificaciones en caliente. El atributo `hotpatch` prevalece sobre `-mhotpatch=` si también se indica. El primer argumento especifica el número de medias palabras que se añaden antes de la etiqueta de función. El segundo, si se indica, especifica las que se añaden después. El máximo para ambos argumentos es 1000000.

Si los dos argumentos valen cero, se desactivan las modificaciones en caliente.

<!-- @atindex @code{target}, S/390 -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), permite configurar opciones de compilación propias del objetivo.

En S/390 se admiten las siguientes opciones:

<!-- @item arch=
@item tune=
@item stack-guard=
@item stack-size=
@item branch-cost=
@item warn-framesize=
@item backchain
@itemx no-backchain
@item hard-dfp
@itemx no-hard-dfp
@item hard-float
@itemx soft-float
@item htm
@itemx no-htm
@item vx
@itemx no-vx
@item packed-stack
@itemx no-packed-stack
@item small-exec
@itemx no-small-exec
@item mvcle
@itemx no-mvcle
@item warn-dynamicstack
@itemx no-warn-dynamicstack -->

`arch=`, `tune=`, `stack-guard=`, `stack-size=`, `branch-cost=`, `warn-framesize=`, `backchain`, `no-backchain`, `hard-dfp`, `no-hard-dfp`, `hard-float`, `soft-float`, `htm`, `no-htm`, `vx`, `no-vx`, `packed-stack`, `no-packed-stack`, `small-exec`, `no-small-exec`, `mvcle`, `no-mvcle`, `warn-dynamicstack`, `no-warn-dynamicstack`.

Las opciones funcionan como las de la línea de órdenes de S/390 sin el prefijo `-m`, salvo que no modifican ninguna macro de características. Por ejemplo:

```c
target("no-vx")
```

no elimina la definición de la macro `__VEC__`.

<!-- @anchor{SH Function Attributes}
@node SH Attributes
@subsubsection SH Attributes -->

#### Atributos de SH

Estos atributos se admiten en la familia SH:

<!-- @atindex @code{function_vector}, SH
@cindex calling functions through the function vector on SH2A -->

<!-- @item function_vector -->

##### `function_vector`

Este atributo se aplica a funciones.

En SH2A declara que la función debe invocarse mediante direccionamiento relativo a TBR. Su argumento es el número de entrada de la función en la tabla de vectores que incluye todas las funciones direccionables respecto de TBR. Antes de llamar a cualquier función marcada, se debe inicializar TBR para que apunte al comienzo de la tabla, normalmente en la rutina de arranque. La tabla admite hasta 256 entradas. Se usa una instrucción de salto sin retardo propia de SH2A, `JSR/N @(disp8,TBR)`.

En una aplicación, el atributo ahorra al menos 8 bytes de código en la primera llamada a una función y 2 bytes por cada llamada sucesiva a la misma función.

<!-- @atindex @code{interrupt_handler}, SH -->

<!-- Bloque 0210, extend.texi 8640–8913 -->

<!-- @item interrupt_handler -->

##### `interrupt_handler`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @atindex @code{nosave_low_regs}, SH -->

<!-- @item nosave_low_regs -->

##### `nosave_low_regs`

Este atributo se aplica a funciones.

En SH indica que una función `interrupt_handler` no debe guardar ni restaurar R0…R7. Se puede usar en objetivos SH3* y SH4* con un segundo banco R0…R7 para manejadores de interrupciones no reentrantes.

<!-- @atindex @code{renesas}, SH -->

<!-- @item renesas -->

##### `renesas`

Este atributo se aplica a funciones.

En SH especifica que la función o estructura sigue la ABI de Renesas.

<!-- @atindex @code{resbank}, SH -->

<!-- @item resbank -->

##### `resbank`

Este atributo se aplica a funciones.

En SH2A habilita el guardado y la restauración de registros a alta velocidad mediante un banco para rutinas `interrupt_handler`. El guardado en el banco ocurre automáticamente después de que la CPU acepte una interrupción que utiliza ese banco.

En el banco se guardan los diecinueve registros de 32 bits (R0 a R14, GBR, MACH, MACL y PR) y el desplazamiento de la dirección de la tabla de vectores. Los bancos se apilan en orden FILO: el primer banco que entra es el último que sale. Se restauran mediante una instrucción RESBANK.

<!-- @atindex @code{sp_switch}, SH -->

<!-- @item sp_switch -->

##### `sp_switch`

Este atributo se aplica a funciones.

En SH indica que una función `interrupt_handler` debe cambiar a otra pila. Su argumento es una cadena que nombra la variable global que contiene la dirección de la pila alternativa.

```c
void *alt_stack;
void f () __attribute__ ((interrupt_handler,
                          sp_switch ("alt_stack")));
```

<!-- @atindex @code{trap_exit}, SH -->

<!-- @item trap_exit -->

##### `trap_exit`

Este atributo se aplica a funciones.

En SH hace que un `interrupt_handler` retorne mediante `trapa` en vez de `rte`. El argumento entero indica el número de trampa.

<!-- @atindex @code{trapa_handler}, SH -->

<!-- @item trapa_handler -->

##### `trapa_handler`

Este atributo se aplica a funciones.

En SH se parece a `interrupt_handler`, pero no guarda ni restaura todos los registros.

<!-- @anchor{Symbian OS Function Attributes}
@node Symbian OS Attributes
@subsubsection Symbian OS Attributes -->

#### Atributos de Symbian OS

Véanse los [atributos de Microsoft Windows](#atributos-de-microsoft-windows) para `dllexport` y `dllimport`.

<!-- @anchor{V850 Function Attributes}
@anchor{V850 Variable Attributes}
@node V850 Attributes
@subsubsection V850 Attributes -->

#### Atributos de V850

El generador de código V850 admite los siguientes atributos:

<!-- @atindex @code{interrupt}, V850
@atindex @code{interrupt_handler}, V850 -->

<!-- @item interrupt
@itemx interrupt_handler -->

##### `interrupt`

##### `interrupt_handler`

Estos atributos se aplican a funciones.

Indican que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas si está presente cualquiera de ellos.

<!-- @atindex @code{sda}, V850 -->

<!-- @item sda -->

##### `sda`

Este atributo se aplica a variables.

Coloca explícitamente la variable en el área de datos pequeños, con capacidad de hasta 64 kilobytes.

<!-- @atindex @code{tda}, V850 -->

<!-- @item tda -->

##### `tda`

Este atributo se aplica a variables.

Coloca explícitamente la variable en el área de datos diminutos, con capacidad total de 256 bytes.

<!-- @atindex @code{zda}, V850 -->

<!-- @item zda -->

##### `zda`

Este atributo se aplica a variables.

Coloca explícitamente la variable en los primeros 32 kilobytes de memoria.

<!-- @anchor{Visium Function Attributes}
@node Visium Attributes
@subsubsection Visium Attributes -->

#### Atributos de Visium

El generador de código Visium admite los siguientes atributos:

<!-- @atindex @code{interrupt}, Visium -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @anchor{x86 Function Attributes}
@anchor{x86 Type Attributes}
@anchor{x86 Variable Attributes}
@node x86 Attributes
@subsubsection x86 Attributes -->

#### Atributos de x86

El generador de código x86 admite los siguientes atributos:

<!-- @atindex @code{cdecl}, x86-32
@cindex functions that pop the argument stack on x86-32
@opindex mrtd -->

<!-- @item cdecl -->

##### `cdecl`

Este atributo se aplica a funciones.

En x86-32, `cdecl` hace que el compilador suponga que la función llamante retira de la pila el espacio usado para pasar los argumentos. Es útil para anular `-mrtd`.

<!-- @atindex @code{fastcall}, x86-32
@cindex functions that pop the argument stack on x86-32 -->

<!-- @item fastcall -->

##### `fastcall`

Este atributo se aplica a funciones.

En x86-32, `fastcall` pasa el primer argumento, si es de tipo entero, en ECX, y el segundo, si es de tipo entero, en EDX. Los argumentos posteriores y los de otros tipos se pasan en la pila. La función llamada retira de la pila los argumentos. Si el número de argumentos es variable, todos se pasan en la pila.

<!-- @atindex @code{thiscall}, x86-32
@cindex functions that pop the argument stack on x86-32 -->

<!-- @item thiscall -->

##### `thiscall`

Este atributo se aplica a funciones.

En x86-32, `thiscall` pasa el primer argumento, si es de tipo entero, en ECX. Los argumentos posteriores y los de otros tipos se pasan en la pila. La función llamada retira de la pila los argumentos. Si el número de argumentos es variable, todos se pasan en la pila. `thiscall` está pensado para funciones miembro no estáticas de C++. Como extensión GCC, se puede usar esta convención en funciones de C y métodos miembro estáticos.

<!-- @atindex @code{ms_abi}, x86
@atindex @code{sysv_abi}, x86 -->

<!-- @item ms_abi
@itemx sysv_abi -->

##### `ms_abi`

##### `sysv_abi`

Estos atributos se aplican a funciones.

En x86 de 32 y 64 bits, un atributo de ABI determina la convención de llamada de una función. `ms_abi` selecciona la ABI de Microsoft; `sysv_abi` selecciona la ABI ELF de System V, utilizada en GNU/Linux y otros sistemas. La ABI de Microsoft es la predeterminada en Windows, y la ABI ELF de System V en los demás sistemas.

Actualmente, `ms_abi` para Microsoft Windows de 64 bits necesita `-maccumulate-outgoing-args`.

<!-- @atindex @code{callee_pop_aggregate_return}, x86 -->

<!-- @item callee_pop_aggregate_return (@var{number}) -->

##### `callee_pop_aggregate_return (number)`

Este atributo se aplica a funciones.

En x86-32 controla el retorno de agregados en memoria. Si corresponde al llamante retirar el puntero oculto junto al resto de los argumentos, indíquese cero en `number`; si corresponde a la función llamada, indíquese uno.

La ABI predeterminada de x86-32 presupone que la función llamada retira de la pila el puntero oculto. En Microsoft Windows para x86-32, el compilador presupone que lo retira la función llamante.

<!-- @atindex @code{ms_hook_prologue}, x86 -->

<!-- @item ms_hook_prologue -->

##### `ms_hook_prologue`

Este atributo se aplica a funciones.

En x86 de 32 y 64 bits permite que GCC genere el prólogo modificable en caliente que se usa en las funciones Win32 de Microsoft Windows XP Service Pack 2 y posteriores.

<!-- @atindex @code{regparm}, x86
@cindex functions that are passed arguments in registers on x86-32 -->

<!-- @item regparm (@var{number}) -->

##### `regparm (number)`

Este atributo se aplica a funciones.

En x86-32, `regparm` hace que los argumentos de tipo entero, del primero al indicado por `number`, se pasen en EAX, EDX y ECX en lugar de la pila. En funciones de número de argumentos variable, todos los argumentos siguen pasándose en la pila.

En algunos sistemas ELF, este atributo no es adecuado para funciones globales de bibliotecas compartidas con vinculación diferida, que es el valor predeterminado. La primera llamada pasa por el código de resolución del cargador, que puede suponer que EAX, EDX y ECX se pueden alterar, como indica la convención habitual. Solaris 8 se ve afectado. Se considera que los sistemas con la biblioteca de C de GNU 2.1 o posterior y FreeBSD no presentan el problema porque sus cargadores guardan esos registros. Para evitar el problema, se puede desactivar la vinculación diferida mediante el enlazador o el cargador.

<!-- @atindex @code{sseregparm}, x86 -->

<!-- @item sseregparm -->

##### `sseregparm`

Este atributo se aplica a funciones.

En x86-32 con SSE, `sseregparm` hace que se pasen hasta tres argumentos de coma flotante en registros SSE en vez de la pila. Las funciones variádicas siguen pasando todos sus argumentos de coma flotante en la pila.

<!-- @atindex @code{force_align_arg_pointer}, x86 -->

<!-- @item force_align_arg_pointer -->

##### `force_align_arg_pointer`

Este atributo se aplica a funciones.

En x86 se puede aplicar `force_align_arg_pointer` a definiciones de funciones individuales. Se generan un prólogo y un epílogo alternativos para realinear la pila si es necesario. Permite combinar código antiguo que se ejecuta con una pila alineada a 4 bytes con código moderno que la mantiene alineada a 16 bytes para SSE.

<!-- @atindex @code{stdcall}, x86-32
@cindex functions that pop the argument stack on x86-32 -->

<!-- @item stdcall -->

##### `stdcall`

Este atributo se aplica a funciones.

En x86-32, `stdcall` hace que el compilador suponga que la función llamada retira de la pila el espacio de los argumentos, salvo si acepta un número variable de argumentos.

<!-- @atindex @code{no_callee_saved_registers}, x86 -->

<!-- Bloque 0211, extend.texi 8914–9260 -->

<!-- @item no_callee_saved_registers -->

##### `no_callee_saved_registers`

Este atributo se aplica a funciones.

Indica que la función no preserva registros. Es decir, puede usar todos los registros como temporales excepto los punteros de pila y de marco. Por ejemplo, sirve para funciones que se llaman desde una rutina de enlace de un manejador de interrupciones escrita en ensamblador que preserva todos los registros y retorna de la interrupción.

<!-- @atindex @code{preserve_none}, x86 -->

<!-- @item preserve_none -->

##### `preserve_none`

Este atributo se aplica a funciones.

Es similar a `no_callee_saved_registers`. En x86-64, r12, r13, r14, r15, rdi y rsi se usan para pasar parámetros enteros y esta convención de llamada puede cambiar.

<!-- @atindex @code{no_caller_saved_registers}, x86 -->

<!-- @item no_caller_saved_registers -->

##### `no_caller_saved_registers`

Este atributo se aplica a funciones.

Indica que la función llamante no tiene que preservar registros: los preserva todos la función llamada. Por ejemplo, se puede aplicar a una función que se invoca desde un manejador de interrupciones. El compilador genera secuencias adecuadas de entrada y salida para guardar y restaurar los registros modificados excepto EFLAGS. Como GCC no preserva YMM ni ZMM, `no_caller_saved_registers` no se puede usar en funciones con AVX habilitado. El atributo tampoco preserva los registros MMX ni x87.

<!-- @atindex @code{interrupt}, x86 -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que se trata de un manejador de interrupciones o de excepciones, según sus parámetros, como se explica a continuación. El compilador genera las secuencias de entrada y salida adecuadas y utiliza `IRET` en vez de `RET` para retornar del manejador de interrupciones. El compilador preserva los registros, salvo EFLAGS, que restaura `IRET`. Como GCC no preserva el estado SSE, MMX ni x87, los manejadores de interrupciones y excepciones se deben compilar con `-mgeneral-regs-only`.

Todo código que pueda ser interrumpido sin cambio de pila debe compilarse con `-mno-red-zone`, porque por diseño del hardware los manejadores pueden y van a acceder a la zona roja.

Un manejador de interrupciones se debe declarar con un argumento puntero obligatorio:

```c
struct interrupt_frame;

__attribute__ ((interrupt))
void
f (struct interrupt_frame *frame)
{
}
```

Es necesario definir `struct interrupt_frame` como indica el manual del procesador.

Los manejadores de excepciones se distinguen de los de interrupciones en que el sistema apila un código de error. Su declaración es similar, pero con una firma obligatoria distinta. El compilador retira el código de error de la pila antes de `IRET`.

```c
#ifdef __x86_64__
typedef unsigned long long int uword_t;
#else
typedef unsigned int uword_t;
#endif

struct interrupt_frame;

__attribute__ ((interrupt))
void
f (struct interrupt_frame *frame, uword_t error_code)
{
  ...
}
```

Los manejadores de excepciones solo deben usarse cuando la excepción apila un código de error. En los demás casos se debe utilizar un manejador de interrupciones. Si se usa el tipo equivocado, el sistema falla.

<!-- @atindex @code{target}, x86 -->

<!-- @item target (@var{options}) -->

##### `target (options)`

Este atributo se aplica a funciones.

Como indican los [atributos comunes](#atributos-comunes), permite especificar opciones de compilación propias del objetivo.

<!-- @atindex @code{target("3dnow")}, x86 -->

<!-- @item 3dnow
@itemx no-3dnow -->

###### `3dnow`

###### `no-3dnow`

En x86 se permiten las opciones siguientes.

Activa o desactiva la generación de instrucciones 3DNow!.

<!-- @atindex @code{target("3dnowa")}, x86 -->

<!-- @item 3dnowa
@itemx no-3dnowa -->

###### `3dnowa`

###### `no-3dnowa`

Activa o desactiva la generación de instrucciones 3DNow! mejoradas.

<!-- @atindex @code{target("abm")}, x86 -->

<!-- @item abm
@itemx no-abm -->

###### `abm`

###### `no-abm`

Activa o desactiva la generación de instrucciones avanzadas de manipulación de bits.

<!-- @atindex @code{target("adx")}, x86 -->

<!-- @item adx
@itemx no-adx -->

###### `adx`

###### `no-adx`

Activa o desactiva la generación de instrucciones ADX.

<!-- @atindex @code{target("aes")}, x86 -->

<!-- @item aes
@itemx no-aes -->

###### `aes`

###### `no-aes`

Activa o desactiva la generación de instrucciones AES.

<!-- @atindex @code{target("avx")}, x86 -->

<!-- @item avx
@itemx no-avx -->

###### `avx`

###### `no-avx`

Activa o desactiva la generación de instrucciones AVX.

<!-- @atindex @code{target("avx2")}, x86 -->

<!-- @item avx2
@itemx no-avx2 -->

###### `avx2`

###### `no-avx2`

Activa o desactiva la generación de instrucciones AVX2.

<!-- @atindex @code{target("avx512bitalg")}, x86 -->

<!-- @item avx512bitalg
@itemx no-avx512bitalg -->

###### `avx512bitalg`

###### `no-avx512bitalg`

Activa o desactiva la generación de instrucciones AVX512BITALG.

<!-- @atindex @code{target("avx512bw")}, x86 -->

<!-- @item avx512bw
@itemx no-avx512bw -->

###### `avx512bw`

###### `no-avx512bw`

Activa o desactiva la generación de instrucciones AVX512BW.

<!-- @atindex @code{target("avx512cd")}, x86 -->

<!-- @item avx512cd
@itemx no-avx512cd -->

###### `avx512cd`

###### `no-avx512cd`

Activa o desactiva la generación de instrucciones AVX512CD.

<!-- @atindex @code{target("avx512dq")}, x86 -->

<!-- @item avx512dq
@itemx no-avx512dq -->

###### `avx512dq`

###### `no-avx512dq`

Activa o desactiva la generación de instrucciones AVX512DQ.

<!-- @atindex @code{target("avx512er")}, x86 -->

<!-- @item avx512er
@itemx no-avx512er -->

###### `avx512er`

###### `no-avx512er`

Activa o desactiva la generación de instrucciones AVX512ER.

<!-- @atindex @code{target("avx512f")}, x86 -->

<!-- @item avx512f
@itemx no-avx512f -->

###### `avx512f`

###### `no-avx512f`

Activa o desactiva la generación de instrucciones AVX512F.

<!-- @atindex @code{target("avx512ifma")}, x86 -->

<!-- @item avx512ifma
@itemx no-avx512ifma -->

###### `avx512ifma`

###### `no-avx512ifma`

Activa o desactiva la generación de instrucciones AVX512IFMA.

<!-- @atindex @code{target("avx512vbmi")}, x86 -->

<!-- @item avx512vbmi
@itemx no-avx512vbmi -->

###### `avx512vbmi`

###### `no-avx512vbmi`

Activa o desactiva la generación de instrucciones AVX512VBMI.

<!-- @atindex @code{target("avx512vbmi2")}, x86 -->

<!-- @item avx512vbmi2
@itemx no-avx512vbmi2 -->

###### `avx512vbmi2`

###### `no-avx512vbmi2`

Activa o desactiva la generación de instrucciones AVX512VBMI2.

<!-- @atindex @code{target("avx512vl")}, x86 -->

<!-- @item avx512vl
@itemx no-avx512vl -->

###### `avx512vl`

###### `no-avx512vl`

Activa o desactiva la generación de instrucciones AVX512VL.

<!-- @atindex @code{target("avx512vnni")}, x86 -->

<!-- @item avx512vnni
@itemx no-avx512vnni -->

###### `avx512vnni`

###### `no-avx512vnni`

Activa o desactiva la generación de instrucciones AVX512VNNI.

<!-- @atindex @code{target("avx512vpopcntdq")}, x86 -->

<!-- @item avx512vpopcntdq
@itemx no-avx512vpopcntdq -->

###### `avx512vpopcntdq`

###### `no-avx512vpopcntdq`

Activa o desactiva la generación de instrucciones AVX512VPOPCNTDQ.

<!-- @atindex @code{target("bmi")}, x86 -->

<!-- @item bmi
@itemx no-bmi -->

###### `bmi`

###### `no-bmi`

Activa o desactiva la generación de instrucciones BMI.

<!-- @atindex @code{target("bmi2")}, x86 -->

<!-- @item bmi2
@itemx no-bmi2 -->

###### `bmi2`

###### `no-bmi2`

Activa o desactiva la generación de instrucciones BMI2.

<!-- @atindex @code{target("cldemote")}, x86 -->

<!-- @item cldemote
@itemx no-cldemote -->

###### `cldemote`

###### `no-cldemote`

Activa o desactiva la generación de instrucciones CLDEMOTE.

<!-- @atindex @code{target("clflushopt")}, x86 -->

<!-- @item clflushopt
@itemx no-clflushopt -->

###### `clflushopt`

###### `no-clflushopt`

Activa o desactiva la generación de instrucciones CLFLUSHOPT.

<!-- @atindex @code{target("clwb")}, x86 -->

<!-- @item clwb
@itemx no-clwb -->

###### `clwb`

###### `no-clwb`

Activa o desactiva la generación de instrucciones CLWB.

<!-- @atindex @code{target("clzero")}, x86 -->

<!-- @item clzero
@itemx no-clzero -->

###### `clzero`

###### `no-clzero`

Activa o desactiva la generación de instrucciones CLZERO.

<!-- @atindex @code{target("crc32")}, x86 -->

<!-- @item crc32
@itemx no-crc32 -->

###### `crc32`

###### `no-crc32`

Activa o desactiva la generación de instrucciones CRC32.

<!-- @atindex @code{target("cx16")}, x86 -->

<!-- @item cx16
@itemx no-cx16 -->

###### `cx16`

###### `no-cx16`

Activa o desactiva la generación de instrucciones CMPXCHG16B.

<!-- @atindex @code{target("default")}, x86 -->

<!-- @item default -->

###### `default`

Véase [Varias versiones de una función](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Function-Multiversioning.html), donde se usa para establecer la versión predeterminada de una función.

<!-- @atindex @code{target("f16c")}, x86 -->

<!-- @item f16c
@itemx no-f16c -->

###### `f16c`

###### `no-f16c`

Activa o desactiva la generación de instrucciones F16C.

<!-- @atindex @code{target("fma")}, x86 -->

<!-- @item fma
@itemx no-fma -->

###### `fma`

###### `no-fma`

Activa o desactiva la generación de instrucciones FMA.

<!-- @atindex @code{target("fma4")}, x86 -->

<!-- @item fma4
@itemx no-fma4 -->

###### `fma4`

###### `no-fma4`

Activa o desactiva la generación de instrucciones FMA4.

<!-- @atindex @code{target("fsgsbase")}, x86 -->

<!-- @item fsgsbase
@itemx no-fsgsbase -->

###### `fsgsbase`

###### `no-fsgsbase`

Activa o desactiva la generación de instrucciones FSGSBASE.

<!-- @atindex @code{target("fxsr")}, x86 -->

<!-- @item fxsr
@itemx no-fxsr -->

###### `fxsr`

###### `no-fxsr`

Activa o desactiva la generación de instrucciones FXSR.

<!-- @atindex @code{target("gfni")}, x86 -->

<!-- @item gfni
@itemx no-gfni -->

###### `gfni`

###### `no-gfni`

Activa o desactiva la generación de instrucciones GFNI.

<!-- @atindex @code{target("hle")}, x86 -->

<!-- @item hle
@itemx no-hle -->

###### `hle`

###### `no-hle`

Activa o desactiva la generación de prefijos de instrucción HLE.

<!-- @atindex @code{target("lwp")}, x86 -->

<!-- @item lwp
@itemx no-lwp -->

###### `lwp`

###### `no-lwp`

Activa o desactiva la generación de instrucciones LWP.

<!-- @atindex @code{target("lzcnt")}, x86 -->

<!-- @item lzcnt
@itemx no-lzcnt -->

###### `lzcnt`

###### `no-lzcnt`

Activa o desactiva la generación de instrucciones LZCNT.

<!-- @atindex @code{target("mmx")}, x86 -->

<!-- @item mmx
@itemx no-mmx -->

###### `mmx`

###### `no-mmx`

Activa o desactiva la generación de instrucciones MMX.

<!-- @atindex @code{target("movbe")}, x86 -->

<!-- @item movbe
@itemx no-movbe -->

###### `movbe`

###### `no-movbe`

Activa o desactiva la generación de instrucciones MOVBE.

<!-- @atindex @code{target("movdir64b")}, x86 -->

<!-- @item movdir64b
@itemx no-movdir64b -->

###### `movdir64b`

###### `no-movdir64b`

Activa o desactiva la generación de instrucciones MOVDIR64B.

<!-- @atindex @code{target("movdiri")}, x86 -->

<!-- @item movdiri
@itemx no-movdiri -->

###### `movdiri`

###### `no-movdiri`

Activa o desactiva la generación de instrucciones MOVDIRI.

<!-- @atindex @code{target("mwait")}, x86 -->

<!-- @item mwait
@itemx no-mwait -->

###### `mwait`

###### `no-mwait`

Activa o desactiva la generación de instrucciones MWAIT y MONITOR.

<!-- @atindex @code{target("mwaitx")}, x86 -->

<!-- @item mwaitx
@itemx no-mwaitx -->

###### `mwaitx`

###### `no-mwaitx`

Activa o desactiva la generación de instrucciones MWAITX.

<!-- @atindex @code{target("pclmul")}, x86 -->

<!-- @item pclmul
@itemx no-pclmul -->

###### `pclmul`

###### `no-pclmul`

Activa o desactiva la generación de instrucciones PCLMUL.

<!-- @atindex @code{target("pconfig")}, x86 -->

<!-- @item pconfig
@itemx no-pconfig -->

###### `pconfig`

###### `no-pconfig`

Activa o desactiva la generación de instrucciones PCONFIG.

<!-- @atindex @code{target("pku")}, x86 -->

<!-- @item pku
@itemx no-pku -->

###### `pku`

###### `no-pku`

Activa o desactiva la generación de instrucciones PKU.

<!-- @atindex @code{target("popcnt")}, x86 -->

<!-- @item popcnt
@itemx no-popcnt -->

###### `popcnt`

###### `no-popcnt`

Activa o desactiva la generación de la instrucción POPCNT.

<!-- @atindex @code{target("prfchw")}, x86 -->

<!-- @item prfchw
@itemx no-prfchw -->

###### `prfchw`

###### `no-prfchw`

Activa o desactiva la generación de la instrucción PREFETCHW.

<!-- @atindex @code{target("ptwrite")}, x86 -->

<!-- Bloque 0212, extend.texi 9261–9622 -->

<!-- @item ptwrite
@itemx no-ptwrite -->

###### `ptwrite`

###### `no-ptwrite`

Activa o desactiva la generación de instrucciones PTWRITE.

<!-- @atindex @code{target("rdpid")}, x86 -->

<!-- @item rdpid
@itemx no-rdpid -->

###### `rdpid`

###### `no-rdpid`

Activa o desactiva la generación de instrucciones RDPID.

<!-- @atindex @code{target("rdrnd")}, x86 -->

<!-- @item rdrnd
@itemx no-rdrnd -->

###### `rdrnd`

###### `no-rdrnd`

Activa o desactiva la generación de instrucciones RDRND.

<!-- @atindex @code{target("rdseed")}, x86 -->

<!-- @item rdseed
@itemx no-rdseed -->

###### `rdseed`

###### `no-rdseed`

Activa o desactiva la generación de instrucciones RDSEED.

<!-- @atindex @code{target("rtm")}, x86 -->

<!-- @item rtm
@itemx no-rtm -->

###### `rtm`

###### `no-rtm`

Activa o desactiva la generación de instrucciones RTM.

<!-- @atindex @code{target("sahf")}, x86 -->

<!-- @item sahf
@itemx no-sahf -->

###### `sahf`

###### `no-sahf`

Activa o desactiva la generación de instrucciones SAHF.

<!-- @atindex @code{target("sgx")}, x86 -->

<!-- @item sgx
@itemx no-sgx -->

###### `sgx`

###### `no-sgx`

Activa o desactiva la generación de instrucciones SGX.

<!-- @atindex @code{target("sha")}, x86 -->

<!-- @item sha
@itemx no-sha -->

###### `sha`

###### `no-sha`

Activa o desactiva la generación de instrucciones SHA.

<!-- @atindex @code{target("shstk")}, x86 -->

<!-- @item shstk
@itemx no-shstk -->

###### `shstk`

###### `no-shstk`

Activa o desactiva las funciones incorporadas de pila sombra de CET.

<!-- @atindex @code{target("sse")}, x86 -->

<!-- @item sse
@itemx no-sse -->

###### `sse`

###### `no-sse`

Activa o desactiva la generación de instrucciones SSE.

<!-- @atindex @code{target("sse2")}, x86 -->

<!-- @item sse2
@itemx no-sse2 -->

###### `sse2`

###### `no-sse2`

Activa o desactiva la generación de instrucciones SSE2.

<!-- @atindex @code{target("sse3")}, x86 -->

<!-- @item sse3
@itemx no-sse3 -->

###### `sse3`

###### `no-sse3`

Activa o desactiva la generación de instrucciones SSE3.

<!-- @atindex @code{target("sse4")}, x86 -->

<!-- @item sse4
@itemx no-sse4 -->

###### `sse4`

###### `no-sse4`

Activa o desactiva la generación de instrucciones SSE4 (SSE4.1 y SSE4.2).

<!-- @atindex @code{target("sse4.1")}, x86 -->

<!-- @item sse4.1
@itemx no-sse4.1 -->

###### `sse4.1`

###### `no-sse4.1`

Activa o desactiva la generación de instrucciones SSE4.1.

<!-- @atindex @code{target("sse4.2")}, x86 -->

<!-- @item sse4.2
@itemx no-sse4.2 -->

###### `sse4.2`

###### `no-sse4.2`

Activa o desactiva la generación de instrucciones SSE4.2.

<!-- @atindex @code{target("sse4a")}, x86 -->

<!-- @item sse4a
@itemx no-sse4a -->

###### `sse4a`

###### `no-sse4a`

Activa o desactiva la generación de instrucciones SSE4A.

<!-- @atindex @code{target("ssse3")}, x86 -->

<!-- @item ssse3
@itemx no-ssse3 -->

###### `ssse3`

###### `no-ssse3`

Activa o desactiva la generación de instrucciones SSSE3.

<!-- @atindex @code{target("tbm")}, x86 -->

<!-- @item tbm
@itemx no-tbm -->

###### `tbm`

###### `no-tbm`

Activa o desactiva la generación de instrucciones TBM.

<!-- @atindex @code{target("vaes")}, x86 -->

<!-- @item vaes
@itemx no-vaes -->

###### `vaes`

###### `no-vaes`

Activa o desactiva la generación de instrucciones VAES.

<!-- @atindex @code{target("vpclmulqdq")}, x86 -->

<!-- @item vpclmulqdq
@itemx no-vpclmulqdq -->

###### `vpclmulqdq`

###### `no-vpclmulqdq`

Activa o desactiva la generación de instrucciones VPCLMULQDQ.

<!-- @atindex @code{target("waitpkg")}, x86 -->

<!-- @item waitpkg
@itemx no-waitpkg -->

###### `waitpkg`

###### `no-waitpkg`

Activa o desactiva la generación de instrucciones WAITPKG.

<!-- @atindex @code{target("wbnoinvd")}, x86 -->

<!-- @item wbnoinvd
@itemx no-wbnoinvd -->

###### `wbnoinvd`

###### `no-wbnoinvd`

Activa o desactiva la generación de instrucciones WBNOINVD.

<!-- @atindex @code{target("xop")}, x86 -->

<!-- @item xop
@itemx no-xop -->

###### `xop`

###### `no-xop`

Activa o desactiva la generación de instrucciones XOP.

<!-- @atindex @code{target("xsave")}, x86 -->

<!-- @item xsave
@itemx no-xsave -->

###### `xsave`

###### `no-xsave`

Activa o desactiva la generación de instrucciones XSAVE.

<!-- @atindex @code{target("xsavec")}, x86 -->

<!-- @item xsavec
@itemx no-xsavec -->

###### `xsavec`

###### `no-xsavec`

Activa o desactiva la generación de instrucciones XSAVEC.

<!-- @atindex @code{target("xsaveopt")}, x86 -->

<!-- @item xsaveopt
@itemx no-xsaveopt -->

###### `xsaveopt`

###### `no-xsaveopt`

Activa o desactiva la generación de instrucciones XSAVEOPT.

<!-- @atindex @code{target("xsaves")}, x86 -->

<!-- @item xsaves
@itemx no-xsaves -->

###### `xsaves`

###### `no-xsaves`

Activa o desactiva la generación de instrucciones XSAVES.

<!-- @atindex @code{target("amx-tile")}, x86 -->

<!-- @item amx-tile
@itemx no-amx-tile -->

###### `amx-tile`

###### `no-amx-tile`

Activa o desactiva la generación de instrucciones AMX-TILE.

<!-- @atindex @code{target("amx-int8")}, x86 -->

<!-- @item amx-int8
@itemx no-amx-int8 -->

###### `amx-int8`

###### `no-amx-int8`

Activa o desactiva la generación de instrucciones AMX-INT8.

<!-- @atindex @code{target("amx-bf16")}, x86 -->

<!-- @item amx-bf16
@itemx no-amx-bf16 -->

###### `amx-bf16`

###### `no-amx-bf16`

Activa o desactiva la generación de instrucciones AMX-BF16.

<!-- @atindex @code{target("uintr")}, x86 -->

<!-- @item uintr
@itemx no-uintr -->

###### `uintr`

###### `no-uintr`

Activa o desactiva la generación de instrucciones UINTR.

<!-- @atindex @code{target("hreset")}, x86 -->

<!-- @item hreset
@itemx no-hreset -->

###### `hreset`

###### `no-hreset`

Activa o desactiva la generación de la instrucción HRESET.

<!-- @atindex @code{target("kl")}, x86 -->

<!-- @item kl
@itemx no-kl -->

###### `kl`

###### `no-kl`

Activa o desactiva la generación de instrucciones KEYLOCKER.

<!-- @atindex @code{target("widekl")}, x86 -->

<!-- @item widekl
@itemx no-widekl -->

###### `widekl`

###### `no-widekl`

Activa o desactiva la generación de instrucciones WIDEKL.

<!-- @atindex @code{target("avxvnni")}, x86 -->

<!-- @item avxvnni
@itemx no-avxvnni -->

###### `avxvnni`

###### `no-avxvnni`

Activa o desactiva la generación de instrucciones AVXVNNI.

<!-- @atindex @code{target("avxifma")}, x86 -->

<!-- @item avxifma
@itemx no-avxifma -->

###### `avxifma`

###### `no-avxifma`

Activa o desactiva la generación de instrucciones AVXIFMA.

<!-- @atindex @code{target("avxvnniint8")}, x86 -->

<!-- @item avxvnniint8
@itemx no-avxvnniint8 -->

###### `avxvnniint8`

###### `no-avxvnniint8`

Activa o desactiva la generación de instrucciones AVXVNNIINT8.

<!-- @atindex @code{target("avxneconvert")}, x86 -->

<!-- @item avxneconvert
@itemx no-avxneconvert -->

###### `avxneconvert`

###### `no-avxneconvert`

Activa o desactiva la generación de instrucciones AVXNECONVERT.

<!-- @atindex @code{target("cmpccxadd")}, x86 -->

<!-- @item cmpccxadd
@itemx no-cmpccxadd -->

###### `cmpccxadd`

###### `no-cmpccxadd`

Activa o desactiva la generación de instrucciones CMPccXADD.

<!-- @atindex @code{target("amx-fp16")}, x86 -->

<!-- @item amx-fp16
@itemx no-amx-fp16 -->

###### `amx-fp16`

###### `no-amx-fp16`

Activa o desactiva la generación de instrucciones AMX-FP16.

<!-- @atindex @code{target("prefetchi")}, x86 -->

<!-- @item prefetchi
@itemx no-prefetchi -->

###### `prefetchi`

###### `no-prefetchi`

Activa o desactiva la generación de instrucciones PREFETCHI.

<!-- @atindex @code{target("raoint")}, x86 -->

<!-- @item raoint
@itemx no-raoint -->

###### `raoint`

###### `no-raoint`

Activa o desactiva la generación de instrucciones RAOINT.

<!-- @atindex @code{target("amx-complex")}, x86 -->

<!-- @item amx-complex
@itemx no-amx-complex -->

###### `amx-complex`

###### `no-amx-complex`

Activa o desactiva la generación de instrucciones AMX-COMPLEX.

<!-- @atindex @code{target("avxvnniint16")}, x86 -->

<!-- @item avxvnniint16
@itemx no-avxvnniint16 -->

###### `avxvnniint16`

###### `no-avxvnniint16`

Activa o desactiva la generación de instrucciones AVXVNNIINT16.

<!-- @atindex @code{target("sm3")}, x86 -->

<!-- @item sm3
@itemx no-sm3 -->

###### `sm3`

###### `no-sm3`

Activa o desactiva la generación de instrucciones SM3.

<!-- @atindex @code{target("sha512")}, x86 -->

<!-- @item sha512
@itemx no-sha512 -->

###### `sha512`

###### `no-sha512`

Activa o desactiva la generación de instrucciones SHA512.

<!-- @atindex @code{target("sm4")}, x86 -->

<!-- @item sm4
@itemx no-sm4 -->

###### `sm4`

###### `no-sm4`

Activa o desactiva la generación de instrucciones SM4.

<!-- @atindex @code{target("usermsr")}, x86 -->

<!-- @item usermsr
@itemx no-usermsr -->

###### `usermsr`

###### `no-usermsr`

Activa o desactiva la generación de instrucciones USER_MSR.

<!-- @atindex @code{target("apxf")}, x86 -->

<!-- @item apxf
@itemx no-apxf -->

###### `apxf`

###### `no-apxf`

Activa o desactiva la generación de código con las funciones APX, entre ellas EGPR, PUSH2POP2, NDD y PPX.

<!-- @atindex @code{target("avx10.1")}, x86 -->

<!-- @item avx10.1
@itemx no-avx10.1 -->

###### `avx10.1`

###### `no-avx10.1`

Activa o desactiva la generación de instrucciones AVX10.1.

<!-- @atindex @code{target("avx10.2")}, x86 -->

<!-- @item avx10.2
@itemx no-avx10.2 -->

###### `avx10.2`

###### `no-avx10.2`

Activa o desactiva la generación de instrucciones AVX10.2.

<!-- @atindex @code{target("amx-avx512")}, x86 -->

<!-- @item amx-avx512
@itemx no-amx-avx512 -->

###### `amx-avx512`

###### `no-amx-avx512`

Activa o desactiva la generación de instrucciones AMX-AVX512.

<!-- @atindex @code{target("amx-tf32")}, x86 -->

<!-- @item amx-tf32
@itemx no-amx-tf32 -->

###### `amx-tf32`

###### `no-amx-tf32`

Activa o desactiva la generación de instrucciones AMX-TF32.

<!-- @atindex @code{target("amx-fp8")}, x86 -->

<!-- @item amx-fp8
@itemx no-amx-fp8 -->

###### `amx-fp8`

###### `no-amx-fp8`

Activa o desactiva la generación de instrucciones AMX-FP8.

<!-- @atindex @code{target("movrs")}, x86 -->

<!-- @item movrs
@itemx no-movrs -->

###### `movrs`

###### `no-movrs`

Activa o desactiva la generación de instrucciones MOVRS.

<!-- @atindex @code{target("amx-movrs")}, x86 -->

<!-- @item amx-movrs
@itemx no-amx-movrs -->

###### `amx-movrs`

###### `no-amx-movrs`

Activa o desactiva la generación de instrucciones AMX-MOVRS.

<!-- @atindex @code{target("cld")}, x86 -->

<!-- @item cld
@itemx no-cld -->

###### `cld`

###### `no-cld`

Activa o desactiva la generación de CLD antes de los movimientos de cadenas.

<!-- @atindex @code{target("fancy-math-387")}, x86 -->

<!-- @item fancy-math-387
@itemx no-fancy-math-387 -->

###### `fancy-math-387`

###### `no-fancy-math-387`

Activa o desactiva la generación de las instrucciones `sin`, `cos` y `sqrt` en la unidad de coma flotante 387.

<!-- @atindex @code{target("ieee-fp")}, x86 -->

<!-- @item ieee-fp
@itemx no-ieee-fp -->

###### `ieee-fp`

###### `no-ieee-fp`

Activa o desactiva la generación de operaciones de coma flotante que dependen de la aritmética IEEE.

<!-- @atindex @code{target("inline-all-stringops")}, x86 -->

<!-- @item inline-all-stringops
@itemx no-inline-all-stringops -->

###### `inline-all-stringops`

###### `no-inline-all-stringops`

Activa o desactiva la integración en línea de las operaciones con cadenas.

<!-- @atindex @code{target("inline-stringops-dynamically")}, x86 -->

<!-- @item inline-stringops-dynamically
@itemx no-inline-stringops-dynamically -->

###### `inline-stringops-dynamically`

###### `no-inline-stringops-dynamically`

Activa o desactiva la generación de código en línea para operaciones pequeñas con cadenas y el uso de llamadas a rutinas de biblioteca para las grandes.

<!-- @atindex @code{target("align-stringops")}, x86 -->

<!-- @item align-stringops
@itemx no-align-stringops -->

###### `align-stringops`

###### `no-align-stringops`

Alinea o no el destino de las operaciones con cadenas integradas en línea.

<!-- @atindex @code{target("recip")}, x86 -->

<!-- @item recip
@itemx no-recip -->

###### `recip`

###### `no-recip`

Activa o desactiva la generación de instrucciones RCPSS, RCPPS, RSQRTSS y RSQRTPS seguidas de un paso adicional de Newton-Raphson en lugar de una división de coma flotante.

<!-- @atindex @code{target("80387")}, x86 -->

<!-- @item 80387
@itemx no-80387 -->

###### `80387`

###### `no-80387`

Genera código con instrucciones 80387 para la coma flotante.

<!-- @atindex @code{target("general-regs-only")}, x86 -->

<!-- @item general-regs-only -->

###### `general-regs-only`

Genera código que solo utiliza registros de propósito general.

<!-- @atindex @code{target("arch=@var{ARCH}")}, x86 -->

Indica la arquitectura para la que se genera el código de la función.

<!-- @atindex @code{target("tune=@var{TUNE}")}, x86 -->

Indica la arquitectura para la que se ajusta la función al compilarla.

<!-- @atindex @code{target("fpmath=@var{FPMATH}")}, x86 -->

Especifica la unidad de coma flotante que se va a utilizar. La opción `target("fpmath=sse,387")` se debe indicar como `target("fpmath=sse+387")`, porque la coma separaría opciones distintas.

<!-- @atindex @code{prefer-vector-width}, x86 -->

En x86, `prefer-vector-width` indica que se deben usar vectores de `OPT` bits en las instrucciones, en lugar de la anchura predeterminada de la plataforma elegida.

Los valores válidos de `OPT` son:

<!-- @item none -->

###### `none`

No aplica ninguna limitación adicional a las impuestas por la plataforma elegida.

<!-- @item 128 -->

###### `128`

Da preferencia a instrucciones de anchura vectorial de 128 bits.

<!-- @item 256 -->

###### `256`

Da preferencia a instrucciones de anchura vectorial de 256 bits.

<!-- Bloque 0213, extend.texi 9623–9892 -->

<!-- @item 512 -->

###### `512`

Da preferencia a instrucciones de anchura vectorial de 512 bits.

<!-- @subsubheading Inlining rules -->

#### Reglas de integración en línea

En x86 no se integra en línea una función con opciones de objetivo distintas de las de su llamante, salvo que las de la función llamada sean un subconjunto. Por ejemplo, una función con `target("sse3")` puede integrar a otra con `target("sse2")`, dado que `-msse3` implica `-msse2`.

Cuando la función especifica `target("arch=ARCH")` o `target("tune=TUNE")`, rige una regla distinta. Se puede integrar en línea una función con los valores predeterminados `-march=x86-64` y `-mtune=generic`, o una marcada `always_inline` cuyo juego de instrucciones sea un subconjunto.

<!-- @atindex @code{indirect_branch}, x86 -->

<!-- @item indirect_branch("@var{choice}") -->

##### `indirect_branch("choice")`

Este atributo se aplica a funciones.

En x86, `indirect_branch` modifica las llamadas y los saltos indirectos según `choice`. `keep` los deja intactos; `thunk` los sustituye por una rutina intermediaria de llamada y retorno; `thunk-inline` integra esa rutina en línea; `thunk-extern` utiliza una rutina externa proporcionada en un archivo objeto independiente.

<!-- @atindex @code{function_return}, x86 -->

<!-- @item function_return("@var{choice}") -->

##### `function_return("choice")`

Este atributo se aplica a funciones.

En x86, `function_return` modifica el retorno de la función según `choice`. `keep` lo deja intacto; `thunk` lo sustituye por una rutina intermediaria de llamada y retorno; `thunk-inline` integra esa rutina en línea; `thunk-extern` utiliza una rutina externa proporcionada en un archivo objeto independiente.

<!-- @atindex @code{nocf_check}, x86 -->

<!-- @item nocf_check -->

##### `nocf_check`

Este atributo se aplica a funciones y tipos de función.

En una función, `nocf_check` indica que, si se compila con `-fcf-protection=branch`, no debe instrumentarse su prólogo. El compilador presupone que la dirección de la función es un destino válido para transferir el flujo de control.

En un tipo puntero a función, `nocf_check` indica que no se deben instrumentar las llamadas a través de ese puntero al compilar con `-fcf-protection=branch`. El compilador supone que la dirección obtenida del puntero es un destino válido. Una llamada directa por el nombre de la función se considera segura y no se instrumenta.

`nocf_check` se aplica al tipo del objeto. Al asignar a un puntero la dirección de una función u otro puntero a función, el atributo no se transfiere desde el tipo del operando derecho: se mantiene el tipo del operando izquierdo. El compilador advierte si no coinciden los atributos `nocf_check`.

```c
int foo (void) __attribute__((nocf_check));
void (*foo1)(void) __attribute__((nocf_check));
void (*foo2)(void);

/* foo's address is assumed to be valid.  */
int
foo (void) 
{
  /* This call site is not checked for control-flow 
     validity.  */
  (*foo1)();

  /* A warning is issued about attribute mismatch.  */
  foo1 = foo2; 

  /* This call site is still not checked.  */
  (*foo1)();

  /* This call site is checked.  */
  (*foo2)();

  /* A warning is issued about attribute mismatch.  */
  foo2 = foo1; 

  /* This call site is still checked.  */
  (*foo2)();

  return 0;
}
```

<!-- @atindex @code{cf_check}, x86 -->

<!-- @item cf_check -->

##### `cf_check`

Este atributo se aplica a funciones.

`cf_check` indica al compilador que coloque una instrucción ENDBR en la entrada de la función cuando se habilita `-fcf-protection=branch`.

<!-- @atindex @code{indirect_return}, x86 -->

<!-- @item indirect_return -->

##### `indirect_return`

Este atributo se aplica a funciones.

`indirect_return` también se puede aplicar a una variable o un tipo de puntero a función. Indica al compilador que la función puede retornar mediante un salto indirecto.

<!-- @atindex @code{fentry_name}, x86 -->

<!-- @item fentry_name("@var{name}") -->

##### `fentry_name("name")`

Este atributo se aplica a funciones.

En x86, `fentry_name` establece qué función llamar a la entrada cuando se activa la instrumentación de funciones con `-pg -mfentry`. Si `name` es nop, se genera una secuencia nop de cinco bytes.

<!-- @atindex @code{fentry_section}, x86 -->

<!-- @item fentry_section("@var{name}") -->

##### `fentry_section("name")`

Este atributo se aplica a funciones.

En x86, `fentry_section` establece la sección en la que se registran las llamadas de instrumentación a la entrada cuando se activa con `-pg -mrecord-mcount`.

<!-- @atindex @code{nodirect_extern_access}, x86
@opindex mno-direct-extern-access -->

<!-- @item nodirect_extern_access -->

##### `nodirect_extern_access`

Este atributo se aplica a funciones y variables.

Aplicado a una función o variable global, equivale a `-mno-direct-extern-access`.

<!-- @atindex @code{ms_struct}, x86
@atindex @code{gcc_struct}, x86 -->

<!-- @item ms_struct
@itemx gcc_struct -->

##### `ms_struct`

##### `gcc_struct`

Estos atributos se pueden aplicar a variables y tipos de estructura.

Al aplicar `packed` a una estructura o usar campos de bits, la ABI de Microsoft puede disponer la estructura de otro modo que GCC. En particular, al intercambiar datos empaquetados entre funciones compiladas con GCC y con el compilador nativo de Microsoft, sea por llamada o por archivo, puede ser necesario manejar ambos formatos.

`ms_struct` y `gcc_struct` corresponden, respectivamente, a `-mms-bitfields` y `-mno-ms-bitfields`. Véanse las [opciones x86](03-20-objetivos.md) para saber cómo afectan a la disposición de las estructuras.

<!-- @anchor{Xstormy16 Function Attributes}
@anchor{Xstormy16 Variable Attributes}
@node Xstormy16 Attributes
@subsubsection Xstormy16 Attributes -->

#### Atributos de Xstormy16

El generador de código Xstormy16 admite los siguientes atributos:

<!-- @atindex @code{interrupt}, Xstormy16 -->

<!-- @item interrupt -->

##### `interrupt`

Este atributo se aplica a funciones.

Indica que la función es un manejador de interrupciones. El compilador genera las secuencias de entrada y salida adecuadas.

<!-- @atindex @code{below100}, Xstormy16 -->

<!-- @item below100 -->

##### `below100`

Este atributo se aplica a variables.

Si una variable lleva `below100` (también se permite `BELOW100`), GCC la sitúa en los primeros 0x100 bytes de memoria y emplea códigos de operación especiales para acceder a ella. Estas variables van a `.bss_below100` o `.data_below100`.

<!-- @node Attribute Syntax
@subsection GNU Attribute Syntax
@cindex attribute syntax
@cindex C standard attributes
@cindex C++ standard attributes
@cindex standard attribute syntax
@cindex GNU attribute syntax -->

### Sintaxis de atributos GNU

GCC ofrece dos sintaxis para especificar atributos: la estándar de C y C++, con corchetes dobles, y la extensión GNU anterior, que utiliza `__attribute__`. Esta última precede a la sintaxis estándar y todavía se utiliza mucho en el código antiguo. Se describen aquí la sintaxis GNU `__attribute__` y las construcciones a las que se aplican los especificadores en C. Algunos detalles pueden diferir en C++ y Objective-C. Por limitaciones de la gramática, algunas formas descritas aquí no siempre se pueden analizar correctamente.

Hay problemas de semántica con los atributos en C++. Por ejemplo, aunque pueden afectar a la generación de código, no quedan reflejados en la decoración de nombres, lo que puede provocar problemas al combinar tipos con atributos y plantillas o sobrecarga. Asimismo, `typeid` no distingue entre tipos con atributos diferentes. En el futuro, puede que solo se admitan atributos en declaraciones de C++, no en declaradores anidados.

Véanse los [atributos específicos de GCC](#64-atributos-específicos-de-gcc) para la semántica de los atributos aplicables a funciones.

Un *especificador de atributo* tiene la forma `__attribute__ ((attribute-list))`. Una *lista de atributos* es una secuencia posiblemente vacía de *atributos* separados por comas. Cada atributo es uno de los siguientes:

- Vacío. Los atributos vacíos se ignoran.

- Un nombre de atributo, que puede ser un identificador como `unused` o una palabra reservada como `const`.

- Un nombre de atributo seguido de una lista de parámetros entre paréntesis. Los parámetros tienen una de estas formas:

<!-- @itemize @bullet -->

  - Un identificador. Por ejemplo, los atributos `mode` usan esta forma.

  - Un identificador seguido de una coma y una lista no vacía de expresiones separadas por comas. Por ejemplo, los atributos `format` usan esta forma.

<!-- @end itemize
@end itemize -->

  - Una lista de expresiones separadas por comas, posiblemente vacía. Por ejemplo, `format_arg` usa una única expresión constante entera y `alias`, una única constante de cadena.

Una *lista de especificadores de atributos* es una secuencia de uno o más especificadores sin otros tokens que los separen.

Se pueden anteponer y añadir dos guiones bajos (`__`) a los nombres de atributo. Así se pueden usar en cabeceras sin preocuparse por la existencia de una macro con el mismo nombre. Por ejemplo, se puede escribir `__noreturn__` en lugar de `noreturn`.

GCC también admite `__attribute` como sinónimo de `__attribute__`.

<!-- @subsubheading Label Attributes -->

#### Atributos de etiqueta

<!-- Bloque 0214, extend.texi 9893–10074 -->

En GNU C se puede situar una lista de especificadores de atributos después de los dos puntos que siguen a una etiqueta, salvo `case` o `default`. GNU C++ solo lo permite si al especificador le sigue inmediatamente un punto y coma, es decir, si la etiqueta se aplica a una sentencia vacía. Sin el punto y coma, los atributos de etiqueta son ambiguos en C++, porque se puede etiquetar una declaración y esta podría comenzar con una lista de atributos. En C90 y C99 no se pueden etiquetar declaraciones, por lo que no se presenta esa ambigüedad.

<!-- @subsubheading Enumerator Attributes -->

#### Atributos de enumerador

En GNU C, una lista de especificadores de atributos puede formar parte de un enumerador. Se coloca después de la constante de enumeración, antes de `=` si lo hay. El atributo opcional del enumerador se aplica a la constante de enumeración. No se puede colocar tras la expresión constante, si la hay.

<!-- @subsubheading Statement Attributes -->

#### Atributos de sentencia

En GNU C, una lista de especificadores de atributos puede formar parte de una sentencia vacía. El atributo se escribe antes del punto y coma. En la sintaxis nueva también se admiten algunos atributos en sentencias no vacías.

<!-- @subsubheading Type Attributes -->

#### Atributos de tipo

<!-- @c Otherwise, there would be the following problems: a shift/reduce
@c conflict between attributes binding the struct/union/enum and
@c binding to the list of specifiers/qualifiers; and "aligned"
@c attributes could use sizeof for the structure, but the size could be
@c changed later by "packed" attributes. -->

Una lista de especificadores de atributos puede formar parte de un especificador `struct`, `union` o `enum`. Se puede colocar inmediatamente después de `struct`, `union` o `enum`, o después de la llave de cierre. Se prefiere la primera forma. Los atributos que siguen a la llave de cierre se refieren al tipo de estructura, unión o enumeración definido, no a una declaración envolvente donde aparezca el especificador de tipo. La definición del tipo no queda completa hasta después de los especificadores de atributos.

<!-- @subsubheading All other attributes -->

#### Los demás atributos

En los demás casos, un especificador de atributo forma parte de una declaración, incluidas las declaraciones de parámetros sin nombre y los nombres de tipo. Se refiere a esa declaración, que puede estar anidada como ocurre en la declaración de un parámetro, o a un declarador concreto dentro de ella. Si se aplica a un parámetro declarado como función o array, el atributo debería aplicarse a la función o al array, no al puntero al que se convierte implícitamente el parámetro. Esto aún no está implementado correctamente.

Cualquier lista de especificadores y calificadores al comienzo de una declaración puede contener especificadores de atributos, incluso si en ese contexto no admite especificadores de clase de almacenamiento. Sin embargo, algunos atributos, como `section`, tienen naturaleza de especificador de clase de almacenamiento y solo tienen sentido donde estos se pueden usar. Hay una limitación: la primera declaración de parámetro al estilo antiguo en una definición de función no puede comenzar con un especificador de atributo. Según la sintaxis que se explica más adelante, el atributo se aplica en su lugar a la función, aunque esto aún no se ha implementado en ese caso. En otros casos, la gramática permite especificadores de atributos que el compilador todavía no admite. Todos los especificadores de atributos en esta posición se refieren a la declaración completa. En el uso obsoleto que infiere el tipo `int` al faltar especificadores de tipo, es posible que esa lista solo contenga especificadores de atributos, sin otros especificadores o calificadores.

Actualmente, el primer parámetro de un prototipo de función debe tener algún especificador de tipo que no sea un especificador de atributo. Esto resuelve una ambigüedad al interpretar `void f(int (__attribute__((foo)) x))`, pero puede cambiar. También se ignoran por ahora los atributos cuando son lo único que aparece entre los paréntesis de un declarador de función, en vez de emitir un error o una advertencia, o de inferir un solo parámetro de tipo int. Esto también puede cambiar.

En una declaración de varios identificadores con una sola lista de especificadores y calificadores, la lista de especificadores de atributos puede aparecer inmediatamente antes de cualquier declarador salvo el primero, dentro de la lista de declaradores separados por comas. Esos atributos solo se aplican al identificador cuyo declarador preceden. Por ejemplo:

```c
__attribute__((noreturn)) void d0 (void),
    __attribute__((format(printf, 1, 2))) d1 (const char *, ...),
     d2 (void);
```

`noreturn` se aplica a todas las funciones declaradas; `format`, solo a `d1`.

Una lista de especificadores de atributos puede aparecer inmediatamente antes de la coma, el signo `=` o el punto y coma que termina la declaración de un identificador, salvo en una definición de función. Se aplica al objeto o función declarado. Si se especifica un nombre de ensamblador para el objeto o función, el atributo debe ir tras `asm`. Véase [Etiquetas de ensamblador](#6115-control-de-los-nombres-usados-en-ensamblador).

En el futuro podría permitirse una lista de especificadores de atributos tras el declarador de una definición de función, antes de las declaraciones de parámetros al estilo antiguo o del cuerpo.

Los especificadores de atributos se pueden mezclar con calificadores de tipo dentro de `[]` en el declarador de un parámetro array. En esta construcción de C99, los calificadores se aplican al puntero al que se convierte implícitamente el array. Los atributos también deberían aplicarse al puntero, no al array, pero por ahora se ignoran porque no está implementado.

Una lista de especificadores de atributos puede aparecer al comienzo de un declarador anidado. Actualmente hay limitaciones: los atributos se aplican correctamente al declarador, pero en la mayoría de los casos no se ha implementado la semántica correspondiente. Los especificadores de atributos que siguen al `*` de un declarador de puntero se pueden mezclar con los calificadores de tipo presentes. A continuación se expone la semántica formal, que se entiende mejor conociendo la especificación de declaradores de ISO C.

Como en C99 6.7.5, párrafo 4, considérese una declaración `T D1`, donde `T` contiene los especificadores de declaración que indican un tipo `Type`, como `int`, y `D1` es un declarador con un identificador `ident`. Para los declaradores derivados cuyo tipo no incluye especificadores de atributos, el tipo de `ident` se determina según ISO C.

Si `D1` tiene la forma `( attribute-specifier-list D )` y `T D` especifica para `ident` el tipo `derived-declarator-type-list Type`, entonces `T D1` especifica para `ident` el tipo `derived-declarator-type-list attribute-specifier-list Type`.

Si `D1` tiene la forma `* type-qualifier-and-attribute-specifier-list D` y `T D` especifica para `ident` el tipo `derived-declarator-type-list Type`, entonces `T D1` especifica para `ident` el tipo `derived-declarator-type-list type-qualifier-and-attribute-specifier-list pointer to Type`.

Por ejemplo:

```c
void (__attribute__((noreturn)) ****f) (void);
```

Esto especifica un puntero a un puntero a un puntero a un puntero a una función que no retorna y cuyo tipo de retorno es `void`. Otro ejemplo:

```c
char *__attribute__((aligned(8))) *f;
```

Esto especifica un puntero a un puntero alineado a 8 bytes que apunta a `char`. Esta sintaxis no funciona con la mayoría de los atributos: por ejemplo, aún no se admiten los usos de `aligned` y `noreturn` de los ejemplos.

Por compatibilidad con el código escrito para versiones que no implementaban atributos en declaradores anidados, se admite cierta flexibilidad. Si un atributo solo aplicable a tipos se aplica a una declaración, se trata como atributo del tipo de esa declaración. Si uno que solo se aplica a declaraciones se coloca en el tipo de una declaración, se trata como atributo de la declaración. Por compatibilidad con el código que coloca esos atributos justo antes del identificador declarado, si se aplica uno al tipo de retorno de una función se trata como atributo del tipo de función; si se aplica al tipo de elemento de un array se trata como atributo del tipo array. Si un atributo solo aplicable a tipos de función se aplica a un tipo puntero a función, se trata como atributo del tipo al que apunta. Si se aplica a un tipo de retorno que no es un puntero a función, se trata como atributo del tipo de función.

<!-- Bloque 0215, extend.texi 10075–10360 -->

<!-- @node Pragmas
@section Pragmas Accepted by GCC
@cindex pragmas
@cindex @code{#pragma} -->

## 6.5. Directivas pragma admitidas por GCC

GCC admite varios tipos de directivas pragma, sobre todo para compilar código escrito originalmente para otros compiladores. Por lo general, no se recomienda usar directivas pragma: los [atributos](#64-atributos-específicos-de-gcc) suelen ser una solución mejor y más portable.

El preprocesador de GNU C reconoce otras directivas además de las del compilador documentadas aquí. Véase el [manual del preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Pragmas.html) para más información.

GCC reconoce también las directivas de OpenMP al indicar `-fopenmp` y las de OpenACC al indicar `-fopenacc`. Véanse [OpenMP y OpenACC](03-07-openmp-openacc.md).

<!-- @menu
* AArch64 Pragmas::
* ARM Pragmas::
* LoongArch Pragmas::
* M32C Pragmas::
* PRU Pragmas::
* RS/6000 and PowerPC Pragmas::
* S/390 Pragmas::
* Darwin Pragmas::
* Solaris Pragmas::
* Symbol-Renaming Pragmas::
* Structure-Layout Pragmas::
* Weak Pragmas::
* Diagnostic Pragmas::
* Visibility Pragmas::
* Push/Pop Macro Pragmas::
* Function Specific Option Pragmas::
* Loop-Specific Pragmas::
@end menu -->

- [Directivas pragma de AArch64](#directivas-pragma-de-aarch64)
- [Directivas pragma de ARM](#directivas-pragma-de-arm)
- [Directivas pragma de LoongArch](#directivas-pragma-de-loongarch)
- [Directivas pragma de M32C](#directivas-pragma-de-m32c)
- [Directivas pragma de PRU](#directivas-pragma-de-pru)
- [Directivas pragma de RS/6000 y PowerPC](#directivas-pragma-de-rs6000-y-powerpc)
- [Directivas pragma de S/390](#directivas-pragma-de-s390)
- [Directivas pragma de Darwin](#directivas-pragma-de-darwin)
- [Directivas pragma de Solaris](#directivas-pragma-de-solaris)
- [Directivas pragma para renombrar símbolos](#directivas-pragma-para-renombrar-símbolos)
- Directivas pragma: Disposición de estructuras
- Directivas pragma: Símbolos débiles
- Directivas pragma: Diagnósticos
- Directivas pragma: Visibilidad
- Directivas pragma: Guardado y restauración de macros
- Directivas pragma: Opciones específicas de función
- Directivas pragma: Opciones de bucle

<!-- @node AArch64 Pragmas
@subsection AArch64 Pragmas -->

### Directivas pragma de AArch64

Las directivas de AArch64 corresponden a sus atributos de función propios del objetivo. Se especifican así:

```c
#pragma GCC target("string")
```

`string` puede ser cualquier cadena aceptada como atributo de objetivo AArch64. Véanse los [atributos de AArch64](#atributos-de-aarch64) para los valores permitidos.

<!-- @node ARM Pragmas
@subsection ARM Pragmas -->

### Directivas pragma de ARM

Las directivas de ARM controlan si se añaden por defecto los atributos `long_call` o `short_call` a las funciones. Véanse los [atributos de ARM](#atributos-de-arm) para conocer sus efectos.

<!-- @cindex pragma, long_calls -->

<!-- @item long_calls -->

#### `long_calls`

Aplica `long_call` a todas las funciones posteriores.

<!-- @cindex pragma, no_long_calls -->

<!-- @item no_long_calls -->

#### `no_long_calls`

Aplica `short_call` a todas las funciones posteriores.

<!-- @cindex pragma, long_calls_off -->

<!-- @item long_calls_off -->

#### `long_calls_off`

No afecta a `long_call` ni a `short_call` en las funciones posteriores.

<!-- @node LoongArch Pragmas
@subsection LoongArch Pragmas -->

### Directivas pragma de LoongArch

La lista de atributos admitidos por la directiva es la misma que la de los atributos de función propios del objetivo. Véanse los [atributos de LoongArch](#atributos-de-loongarch).

Ejemplo:

```c
#pragma GCC target("strict-align")
```

<!-- @node M32C Pragmas
@subsection M32C Pragmas -->

### Directivas pragma de M32C

<!-- @cindex pragma, memregs -->

<!-- @item GCC memregs @var{number} -->

#### `GCC memregs number`

Anula `-memregs=` para el archivo actual. Debe usarse con cuidado y antes de cualquier función del archivo: mezclar diferentes valores de memregs en diferentes archivos objeto puede hacerlos incompatibles. Es útil cuando una función crítica para el rendimiento utiliza un registro de memoria para valores temporales, ya que puede permitir reducir el número de estos registros.

<!-- @cindex pragma, address -->

<!-- @item ADDRESS @var{name} @var{address} -->

#### `ADDRESS name address`

En los símbolos declarados que coincidan con `name`, esta directiva fuerza la ubicación del símbolo en la dirección numérica dada, lo hace volátil y cambia su ámbito a estático. Existe por compatibilidad con otros compiladores, pero no admite la sintaxis numérica habitual `1234H`; utilícese `0x1234`. Ejemplo:

```c
#pragma ADDRESS port3 0x103
char port3;
```

<!-- @node PRU Pragmas
@subsection PRU Pragmas -->

### Directivas pragma de PRU

<!-- @cindex pragma, ctable_entry -->

<!-- @item ctable_entry @var{index} @var{constant_address} -->

#### `ctable_entry index constant_address`

Establece el valor `constant_address` en la entrada CTABLE de PRU indicada por `index`. Permite que GCC emita instrucciones LBCO/SBCO cuando se conoce la dirección de carga o almacenamiento y se puede direccionar mediante una entrada de CTABLE. Por ejemplo:

```c
/* will compile to "sbco Rx, 2, 0x10, 4" */
#pragma ctable_entry 2 0x4802a000
*(unsigned int *)0x4802a010 = val;
```

<!-- @node RS/6000 and PowerPC Pragmas
@subsection RS/6000 and PowerPC Pragmas -->

### Directivas pragma de RS/6000 y PowerPC

Los objetivos RS/6000 y PowerPC definen una directiva que controla si `longcall` se añade por defecto a las declaraciones de funciones. Prevalece sobre `-mlongcall`, pero no sobre los atributos `longcall` y `shortcall`. Véanse las [opciones de RS/6000 y PowerPC](03-20-objetivos.md) para determinar cuándo son necesarias las llamadas largas.

<!-- @cindex pragma, longcall -->

<!-- @item longcall (1) -->

#### `longcall (1)`

Aplica `longcall` a todas las declaraciones de función posteriores.

<!-- @item longcall (0) -->

#### `longcall (0)`

No aplica `longcall` a las declaraciones de función posteriores.

<!-- @c Describe h8300 pragmas here.
@c Describe sh pragmas here.
@c Describe v850 pragmas here. -->

<!-- @node S/390 Pragmas
@subsection S/390 Pragmas -->

### Directivas pragma de S/390

Las directivas de S/390 corresponden a los atributos de función de ese objetivo y a algunas opciones adicionales:

<!-- @item zvector
@itemx no-zvector -->

`zvector`, `no-zvector`.

A diferencia de las opciones del atributo target, las de la directiva sí cambian el valor de macros del preprocesador como `__VEC__`. Se pueden especificar de estos modos:

```c
#pragma GCC target("string[,string]...")
#pragma GCC target("string"[,"string"]...)
```

<!-- @node Darwin Pragmas
@subsection Darwin Pragmas -->

### Directivas pragma de Darwin

Estas directivas están disponibles para todas las arquitecturas con el sistema operativo Darwin. Son útiles por compatibilidad con otros compiladores de macOS.

<!-- @cindex pragma, mark -->

<!-- @item mark @var{tokens}@dots{} -->

#### `mark tokens...`

La directiva se acepta, pero no tiene efecto.

<!-- @cindex pragma, options align -->

<!-- @item options align=@var{alignment} -->

#### `options align=alignment`

Establece la alineación de los campos de estructuras. `alignment` puede valer `mac68k` para emular la alineación m68k o `power` para emular la de PowerPC. Los usos de la directiva se pueden anidar; para restaurar el ajuste anterior, utilícese `reset` como `alignment`.

<!-- @cindex pragma, segment -->

<!-- @item segment @var{tokens}@dots{} -->

#### `segment tokens...`

La directiva se acepta, pero no tiene efecto.

<!-- @cindex pragma, unused -->

<!-- @item unused (@var{var} [, @var{var}]@dots{}) -->

#### `unused (var [, var]...)`

Indica que se permite que las variables no se utilicen. GCC no emite advertencias para las variables de la lista. El efecto se parece al de `unused`, salvo que la directiva puede aparecer en cualquier parte del ámbito de las variables.

<!-- @node Solaris Pragmas
@subsection Solaris Pragmas -->

### Directivas pragma de Solaris

Solaris admite `#pragma redefine_extname`; véanse las [directivas para renombrar símbolos](#directivas-pragma-para-renombrar-símbolos). También admite otras directivas `#pragma` por compatibilidad con el compilador del sistema.

<!-- @cindex pragma, align -->

<!-- @item align @var{alignment} (@var{variable} [, @var{variable}]...) -->

#### `align alignment (variable [, variable]...)`

Eleva la alineación mínima de cada `variable` a `alignment`. Equivale al atributo de GCC `aligned`, descrito en [Atributos comunes](#atributos-comunes). Los argumentos de la directiva se someten a expansión de macros al compilar C y Objective-C. Actualmente no se expanden en C++, pero es un error que puede corregirse en una versión futura.

<!-- @cindex pragma, fini -->

<!-- @item fini (@var{function} [, @var{function}]...) -->

#### `fini (function [, function]...)`

Hace que se llame a cada `function` de la lista después de main o durante la descarga de un módulo compartido, añadiendo una llamada a `.fini`.

<!-- @cindex pragma, init -->

<!-- @item init (@var{function} [, @var{function}]...) -->

#### `init (function [, function]...)`

Hace que se llame a cada `function` de la lista durante la inicialización, antes de `main`, o al cargar un módulo compartido, añadiendo una llamada a `.init`.

<!-- @node Symbol-Renaming Pragmas
@subsection Symbol-Renaming Pragmas -->

### Directivas pragma para renombrar símbolos

GCC admite una directiva `#pragma` que cambia el nombre usado en ensamblador para una declaración. Aunque está disponible en todas las plataformas, se pensó principalmente para la compatibilidad con las cabeceras del sistema Solaris. Se puede lograr el mismo efecto con la extensión de [etiquetas de ensamblador](#6115-control-de-los-nombres-usados-en-ensamblador).

<!-- @cindex pragma, redefine_extname -->

<!-- @item redefine_extname @var{oldname} @var{newname} -->

#### `redefine_extname oldname newname`

Esta directiva asigna a la función C `oldname` el símbolo de ensamblador `newname`. La macro del preprocesador `__PRAGMA_REDEFINE_EXTNAME` está definida si la directiva está disponible, actualmente en todas las plataformas.

Esta directiva interactúa de forma compleja con las etiquetas `asm`. Estos son algunos casos particulares:

<!-- @enumerate -->

1. La directiva solo se aplica a declaraciones de enlace externo; en las demás se ignora sin aviso. Las etiquetas `asm` no tienen esa restricción.

2. En C++, la directiva solo se aplica a declaraciones de enlace «C»; en las demás se ignora sin aviso. Las etiquetas `asm` no tienen esa restricción.

3. Si se intenta cambiar el nombre de ensamblador de una declaración cuyo nombre ya se ha determinado, por haber usado antes cualquiera de estos mecanismos o por haberlo necesitado el compilador para generar código, se emite una advertencia y el nombre se conserva si el nuevo nombre es distinto.

<!-- @end enumerate -->

4. El `oldname` de `#pragma redefine_extname` es siempre el nombre del lenguaje C.

<!-- Bloque 0216, extend.texi 10361–10655 -->

<!-- @node Structure-Layout Pragmas -->

<!-- @subsection Structure-Layout Pragmas -->

### Directivas pragma de disposición de estructuras

<!-- @cindex pragma, pack -->

<!-- @cindex pack pragma -->

Por compatibilidad con los compiladores de Microsoft Windows, GCC admite directivas `#pragma pack` que cambian la alineación máxima de los miembros de las estructuras, uniones y clases definidas a continuación, salvo los campos de bits de ancho cero. El valor `n` especifica la nueva alineación en bytes y puede ser 1, 2, 4, 8 o 16. También se admite 0, que indica que debe usarse la alineación predeterminada, como si no estuviera activa ninguna directiva `#pragma pack`.

<!-- @table @code -->

<!-- @item #pragma pack(@var{n}) -->

#### `#pragma pack(n)`

Fija la nueva alineación según `n`.

<!-- @item #pragma pack() -->

#### `#pragma pack()`

Restablece la alineación que estaba vigente al comenzar la compilación. Véase también la opción `-fpack-struct[=n]` en las [opciones de generación de código](03-18-generacion-codigo.md).

<!-- @item #pragma pack(push[,@var{n}]) -->

#### `#pragma pack(push[,n])`

Guarda en una pila interna el ajuste de alineación actual y, opcionalmente, fija otro.

<!-- @item #pragma pack(pop) -->

#### `#pragma pack(pop)`

Restaura el ajuste de alineación guardado en la cima de la pila interna y retira esa entrada. `#pragma pack([n])` no altera la pila; por tanto, un `#pragma pack(push)` puede ir seguido de varios `#pragma pack(n)` y un solo `#pragma pack(pop)` basta para restaurar el estado inicial.

<!-- @end table -->

También se puede empaquetar una estructura con el atributo de tipo `packed` (véase [Atributos comunes](#atributos-comunes)). No obstante, `packed` interfiere con `#pragma pack` y el uso conjunto puede provocar advertencias espurias o un comportamiento inesperado.

<!-- @c FIXME: This is PR 60972. -->

<!-- @cindex pragma, ms_struct -->

<!-- @cindex ms_struct pragma -->

<!-- @cindex Microsoft struct layout -->

Algunos objetivos, como x86 y PowerPC, admiten la directiva `#pragma ms_struct`. Las declaraciones de estructuras y uniones que siguen adoptan la misma disposición que con `__attribute__ ((ms_struct))`; véase [Atributos de x86](#atributos-de-x86).

<!-- @table @code -->

<!-- @item #pragma ms_struct on -->

#### `#pragma ms_struct on`

Activa la disposición de Microsoft.

<!-- @item #pragma ms_struct off -->

#### `#pragma ms_struct off`

Desactiva la disposición de Microsoft.

<!-- @item #pragma ms_struct reset -->

#### `#pragma ms_struct reset`

Restablece la disposición predeterminada.

<!-- @end table -->

<!-- @cindex pragma, scalar_storage_order -->

La mayoría de los objetivos admiten además la directiva `#pragma scalar_storage_order`, que dispone las estructuras y uniones declaradas a continuación del mismo modo que `__attribute__ ((scalar_storage_order))`; véase [Atributos comunes](#atributos-comunes).

<!-- @table @code -->

<!-- @item #pragma scalar_storage_order big-endian -->

#### `#pragma scalar_storage_order big-endian`

<!-- @itemx #pragma scalar_storage_order little-endian -->

#### `#pragma scalar_storage_order little-endian`

Establecen el orden de almacenamiento de los campos escalares en big-endian o little-endian, respectivamente.

<!-- @item #pragma scalar_storage_order default -->

#### `#pragma scalar_storage_order default`

Restablece el orden de bytes vigente al empezar la compilación. Véase también la opción `-fsso-struct=endianness` en las [opciones del dialecto de C](03-04-dialecto-c.md).

<!-- @end table -->

<!-- @node Weak Pragmas -->

<!-- @subsection Weak Pragmas -->

### Directivas pragma para símbolos débiles

Por compatibilidad con SVR4, GCC admite directivas `#pragma` para declarar símbolos débiles y definir alias débiles.

<!-- @table @code -->

<!-- @cindex pragma, weak -->

<!-- @item #pragma weak @var{symbol} -->

#### `#pragma weak symbol`

Declara `symbol` como débil, como si la declaración llevara el atributo del mismo nombre. La directiva puede aparecer antes o después de la declaración de `symbol`. No constituye un error que `symbol` no llegue a definirse.

<!-- @item #pragma weak @var{symbol1} = @var{symbol2} -->

#### `#pragma weak symbol1 = symbol2`

Declara `symbol1` como alias débil de `symbol2`. Si `symbol2` no está definido en la unidad de traducción actual, se produce un error.

<!-- @end table -->

<!-- @node Diagnostic Pragmas -->

<!-- @subsection Diagnostic Pragmas -->

### Directivas pragma de diagnóstico

GCC permite activar o desactivar selectivamente ciertos diagnósticos y cambiar su categoría. Por ejemplo, un proyecto puede exigir que todos los fuentes se compilen con `-Werror` y admitir excepciones en determinados archivos para algunas advertencias. También puede activar diagnósticos concretos y tratarlos como errores según las macros del preprocesador que estén definidas.

<!-- @table @code -->

<!-- @cindex pragma, diagnostic -->

<!-- @item #pragma GCC diagnostic @var{kind} @var{option} -->

#### `#pragma GCC diagnostic kind option`

Cambia el tratamiento de un diagnóstico. No todos los diagnósticos son modificables: en la actualidad solo se pueden controlar las advertencias (normalmente mediante `-W...`), y no todas. Utilícese `-fdiagnostics-show-option` para averiguar qué diagnósticos se pueden controlar y con qué opción.

`kind` puede ser `error` para tratar el diagnóstico como un error, `warning` para tratarlo como una advertencia, incluso si está activa `-Werror`, o `ignored` para ignorarlo. `option` es una cadena entre comillas dobles que coincide con la opción de la línea de órdenes.

```c
#pragma GCC diagnostic warning "-Wformat"
#pragma GCC diagnostic error "-Wformat"
#pragma GCC diagnostic ignored "-Wformat"
```

Estas directivas prevalecen sobre las opciones de la línea de órdenes. GCC registra dónde aparece cada directiva y emite diagnósticos según el estado vigente en ese punto del archivo fuente. Por tanto, las directivas situadas después de una línea no afectan a los diagnósticos que esta provoque.

<!-- @item #pragma GCC diagnostic push -->

#### `#pragma GCC diagnostic push`

<!-- @itemx #pragma GCC diagnostic pop -->

#### `#pragma GCC diagnostic pop`

Con cada `push`, GCC guarda el estado de los diagnósticos; con cada `pop`, lo restaura. Si no hay un `push` que corresponda a un `pop`, se restablecen las opciones de la línea de órdenes.

```c
#pragma GCC diagnostic error "-Wuninitialized"
  foo(a);                       /* error is given for this one */
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wuninitialized"
  foo(b);                       /* no diagnostic for this one */
#pragma GCC diagnostic pop
  foo(c);                       /* error is given for this one */
#pragma GCC diagnostic pop
  foo(d);                       /* depends on command-line options */
```

<!-- @item #pragma GCC diagnostic ignored_attributes -->

#### `#pragma GCC diagnostic ignored_attributes`

Al igual que `-Wno-attributes=`, esta directiva permite suprimir las advertencias sobre atributos desconocidos con ámbito (en C++11 y C23). Por ejemplo, `#pragma GCC diagnostic ignored_attributes "vendor::attr"` suprime la advertencia para la declaración siguiente:

```text
[[vendor::attr]] void f();
```

En cambio, `#pragma GCC diagnostic ignored_attributes "vendor::"` la suprime para ambas declaraciones:

```text
[[vendor::safe]] void f();
[[vendor::unsafe]] void f2();
```

<!-- @end table -->

GCC también ofrece un mecanismo sencillo para mostrar mensajes durante la compilación.

<!-- @table @code -->

<!-- @cindex pragma, diagnostic -->

<!-- @item #pragma message @var{string} -->

#### `#pragma message string`

Muestra `string` como mensaje del compilador durante la compilación. Es solo informativo: no es una advertencia ni un error. Se pueden insertar saltos de línea en la cadena mediante la secuencia de escape `\n`.

```c
#pragma message "Compiling " __FILE__ "..."
```

`string` puede ir entre paréntesis y se muestra junto con su ubicación. Por ejemplo:

```c
#define DO_PRAGMA(x) _Pragma (#x)
#define TODO(x) DO_PRAGMA(message ("TODO - " #x))

TODO(Remember to fix this)
```

<!-- @noindent -->

El resultado es `/tmp/file.c:4: note: #pragma message: TODO - Remember to fix this`.

<!-- @cindex pragma, diagnostic -->

<!-- @item #pragma GCC error @var{message} -->

#### `#pragma GCC error message`

Genera un mensaje de error. Esta directiva sí indica un error de compilación y se trata como tal.

Se pueden insertar saltos de línea con la secuencia de escape `\n`. Se mostrarán como saltos de línea incluso si `-fmessage-length` vale cero.

Solo se genera el error si la directiva sigue presente al terminar el preprocesamiento. No importa que el código que la contiene sea inalcanzable:

```c
#if 0
#pragma GCC error "this error is not seen"
#endif
void foo (void)
{
  return;
#pragma GCC error "this error is seen"
}
```

<!-- @cindex pragma, diagnostic -->

<!-- @item #pragma GCC warning @var{message} -->

#### `#pragma GCC warning message`

Funciona como `pragma GCC error`, pero emite una advertencia en lugar de un error. Si está activa `-Werror`, también genera un error.

<!-- @end table -->

<!-- @node Visibility Pragmas -->

<!-- @subsection Visibility Pragmas -->

### Directivas pragma de visibilidad

<!-- @table @code -->

<!-- @cindex pragma, visibility -->

<!-- @item #pragma GCC visibility push(@var{visibility}) -->

#### `#pragma GCC visibility push(visibility)`

<!-- @itemx #pragma GCC visibility pop -->

#### `#pragma GCC visibility pop`

Permite fijar la visibilidad de varias declaraciones sin asignar a cada una su propio atributo de visibilidad (véase [Atributos de GCC](#64-atributos-específicos-de-gcc)).

En C++, `#pragma GCC visibility` solo afecta a las declaraciones con ámbito de espacio de nombres. No afecta a miembros de clases ni a especializaciones de plantillas; para modificar la visibilidad de un miembro o de una instanciación en particular se debe usar un atributo.

<!-- @end table -->

<!-- @node Push/Pop Macro Pragmas -->

<!-- @subsection Push/Pop Macro Pragmas -->

### Directivas pragma para guardar y restaurar macros

Por compatibilidad con los compiladores de Microsoft Windows, GCC admite `#pragma push_macro("macro_name")` y `#pragma pop_macro("macro_name")`.

<!-- @table @code -->

<!-- @cindex pragma, push_macro -->

<!-- @item #pragma push_macro(@var{"macro_name"}) -->

#### `#pragma push_macro("macro_name")`

Guarda el valor de la macro `macro_name` en la cima de su pila.

<!-- @cindex pragma, pop_macro -->

<!-- @item #pragma pop_macro(@var{"macro_name"}) -->

#### `#pragma pop_macro("macro_name")`

Establece como valor de la macro `macro_name` el que está en la cima de su pila. Si la pila está vacía, el valor de la macro no cambia.

<!-- @end table -->

Por ejemplo:

```c
#define X  1
#pragma push_macro("X")
#undef X
#define X -1
#pragma pop_macro("X")
int x [X];
```

<!-- @noindent -->

En este ejemplo, `#pragma push_macro` guarda la definición de `X` como 1 y `#pragma pop_macro` la restaura.

<!-- Bloque 0217, extend.texi 10656–10904 -->

<!-- @node Function Specific Option Pragmas -->

<!-- @subsection Function Specific Option Pragmas -->

### Directivas pragma de opciones por función

<!-- @table @code -->

<!-- @cindex pragma GCC target -->

<!-- @item #pragma GCC target (@var{string}, @dots{}) -->

#### `#pragma GCC target (string, ...)`

Fija opciones específicas del objetivo para las funciones definidas más adelante en el archivo fuente. Se pueden indicar una o más cadenas. Cada función definida a partir de ese punto se trata como si se hubiera declarado con un atributo `target(string)` por cada argumento `string`. Los paréntesis que rodean las cadenas son opcionales. Véanse la sintaxis y el atributo `target` en [Atributos comunes](#atributos-comunes).

Actualmente, `#pragma GCC target` solo está implementada para x86, ARM, AArch64, PowerPC, RISC-V y S/390.

<!-- @cindex pragma GCC optimize -->

<!-- @item #pragma GCC optimize (@var{string}, @dots{}) -->

#### `#pragma GCC optimize (string, ...)`

Fija opciones globales de optimización para las funciones definidas más adelante en el archivo fuente. Se pueden indicar una o más cadenas. Cada función definida a partir de ese punto se trata como si se hubiera declarado con un atributo `optimize(string)` por cada argumento `string`. Los paréntesis que rodean las cadenas son opcionales. Véanse la sintaxis y el atributo `optimize` en [Atributos comunes](#atributos-comunes).

<!-- @cindex pragma GCC push_options -->

<!-- @cindex pragma GCC pop_options -->

<!-- @item #pragma GCC push_options -->

#### `#pragma GCC push_options`

<!-- @itemx #pragma GCC pop_options -->

#### `#pragma GCC pop_options`

Estas directivas mantienen una pila de las opciones vigentes de objetivo y de optimización. Están pensadas para archivos incluidos en los que se desea cambiar temporalmente de `#pragma GCC target` o `#pragma GCC optimize` y luego restaurar las opciones anteriores.

<!-- @cindex pragma GCC reset_options -->

<!-- @item #pragma GCC reset_options -->

#### `#pragma GCC reset_options`

Anula las directivas `#pragma GCC target` y `#pragma GCC optimize` vigentes y vuelve a las opciones de la línea de órdenes.

<!-- @end table -->

<!-- @node Loop-Specific Pragmas -->

<!-- @subsection Loop-Specific Pragmas -->

### Directivas pragma de bucles

<!-- @table @code -->

<!-- @cindex pragma GCC ivdep -->

<!-- @item #pragma GCC ivdep -->

#### `#pragma GCC ivdep`

Con esta directiva, quien programa afirma que no hay dependencias entre iteraciones que impidan ejecutar simultáneamente iteraciones consecutivas del bucle siguiente mediante instrucciones SIMD (una instrucción, múltiples datos).

Por ejemplo, el compilador solo puede vectorizar incondicionalmente el bucle siguiente si lleva la directiva:

```c
void foo (int n, int *a, int *b, int *c)
{
  int i, j;
#pragma GCC ivdep
  for (i = 0; i < n; ++i)
    a[i] = b[i] + c[i];
}
```

<!-- @noindent -->

En este ejemplo, el calificador `restrict` habría tenido el mismo efecto. En el siguiente no sería posible. Supóngase `k < -m` o `k >= m`. Solo con la directiva puede saber el compilador que puede vectorizar el bucle incondicionalmente:

```c
void ignore_vec_dep (int *a, int k, int c, int m)
{
#pragma GCC ivdep
  for (int i = 0; i < m; i++)
    a[i] = a[i + k] * c;
}
```

<!-- @cindex pragma GCC novector -->

<!-- @item #pragma GCC novector -->

#### `#pragma GCC novector`

Con esta directiva, quien programa indica que se debe impedir la ejecución simultánea de iteraciones del bucle siguiente mediante instrucciones SIMD (una instrucción, múltiples datos).

Por ejemplo, con la directiva el compilador no puede vectorizar este bucle:

```c
void foo (int n, int *a, int *b, int *c)
{
  int i, j;
#pragma GCC novector
  for (i = 0; i < n; ++i)
    a[i] = b[i] + c[i];
}
```

<!-- @cindex pragma GCC unroll @var{n} -->

<!-- @item #pragma GCC unroll @var{n} -->

#### `#pragma GCC unroll n`

Permite controlar cuántas veces se desenrolla un bucle. Debe colocarse inmediatamente antes de un bucle `for`, `while` o `do`, o de un `#pragma GCC ivdep`, y solo se aplica al bucle siguiente. `n` es una expresión constante entera que especifica el factor de desenrollado. Los valores 0 y 1 impiden todo desenrollado del bucle.

Si se vectoriza el bucle, el vectorizador considera un desenrollado adicional para respetar el factor indicado. Después de vectorizarlo, se descarta la directiva. El modelo de costes del objetivo determina si se desenrolla o no el bucle. En pasadas posteriores se puede desenrollar aún más el bucle vectorizado, según ese mismo modelo.

<!-- @end table -->

<!-- @node Thread-Local -->

<!-- @section Thread-Local Storage -->

## 6.6. Almacenamiento local de hilo

<!-- @cindex Thread-Local Storage -->

<!-- @cindex @acronym{TLS} -->

<!-- @cindex @code{__thread} -->

El almacenamiento local de hilo (TLS) es un mecanismo que asigna las variables de modo que exista una instancia por cada hilo existente. El modelo de ejecución con el que GCC lo implementa tiene su origen en la ABI específica de IA-64 y se ha trasladado a otros procesadores. Requiere un soporte considerable del enlazador (`ld`), del enlazador dinámico (`ld.so`) y de las bibliotecas del sistema (`libc.so` y `libpthread.so`), por lo que no está disponible en todas partes.

La extensión se expone mediante una nueva palabra clave de clase de almacenamiento: `__thread`. Por ejemplo:

```c
__thread int i;
extern __thread struct state s;
static __thread char *p;
```

El especificador `__thread` se puede usar solo o junto con `extern` o `static`, pero no con otros especificadores de clase de almacenamiento. Si se usa con `extern` o `static`, `__thread` debe aparecer inmediatamente después del otro especificador.

`__thread` se puede aplicar a variables globales, a variables estáticas de ámbito de archivo o de función y a miembros de datos estáticos de una clase. No se puede aplicar a variables automáticas de ámbito de bloque ni a miembros de datos no estáticos.

Al aplicar el operador de dirección a una variable local de hilo, se evalúa en tiempo de ejecución y devuelve la dirección de la instancia de esa variable en el hilo actual. Cualquier hilo puede usar la dirección obtenida. Al terminar el hilo, dejan de ser válidos los punteros a sus variables locales de hilo.

Ninguna inicialización estática puede referirse a la dirección de una variable local de hilo.

En C++, si una variable local de hilo tiene inicializador, este debe ser una `constant-expression`, tal como se define en 5.19.2 de la norma ANSI/ISO de C++.

Véase [ELF Handling For Thread-Local Storage](https://www.akkadia.org/drepper/tls.pdf) para una explicación detallada de los cuatro modelos de direccionamiento del almacenamiento local de hilo y de cómo se espera que funcione el entorno de ejecución.

<!-- @menu: C99 Thread-Local Edits; C++98 Thread-Local Edits -->

- [Cambios a C99](#cambios-a-isoiec-98991999-para-el-almacenamiento-local-de-hilo)
- [Cambios a C++98](#cambios-a-isoiec-148821998-para-el-almacenamiento-local-de-hilo)

<!-- @node C99 Thread-Local Edits -->

<!-- @subsection ISO/IEC 9899:1999 Edits for Thread-Local Storage -->

### Cambios a ISO/IEC 9899:1999 para el almacenamiento local de hilo

Los cambios siguientes a ISO/IEC 9899:1999 (C99) documentan la semántica exacta de esta extensión del lenguaje.

<!-- @itemize @bullet -->

<!-- @item -->

*5.1.2 Entornos de ejecución*

Añádase el texto siguiente después del párrafo 1:

<!-- @quotation -->

> En cualquiera de los entornos de ejecución, un **hilo** es un flujo de control dentro de un programa. La implementación define si un programa puede tener más de un hilo. También define cómo se crean los hilos posteriores al primero, el nombre y el tipo de la función llamada al iniciar un hilo y cómo pueden terminar los hilos. No obstante, los objetos con duración de almacenamiento de hilo deberán inicializarse antes del inicio del hilo.

<!-- @end quotation -->

<!-- @item -->

*6.2.4 Duraciones de almacenamiento de objetos*

Añádase el texto siguiente antes del párrafo 3:

<!-- @quotation -->

> Un objeto cuyo identificador se declara con el especificador de clase de almacenamiento `__thread` tiene **duración de almacenamiento de hilo**. Su tiempo de vida abarca toda la ejecución del hilo y su valor almacenado se inicializa una sola vez, antes de que arranque el hilo.

<!-- @end quotation -->

<!-- @item -->

*6.4.1 Palabras clave*

Añádase `__thread`.

<!-- @item -->

*6.7.1 Especificadores de clase de almacenamiento*

Añádase `__thread` a la lista de especificadores de clase de almacenamiento del párrafo 1.

Sustitúyase el párrafo 2 por:

<!-- @quotation -->

> Salvo `__thread`, se admitirá como máximo un especificador de clase de almacenamiento […]. El especificador `__thread` se puede usar solo o inmediatamente después de `extern` o `static`.

<!-- @end quotation -->

Añádase el texto siguiente después del párrafo 6:

<!-- @quotation -->

> La declaración del identificador de una variable con ámbito de bloque que especifique `__thread` deberá especificar también `extern` o `static`.

> El especificador `__thread` solo deberá usarse con variables.

<!-- @end quotation -->

<!-- @end itemize -->

<!-- Bloque 0218, extend.texi 10905–11195 -->

<!-- @node C++98 Thread-Local Edits -->

<!-- @subsection ISO/IEC 14882:1998 Edits for Thread-Local Storage -->

### Cambios a ISO/IEC 14882:1998 para el almacenamiento local de hilo

Los cambios siguientes a ISO/IEC 14882:1998 (C++98) documentan la semántica exacta de esta extensión del lenguaje.

<!-- @itemize @bullet -->

<!-- @item -->

**[intro.execution]**

Añádase después del párrafo 4:

<!-- @quotation -->

> Un **hilo** es un flujo de control en la máquina abstracta. La implementación define si puede haber más de un hilo.

<!-- @end quotation -->

Añádase después del párrafo 7:

<!-- @quotation -->

> No se especifica si se requieren acciones adicionales para garantizar si los efectos secundarios son visibles para otros hilos ni cuándo lo son.

<!-- @end quotation -->

<!-- @item -->

**[lex.key]**

Añádase `__thread`.

<!-- @item -->

**[basic.start.main]**

Añádase después del párrafo 5:

<!-- @quotation -->

> El hilo que comienza su ejecución en la función `main` se denomina **hilo principal**. La implementación define cómo se designan y qué tipo tienen las funciones que inician los demás hilos. Tanto cada función así designada como `main` se denominan **funciones de inicio de hilo**. La implementación define qué sucede si una función de inicio retorna y qué sucede con los demás hilos si uno cualquiera llama a `exit`.

<!-- @end quotation -->

<!-- @item -->

**[basic.start.init]**

Añádase después del párrafo 4:

<!-- @quotation -->

> El almacenamiento de un objeto con duración de almacenamiento de hilo deberá inicializarse estáticamente antes de la primera sentencia de la función de inicio del hilo. Dicho objeto no deberá requerir inicialización dinámica.

<!-- @end quotation -->

<!-- @item -->

**[basic.start.term]**

Añádase después del párrafo 3:

<!-- @quotation -->

> El tipo de un objeto con duración de almacenamiento de hilo no deberá tener destructor no trivial ni ser de tipo array cuyos elementos tengan, directa o indirectamente, destructores no triviales.

<!-- @end quotation -->

<!-- @item -->

**[basic.stc]**

Añádase «duración de almacenamiento de hilo» a la lista del párrafo 1.

Sustitúyase el párrafo 2 por:

<!-- @quotation -->

> Las duraciones de almacenamiento de hilo, estática y automática se asocian a los objetos introducidos por declaraciones […].

<!-- @end quotation -->

Añádase `__thread` a la lista de especificadores del párrafo 3.

<!-- @item -->

**[basic.stc.thread]**

Añádase un nuevo apartado antes de **[basic.stc.static]**:

<!-- @quotation -->

> La palabra clave `__thread` aplicada a un objeto no local le confiere duración de almacenamiento de hilo.

> Una variable local o un miembro de datos de una clase declarado a la vez como `static` y `__thread` adquiere duración de almacenamiento de hilo.

<!-- @end quotation -->

<!-- @item -->

**[basic.stc.static]**

Sustitúyase el párrafo 1 por:

<!-- @quotation -->

> Todos los objetos que no tienen duración de almacenamiento de hilo ni dinámica y que no son locales […].

<!-- @end quotation -->

<!-- @item -->

**[dcl.stc]**

Añádase `__thread` a la lista del párrafo 1.

Sustitúyase el párrafo 1 por:

<!-- @quotation -->

> Salvo `__thread`, en una `decl-specifier-seq` dada deberá aparecer como máximo un `storage-class-specifier`. El especificador `__thread` se puede usar solo o inmediatamente después de `extern` o `static`. […]

<!-- @end quotation -->

Añádase después del párrafo 5:

<!-- @quotation -->

> El especificador `__thread` solo se puede aplicar a nombres de objetos y a uniones anónimas.

<!-- @end quotation -->

<!-- @item -->

**[class.mem]**

Añádase después del párrafo 6:

<!-- @quotation -->

> Los miembros que no sean `static` no deberán ser `__thread`.

<!-- @end quotation -->

<!-- @end itemize -->

<!-- @node OpenMP -->

<!-- @section OpenMP -->

## 6.7. OpenMP

<!-- @cindex OpenMP extension support -->

OpenMP (Open Multi-Processing) es una interfaz de programación de aplicaciones (API) para programar multiprocesamiento con memoria compartida y en varias plataformas con C/C++ y Fortran, en numerosas arquitecturas, incluidas las plataformas Unix y Microsoft Windows. Consta de directivas del compilador, rutinas de biblioteca y variables de entorno que influyen en el comportamiento en tiempo de ejecución.

GCC implementa la mayor parte de la [API OpenMP v5.2](https://www.openmp.org/specifications/), con algunas omisiones y funciones adicionales de versiones posteriores. Véase el [estado de la implementación de OpenMP](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/libgomp/OpenMP-Implementation-Status.html) para conocer las funciones admitidas.

Para activar en C y C++ el procesamiento de `#pragma omp`, `[[omp::decl(...)]]`, `[[omp::directive(...)]]` y `[[omp::sequence(...)]]`, se debe invocar GCC con `-fopenmp`. Esta opción también enlaza automáticamente la biblioteca de ejecución de OpenMP. Véase el [manual de libgomp](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/libgomp/).

Véanse las [opciones de OpenMP y OpenACC](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/OpenMP-and-OpenACC-Options.html) para otras opciones útiles con `-fopenmp`.

<!-- @node OpenACC -->

<!-- @section OpenACC -->

## 6.8. OpenACC

<!-- @cindex OpenACC extension support -->

OpenACC es una interfaz de programación de aplicaciones (API) que permite delegar la ejecución de código en dispositivos aceleradores. Consta de directivas del compilador, rutinas de biblioteca y variables de entorno que influyen en el comportamiento en tiempo de ejecución.

GCC procura ser compatible con la [API OpenACC v2.6](https://www.openacc.org/).

Para activar en C y C++ el procesamiento de las directivas `#pragma acc`, se debe invocar GCC con `-fopenacc`. Esta opción también enlaza automáticamente la biblioteca de ejecución de OpenACC. Véase el [manual de libgomp](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/libgomp/).

Véanse las [opciones de OpenMP y OpenACC](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/OpenMP-and-OpenACC-Options.html) para otras opciones útiles con `-fopenacc`.

<!-- @node Inline -->

<!-- @section An Inline Function is As Fast As a Macro -->

## 6.9. Una función en línea es tan rápida como una macro

<!-- @cindex inline functions -->

<!-- @cindex integrating function code -->

<!-- @cindex open coding -->

<!-- @cindex macros, inline alternative -->

Al declarar una función en línea se indica a GCC que haga más rápidas las llamadas a esa función. Una forma de conseguirlo consiste en integrar el código de la función en el de quienes la llaman. Esto acelera la ejecución al eliminar el coste de la llamada; además, si algún argumento efectivo es constante, su valor conocido puede permitir simplificaciones durante la compilación, de modo que no sea necesario incluir todo el código de la función. El efecto sobre el tamaño es menos previsible: el código objeto puede crecer o reducirse según el caso. Con `-finline-functions` también se puede pedir a GCC que intente integrar todas las funciones «lo bastante sencillas» en sus llamantes.

GCC implementa tres semánticas distintas para declarar una función en línea. Una se usa con `-std=gnu89`, con `-fgnu89-inline` o cuando todas las declaraciones en línea llevan el atributo `gnu_inline`. Otra se usa con `-std=c99`, `-std=gnu99` o una opción para una versión posterior de C, sin `-fgnu89-inline`. La tercera se usa al compilar C++.

Para declarar una función en línea, utilícese la palabra clave `inline` en su declaración, así:

```c
static inline int
inc (int *a)
{
  return (*a)++;
}
```

En un archivo de cabecera destinado a programas ISO C90, escríbase `__inline__` en lugar de `inline`. Véase [Palabras clave alternativas](#61223-palabras-clave-alternativas).

Las tres semánticas se comportan de manera similar en dos casos importantes: cuando `inline` se aplica a una función `static`, como en el ejemplo anterior, y cuando primero se declara una función sin `inline` y después se define con `inline`, así:

```c
extern int inc (int *a);
inline int
inc (int *a)
{
  return (*a)++;
}
```

En ambos casos habituales, el programa se comporta como si no se hubiera usado `inline`, salvo por la velocidad.

<!-- @cindex inline functions, omission of -->

<!-- @opindex fkeep-inline-functions -->

Si una función es en línea y `static`, todas sus llamadas se integran en los llamantes y nunca se usa su dirección, no se hace referencia a su propio código ensamblador. En tal caso, GCC no emite código ensamblador para la función a menos que se especifique `-fkeep-inline-functions`. Si hay una llamada no integrada, la función se compila a ensamblador como de costumbre. También se debe compilar normalmente si el programa usa su dirección, porque eso no se puede integrar en línea.

<!-- @opindex Winline -->

Ciertos elementos de la definición de una función pueden impedir la sustitución en línea: las funciones variádicas, el uso de `alloca`, el `goto` calculado (véase [Etiquetas como valores](#6123-etiquetas-como-valores)), el `goto` no local, las funciones anidadas, `setjmp`, `__builtin_longjmp`, `__builtin_return` y `__builtin_apply_args`. Con `-Winline` se advierte que una función marcada como `inline` no se pudo sustituir y se indica el motivo.

<!-- @cindex automatic @code{inline} for C++ member fns -->

<!-- @cindex @code{inline} automatic for C++ member fns -->

<!-- @cindex member fns, automatically @code{inline} -->

<!-- @cindex C++ member fns, automatically @code{inline} -->

<!-- @opindex fno-default-inline -->

Como exige ISO C++, GCC considera en línea las funciones miembro definidas dentro del cuerpo de una clase, aunque no se declaren explícitamente con `inline`. Se puede desactivar ese comportamiento con `-fno-default-inline`; véanse las [opciones del dialecto de C++](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C_002b_002b-Dialect-Options.html).

Sin optimización, GCC no integra funciones en línea salvo que se les aplique el atributo `always_inline`, así:

```c
/* Prototype.  */
inline void foo (const char) __attribute__((always_inline));
```

El resto de este apartado se refiere específicamente a la integración en línea de GNU C90.

<!-- Bloque 0219, extend.texi 11196–11428 -->

<!-- @cindex non-static inline function -->

Si una función en línea no es `static`, el compilador debe suponer que puede recibir llamadas desde otros archivos fuente. Como un símbolo global solo se puede definir una vez en un programa, la función no debe estar definida en esos otros archivos y sus llamadas no pueden integrarse. Por tanto, una función en línea que no sea `static` se compila siempre por separado del modo habitual.

Si en la definición se indican tanto `inline` como `extern`, solo se utiliza para la integración en línea. La función no se compila por separado en ningún caso, ni siquiera si se usa explícitamente su dirección. Esa dirección se convierte en una referencia externa, como si la función se hubiera declarado pero no definido.

La combinación de `inline` y `extern` tiene casi el efecto de una macro. Para usarla, póngase la definición con esas palabras clave en una cabecera y otra copia de la definición (sin `inline` ni `extern`) en un archivo de biblioteca. La definición de la cabecera hace que se integren la mayoría de las llamadas. Los usos que queden hacen referencia a la única copia en la biblioteca.

<!-- @node Volatiles -->

<!-- @section When is a Volatile Object Accessed? -->

## 6.10. ¿Cuándo se accede a un objeto volátil?

<!-- @cindex accessing volatiles -->

<!-- @cindex volatile read -->

<!-- @cindex volatile write -->

<!-- @cindex volatile access -->

C tiene el concepto de objetos volátiles. Normalmente se accede a ellos mediante punteros y se usan para acceder al hardware o para la comunicación entre hilos. La norma recomienda a los compiladores abstenerse de optimizar los accesos a objetos volátiles, pero deja a la implementación la definición de qué constituye un acceso volátil. El requisito mínimo es que, en un punto de secuencia, todos los accesos previos a objetos volátiles se hayan estabilizado y no haya ocurrido ningún acceso posterior. Así, la implementación puede reordenar y combinar accesos volátiles entre puntos de secuencia, pero no a través de un punto de secuencia. El uso de `volatile` no permite infringir la restricción de actualizar un objeto varias veces entre dos puntos de secuencia.

Los accesos a objetos no volátiles no se ordenan con respecto a los accesos volátiles. No se puede usar un objeto volátil como barrera de memoria para ordenar una secuencia de escrituras en memoria no volátil. Por ejemplo:

```c
int *ptr = something;
volatile int vobj;
*ptr = something;
vobj = 1;
```

<!-- @noindent -->

Salvo que `*ptr` y `vobj` puedan designar la misma ubicación, no se garantiza que la escritura en `*ptr` haya ocurrido cuando se actualiza `vobj`. Si se necesita esa garantía, debe usarse una barrera de memoria más fuerte, como:

```c
int *ptr = something;
volatile int vobj;
*ptr = something;
asm volatile ("" : : : "memory");
vobj = 1;
```

Un objeto volátil escalar se lee cuando se accede a él en un contexto `void`:

```c
volatile int *src = somevalue;
*src;
```

Esas expresiones son valores de la derecha (rvalues), y GCC las implementa como una lectura del objeto volátil apuntado.

Las asignaciones también son expresiones y tienen un valor de la derecha. Sin embargo, al asignar a un escalar volátil, el objeto no se vuelve a leer, tanto si se utiliza el valor de la expresión de asignación como si no. Si se utiliza, el valor es el que se asignó al objeto volátil. Por ejemplo, en ninguno de los casos siguientes se lee `vobj`:

```c
int obj;
volatile int vobj;
vobj = something;
obj = vobj = something;
obj ? vobj = onething : vobj = anotherthing;
obj = (something, vobj = anotherthing);
```

Si se necesita leer el objeto volátil tras una asignación, se debe usar una expresión separada con un punto de secuencia intermedio.

Como los campos de bits no tienen direcciones individuales, puede producirse una lectura implícita de un campo de bits volátil al escribirlo o al acceder a campos adyacentes. Al optimizar operaciones sobre campos de bits, se puede acceder solo a una parte de los campos adyacentes si estos cruzan el límite de una unidad de almacenamiento. Por ello, no se recomienda usar campos de bits volátiles para acceder a hardware.

<!-- @node Using Assembly Language with C -->

<!-- @section How to Use Inline Assembly Language in C Code -->

## 6.11. Cómo usar ensamblador en línea en código C

<!-- @cindex @code{asm} keyword -->

<!-- @cindex assembly language in C -->

<!-- @cindex inline assembly language -->

<!-- @cindex mixing assembly language and C -->

La palabra clave `asm` permite insertar instrucciones de ensamblador en código C. GCC proporciona dos formas de sentencias `asm` en línea. Una sentencia [`asm` básico](#asm-básico) no tiene operandos; una sentencia [`asm` extendido](#asm-extendido) tiene uno o más. Se prefiere la forma extendida para mezclar C y ensamblador dentro de una función. También se puede usar en el nivel superior, con ciertas restricciones.

También se puede usar `asm` para sustituir el nombre en ensamblador de un símbolo de C o para ubicar una variable de C en un registro concreto.

<!-- @node Basic Asm -->

<!-- @subsection Basic Asm --- Assembler Instructions Without Operands -->

### Asm básico

<!-- @cindex basic @code{asm} -->

<!-- @cindex assembly language in C, basic -->

Una sentencia `asm` básica tiene la sintaxis siguiente:

```c
asm asm-qualifiers ( AssemblerInstructions )
```

En C, la palabra clave `asm` es una extensión GNU. Si se escribe código C que ha de poder compilarse con `-ansi` y con las opciones `-std` que seleccionan dialectos sin extensiones GNU, utilícese `__asm__` en lugar de `asm` (véase [Palabras clave alternativas](#61223-palabras-clave-alternativas)). En C++, `asm` es una palabra clave estándar, pero `__asm__` se puede usar en código compilado con `-fno-asm`.

**Calificadores**

<!-- @table @code -->

<!-- @item volatile -->

**`volatile`**

El calificador opcional `volatile` no tiene efecto. Todos los bloques `asm` básicos son volátiles implícitamente. Las sentencias `asm` básicas que aparecen fuera de funciones no pueden llevar calificadores.

<!-- @item inline -->

**`inline`**

Si se usa `inline`, a efectos de integración en línea se toma como tamaño de la sentencia `asm` el menor posible (véase [Tamaño de una sentencia asm](#6117-tamaño-de-una-sentencia-asm)).

<!-- @end table -->

**Parámetros**

<!-- @table @var -->

<!-- @item AssemblerInstructions -->

**`AssemblerInstructions`**

Es una cadena literal que especifica el código ensamblador. En C++ con `-std=gnu++11` o posterior, también puede ser una expresión constante entre paréntesis (véase [Expresiones constantes en asm](#6114-expresiones-constantes-de-c11-en-lugar-de-literales-de-cadena)).

La cadena puede contener cualquier instrucción que reconozca el ensamblador, incluidas las directivas. GCC no analiza las propias instrucciones, no sabe qué significan ni siquiera si son una entrada válida para el ensamblador.

Se pueden reunir varias instrucciones en una sola cadena `asm` y separarlas con los caracteres usados normalmente en el ensamblador del sistema. Una combinación que funciona en la mayoría de los casos es un salto de línea seguido de un tabulador (`\n\t`). Algunos ensambladores admiten el punto y coma como separador de líneas; téngase en cuenta, no obstante, que en algunos dialectos el punto y coma inicia un comentario.

<!-- @end table -->

**Observaciones**

El [`asm` extendido](#asm-extendido) suele producir código más pequeño, seguro y eficiente; en la mayoría de los casos es preferible al `asm` básico. No obstante, las funciones declaradas con el atributo `naked` requieren exclusivamente `asm` básico (véase [Atributos comunes](#atributos-comunes)).

Las sentencias `asm` básicas se pueden usar dentro de una función de C o con ámbito de archivo («nivel superior»). En este último caso permiten emitir directivas del ensamblador, definir macros de ensamblador que se invoquen en otros puntos del archivo o escribir funciones enteras en ensamblador.

Acceder con seguridad a datos de C y llamar a funciones desde `asm` básico es más complejo de lo que parece. Para acceder a datos de C conviene usar `asm` extendido.

No se debe esperar que una secuencia de sentencias `asm` siga siendo perfectamente consecutiva tras compilar. Si determinadas instrucciones deben permanecer juntas en la salida, colóquense en una sola sentencia `asm` con varias instrucciones. Los optimizadores de GCC pueden mover sentencias `asm` respecto de otro código, incluso a través de saltos.

Las sentencias `asm` no pueden saltar al interior de otras sentencias `asm`. GCC desconoce esos saltos y no los puede tener en cuenta al optimizar. Solo `asm` extendido admite saltos desde `asm` a etiquetas de C.

En ciertas circunstancias, al optimizar GCC puede duplicar código ensamblador o eliminar duplicados. Si ese código define símbolos o etiquetas, esto puede provocar errores inesperados de símbolos duplicados durante la compilación.

**Advertencia:** las normas de C no especifican una semántica para `asm`, lo que puede provocar incompatibilidades entre compiladores. Estas incompatibilidades no siempre generan advertencias ni errores del compilador.

GCC no analiza las `AssemblerInstructions` de `asm` básico, por lo que no se le puede comunicar lo que ocurre dentro. No ve los símbolos de `asm` y puede descartarlos por falta de referencias. Tampoco conoce los efectos secundarios del código ensamblador, como las modificaciones de memoria o registros. A diferencia de otros compiladores, GCC supone que no cambian los registros de propósito general. Esta suposición puede cambiar en una versión futura.

<!-- Bloque 0220, extend.texi 11429–11696 -->

Para evitar complicaciones por cambios de semántica y por incompatibilidades entre compiladores, considérese sustituir el `asm` básico por `asm` extendido. Véase [Cómo convertir asm básico en asm extendido](https://gcc.gnu.org/wiki/ConvertBasicAsmToExtended).

La optimización en tiempo de enlace (LTO) suele requerir convertir las sentencias `asm` básicas de nivel superior a `asm` extendido. De lo contrario, es probable que el enlazador informe de símbolos no encontrados. Como alternativa se puede usar `-flto-toplevel-asm-heuristics`.

El compilador copia literalmente las instrucciones de una sentencia `asm` básica al archivo de salida en ensamblador, sin procesar dialectos ni los operadores `%` de `asm` extendido. Esto da lugar a pequeñas diferencias entre las cadenas del `asm` básico y las plantillas del `asm` extendido. Por ejemplo, para hacer referencia a un registro se podría usar `%eax` en `asm` básico y `%%eax` en `asm` extendido.

En objetivos con varios dialectos de ensamblador, como x86, todos los bloques `asm` básicos usan el dialecto elegido con la opción `-masm` en la línea de órdenes (véase [Opciones de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Options.html)). El `asm` básico no permite facilitar cadenas distintas según el dialecto.

Si una sentencia `asm` básica tiene una cadena de ensamblador no vacía, GCC supone que el bloque no altera ningún registro de propósito general, aunque puede leer o escribir cualquier variable accesible globalmente.

Ejemplo de `asm` básico para i386:

```c
/* Note that this code will not compile with -masm=intel */
#define DebugBreak() asm("int $3")
```

<!-- @node Extended Asm -->

<!-- @subsection Extended Asm - Assembler Instructions with C Expression Operands -->

### Asm extendido

<!-- @cindex extended @code{asm} -->

<!-- @cindex assembly language in C, extended -->

Con `asm` extendido se pueden leer y escribir variables de C desde ensamblador y saltar desde el código ensamblador a etiquetas de C. La sintaxis utiliza dos puntos (`:`) para separar los parámetros de operandos que siguen a la plantilla de ensamblador:

```c
asm asm-qualifiers ( AssemblerTemplate 
                 : OutputOperands 
                 [ : InputOperands
                 [ : Clobbers ] ])

asm asm-qualifiers ( AssemblerTemplate 
                      : OutputOperands
                      : InputOperands
                      : Clobbers
                      : GotoLabels)
```

En la última forma, `asm-qualifiers` contiene `goto`; en la primera, no.

La palabra clave `asm` es una extensión GNU. En código que deba poder compilarse con `-ansi` y las distintas opciones `-std`, utilícese `__asm__` en lugar de `asm` (véase [Palabras clave alternativas](#61223-palabras-clave-alternativas)).

**Calificadores**

<!-- @table @code -->

<!-- @item volatile -->

**`volatile`**

El uso habitual de `asm` extendido consiste en manipular valores de entrada para producir valores de salida. Sin embargo, las sentencias `asm` también pueden tener efectos secundarios. En tal caso, puede ser necesario emplear `volatile` para desactivar determinadas optimizaciones. Véase [Volatile](#volatile).

<!-- @item inline -->

**`inline`**

Si se usa `inline`, a efectos de integración en línea se toma como tamaño de la sentencia `asm` el menor posible (véase [Tamaño de una sentencia asm](#6117-tamaño-de-una-sentencia-asm)).

<!-- @item goto -->

**`goto`**

Este calificador informa al compilador de que la sentencia `asm` puede saltar a una de las etiquetas de `GotoLabels`. Véase [Etiquetas de salto](#etiquetas-de-salto).

<!-- @end table -->

**Parámetros**

<!-- @table @var -->

<!-- @item AssemblerTemplate -->

**`AssemblerTemplate`**

Cadena literal que sirve de plantilla para el código ensamblador. Combina texto fijo con elementos que hacen referencia a los parámetros de entrada, salida y salto. Véase [Plantilla de ensamblador](#plantilla-de-ensamblador).

<!-- @item OutputOperands -->

**`OutputOperands`**

Lista separada por comas que describe las variables de C modificadas por las instrucciones de `AssemblerTemplate`. Se admite una lista vacía. Véase [Operandos de salida](#operandos-de-salida).

<!-- @item InputOperands -->

**`InputOperands`**

Lista separada por comas que describe las expresiones de C leídas por las instrucciones de `AssemblerTemplate`. Se admite una lista vacía. Véase [Operandos de entrada](#operandos-de-entrada).

<!-- @item Clobbers -->

**`Clobbers`**

Lista separada por comas de registros u otros valores modificados por `AssemblerTemplate`, aparte de los indicados como salidas. Se admite una lista vacía. Véase [Elementos alterados y registros temporales](#elementos-alterados-y-registros-temporales).

<!-- @item GotoLabels -->

**`GotoLabels`**

En la forma `goto` de `asm`, esta parte contiene todas las etiquetas de C a las que puede saltar el código de `AssemblerTemplate`. Véase [Etiquetas de salto](#etiquetas-de-salto).

Las sentencias `asm` no pueden saltar al interior de otras sentencias `asm`, solo a las etiquetas indicadas en `GotoLabels`. Los optimizadores de GCC no conocen otros saltos y no pueden tenerlos en cuenta al optimizar.

<!-- @end table -->

El total de operandos de entrada, salida y salto está limitado a 30.

**Observaciones**

La sentencia `asm` permite incluir instrucciones de ensamblador directamente en código C. Puede servir para mejorar el rendimiento en código sensible a los tiempos de ejecución o para acceder a instrucciones que no están fácilmente disponibles para programas en C.

Al igual que el `asm` básico, el `asm` extendido se puede usar dentro de funciones de C o con ámbito de archivo («nivel superior»). En ese ámbito permite emitir directivas del ensamblador, definir macros de ensamblador invocables en otros puntos del archivo o escribir funciones enteras en ensamblador. Fuera de una función, las sentencias `asm` extendidas no pueden usar calificadores ni especificar elementos alterados. Tampoco pueden usar los modificadores `%`, `+` o `&` en las restricciones, y solo pueden usar restricciones que no permitan ningún registro.

Las funciones declaradas con el atributo `naked` requieren `asm` básico (véase [Atributos comunes](#atributos-comunes)).

Aunque `asm` tiene usos muy variados, conviene entender la sentencia como una serie de instrucciones de bajo nivel que transforma parámetros de entrada en parámetros de salida. Un ejemplo sencillo, aunque no especialmente útil, para i386 sería:

```c
int src = 1;
int dst;   

asm ("mov %1, %0\n\t"
    "add $1, %0"
    : "=r" (dst) 
    : "r" (src));

printf("%d\n", dst);
```

Este código copia `src` en `dst` y suma 1 a `dst`.

<!-- @anchor{Volatile} -->

<!-- @subsubsection Volatile -->

#### Volatile

<!-- @cindex volatile @code{asm} -->

<!-- @cindex @code{asm} volatile -->

Los optimizadores de GCC pueden descartar sentencias `asm` si determinan que no se necesitan sus variables de salida. También pueden sacar el código de un bucle si consideran que siempre devuelve el mismo resultado, es decir, si ninguno de los valores de entrada cambia entre llamadas. El calificador `volatile` desactiva estas optimizaciones. Las sentencias `asm` sin operandos de salida y las sentencias `asm goto` son volátiles implícitamente.

Este código para i386 muestra un caso en el que no se usa ni se necesita `volatile`. Cuando se comprueban aserciones, el código utiliza `asm` para la validación. En caso contrario, ningún código hace referencia a `dwRes`, de modo que los optimizadores pueden descartar la sentencia `asm` y, con ello, prescindir de toda la rutina `DoCheck`. Omitir `volatile` cuando no es necesario permite generar código lo más eficiente posible.

```c
void DoCheck(uint32_t dwSomeValue)
{
   uint32_t dwRes;

   // Assumes dwSomeValue is not zero.
   asm ("bsfl %1,%0"
     : "=r" (dwRes)
     : "r" (dwSomeValue)
     : "cc");

   assert(dwRes > 3);
}
```

En el ejemplo siguiente, los optimizadores pueden reconocer que la entrada (`dwSomeValue`) no cambia en toda la ejecución de la función. Por tanto, pueden sacar el `asm` del bucle para generar código más eficiente. También aquí `volatile` desactiva esa optimización.

```c
void do_print(uint32_t dwSomeValue)
{
   uint32_t dwRes;

   for (uint32_t x=0; x < 5; x++)
   {
      // Assumes dwSomeValue is not zero.
      asm ("bsfl %1,%0"
        : "=r" (dwRes)
        : "r" (dwSomeValue)
        : "cc");

      printf("%u: %u %u\n", x, dwSomeValue, dwRes);
   }
}
```

El siguiente ejemplo presenta un caso que sí requiere `volatile`. Usa la instrucción x86 `rdtsc`, que lee el contador de marcas de tiempo del equipo. Sin `volatile`, los optimizadores podrían suponer que el bloque `asm` devuelve siempre el mismo valor y eliminar la segunda llamada.

```text
uint64_t msr;

asm volatile ( "rdtsc\n\t"    // Returns the time in EDX:EAX.
        "shl $32, %%rdx\n\t"  // Shift the upper bits left.
        "or %%rdx, %0"        // 'Or' in the lower bits.
        : "=a" (msr)
        : 
        : "rdx");

printf("msr: %llx\n", msr);

// Do other work...

// Reprint the timestamp
asm volatile ( "rdtsc\n\t"    // Returns the time in EDX:EAX.
        "shl $32, %%rdx\n\t"  // Shift the upper bits left.
        "or %%rdx, %0"        // 'Or' in the lower bits.
        : "=a" (msr)
        : 
        : "rdx");

printf("msr: %llx\n", msr);
```

Los optimizadores de GCC no tratan este código como el no volátil de los ejemplos anteriores. No lo sacan de los bucles ni lo omiten por considerar que el resultado de una llamada anterior sigue siendo válido.

Incluso las instrucciones `volatile asm` se pueden mover con respecto a otro código, incluso a través de saltos. En muchos objetivos, por ejemplo, un registro del sistema controla el modo de redondeo de las operaciones de coma flotante. No es fiable ajustarlo con `volatile asm` como en el ejemplo siguiente para PowerPC.

```c
asm volatile("mtfsf 255, %0" : : "f" (fpenv));
sum = x + y;
```

<!-- Bloque 0221, extend.texi 11697–11930 -->

El compilador puede adelantar la suma hasta antes de `volatile asm`. Para obtener el comportamiento esperado, añádase al `asm` una dependencia artificial mediante una variable a la que haga referencia el código posterior, por ejemplo:

```c
asm volatile ("mtfsf 255,%1" : "=X" (sum) : "f" (fpenv));
sum = x + y;
```

En ciertas circunstancias, al optimizar GCC puede duplicar código ensamblador o eliminar duplicados. Si el código `asm` define símbolos o etiquetas, esto puede provocar errores inesperados de símbolos duplicados. Puede resultar útil `%=` (véase [Plantilla de ensamblador](#plantilla-de-ensamblador)).

<!-- @anchor{AssemblerTemplate} -->

<!-- @subsubsection Assembler Template -->

#### Plantilla de ensamblador

<!-- @cindex @code{asm} assembler template -->

Una plantilla de ensamblador es una cadena literal que contiene instrucciones de ensamblador. En C++ con `-std=gnu++11` o posterior, también puede ser una expresión constante entre paréntesis (véase [Expresiones constantes en asm](#6114-expresiones-constantes-de-c11-en-lugar-de-literales-de-cadena)).

El compilador sustituye los elementos de la plantilla que hacen referencia a entradas, salidas y etiquetas de salto y envía al ensamblador la cadena resultante. La cadena puede contener cualquier instrucción que reconozca el ensamblador, incluidas las directivas. GCC no analiza las propias instrucciones, no sabe qué significan ni siquiera si son una entrada válida para el ensamblador. Sin embargo, sí cuenta las sentencias (véase [Tamaño de una sentencia asm](#6117-tamaño-de-una-sentencia-asm)).

Se pueden reunir varias instrucciones en una sola cadena `asm` y separarlas con los caracteres usados normalmente en el ensamblador del sistema. Una combinación que funciona en la mayoría de los casos es un salto de línea seguido de un tabulador para avanzar al campo de instrucción (`\n\t`). Algunos ensambladores admiten el punto y coma como separador; téngase en cuenta, no obstante, que en algunos dialectos inicia un comentario.

No se debe esperar que una secuencia de sentencias `asm` siga siendo perfectamente consecutiva tras compilar, ni siquiera si se usa `volatile`. Si determinadas instrucciones deben permanecer juntas en la salida, colóquense en una sola sentencia `asm` con varias instrucciones.

Acceder a datos de un programa en C sin operandos de entrada o de salida, por ejemplo usando símbolos globales directamente desde la plantilla, puede no funcionar como se espera. Del mismo modo, llamar a funciones directamente desde una plantilla requiere conocer en detalle el ensamblador y la ABI del objetivo.

Como GCC no analiza la plantilla, no ve los símbolos a los que hace referencia. Puede descartarlos por falta de referencias, salvo que también se indiquen como operandos de entrada, salida o salto.

**Cadenas de formato especiales**

Además de los elementos que describen los operandos de entrada, salida y salto, los siguientes tienen significado especial en la plantilla:

<!-- @table @samp -->

<!-- @item %% -->

**`%%`**

Emite un solo `%` en el código ensamblador.

<!-- @item %= -->

**`%=`**

Emite un número único para cada instancia de la sentencia `asm` en toda la compilación. Es útil para crear etiquetas locales y hacer referencia a ellas varias veces en una misma plantilla que genera varias instrucciones.

<!-- @item %@{ -->

**`%{`**

<!-- @itemx %| -->

**`%|`**

<!-- @itemx %@} -->

**`%}`**

Emiten, respectivamente, los caracteres `{`, `|` y `}` en el código ensamblador. Sin escape, estos caracteres sirven para indicar alternativas para varios dialectos, como se describe a continuación.

<!-- @end table -->

**Varios dialectos de ensamblador en plantillas `asm`**

GCC admite varios dialectos de ensamblador en objetivos como x86. `-masm` controla el dialecto predeterminado para el ensamblador en línea. La documentación de `-masm` para el objetivo enumera los dialectos admitidos y el que se usa si no se da la opción. Es importante conocerlo: un código ensamblador que compila bien con un dialecto probablemente falle con otro. Véanse las [opciones de x86](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/x86-Options.html).

Si el código debe admitir varios dialectos, por ejemplo en cabeceras públicas que deban funcionar con distintas opciones de compilación, utilícense construcciones de esta forma:

```text
{ dialect0 | dialect1 | dialect2... }
```

La construcción emite `dialect0` al compilar con el dialecto 0, `dialect1` con el dialecto 1, etc. Si hay menos alternativas entre las llaves que dialectos admitidos por el compilador, la construcción no emite nada para los que no tienen alternativa.

Por ejemplo, si un compilador x86 admite dos dialectos (`att` e `intel`), una plantilla como la siguiente:

```text
"bt{l %[Offset],%[Base] | %[Base],%[Offset]}; jc %l2"
```

<!-- @noindent -->

equivale a una de estas dos:

```text
"btl %[Offset],%[Base] ; jc %l2"   /* att dialect */
"bt %[Base],%[Offset]; jc %l2"     /* intel dialect */
```

Con el mismo compilador, este código:

```text
"xchg{l}\t{%%}ebx, %1"
```

<!-- @noindent -->

corresponde a una de estas dos formas:

```text
"xchgl\t%%ebx, %1"                 /* att dialect */
"xchg\tebx, %1"                    /* intel dialect */
```

No se pueden anidar alternativas de dialecto.

<!-- @anchor{OutputOperands} -->

<!-- @subsubsection Output Operands -->

#### Operandos de salida

<!-- @cindex @code{asm} output operands -->

Una sentencia `asm` tiene cero o más operandos de salida que indican los nombres de las variables de C modificadas por el código ensamblador.

En este ejemplo para i386, `old` (designado como `%0` en la plantilla) y `*Base` (`%1`) son salidas, y `Offset` (`%2`) es una entrada:

```text
bool old;

__asm__ ("btsl %2,%1\n\t" // Turn on zero-based bit #Offset in Base.
         "sbb %0,%0"      // Use the CF to calculate old.
   : "=r" (old), "+rm" (*Base)
   : "Ir" (Offset)
   : "cc");

return old;
```

Los operandos se separan por comas. Cada uno tiene este formato:

```text
[ [asmSymbolicName] ] constraint (cvariablename)
```

<!-- @table @var -->

<!-- @item asmSymbolicName -->

**`asmSymbolicName`**

Especifica un nombre simbólico opcional para el operando. Los corchetes literales `[]` en torno a `asmSymbolicName` son obligatorios tanto en la especificación del operando como al referirse a él dentro de la plantilla, por ejemplo `%[Value]`. El ámbito del nombre es la sentencia `asm` que lo define. Se acepta cualquier identificador válido de C, incluso un nombre ya definido en el código circundante. Dos operandos de una misma sentencia `asm` no pueden usar el mismo nombre simbólico.

Si no se usa `asmSymbolicName`, en la plantilla se indica la posición del operando en la lista, numerada desde cero. Por ejemplo, si hay tres operandos de salida, `%0` identifica el primero, `%1` el segundo y `%2` el tercero.

<!-- @item constraint -->

**`constraint`**

Cadena constante que especifica restricciones para la ubicación del operando; véase [Restricciones](#6113-restricciones-de-los-operandos-de-asm). En C++ con `-std=gnu++11` o posterior, también puede ser una expresión constante entre paréntesis (véase [Expresiones constantes en asm](#6114-expresiones-constantes-de-c11-en-lugar-de-literales-de-cadena)).

Las restricciones de salida deben empezar por `=` (una variable sobrescribe un valor existente) o por `+` (lectura y escritura). Con `=` no debe suponerse que la ubicación contiene el valor anterior al entrar en `asm`, salvo si el operando está vinculado a una entrada; véase [Operandos de entrada](#operandos-de-entrada).

Tras el prefijo debe haber una o más [restricciones](#6113-restricciones-de-los-operandos-de-asm) que indiquen dónde reside el valor. Entre las habituales están `r` para un registro y `m` para memoria. Si se indica más de una ubicación posible, por ejemplo `"=rm"`, el compilador elige la más eficiente en ese contexto. Ofrecer tantas alternativas como permita la sentencia `asm` deja margen para que los optimizadores generen el mejor código posible. Si se necesita un registro concreto pero las restricciones de la máquina no permiten elegirlo, una [variable local de registro](#61162-especificación-de-registros-para-variables-locales) puede ser una solución.

<!-- @item cvariablename -->

**`cvariablename`**

Especifica una expresión de C que sea un valor de la izquierda (lvalue) y reciba el resultado, normalmente un nombre de variable. Los paréntesis que la rodean son obligatorios.

<!-- @end table -->

Al elegir los registros para representar los operandos de salida, el compilador no usa los declarados como alterados; véase [Elementos alterados y registros temporales](#elementos-alterados-y-registros-temporales).

Las expresiones de los operandos de salida deben ser valores de la izquierda (lvalues). El compilador no puede comprobar si el tipo de dato de cada operando es adecuado para la instrucción. Si una expresión de salida no tiene dirección propia, como en un campo de bits, la restricción debe admitir un registro. En ese caso, GCC usa el registro como salida de `asm` y luego guarda su contenido en el operando de salida.

Un operando que use el modificador de restricción `+` cuenta como dos, entrada y salida, para el máximo de 30 operandos por sentencia `asm`.

Utilícese el [modificador de restricción](#61133-caracteres-modificadores-de-restricciones) `&` en todos los operandos de salida que no deban solaparse con una entrada. De lo contrario, GCC podría asignar la salida al mismo registro que una entrada no vinculada, suponiendo que el ensamblador consume las entradas antes de producir las salidas. Esa suposición puede ser falsa si el código contiene varias instrucciones.

<!-- Bloque 0222, extend.texi 11931–12222 -->

El mismo problema puede darse si una salida (`a`) admite una restricción de registro y otra (`b`) admite una de memoria. El código que genera GCC para acceder a la dirección de memoria de `b` puede usar registros que `a` también podría utilizar, y GCC considera esos registros entradas del `asm`. Como antes, supone que dichos registros se consumen antes de escribir ninguna salida. El comportamiento puede ser incorrecto si `asm` escribe en `a` antes de usar `b`. Combinar el modificador `&` con la restricción de registro de `a` garantiza que modificar `a` no cambie la dirección referida por `b`. De lo contrario, la ubicación de `b` queda indefinida si se modifica `a` antes de usar `b`.

`asm` admite modificadores de operandos, por ejemplo `%k2` en lugar de `%2`. Los [modificadores genéricos](#modificadores-genéricos-de-operandos) están disponibles en todos los objetivos. Otros dependen del hardware; véase, por ejemplo, la [lista de modificadores de x86](#modificadores-de-operandos-de-x86).

Si el código C posterior a `asm` no usa ninguno de los operandos de salida, utilícese `volatile` para evitar que los optimizadores descarten esa sentencia por innecesaria; véase [Volatile](#volatile).

Este código no usa el `asmSymbolicName` opcional. Por ello, identifica el primer operando de salida como `%0` (si hubiera un segundo, sería `%1`, y así sucesivamente). El número del primer operando de entrada es el que sigue al de la última salida. En este ejemplo para i386, `Mask` se designa como `%1`:

```text
uint32_t Mask = 1234;
uint32_t Index;

  asm ("bsfl %1, %0"
     : "=r" (Index)
     : "r" (Mask)
     : "cc");
```

El código sobrescribe la variable `Index` (`=`) y coloca el valor en un registro (`r`). Utilizar la restricción genérica `r` en lugar de la que designa un registro concreto permite al compilador elegir el registro y puede dar lugar a código más eficiente. Puede que esto no sea posible si una instrucción exige un registro específico.

El siguiente ejemplo para i386 usa la sintaxis `asmSymbolicName`. Produce el mismo resultado, pero puede ser más legible o más fácil de mantener, ya que añadir o quitar operandos no obliga a renumerarlos. Los nombres `aIndex` y `aMask` solo se usan para destacar dónde se emplea cada nombre; también se pueden reutilizar `Index` y `Mask`.

```text
uint32_t Mask = 1234;
uint32_t Index;

  asm ("bsfl %[aMask], %[aIndex]"
     : [aIndex] "=r" (Index)
     : [aMask] "r" (Mask)
     : "cc");
```

Más ejemplos de operandos de salida:

```text
uint32_t c = 1;
uint32_t d;
uint32_t *e = &c;

asm ("mov %[e], %[d]"
   : [d] "=rm" (d)
   : [e] "rm" (*e));
```

Aquí `d` puede residir en un registro o en memoria. Como el compilador podría tener ya en un registro el valor actual de la ubicación `uint32_t` a la que apunta `e`, indicar ambas restricciones le permite elegir la mejor ubicación para `d`.

<!-- @anchor{FlagOutputOperands} -->

<!-- @subsubsection Flag Output Operands -->

#### Operandos de salida de indicadores

<!-- @cindex @code{asm} flag output operands -->

Algunos objetivos tienen un registro especial que contiene los indicadores del resultado de una operación o de una comparación. Normalmente el `asm` no modifica su contenido, o bien se considera que la sentencia `asm` lo altera.

En ciertos objetivos existe una forma especial de operando de salida que permite devolver condiciones del registro de indicadores como salidas del `asm`. Las condiciones admitidas dependen del objetivo, pero, por regla general, la variable de salida debe ser un escalar entero y el valor es booleano. En los objetivos que lo admiten se define el símbolo de preprocesador `__GCC_ASM_FLAG_OUTPUTS__`.

Por la naturaleza especial de los operandos de salida de indicadores, sus restricciones no pueden incluir alternativas.

Normalmente, el objetivo solo tiene un registro de indicadores, por lo que este es un operando implícito de muchas instrucciones. En ese caso no se debe hacer referencia al operando desde la plantilla mediante `%0`, etc., ya que no hay texto correspondiente en ensamblador.

<!-- @table @asis -->

<!-- @item ARM -->

**`ARM`**

<!-- @itemx AArch64 -->

**`AArch64`**

En la familia ARM, las restricciones de salida de indicadores tienen la forma `=@cccond`, donde `cond` es una condición estándar definida para `ConditionHolds` en el manual de referencia de la arquitectura ARM (ARM ARM).

<!-- @table @code -->

<!-- @item eq -->

**`eq`**

Indicador Z activado, o igual.

<!-- @item ne -->

**`ne`**

Indicador Z desactivado, o distinto.

<!-- @item cs -->

**`cs`**

<!-- @itemx hs -->

**`hs`**

Indicador C activado, o mayor o igual sin signo.

<!-- @item cc -->

**`cc`**

<!-- @itemx lo -->

**`lo`**

Indicador C desactivado, o menor sin signo.

<!-- @item mi -->

**`mi`**

Indicador N activado, o «menos».

<!-- @item pl -->

**`pl`**

Indicador N desactivado, o «más».

<!-- @item vs -->

**`vs`**

Indicador V activado, o desbordamiento con signo.

<!-- @item vc -->

**`vc`**

Indicador V desactivado.

<!-- @item hi -->

**`hi`**

Mayor sin signo.

<!-- @item ls -->

**`ls`**

Menor o igual sin signo.

<!-- @item ge -->

**`ge`**

Mayor o igual con signo.

<!-- @item lt -->

**`lt`**

Menor con signo.

<!-- @item gt -->

**`gt`**

Mayor con signo.

<!-- @item le -->

**`le`**

Menor o igual con signo.

<!-- @end table -->

No se admiten restricciones de salida de indicadores en modo thumb1.

<!-- @item x86 family -->

**Familia x86**

En la familia x86, las restricciones de salida de indicadores tienen la forma `=@cccond`, donde `cond` es una condición estándar definida en el manual de la ISA para `jcc` o `setcc`.

<!-- @table @code -->

<!-- @item a -->

**`a`**

«Por encima», o mayor sin signo.

<!-- @item ae -->

**`ae`**

«Por encima o igual», o mayor o igual sin signo.

<!-- @item b -->

**`b`**

«Por debajo», o menor sin signo.

<!-- @item be -->

**`be`**

«Por debajo o igual», o menor o igual sin signo.

<!-- @item c -->

**`c`**

Indicador de acarreo activado.

<!-- @item e -->

**`e`**

<!-- @itemx z -->

**`z`**

«Igual», o indicador de cero activado.

<!-- @item g -->

**`g`**

Mayor con signo.

<!-- @item ge -->

**`ge`**

Mayor o igual con signo.

<!-- @item l -->

**`l`**

Menor con signo.

<!-- @item le -->

**`le`**

Menor o igual con signo.

<!-- @item o -->

**`o`**

Indicador de desbordamiento activado.

<!-- @item p -->

**`p`**

Indicador de paridad activado.

<!-- @item s -->

**`s`**

Indicador de signo activado.

<!-- @item na -->

**`na`**

<!-- @itemx nae -->

**`nae`**

<!-- @itemx nb -->

**`nb`**

<!-- @itemx nbe -->

**`nbe`**

<!-- @itemx nc -->

**`nc`**

<!-- @itemx ne -->

**`ne`**

<!-- @itemx ng -->

**`ng`**

<!-- @itemx nge -->

**`nge`**

<!-- @itemx nl -->

**`nl`**

<!-- @itemx nle -->

**`nle`**

<!-- @itemx no -->

**`no`**

<!-- @itemx np -->

**`np`**

<!-- @itemx ns -->

**`ns`**

<!-- @itemx nz -->

**`nz`**

«No `flag`», o las versiones invertidas de las condiciones anteriores.

<!-- @end table -->

<!-- @item s390 -->

**`s390`**

Para s390, la restricción de salida de indicadores es `=@cc`. Solo se permite una restricción de ese tipo. El resultado debe almacenarse en una variable de tipo `int`.

<!-- @end table -->

<!-- @anchor{InputOperands} -->

<!-- @subsubsection Input Operands -->

#### Operandos de entrada

<!-- @cindex @code{asm} input operands -->

<!-- @cindex @code{asm} expressions -->

Los operandos de entrada ponen los valores de variables y expresiones de C a disposición del código ensamblador.

Los operandos se separan por comas. Cada uno tiene este formato:

```text
[ [asmSymbolicName] ] constraint (cexpression)
```

<!-- @table @var -->

<!-- @item asmSymbolicName -->

**`asmSymbolicName`**

Especifica un nombre simbólico opcional para el operando. Los corchetes literales `[]` en torno a `asmSymbolicName` son obligatorios tanto en la especificación del operando como al referirse a él dentro de la plantilla, por ejemplo `%[Value]`. El ámbito del nombre es la sentencia `asm` que lo define. Se acepta cualquier identificador válido de C, incluso un nombre ya definido en el código circundante. Dos operandos de la misma sentencia `asm` no pueden usar el mismo nombre simbólico.

Si no se usa `asmSymbolicName`, en la plantilla se indica la posición del operando en la lista, numerada desde cero. Por ejemplo, si hay dos salidas y tres entradas, `%2` identifica la primera entrada, `%3` la segunda y `%4` la tercera.

<!-- @item constraint -->

**`constraint`**

Cadena constante que especifica restricciones para la ubicación del operando; véase [Restricciones](#6113-restricciones-de-los-operandos-de-asm). En C++ con `-std=gnu++11` o posterior, también puede ser una expresión constante entre paréntesis (véase [Expresiones constantes en asm](#6114-expresiones-constantes-de-c11-en-lugar-de-literales-de-cadena)).

Las cadenas de restricciones de entrada no pueden comenzar con `=` ni `+`. Si se indica más de una ubicación posible, por ejemplo `"irm"`, el compilador elige la más eficiente en ese contexto. Cuando se necesita un registro concreto pero las restricciones de la máquina no permiten elegirlo, una [variable local de registro](#61162-especificación-de-registros-para-variables-locales) puede ser una solución.

Las restricciones de entrada también pueden ser dígitos, por ejemplo `"0"`. Eso indica que la entrada debe ocupar la misma ubicación que la salida con ese índice, numerado desde cero. Si se utiliza `asmSymbolicName` para los operandos de salida, en lugar de dígitos se pueden usar estos nombres entre corchetes (`[]`).

<!-- @item cexpression -->

**`cexpression`**

Es la variable o expresión de C pasada como entrada a la sentencia `asm`. Los paréntesis que la rodean son obligatorios.

<!-- @end table -->

Al elegir los registros para representar los operandos de entrada, el compilador no usa los declarados como alterados; véase [Elementos alterados y registros temporales](#elementos-alterados-y-registros-temporales).

Si hay operandos de entrada pero no de salida, se ponen dos signos de dos puntos consecutivos donde irían las salidas:

```c
__asm__ ("some instructions"
   : /* No outputs. */
   : "r" (Offset / 8));
```

**Advertencia:** no se debe modificar el contenido de operandos que sean solo de entrada, salvo los vinculados a una salida. El compilador supone que al salir de la sentencia `asm` contienen los mismos valores que antes de ejecutarla. No se pueden usar elementos alterados para comunicar al compilador que los valores de estas entradas cambian. Una solución habitual es vincular la entrada que cambia a una variable de salida que no se usa. No obstante, si el código posterior a `asm` no usa ninguno de los operandos de salida, los optimizadores de GCC pueden descartar la sentencia por innecesaria; véase [Volatile](#volatile).

<!-- Bloque 0223, extend.texi 12223–12437 -->

`asm` admite modificadores de operandos, por ejemplo `%k2` en lugar de `%2`. Los [modificadores genéricos](#modificadores-genéricos-de-operandos) están disponibles en todos los objetivos. Otros dependen del hardware; véase, por ejemplo, la [lista de modificadores de x86](#modificadores-de-operandos-de-x86).

En este ejemplo con la instrucción ficticia `combine`, la restricción `"0"` del operando de entrada 1 indica que debe ocupar la misma ubicación que el operando de salida 0. Solo se pueden usar números en las restricciones de entrada, y cada número ha de señalar un operando de salida. Solo un número o el nombre simbólico de ensamblador en la restricción garantiza que ambos operandos ocupen la misma ubicación. El mero hecho de que `foo` sea el valor de ambos no garantiza que estén en el mismo sitio en el ensamblador generado.

```c
asm ("combine %2, %0" 
   : "=r" (foo) 
   : "0" (foo), "g" (bar));
```

Ejemplo con nombres simbólicos:

```c
asm ("cmoveq %1, %2, %[result]" 
   : [result] "=r"(result) 
   : "r" (test), "r" (new), "[result]" (old));
```

<!-- @anchor{Clobbers and Scratch Registers} -->

<!-- @subsubsection Clobbers and Scratch Registers -->

#### Elementos alterados y registros temporales

<!-- @cindex @code{asm} clobbers -->

<!-- @cindex @code{asm} scratch registers -->

El compilador conoce los cambios en los operandos de salida, pero el código `asm` en línea puede modificar más elementos. Por ejemplo, los cálculos pueden requerir registros adicionales, o el procesador puede sobrescribir un registro como efecto secundario de una instrucción. Para comunicar esos cambios al compilador, enumérense en la lista de elementos alterados (clobbers). Sus elementos son nombres de registros o las entradas especiales que se describen a continuación. Cada elemento es una cadena constante entre comillas dobles y se separa de los demás por comas. En C++ con `-std=gnu++11` o posterior, también se puede usar una expresión constante entre paréntesis (véase [Expresiones constantes en asm](#6114-expresiones-constantes-de-c11-en-lugar-de-literales-de-cadena)).

La lista de elementos alterados no puede solaparse con ningún operando de entrada o de salida. Por ejemplo, un operando no puede indicar una clase de registros que tenga un solo miembro si ese registro figura en la lista. Las [variables ligadas a registros explícitos](#6116-variables-en-registros-específicos) y usadas como entradas o salidas de `asm` tampoco pueden solaparse, ni en parte, con la lista de elementos alterados. En particular, no se puede indicar que se modifica un operando de entrada sin indicarlo también como salida.

Al elegir los registros que representan los operandos de entrada y salida, el compilador no usa los que se declaran como alterados. Esos registros quedan disponibles para cualquier uso en el código ensamblador.

La lista tampoco debe incluir el registro del puntero de pila. El compilador requiere que el puntero de pila tenga el mismo valor antes y después de la sentencia `asm`. Versiones anteriores de GCC no aplicaban esta regla y permitían incluirlo, con una semántica poco clara. Ese uso está obsoleto y en futuras versiones de GCC puede convertirse en error.

Ejemplo realista para VAX que muestra el uso de registros declarados como alterados:

```c
asm volatile ("movc3 %0, %1, %2"
                   : /* No outputs. */
                   : "g" (from), "g" (to), "g" (count)
                   : "r0", "r1", "r2", "r3", "r4", "r5", "memory");
```

También hay tres entradas especiales para la lista de elementos alterados:

<!-- @table @code -->

<!-- @item "cc" -->

**`"cc"`**

`"cc"` indica que el código ensamblador modifica el registro de indicadores. En algunas máquinas, GCC representa los códigos de condición mediante un registro de hardware concreto y `"cc"` le da nombre. En otras máquinas, los códigos de condición se gestionan de otro modo y especificar `"cc"` no tiene efecto. Se admite en cualquier objetivo.

<!-- @item "memory" -->

**`"memory"`**

`"memory"` indica al compilador que el código ensamblador lee o escribe memoria aparte de la que figura en los operandos de entrada y salida, por ejemplo memoria apuntada por un parámetro de entrada. Para garantizar que la memoria contenga los valores correctos, GCC puede tener que volcar a memoria valores de registros concretos antes de ejecutar `asm`. Tampoco supone que los valores leídos de memoria antes del `asm` sigan siendo los mismos después de este: vuelve a cargarlos cuando hace falta. Por tanto, `"memory"` actúa como barrera de memoria de lectura y escritura para el compilador.

Esta entrada no impide que el **procesador** realice lecturas especulativas más allá de la sentencia `asm`. Para impedirlas se necesitan instrucciones de barrera específicas del procesador.

<!-- @item "redzone" -->

**`"redzone"`**

`"redzone"` indica al compilador que el ensamblador puede escribir en la zona roja de la pila, el área situada debajo del puntero de pila. En algunas arquitecturas y convenciones de llamada se garantiza que los manejadores de señales, las interrupciones y las excepciones no la modifican, de modo que el compilador puede guardar allí valores temporales en funciones hoja. En objetivos sin zona roja se ignora. Debe usarse, por ejemplo, si el código contiene llamadas o apila algún valor sin proteger antes la zona roja restando su tamaño del puntero de pila y restaurándolo después.

<!-- @end table -->

Volcar registros en memoria afecta al rendimiento y puede ser un problema en código sensible a los tiempos de ejecución. Como ilustran los ejemplos siguientes, se puede dar a GCC información más precisa para evitarlo. Como mínimo, las reglas de alias permiten a GCC saber qué valores no necesita volcar a memoria.

La siguiente instrucción ficticia de suma de cuadrados recibe dos punteros a valores de coma flotante en memoria y devuelve un resultado en un registro de coma flotante. `x` e `y` aparecen dos veces cada uno entre los parámetros de `asm`: una para especificar la memoria a la que se accede y otra para especificar el registro base que usa `asm`. En general no se desperdicia ningún registro, pues GCC puede usar el mismo para ambos fines. No debe suponerse que `%1` y `%3` para `x` designan lo mismo dentro de este `asm`. De hecho, `%3` bien podría no ser un registro, sino una referencia simbólica en memoria al objeto apuntado por `x`.

```c
asm ("sumsq %0, %1, %2"
     : "+f" (result)
     : "r" (x), "r" (y), "m" (*x), "m" (*y));
```

Esta instrucción ficticia representa `*z++ = *x++ * *y++`. Los registros de los punteros `x`, `y` y `z` deben declararse como entradas y salidas porque el `asm` los modifica.

```c
asm ("vecmul %0, %1, %2"
     : "+r" (z), "+r" (x), "+r" (y), "=m" (*z)
     : "m" (*x), "m" (*y));
```

Ejemplo x86 con un operando en memoria que contiene una cadena de longitud desconocida:

```c
asm("repne scasb"
    : "=c" (count), "+D" (p)
    : "m" (*(const char (*)[]) p), "0" (-1), "a" (0));
```

Si se sabe que el código solo leerá un array de diez bytes, se puede usar una entrada de memoria como `"m" (*(const char (*)[10]) p)`.

Ejemplo en ensamblador para PowerPC que multiplica un vector por un escalar, con registros vectoriales y códigos de condición declarados como alterados, así como registros de desplazamiento inicializados que `asm` no modifica.

```c
void
dscal (size_t n, double *x, double alpha)
{
  asm ("/* lots of asm here */"
       : "+m" (*(double (*)[n]) x), "+&r" (n), "+b" (x)
       : "d" (alpha), "b" (32), "b" (48), "b" (64),
         "b" (80), "b" (96), "b" (112)
       : "cr0",
         "vs32","vs33","vs34","vs35","vs36","vs37","vs38","vs39",
         "vs40","vs41","vs42","vs43","vs44","vs45","vs46","vs47");
}
```

En lugar de reservar registros concretos como alterados para obtener registros temporales para `asm`, se puede definir una variable y convertirla en una salida de escritura temprana (early-clobber), como `a2` y `a3` en el ejemplo siguiente. Esto da más libertad al asignador de registros del compilador. También se puede definir una variable de salida vinculada a una entrada, como `a0` y `a1`, vinculadas respectivamente a `ap` y `lda`. Con salidas vinculadas, el `asm` no puede usar el valor de entrada después de modificar el registro de salida, porque ambos son el mismo registro. Además, si falta el modificador de escritura temprana, GCC podría asignar ese mismo registro a otra entrada si logra demostrar que ambas tienen el mismo valor al entrar en `asm`. Por eso `a1` tiene el modificador: podría saberse que su entrada vinculada `lda` vale 16 y, sin el modificador, compartir registro con `%11`. En cambio, `ap` no puede coincidir con ninguna otra entrada; por tanto, con `a0` el modificador no se necesita ni conviene: haría que GCC asignara un registro separado a la entrada `"m" (*(const double (*)[]) ap)`. Vincular una entrada con una salida permite disponer de un registro temporal inicializado que `asm` modifica. Si no está vinculada, GCC supone que la entrada no cambia; por ejemplo, `"b" (16)`, más abajo, fija `%11` a 16, y GCC podría volver a usar ese registro si necesita el valor 16 en el código posterior. Incluso se puede usar una salida `asm` normal como temporal si todas las entradas que podrían compartir su registro se consumen antes de utilizarlo como temporal. Los registros VSX que la sentencia `asm` declaró como alterados podrían haberse tratado de ese modo, si no fuera por el límite de GCC al número de parámetros de `asm`.

<!-- Bloque 0224, extend.texi 12438–12761 -->

```c
static void
dgemv_kernel_4x4 (long n, const double *ap, long lda,
                  const double *x, double *y, double alpha)
{
  double *a0;
  double *a1;
  double *a2;
  double *a3;

  __asm__
    (
     /* lots of asm here */
     "#n=%1 ap=%8=%12 lda=%13 x=%7=%10 y=%0=%2 alpha=%9 o16=%11\n"
     "#a0=%3 a1=%4 a2=%5 a3=%6"
     :
       "+m" (*(double (*)[n]) y),
       "+&r" (n),	// 1
       "+b" (y),	// 2
       "=b" (a0),	// 3
       "=&b" (a1),	// 4
       "=&b" (a2),	// 5
       "=&b" (a3)	// 6
     :
       "m" (*(const double (*)[n]) x),
       "m" (*(const double (*)[]) ap),
       "d" (alpha),	// 9
       "r" (x),		// 10
       "b" (16),	// 11
       "3" (ap),	// 12
       "4" (lda)	// 13
     :
       "cr0",
       "vs32","vs33","vs34","vs35","vs36","vs37",
       "vs40","vs41","vs42","vs43","vs44","vs45","vs46","vs47"
     );
}
```

<!-- @anchor{GotoLabels} -->

<!-- @subsubsection Goto Labels -->

#### Etiquetas de salto

<!-- @cindex @code{asm} goto labels -->

`asm goto` permite que el código ensamblador salte a una o más etiquetas de C. La parte `GotoLabels` enumera, separadas por comas, todas las etiquetas de C a las que puede saltar. GCC supone que, al salir de `asm`, la ejecución continúa en la sentencia siguiente. Si no es así, considérese usar la función intrínseca `__builtin_unreachable` después de `asm`. Los atributos de etiqueta `hot` y `cold` pueden mejorar la optimización de `asm goto` (véase [Atributos comunes](#atributos-comunes)).

Si el ensamblador modifica algún valor, utilícese `"memory"` en la lista de elementos alterados para que los optimizadores vuelquen a memoria los valores de los registros y los vuelvan a cargar después de `asm` si es necesario.

Las sentencias `asm goto` son siempre volátiles implícitamente.

Téngase cuidado si `asm goto` solo asigna operandos de salida en algunas rutas del flujo de control. Si una salida no se asigna ni se usa en una ruta dada, no hay problema. De lo contrario, úsese el modificador de restricción `+` para indicar que el operando es de entrada y salida. Así se obtienen los valores correctos en todas las rutas posibles que salen de `asm goto`.

Para referirse a una etiqueta en la plantilla, escríbase `%l` (ele minúscula) seguido de su posición en `GotoLabels`, numerada desde cero, más el número de operandos de entrada y salida. Una salida con el modificador `+` cuenta como dos operandos, pues se considera a la vez entrada y salida. Si, por ejemplo, `asm` tiene tres entradas, una salida con `+` y otra con `=`, y hace referencia a dos etiquetas, la primera se escribe `%l6` y la segunda `%l7`.

Como alternativa, se puede escribir entre corchetes el nombre de la propia etiqueta de C. Por ejemplo, para la etiqueta `carry` se puede usar `%l[carry]`. La etiqueta debe seguir figurando en `GotoLabels`. Es preferible usar referencias por nombre, ya que así no hay que contar los operandos ni tratar de manera especial las salidas con `+`.

Ejemplo de `asm goto` para i386:

```c
asm goto (
    "btl %1, %0\n\t"
    "jc %l2"
    : /* No outputs. */
    : "r" (p1), "r" (p2) 
    : "cc" 
    : carry);

return 0;

carry:
return 1;
```

El siguiente ejemplo muestra un `asm goto` que declara la memoria como alterada:

```c
int frob(int x)
{
  int y;
  asm goto ("frob %%r5, %1; jc %l[error]; mov (%2), %%r5"
            : /* No outputs. */
            : "r"(x), "r"(&y)
            : "r5", "memory" 
            : error);
  return y;
error:
  return -1;
}
```

Este ejemplo usa un operando de salida:

```c
int foo(int count)
{
  asm goto ("dec %0; jb %l[stop]"
            : "+r" (count)
            :
            :
            : stop);
  return count;
stop:
  return 0;
}
```

El siguiente ejemplo artificial asigna una salida solo en una de las rutas dentro de `asm goto`. Usar `=` en vez de `+` sería incorrecto porque `factor` se usa en todas las rutas que salen de `asm goto`.

```c
int foo(int inp)
{
  int factor = 0;
  asm goto ("cmp %1, 10; jb %l[lab]; mov 2, %0"
            : "+r" (factor)
            : "r" (inp)
            :
            : lab);
lab:
  return inp * factor; /* return 2 * inp or 0 if inp < 10 */
}
```

<!-- @anchor{GenericOperandmodifiers} -->

<!-- @subsubsection Generic Operand Modifiers -->

#### Modificadores genéricos de operandos

<!-- @noindent -->

En la tabla siguiente se indican los modificadores que admiten todos los objetivos y sus efectos:

| Modificador | Descripción | Ejemplo |
| --- | --- | --- |
| `c` | Exige un operando constante y emite la expresión constante sin signos de puntuación. | `%c0` |
| `cc` | Como `%c`, pero hace un esfuerzo adicional para emitir el valor sin signos de puntuación. Por ejemplo, `%c` puede no emitir direcciones constantes en código independiente de la posición en algunas arquitecturas. | `%cc0` |
| `n` | Como `%c`, pero cambia el signo de la constante antes de emitirla. | `%n0` |
| `a` | Sustituye el operando por una referencia a memoria y lo usa como dirección. Puede servir para emitir instrucciones de carga de direcciones: la sintaxis del ensamblador suele exigir que el operando se escriba como una referencia a memoria. | `%a0` |
| `l` | Emite el nombre de la etiqueta sin signos de puntuación. | `%l0` |

<!-- @anchor{aarch64Operandmodifiers} -->

<!-- @subsubsection AArch64 Operand Modifiers -->

#### Modificadores de operandos de AArch64

En la tabla siguiente se indican los modificadores que admite AArch64 y sus efectos:

| Modificador | Descripción |
| --- | --- |
| `w` | Emite el nombre de un registro de propósito general de 32 bits o, si el operando es la constante cero, el registro cero de 32 bits (`wzr`). |
| `x` | Emite el nombre de un registro de propósito general de 64 bits o, si el operando es la constante cero, el registro cero de 64 bits (`xzr`). |
| `b` | Emite el nombre de un registro de coma flotante o SIMD con el prefijo `b` (byte, 8 bits). |
| `h` | Emite el nombre de un registro de coma flotante o SIMD con el prefijo `h` (media palabra, 16 bits). |
| `s` | Emite el nombre de un registro de coma flotante o SIMD con el prefijo `s` (palabra simple, 32 bits). |
| `d` | Emite el nombre de un registro de coma flotante o SIMD con el prefijo `d` (palabra doble, 64 bits). |
| `q` | Emite el nombre de un registro de coma flotante o SIMD con el prefijo `q` (palabra cuádruple, 128 bits). |
| `Z` | Emite el nombre de un registro de coma flotante o SIMD como registro SVE, con el prefijo `z`. No cambia los operandos que ya son registros SVE. |

<!-- @anchor{x86Operandmodifiers} -->

<!-- @subsubsection x86 Operand Modifiers -->

#### Modificadores de operandos de x86

En la plantilla de una sentencia `asm` extendida, las referencias a operandos de entrada, salida y salto pueden incluir modificadores para cambiar el formato de los operandos en el código enviado al ensamblador. Por ejemplo, el siguiente código usa `h` y `b` para x86:

```c
uint16_t  num;
asm volatile ("xchg %h0, %b0" : "+a" (num) );
```

<!-- @noindent -->

Estos modificadores generan el código ensamblador siguiente:

```asm
xchg %ah, %al
```

El resto de la explicación utiliza este código como ejemplo:

```c
int main()
{
   int iInt = 1;

top:

   asm volatile goto ("some assembler instructions here"
   : /* No outputs. */
   : "q" (iInt), "X" (sizeof(unsigned char) + 1), "i" (42)
   : /* No clobbers. */
   : top);
}
```

Sin modificadores, los operandos se emitirían así en los dialectos `att` e `intel` del ensamblador:

| Operando | `att` | `intel` |
| --- | --- | --- |
| `%0` | `%eax` | `eax` |
| `%1` | `$2` | `2` |
| `%3` | `$.L3` | `OFFSET FLAT:.L3` |

La tabla siguiente enumera los modificadores admitidos y sus efectos:

| Modificador | Descripción | Operando | `att` | `intel` |
| --- | --- | --- | --- | --- |
| `A` | Emite una referencia absoluta a memoria. | `%A0` | `*%rax` | `rax` |
| `b` | Emite el nombre del registro en modo `QImode`. | `%b0` | `%al` | `al` |
| `c` | Exige un operando constante y emite la expresión constante sin signos de puntuación. | `%c1` | `2` | `2` |
| `E` | En un objetivo de 64 bits, emite la dirección en modo entero doble (`DImode`, 8 bytes). De lo contrario el modo no está especificado (`VOIDmode`). | `%E1` | `%(rax)` | `[rax]` |
| `h` | Emite el nombre en modo `QImode` del registro alto. | `%h0` | `%ah` | `ah` |
| `H` | Suma 8 bytes a una referencia a memoria cuya dirección admite desplazamiento. Es útil para acceder a los 8 bytes altos de valores SSE. Si la referencia es `(%rax)`, genera los resultados que se muestran en la tabla. | `%H0` | `8(%rax)` | `8[rax]` |
| `k` | Emite el nombre del registro en modo `SImode`. | `%k0` | `%eax` | `eax` |
| `l` | Emite el nombre de la etiqueta sin signos de puntuación. | `%l3` | `.L3` | `.L3` |
| `p` | Emite el nombre del símbolo tal cual, sin prefijos propios de la sintaxis. | `%p2` | `42` | `42` |
| `P` | En funciones, emite el sufijo PLT y genera código independiente de la posición (PIC). Por ejemplo, para `foo()` emite `foo@PLT` en vez de `foo`. En una constante, elimina los prefijos propios de la sintaxis y emite la constante sin adornos; véase `p`. |  |  |  |
| `q` | Emite el nombre del registro en modo `DImode`. | `%q0` | `%rax` | `rax` |
| `w` | Emite el nombre del registro en modo `HImode`. | `%w0` | `%ax` | `ax` |
| `z` | Emite el sufijo del código de operación según el tamaño del operando entero actual: `b`, `w`, `l` o `q`. | `%z0` | `l` |  |

<!-- Bloque 0225, extend.texi 12762–13003 -->

`V` es un modificador especial que emite el nombre del registro entero completo sin el prefijo `%`.

<!-- @anchor{x86floatingpointasmoperands} -->

<!-- @subsubsection x86 Floating-Point @code{asm} Operands -->

#### Operandos de coma flotante de `asm` en x86

En los objetivos x86 hay varias reglas para los operandos de `asm` que usan registros organizados en pila. Las reglas solo se aplican a esos operandos:

<!-- @enumerate -->

1. Dado un conjunto de registros de entrada cuyos valores dejan de estar vivos en `asm`, es necesario saber cuáles extrae implícitamente de la pila el `asm` y cuáles debe extraer GCC explícitamente.

   Un registro de entrada que `asm` extrae implícitamente se debe declarar como alterado, salvo que una restricción lo vincule a un operando de salida.

2. Para cada registro de entrada que `asm` extraiga implícitamente, es preciso saber cómo ajustar la pila para compensar la extracción. Si alguna entrada que no se extrae está más cerca de la cima que el registro extraído implícitamente, no se puede saber cómo queda la pila, pues no está claro cómo se desplaza el resto.

   Todos los registros de entrada que se extraen implícitamente deben estar más cerca de la cima de la pila de registros que cualquiera que no se extraiga implícitamente.

   Si una entrada deja de estar viva en `asm`, el compilador podría usar el registro de entrada durante la recarga de una salida. Considérese este ejemplo:

   ```c
   asm ("foo" : "=t" (a) : "f" (b));
   ```

   <!-- @noindent -->

   Este código indica que `asm` no extrae la entrada `b` y que apila un resultado, de modo que tras `asm` la pila contiene un elemento más. Sin embargo, la fase de recarga podría decidir usar el mismo registro para la entrada y para la salida.

   Para evitarlo, si algún operando de entrada usa la restricción `f`, todas las restricciones de registros de salida deben usar el modificador de escritura temprana `&`.

   La forma correcta del ejemplo anterior es:

   ```c
   asm ("foo" : "=&t" (a) : "f" (b));
   ```

3. Algunos operandos deben ocupar lugares concretos de la pila. Esto se aplica a todas las salidas: GCC no tiene otro modo de saber en qué registros aparecen si no se indican en las restricciones.

   Los operandos de salida deben indicar en qué registro concreto aparece cada resultado después de `asm`. No se admite `=f`: la restricción debe elegir una clase de un solo registro.

4. No se pueden «insertar» operandos de salida entre los registros existentes en la pila. Como ningún código de operación del 387 usa operandos de lectura y escritura, los operandos de salida no están vivos antes de `asm` y la propia sentencia los apila. Solo tiene sentido apilarlos en la cima.

   Los operandos de salida deben empezar en la cima de la pila de registros, sin saltarse ningún registro.

5. Algunas sentencias `asm` pueden necesitar espacio adicional en la pila para cálculos internos. Se puede garantizar declarándole al compilador como alterados registros de pila que no estén vinculados a las entradas ni a las salidas.

<!-- @end enumerate -->

Este `asm` recibe una entrada, la extrae internamente de la pila y produce dos salidas.

```c
asm ("fsincos" : "=t" (cos), "=u" (sin) : "0" (inp));
```

<!-- @noindent -->

Este `asm` recibe dos entradas, que extrae el código de operación `fyl2xp1`, y las sustituye por una salida. Se debe declarar `st(1)` como alterado para que el compilador sepa que `fyl2xp1` extrae ambas entradas.

```c
asm ("fyl2xp1" : "=t" (result) : "0" (x), "u" (y) : "st(1)");
```

<!-- @anchor{msp430Operandmodifiers} -->

<!-- @subsubsection MSP430 Operand Modifiers -->

#### Modificadores de operandos de MSP430

La tabla siguiente describe los modificadores que admite MSP430 y sus efectos:

| Modificador | Descripción |
| --- | --- |
| `A` | Selecciona los 16 bits bajos del operando, sea constante, registro o memoria. |
| `B` | Selecciona los 16 bits altos del operando, sea constante, registro o memoria. |
| `C` | Selecciona los bits 32–47 del operando, sea constante, registro o memoria. |
| `D` | Selecciona los bits 48–63 del operando, sea constante, registro o memoria. |
| `H` | Equivale a `B` por compatibilidad con versiones anteriores. |
| `I` | Emite el complemento lógico (`NOT`) del valor constante. |
| `J` | Emite un entero sin el prefijo `#`. |
| `L` | Equivale a `A` por compatibilidad con versiones anteriores. |
| `O` | Desplazamiento del marco actual respecto a la cima de la pila. |
| `Q` | Usa el sufijo de instrucción `A`. |
| `R` | Invierte el código de condición para comparaciones sin signo. |
| `W` | Resta 16 al valor constante. |
| `X` | Usa el sufijo de instrucción `X`. |
| `Y` | Resta 4 al valor constante. |
| `Z` | Resta 1 al valor constante. |
| `b` | Añade `.B`, `.W` o `.A` a la instrucción según el modo. |
| `d` | Desplaza 1 byte una referencia a memoria o un valor constante. |
| `e` | Desplaza 3 bytes una referencia a memoria o un valor constante. |
| `f` | Desplaza 5 bytes una referencia a memoria o un valor constante. |
| `g` | Desplaza 7 bytes una referencia a memoria o un valor constante. |
| `p` | Emite 2 elevado a la potencia del valor constante dado. Sirve para seleccionar la posición de bit indicada. |
| `r` | Invierte el código de condición para comparaciones con signo. |
| `x` | Equivale a `X`, pero solo para punteros. |

<!-- @anchor{loongarchOperandmodifiers} -->

<!-- @subsubsection LoongArch Operand Modifiers -->

#### Modificadores de operandos de LoongArch

La tabla siguiente describe los modificadores que admite LoongArch y sus efectos:

| Modificador | Descripción |
| --- | --- |
| `d` | Igual que `c`. |
| `i` | Emite el carácter `i` si el operando no es un registro. |
| `m` | Igual que `c`, pero el valor que emite es `operand - 1`. |
| `u` | Emite un registro LASX. |
| `w` | Emite un registro LSX. |
| `X` | Emite en hexadecimal un operando entero constante. |
| `z` | Emite el operando sin modificar, seguido de una coma. |

En la plantilla de una sentencia `asm` extendida, las referencias a operandos de entrada y salida pueden incluir modificadores para cambiar el formato de los operandos en el código enviado al ensamblador. El siguiente ejemplo usa `w` para LoongArch:

```c
test-asm.c:

#include <lsxintrin.h>

__m128i foo (void)
{
__m128i  a,b,c;
__asm__ ("vadd.d %w0,%w1,%w2\n\t"
   :"=f" (c)
   :"f" (a),"f" (b));

return c;
}
```

<!-- @noindent -->

La orden para compilar el ejemplo es:

```bash
gcc test-asm.c -mlsx -S -o test-asm.s
```

<!-- @noindent -->

La sentencia produce este código ensamblador:

```asm
vadd.d $vr0,$vr0,$vr1
```

Es una instrucción de suma de vectores de 128 bits. `c` (designado como `%0` en la plantilla) es la salida, y `a` (`%1`) y `b` (`%2`) son las entradas. `__m128i` es un tipo vectorial definido en `lsxintrin.h` (véase [Funciones intrínsecas de vectores LoongArch SX](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/LoongArch-SX-Vector-Intrinsics.html)). La restricción `=f` usa un registro de coma flotante para la salida; la `f` del operando de entrada también exige un registro de coma flotante. Véase [Restricciones de los operandos de asm](#6113-restricciones-de-los-operandos-de-asm).

<!-- @anchor{riscvOperandmodifiers} -->

<!-- @subsubsection RISC-V Operand Modifiers -->

#### Modificadores de operandos de RISC-V

La tabla siguiente describe los modificadores que admite RISC-V y sus efectos:

| Modificador | Descripción |
| --- | --- |
| `z` | Emite `zero` en lugar de 0 si el operando es un inmediato de valor cero. |
| `i` | Emite el carácter `i` si el operando es inmediato. |
| `N` | Emite la codificación del registro como entero de 0 a 31. |
| `H` | Emite el nombre del registro siguiente para enteros. |

<!-- @anchor{shOperandmodifiers} -->

<!-- @subsubsection SH Operand Modifiers -->

#### Modificadores de operandos de SH

La tabla siguiente describe los modificadores que admite la familia de procesadores SH y sus efectos:

| Modificador | Descripción |
| --- | --- |
| `.` | Emite `.s` si la instrucción necesita una ranura de retardo. |
| `,` | Emite `LOCAL_LABEL_PREFIX`. |
| `@` | Emite `trap`, `rte` o `rts` según la directiva pragma de interrupción que se use. |
| `#` | Emite `nop` si no hay ninguna instrucción que colocar en la ranura de retardo. |
| `'` | Emite el sufijo de probabilidad (`/u` para improbable). |
| `>` | Emite el destino del salto si se usa `-fverbose-asm`. |
| `O` | Exige un operando constante y emite la expresión constante sin signos de puntuación. |
| `R` | Emite `LSW` de un valor de doble precisión; cambia en little-endian. |
| `S` | Emite `MSW` de un valor de doble precisión; cambia en little-endian. |
| `T` | Emite la palabra siguiente de un valor de doble precisión; equivale a `R` en big-endian. |
| `M` | Emite el sufijo `.b `, `.w`, `.l`, `.s` o `.d` si el operando es un `MEM`. |
| `N` | Emite `r63` si el operando es `const_int 0`. |
| `d` | Emite un `V2SF` como `dN` en vez de `fpN`. |
| `m` | Emite el par `base,offset` o `base,index` para `LD` y `ST`. |
| `U` | Como `%m`, para `LD` y `ST`, `HI` y `LO`. |
| `V` | Emite la posición de un único bit a uno. |
| `W` | Emite la posición de un único bit a cero. |
| `t` | Emite una dirección de memoria que es un registro. |
| `u` | Emite los 16 bits bajos de `CONST_INT` como valor sin signo. |
| `o` | Emite un operador. |

<!-- Bloque 0226, extend.texi 13004–13011 -->

<!-- @lowersections -->

<!-- @include md.texi -->

<!-- Bloque 0227, md.texi 1–4 -->

<!-- @c Copyright (C) 1988-2026 Free Software Foundation, Inc. -->

<!-- @c This is part of the GCC manual. -->

<!-- @c For copying conditions, see the file gcc.texi. -->

<!-- Bloque 0228, md.texi 1235–1238 -->

<!-- @c Most of this node appears by itself (in a different place) even -->

<!-- @c when the INTERNALS flag is clear.  Passages that require the internals -->

<!-- @c manual's context are conditionalized to appear only in the internals manual. -->

<!-- Bloque 0229, md.texi 1251–1270 -->

<!-- @ifclear INTERNALS -->

<!-- @node Constraints -->

<!-- @section Constraints for @code{asm} Operands -->

#### 6.11.3. Restricciones de los operandos de `asm`

<!-- @cindex operand constraints, @code{asm} -->

<!-- @cindex constraints, @code{asm} -->

<!-- @cindex @code{asm} constraints -->

Aquí se detallan las letras de restricción que se pueden usar con operandos de `asm`.

<!-- @end ifclear -->

Las restricciones permiten indicar si un operando puede estar en un registro y en qué clases de registro; si puede ser una referencia a memoria y con qué tipos de dirección; o si puede ser una constante inmediata y qué valores puede tomar. También pueden exigir que dos operandos coincidan. No se admiten efectos secundarios en operandos de `asm` en línea, salvo con las restricciones `<` o `>`, porque no se garantiza que ocurran exactamente una vez en una instrucción que pueda actualizar el registro de direccionamiento.

<!-- Bloque 0230, md.texi 1283–1440 -->

<!-- @ifclear INTERNALS -->

<!--
@menu
* Simple Constraints::  Basic use of constraints.
* Multi-Alternative::   When an insn has two alternative constraint-patterns.
* Modifiers::           More precise control over effects of constraints.
* Machine Constraints:: Special constraints for some particular machines.
@end menu
-->

- [Restricciones simples](#61131-restricciones-simples)
- [Restricciones con varias alternativas](#61132-restricciones-con-varias-alternativas)
- [Modificadores de restricciones](#61133-caracteres-modificadores-de-restricciones)
- [Restricciones específicas de máquina](#61134-restricciones-específicas-de-máquina)

<!-- @end ifclear -->

<!-- @node Simple Constraints -->

<!-- @subsection Simple Constraints -->

##### 6.11.3.1. Restricciones simples

<!-- @cindex simple constraints -->

La restricción más simple es una cadena de letras, cada una de las cuales describe un tipo de operando admitido. Se permiten las siguientes:

<!-- @table @asis -->

<!-- @item whitespace -->

**Espacios en blanco**

Los caracteres de espacio en blanco se ignoran y pueden insertarse en cualquier posición salvo la primera. Esto permite alinear visualmente las alternativas de distintos operandos en la descripción de la máquina aunque difiera el número de restricciones y modificadores.

<!-- @cindex @samp{m} in constraint -->

<!-- @cindex memory references in constraints -->

<!-- @item @samp{m} -->

**`m`**

Admite un operando de memoria con cualquier tipo de dirección que la máquina admita en general. El backend puede redefinir con la macro `TARGET_MEM_CONSTRAINT` la letra de la restricción general de memoria.

<!-- @cindex offsettable address -->

<!-- @cindex @samp{o} in constraint -->

<!-- @item @samp{o} -->

**`o`**

Admite un operando de memoria solo si su dirección **admite desplazamiento**. Esto significa que la dirección que resulta de sumarle un entero pequeño (concretamente, el ancho en bytes del operando según su modo de máquina) sigue siendo una dirección de memoria válida.

<!-- @cindex autoincrement/decrement addressing -->

Por ejemplo, una dirección constante admite desplazamiento, lo mismo que la suma de un registro y una constante, siempre que una constante algo mayor quepa en el rango de desplazamientos de dirección admitidos por la máquina. En cambio, una dirección con autoincremento o autodecremento no lo admite. En direcciones indirectas o indexadas más complejas, depende de los demás modos de direccionamiento que admita la máquina.

En un operando de salida al que pueda vincularse otro operando, `o` solo es válida si va acompañada de `<` cuando la máquina admite el predecremento y de `>` cuando admite el preincremento.

<!-- @cindex @samp{V} in constraint -->

<!-- @item @samp{V} -->

**`V`**

Admite un operando de memoria cuya dirección no admite desplazamiento. Es decir, cualquiera que cumpla `m` pero no `o`.

<!-- @cindex @samp{<} in constraint -->

<!-- @item @samp{<} -->

**`<`**

Admite un operando de memoria con direccionamiento de autodecremento, sea predecremento o postdecremento. En `asm` en línea, solo se permite si el operando se usa exactamente una vez en una instrucción que pueda manejar sus efectos secundarios. Omitir un operando con `<` en la cadena de restricciones de la plantilla de `asm` en línea o usarlo en varias instrucciones no es válido: los efectos no se producirían o se producirían más de una vez. En algunos objetivos, los operandos cuya cadena incluye `<` deben acompañarse de sufijos especiales de instrucción, como `%U0` en PowerPC o `%P0` en IA-64.

<!-- @cindex @samp{>} in constraint -->

<!-- @item @samp{>} -->

**`>`**

Admite un operando de memoria con direccionamiento de autoincremento, sea preincremento o postincremento. En `asm` en línea se aplican las mismas restricciones que para `<`.

<!-- @cindex @samp{r} in constraint -->

<!-- @cindex registers in constraints -->

<!-- @item @samp{r} -->

**`r`**

Admite un operando de registro siempre que se encuentre en un registro de propósito general.

<!-- @cindex hard registers in constraint -->

<!-- @item @samp{@{r@}} -->

**`{r}`**

Vincula el operando al registro físico `r`. Puede ser cualquier registro de propósito general, de coma flotante o vectorial, salvo un registro fijo como el puntero de pila. El conjunto de registros fijos depende del objetivo.

<!-- @cindex constants in constraints -->

<!-- @cindex @samp{i} in constraint -->

<!-- @item @samp{i} -->

**`i`**

Admite un operando entero inmediato, es decir, de valor constante. Incluye las constantes simbólicas cuyo valor no se conoce hasta el ensamblado o más tarde.

<!-- @cindex @samp{n} in constraint -->

<!-- @item @samp{n} -->

**`n`**

Admite un operando entero inmediato con valor numérico conocido. Muchos sistemas no admiten constantes resueltas durante el ensamblado para operandos de ancho inferior a una palabra. Las restricciones para esos operandos deben usar `n` en lugar de `i`.

<!-- @cindex @samp{I} in constraint -->

<!-- @item @samp{I}, @samp{J}, @samp{K}, @dots{} @samp{P} -->

**`I`, `J`, `K`, … `P`**

Otras letras de `I` a `P` se pueden definir según la máquina para admitir operandos enteros inmediatos con valores explícitos de un intervalo dado. Por ejemplo, en el 68000, `I` se define como el intervalo de 1 a 8, que es el permitido como número de posiciones de desplazamiento en esas instrucciones.

<!-- @cindex @samp{E} in constraint -->

<!-- @item @samp{E} -->

**`E`**

Admite un operando inmediato de coma flotante (código de expresión `const_double`), pero solo si el formato de coma flotante del objetivo coincide con el de la máquina anfitriona en la que se ejecuta el compilador.

<!-- @cindex @samp{F} in constraint -->

<!-- @item @samp{F} -->

**`F`**

Admite un operando inmediato de coma flotante (código de expresión `const_double` o `const_vector`).

<!-- @cindex @samp{G} in constraint -->

<!-- @cindex @samp{H} in constraint -->

<!-- @item @samp{G}, @samp{H} -->

**`G`, `H`**

`G` y `H` se pueden definir según la máquina para admitir operandos inmediatos de coma flotante en intervalos determinados.

<!-- @cindex @samp{s} in constraint -->

<!-- @item @samp{s} -->

**`s`**

Admite un operando entero inmediato cuyo valor no es un entero explícito.

Puede resultar extraño: si una instrucción admite un operando constante de valor desconocido al compilar, también debe admitir cualquier valor conocido. ¿Por qué utilizar `s` en lugar de `i`? En ocasiones permite generar mejor código.

Por ejemplo, en una instrucción de palabra completa del 68000 se puede usar un operando inmediato. Si su valor va de −128 a 127, se obtiene mejor código cargándolo en un registro y usando dicho registro, porque la carga se puede realizar con `moveq`. Para lograrlo, se define `K` como «cualquier entero fuera del intervalo de −128 a 127» y se especifica `Ks` en las restricciones del operando.

<!-- @cindex @samp{g} in constraint -->

<!-- @item @samp{g} -->

**`g`**

Admite cualquier operando de registro, memoria o entero inmediato, salvo registros que no sean de propósito general.

<!-- @cindex @samp{X} in constraint -->

<!-- @item @samp{X} -->

**`X`**

<!-- Bloque 0231, md.texi 1447–1468 -->

<!-- @ifclear INTERNALS -->

Admite cualquier operando.

<!-- @end ifclear -->

<!-- @cindex @samp{0} in constraint -->

<!-- @cindex digits in constraint -->

<!-- @item @samp{0}, @samp{1}, @samp{2}, @dots{} @samp{9} -->

**`0`, `1`, `2`, … `9`**

Admite un operando que coincida con el operando del número indicado. Si un dígito se combina con letras en la misma alternativa, debe ir al final.

Ese número puede tener más de un dígito: varios dígitos consecutivos se interpretan como un solo entero decimal. Apenas hay posibilidad de ambigüedad, pues hasta ahora nunca se ha querido que `10` indique que coincide con el operando 1 **o** con el 0. Si se desea ese efecto, se pueden usar varias alternativas.

<!-- @cindex matching constraint -->

<!-- @cindex constraint, matching -->

Esto se denomina **restricción de coincidencia**: en realidad, el ensamblador tiene un solo operando que desempeña dos funciones que `asm` distingue.

<!-- Bloque 0232, md.texi 1473–1489 -->

<!-- @ifclear INTERNALS -->

Por ejemplo, una instrucción de suma utiliza dos operandos de entrada y uno de salida, pero en la mayoría de las máquinas CISC solo tiene en realidad dos operandos, uno de ellos de entrada y salida:

<!-- @end ifclear -->

```asm
addl #35,r12
```

En estos casos se usan restricciones de coincidencia. Más precisamente, de los dos operandos que coinciden, uno debe ser solo de entrada y el otro solo de salida. Además, el número de la restricción debe ser menor que el número del operando que la usa.

<!-- Bloque 0233, md.texi 1498–1535 -->

<!-- @cindex load address instruction -->

<!-- @cindex push address instruction -->

<!-- @cindex address constraints -->

<!-- @cindex @samp{p} in constraint -->

<!-- @item @samp{p} -->

**`p`**

Admite un operando que sea una dirección de memoria válida. Sirve para instrucciones que cargan o apilan direcciones.

<!-- @findex address_operand -->

La restricción `p` debe ir acompañada de `address_operand` como predicado de `match_operand`. El predicado interpreta el modo indicado en `match_operand` como el modo de la referencia a memoria para la cual sería válida la dirección.

<!-- @cindex @samp{:} in constraint -->

<!-- @item @samp{:} -->

**`:`**

Esta restricción, que solo se admite en operandos de entrada, indica que el patrón de `asm` en línea define el símbolo de una función o variable concreta. No debe mezclarse con otras restricciones en el mismo operando. El operando debe ser la dirección de una función o de una variable no automática. Conviene usar el modificador `cc` al emitir el operando para que se muestre como etiqueta incluso en código independiente de la posición.

```c
void foo (void);
asm (".globl %cc0; %cc0: ret" : : ":" (foo));
```

<!-- @cindex other register constraints -->

<!-- @cindex extensible constraints -->

<!-- @item @var{other-letters} -->

**`other-letters`**

Pueden definirse otras letras específicas de cada máquina para designar clases de registros u otros tipos de operandos. En 68000/68020, `d`, `a` y `f` designan registros de datos, de direcciones y de coma flotante, respectivamente.

<!-- @end table -->

<!-- Bloque 0234, md.texi 1663–1680 -->

<!-- @node Multi-Alternative -->

<!-- @subsection Multiple Alternative Constraints -->

##### 6.11.3.2. Restricciones con varias alternativas

<!-- @cindex multiple alternative constraints -->

A veces, una instrucción admite varios conjuntos alternativos de operandos. Por ejemplo, en el 68000 una instrucción de OR lógico puede combinar un registro o un inmediato con un operando en memoria y guardar allí el resultado, o combinar un operando de cualquier tipo con un registro y guardar el resultado en el registro. No permite combinar dos ubicaciones de memoria.

Estas restricciones se representan mediante varias alternativas. Una alternativa se describe con una serie de letras por operando. Para escribir la restricción completa de un operando se escriben las letras de la primera alternativa, una coma, las de la segunda y así hasta la última. Todos los operandos de una misma instrucción deben tener el mismo número de alternativas.

<!-- Bloque 0235, md.texi 1742–1757 -->

<!-- @ifclear INTERNALS -->

La primera alternativa para el OR lógico del 68000 se podría escribir `"+m" (output) : "ir" (input)`. La segunda podría ser `"+r" (output): "irm" (input)`. Sin embargo, como no se pueden usar dos ubicaciones de memoria en la misma instrucción, no basta con escribir `"+rm" (output) : "irm" (input)`. Con varias alternativas se puede escribir `"+m,r" (output) : "ir,irm" (input)`. Así se comunican al compilador todas las combinaciones admitidas y se le permite elegir la más eficiente en ese contexto.

Desde la plantilla no se puede averiguar qué alternativa se eligió. Sin embargo, puede ser posible envolver las sentencias `asm` con funciones integradas como `__builtin_constant_p` para obtener el resultado deseado.

<!-- @end ifclear -->

<!-- Bloque 0236, md.texi 1778–1842 -->

<!-- @node Modifiers -->

<!-- @subsection Constraint Modifier Characters -->

##### 6.11.3.3. Caracteres modificadores de restricciones

<!-- @cindex modifiers in constraints -->

<!-- @cindex constraint modifier characters -->

<!-- @c prevent bad page break with this line -->

Estos son los caracteres modificadores de restricciones:

<!-- @table @samp -->

<!-- @cindex @samp{=} in constraint -->

<!-- @item = -->

**`=`**

Indica que la instrucción escribe en el operando: su valor anterior se descarta y se sustituye por datos nuevos.

<!-- @cindex @samp{+} in constraint -->

<!-- @item + -->

**`+`**

Indica que la instrucción lee y escribe el operando.

Cuando el compilador ajusta los operandos para satisfacer las restricciones, necesita saber cuáles lee y cuáles escribe la instrucción. `=` identifica uno que solo se escribe y `+` uno que se lee y se escribe. Se supone que los demás solo se leen.

Si se especifica `=` o `+` en una restricción, debe ocupar la primera posición de la cadena.

<!-- @cindex @samp{&} in constraint -->

<!-- @cindex earlyclobber operand -->

<!-- @item & -->

**`&`**

Indica que, en esa alternativa, se trata de un operando de **escritura temprana** (earlyclobber), que se escribe antes de que la instrucción termine de usar las entradas. Por tanto, no puede residir en un registro que la instrucción lea directamente o que forme parte de una dirección de memoria.

`&` solo se aplica a la alternativa en la que se escribe. Si hay varias, puede que una lo requiera y otras no. Véase, por ejemplo, la instrucción `movdf` del 68000.

Un operando que lee la instrucción puede vincularse a uno de escritura temprana si su único uso como entrada ocurre antes de escribir ese resultado. Añadir alternativas de este tipo suele permitir a GCC generar mejor código cuando la escritura temprana solo puede afectar a algunas entradas. Véase, por ejemplo, la instrucción `mulsi3` de ARM.

Además, si el operando de escritura temprana es también de lectura y escritura, solo se escribe después de haberlo usado.

`&` no elimina la necesidad de escribir `=` o `+`. Como los operandos de escritura temprana siempre se escriben, uno de solo lectura está mal formado y el compilador lo rechazará.

<!-- @cindex @samp{%} in constraint -->

<!-- @item % -->

**`%`**

Declara que la instrucción es conmutativa para este operando y el que le sigue. El compilador puede intercambiarlos si así logra satisfacer las restricciones de todos los operandos a menor coste. `%` se aplica a todas las alternativas y debe figurar como primer carácter de la restricción. Solo se puede usar en operandos de solo lectura.

<!-- Bloque 0237, md.texi 1857–1860 -->

GCC solo puede manejar un par conmutativo en una sentencia `asm`. Si se usa más de uno, el compilador puede fallar. Si las dos alternativas son idénticas, no hace falta el modificador; solo haría perder tiempo en la pasada de recarga.

<!-- Bloque 0238, md.texi 1898–2309 -->

<!-- @cindex @samp{-} in constraint -->

<!-- @item - -->

**`-`**

Indica que determinadas restricciones que le siguen dentro de la misma alternativa se deben cotejar de otra manera. En código independiente de la posición (PIC), las restricciones como `i`, `s` o `n` normalmente no admiten operandos simbólicos o los limitan mucho. El modificador `-`, que solo se admite fuera de funciones, permite operandos simbólicos incluso en PIC. Suele usarse junto con el modificador de operando `cc`.

```c
extern void foo (void), bar (void);
int v;
extern int w;
asm (".globl %cc0, %cc2; .text; %cc0: call %cc1; ret; .data; %cc2: .word %cc3"
     :: ":" (foo), "-s" (&bar), ":" (&w), "-i" (&v));
```

Esta declaración `asm` informa al compilador de que define la función `foo` y la variable `w` y usa la función `bar` y la variable `v`. Se compilará incluso en PIC, pero corresponde a quien escribe el código asegurarse de que se ensambla correctamente y se comporta como se espera.

<!-- @end table -->

<!-- @node Machine Constraints -->

<!-- @subsection Constraints for Particular Machines -->

##### 6.11.3.4. Restricciones específicas de máquina

<!-- @cindex machine specific constraints -->

<!-- @cindex constraints, machine specific -->

Siempre que sea posible, utilícense letras de restricción de propósito general en los argumentos de `asm`, pues facilitan la lectura del código. De no ser posible, conviene usar letras que habitualmente tengan significados muy parecidos en distintas arquitecturas. Las más comunes son `m` y `r`, para memoria y registros de propósito general, respectivamente (véase [Restricciones simples](#61131-restricciones-simples)), e `I`, que suele designar el formato de constante inmediata más habitual.

Cada arquitectura define restricciones adicionales. El compilador las usa para generar instrucciones y para las sentencias `asm`, por lo que algunas no son especialmente útiles para estas últimas. A continuación se recogen algunas restricciones dependientes de la máquina, incluidas unas que son útiles en `asm` y otras que no. El archivo fuente del compilador que encabeza cada arquitectura es la referencia definitiva para el significado de sus restricciones.

<!-- @c Please keep this table alphabetized by target! -->

<!-- @table @emph -->

<!-- @item AArch64 family---@file{config/aarch64/constraints.md} -->

###### AArch64

Fuente: [`config/aarch64/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/aarch64/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `k` | El registro del puntero de pila (`SP`). |
| `w` | Registro de coma flotante, registro vectorial Advanced SIMD o registro vectorial SVE. |
| `x` | Como `w`, pero limitado a los registros 0 a 15 inclusive. |
| `y` | Como `w`, pero limitado a los registros 0 a 7 inclusive. |
| `Upl` | Uno de los ocho registros de predicado SVE inferiores (`P0` a `P7`). |
| `Upa` | Cualquier registro de predicado SVE (`P0` a `P15`). |
| `I` | Constante entera válida como operando inmediato de una instrucción `ADD`. |
| `J` | Constante entera válida como operando inmediato de una instrucción `SUB` una vez que se cambia su signo. |
| `K` | Constante entera utilizable en una instrucción lógica de 32 bits. |
| `L` | Constante entera utilizable en una instrucción lógica de 64 bits. |
| `M` | Constante entera válida como operando inmediato de una pseudoinstrucción `MOV` de 32 bits. Según su valor, `MOV` puede ensamblarse como una de varias instrucciones de máquina. |
| `N` | Constante entera válida como operando inmediato de una pseudoinstrucción `MOV` de 64 bits. |
| `S` | Dirección simbólica absoluta o referencia a una etiqueta. |
| `Y` | Constante cero de coma flotante. |
| `Z` | Constante entera cero. |
| `Ush` | Parte alta (desde el bit 12) de la dirección relativa al contador de programa de un símbolo situado a menos de 4 GB de la instrucción. |
| `Q` | Dirección de memoria con un solo registro base y sin desplazamiento. |
| `Ump` | Dirección de memoria apta para una instrucción de carga o almacenamiento por pares en modos `SI`, `DI`, `SF` y `DF`. |

<!-- @item AMD GCN ---@file{config/gcn/constraints.md} -->

###### AMD GCN

Fuente: [`config/gcn/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/gcn/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `I` | Entero inmediato de −16 a 64. |
| `J` | Entero inmediato de 16 bits con signo. |
| `Kf` | Constante inmediata −1. |
| `L` | Entero inmediato de 15 bits sin signo. |
| `A` | Constante inmediata que se puede incluir directamente en la codificación de una instrucción: entero de −16 a 64 o valor de coma flotante `0.0`, `±0.5`, `±1.0`, `±2.0`, `±4.0` o `1.0/(2.0*PI)`. |
| `B` | Entero inmediato de 32 bits con signo que se puede adjuntar a la codificación de una instrucción. |
| `C` | Entero inmediato de 32 bits de −16 a 4294967295, es decir, un entero de 32 bits sin signo o un valor admitido por la restricción `A`. |
| `DA` | Constante inmediata de 64 bits que se puede dividir en dos constantes `A`. |
| `DB` | Constante inmediata de 64 bits que se puede dividir en dos constantes `B`. |
| `U` | Cualquier `unspec`. |
| `Y` | Cualquier `symbol_ref` o `label_ref`. |
| `v` | Registro VGPR. |
| `a` | Registro VGPR del acelerador (desde CDNA1). |
| `Sg` | Registro SGPR. |
| `SD` | Registros SGPR válidos como destinos de instrucciones, incluidos VCC, M0 y EXEC. |
| `SS` | Registros SGPR válidos como fuentes de instrucciones, incluidos VCC, M0, EXEC y SCC. |
| `Sm` | Registros SGPR válidos como fuente para instrucciones escalares de memoria, excepto M0 y EXEC. |
| `Sv` | Registros SGPR válidos como fuente o destino para instrucciones vectoriales, excepto EXEC. |
| `ca` | Todos los registros de condición: SCC, VCCZ y EXECZ. |
| `cs` | Registro de condición escalar: SCC. |
| `cV` | Registro de condición vectorial: VCC, VCC_LO y VCC_HI. |
| `e` | Registro EXEC (EXEC_LO y EXEC_HI). |
| `RB` | Operando de memoria con un espacio de direcciones apto para instrucciones `buffer_*`. |
| `RF` | Operando de memoria con un espacio de direcciones apto para instrucciones `flat_*`. |
| `RS` | Operando de memoria con un espacio de direcciones apto para instrucciones `s_*`. |
| `RL` | Operando de memoria con un espacio de direcciones apto para instrucciones LDS `ds_*`. |
| `RG` | Operando de memoria con un espacio de direcciones apto para instrucciones GDS `ds_*`. |
| `RD` | Operando de memoria con un espacio de direcciones apto para cualquier instrucción `ds_*`. |
| `RM` | Operando de memoria con un espacio de direcciones apto para instrucciones `global_*`. |

<!-- @item ARC ---@file{config/arc/constraints.md} -->

###### ARC

Fuente: [`config/arc/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/arc/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `q` | Registros utilizables en instrucciones ARCompact de 16 bits: `r0` a `r3` y `r12` a `r15`. La restricción solo puede cumplirse si está activa la opción `-mq`. |
| `e` | Registros que pueden servir como base de direcciones en instrucciones de memoria ARCompact de 16 bits: `r0` a `r3`, `r12` a `r15` y `sp`. La restricción solo puede cumplirse si está activa la opción `-mq`. |
| `D` | Registros ARC FPX (dpfp) de 64 bits: `D0` y `D1`. |
| `I` | Constante entera de 12 bits con signo. |
| `Cal` | Constante para operaciones aritméticas y lógicas. Puede ser cualquier constante que el ensamblador o el enlazador pueda colocar en un inmediato largo sin requerir una reubicación PIC. |
| `K` | Constante entera de 3 bits sin signo. |
| `L` | Constante entera de 6 bits sin signo. |
| `CnL` | Complemento a uno de una constante entera de 6 bits sin signo. |
| `CmL` | Complemento a dos de una constante entera de 6 bits sin signo. |
| `M` | Constante entera de 5 bits sin signo. |
| `O` | Constante entera de 7 bits sin signo. |
| `P` | Constante entera de 8 bits sin signo. |
| `H` | Cualquier valor `const_double`. |

<!-- @item ARM family---@file{config/arm/constraints.md} -->

###### ARM

Fuente: [`config/arm/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/arm/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `h` | En estado Thumb, los registros del núcleo `r8` a `r15`. |
| `k` | Registro del puntero de pila. |
| `l` | En estado Thumb, los registros del núcleo `r0` a `r7`. En estado ARM es un alias de `r`. |
| `t` | Registros VFP de coma flotante `s0` a `s31`, para valores de 32 bits. |
| `w` | Registros VFP de coma flotante `d0` a `d31` o el subconjunto `d0` a `d15` que corresponda según las opciones de la línea de órdenes. Solo se usan para valores de 64 bits. No se admiten en Thumb1. |
| `G` | Constante de coma flotante `0.0`. |
| `I` | Entero válido como operando inmediato de una instrucción de procesamiento de datos; es decir, un entero de 0 a 255 rotado un número de posiciones múltiplo de 2. |
| `J` | Entero de −4095 a 4095. |
| `K` | Entero cuyo complemento a uno satisface `I`. |
| `L` | Entero cuyo complemento a dos satisface `I`. |
| `M` | Entero de 0 a 32. |
| `Q` | Referencia a memoria cuya dirección exacta está en un solo registro. Para sentencias `asm` se prefiere `m`. |
| `R` | Elemento del conjunto de constantes. |
| `S` | Símbolo del segmento de texto del archivo actual. |
| `Uv` | Referencia a memoria apropiada para instrucciones de carga o almacenamiento VFP (registro más desplazamiento constante). |
| `Uq` | Referencia a memoria apropiada para la instrucción `ldrsb` de ARMv4. |

<!-- @item AVR family---@file{config/avr/constraints.md} -->

###### AVR

Fuente: [`config/avr/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/avr/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `l` | Registros `r0` a `r15`. |
| `a` | Registros `r16` a `r23`. |
| `d` | Registros `r16` a `r31`. |
| `w` | Registros `r24` a `r31`. Pueden usarse en la instrucción `adiw`. |
| `e` | Registro de puntero (`r26` a `r31`). |
| `b` | Registro de puntero base (`r28` a `r31`). |
| `q` | Registro del puntero de pila (`SPH:SPL`). |
| `t` | Registro temporal `r0`. |
| `x` | Par de registros X (`r27:r26`). |
| `y` | Par de registros Y (`r29:r28`). |
| `z` | Par de registros Z (`r31:r30`). |
| `I` | Constante mayor que −1 y menor que 64. |
| `J` | Constante mayor que −64 y menor que 1. |
| `K` | Constante entera 2. |
| `L` | Constante entera 0. |
| `M` | Constante que cabe en 8 bits. |
| `N` | Constante entera −1. |
| `O` | Constante entera 8, 16 o 24. |
| `P` | Constante entera 1. |
| `G` | Constante de coma flotante `0.0`. |
| `Q` | Dirección de memoria basada en el puntero Y o Z, con desplazamiento. |

<!-- @item Blackfin family---@file{config/bfin/constraints.md} -->

###### Blackfin

Fuente: [`config/bfin/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/bfin/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro P. |
| `d` | Registro D. |
| `z` | Registro P que una llamada puede alterar. |
| `qn` | Un solo registro. Si `n` está entre 0 y 7, se trata del registro D correspondiente. Si es `A`, se trata de P0. |
| `D` | Registro D de número par. |
| `W` | Registro D de número impar. |
| `e` | Registro acumulador. |
| `A` | Registro acumulador de número par. |
| `B` | Registro acumulador de número impar. |
| `b` | Registro I. |
| `v` | Registro B. |
| `f` | Registro M. |
| `c` | Registros usados para búferes circulares: I, B o L. |
| `C` | Registro CC. |
| `t` | LT0 o LT1. |
| `k` | LC0 o LC1. |
| `u` | LB0 o LB1. |
| `x` | Cualquier registro D, P, B, M, I o L. |
| `y` | Registros adicionales que suelen usarse solo en prólogos y epílogos: RETS, RETN, RETI, RETX, RETE, ASTAT, SEQSTAT y USP. |
| `w` | Cualquier registro salvo los acumuladores o CC. |
| `Ksh` | Entero de 16 bits con signo (de −32768 a 32767). |
| `Kuh` | Entero de 16 bits sin signo (de 0 a 65535). |
| `Ks7` | Entero de 7 bits con signo (de −64 a 63). |
| `Ku7` | Entero de 7 bits sin signo (de 0 a 127). |
| `Ku5` | Entero de 5 bits sin signo (de 0 a 31). |
| `Ks4` | Entero de 4 bits con signo (de −8 a 7). |
| `Ks3` | Entero de 3 bits con signo (de −3 a 4). |
| `Ku3` | Entero de 3 bits sin signo (de 0 a 7). |
| `Pn` | Constante `n`, donde `n` es una constante de un solo dígito entre 0 y 4. |
| `PA` | Entero igual a una de las constantes `MACFLAG_XXX` y apto para cualquiera de los acumuladores. |
| `PB` | Entero igual a una de las constantes `MACFLAG_XXX` y apto solo para el acumulador A1. |
| `M1` | Constante 255. |
| `M2` | Constante 65535. |
| `J` | Constante entera con exactamente un bit a uno. |
| `L` | Constante entera con todos los bits a uno salvo uno. |
| `H`, `Q` | Cualquier `SYMBOL_REF`. |

<!-- Bloque 0239, md.texi 2310–2434 -->

<!-- @item C-SKY---@file{config/csky/constraints.md} -->

###### C-SKY

Fuente: [`config/csky/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/csky/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registros mini `r0` a `r7`. |
| `b` | Registros bajos `r0` a `r15`. |
| `c` | Registro C. |
| `y` | Registros HI y LO. |
| `l` | Registro LO. |
| `h` | Registro HI. |
| `v` | Registros vectoriales. |
| `z` | Registro del puntero de pila (`SP`). |
| `Q` | Dirección de memoria con un registro base y, además, un desplazamiento corto o un registro índice con su escala. |
| `W` | Dirección de memoria con un registro base y un registro índice con su escala. |

<!-- Bloque 0240, md.texi 2442–2493 -->

<a id="bloque-0240"></a>

<!-- @item Epiphany---@file{config/epiphany/constraints.md} -->

###### Epiphany

Fuente: [`config/epiphany/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/epiphany/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `U16` | Constante de 16 bits sin signo. |
| `K` | Constante de 5 bits sin signo. |
| `L` | Constante de 11 bits con signo. |
| `Cm1` | Constante de 11 bits con signo sumada a −1. Solo se admite si está activa la opción `-m1reg-reg`. |
| `Cl1` | Resultado de desplazar −1 a la izquierda: máscara de bits con un bloque inicial de unos y un bloque final de ceros. Solo se admite si está activa la opción `-m1reg-reg`. |
| `Cr1` | Resultado de desplazar −1 a la derecha: máscara de bits con un bloque final de unos y el resto de ceros. También se puede expresar como una potencia de dos menos uno. Solo se admite si está activa `-m1reg-reg`. |
| `Cal` | Constante para operaciones aritméticas y lógicas. Es como `i`, salvo que, en código independiente de la posición, no admite símbolos ni expresiones que requieran reubicaciones. |
| `Csy` | Constante simbólica para una instrucción de llamada o salto. |
| `Rcs` | Clase de registros utilizable en instrucciones cortas. Como restricción de clase de registro, puede dirigir la asignación de registros. Solo se admite si `-mprefer-short-insn-regs` está activa. |
| `Rsc` | Clase de registros que pueden contener la dirección de una llamada hermana (sibcall); es decir, registros cuyo valor debe preservar el llamante. |
| `Rct` | Clase de registros de control del núcleo. |
| `Rgs` | Grupo de registros utilizable en instrucciones cortas. Esta restricción no usa una clase de registros: se limita a aceptar los registros adecuados y no dirige la asignación. |

<!-- Bloque 0241, md.texi 2499–2975 -->

<a id="bloque-0241"></a>

| Restricción | Operando admitido |
| --- | --- |
| `Rra` | Admite la dirección de retorno si se puede sustituir por el registro de enlace. |
| `Rcc` | Admite el registro de códigos de condición de enteros. |
| `Sra` | Admite la dirección de retorno si reside en una posición de la pila. |
| `Cfm` | Admite valores del registro de control para cambiar el modo de coma flotante, encapsulados en `UNSPEC_FP_MODE`. |

<!-- @item FRV---@file{config/frv/frv.h} -->

###### FRV

Fuente: [`config/frv/frv.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/frv/frv.h).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro de la clase `ACC_REGS` (`acc0` a `acc7`). |
| `b` | Registro de la clase `EVEN_ACC_REGS` (`acc0` a `acc7`). |
| `c` | Registro de la clase `CC_REGS` (`fcc0` a `fcc3` e `icc0` a `icc3`). |
| `d` | Registro de la clase `GPR_REGS` (`gr0` a `gr63`). |
| `e` | Registro de la clase `EVEN_REGS` (`gr0` a `gr63`). Los registros impares no se excluyen por la clase, sino por el uso de un modo de máquina de más de 4 bytes. |
| `f` | Registro de la clase `FPR_REGS` (`fr0` a `fr63`). |
| `h` | Registro de la clase `FEVEN_REGS` (`fr0` a `fr63`). Los registros impares no se excluyen por la clase, sino por el uso de un modo de máquina de más de 4 bytes. |
| `l` | Registro de la clase `LR_REG` (el registro `lr`). |
| `q` | Registro de la clase `QUAD_REGS` (`gr2` a `gr63`). Los números de registro no divisibles por 4 no se excluyen por la clase, sino por el uso de un modo de máquina de más de 8 bytes. |
| `t` | Registro de la clase `ICC_REGS` (`icc0` a `icc3`). |
| `u` | Registro de la clase `FCC_REGS` (`fcc0` a `fcc3`). |
| `v` | Registro de la clase `ICR_REGS` (`cc4` a `cc7`). |
| `w` | Registro de la clase `FCR_REGS` (`cc0` a `cc3`). |
| `x` | Registro de la clase `QUAD_FPR_REGS` (`fr0` a `fr63`). Los números de registro no divisibles por 4 no se excluyen por la clase, sino por el uso de un modo de máquina de más de 8 bytes. |
| `z` | Registro de la clase `SPR_REGS` (`lcr` y `lr`). |
| `A` | Registro de la clase `QUAD_ACC_REGS` (`acc0` a `acc7`). |
| `B` | Registro de la clase `ACCG_REGS` (`accg0` a `accg7`). |
| `C` | Registro de la clase `CR_REGS` (`cc0` a `cc7`). |
| `G` | Constante cero de coma flotante. |
| `I` | Constante entera de 6 bits con signo. |
| `J` | Constante entera de 10 bits con signo. |
| `L` | Constante entera de 16 bits con signo. |
| `M` | Constante entera de 16 bits sin signo. |
| `N` | Constante entera negativa de 12 bits con signo, de −2048 a −1. |
| `O` | Constante cero. |
| `P` | Constante entera positiva de 12 bits con signo, de 1 a 2047. |

<!-- @item FT32---@file{config/ft32/constraints.md} -->

###### FT32

Fuente: [`config/ft32/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/ft32/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `A` | Dirección absoluta. |
| `B` | Dirección con desplazamiento. |
| `W` | Operando de memoria con direccionamiento indirecto por registro. |
| `e` | Dirección con desplazamiento. |
| `f` | Dirección con desplazamiento. |
| `O` | Constante cero o uno. |
| `I` | Constante de 16 bits con signo (−32768 a 32767). |
| `w` | Máscara de campo de bits apta para `bext` o `bins`. |
| `x` | Máscara de campo de bits invertida, apta para `bext` o `bins`. |
| `L` | Constante de 16 bits sin signo, múltiplo de 4 (0 a 65532). |
| `S` | Constante de 20 bits con signo (−524288 a 524287). |
| `b` | Constante para el ancho de un campo de bits (1 a 16). |
| `KA` | Constante de 10 bits con signo (−512 a 511). |

<!-- @item Hewlett-Packard PA-RISC---@file{config/pa/pa.h} -->

###### Hewlett-Packard PA-RISC

Fuente: [`config/pa/pa.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/pa/pa.h).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro general 1. |
| `f` | Registro de coma flotante. |
| `q` | Registro del número de posiciones de desplazamiento. |
| `x` | Registro de coma flotante (obsoleto). |
| `y` | Registro superior de coma flotante (32 bits) o registro de coma flotante (64 bits). |
| `Z` | Cualquier registro. |
| `I` | Constante entera de 11 bits con signo. |
| `J` | Constante entera de 14 bits con signo. |
| `K` | Constante entera que se puede depositar con una instrucción `zdepi`. |
| `L` | Constante entera de 5 bits con signo. |
| `M` | Constante entera 0. |
| `N` | Constante entera que se puede cargar mediante `ldil`. |
| `O` | Constante entera cuyo valor más uno es una potencia de 2. |
| `P` | Constante entera utilizable en operaciones `and` de instrucciones `depi` y `extru`. |
| `S` | Constante entera 31. |
| `U` | Constante entera 63. |
| `G` | Constante de coma flotante `0.0`. |
| `A` | Operando de memoria `lo_sum` de la tabla de enlace de datos. |
| `Q` | Operando de memoria que puede ser destino de una instrucción de almacenamiento de enteros. |
| `R` | Operando de memoria indexado, con escala o sin ella. |
| `T` | Operando de memoria para cargas y almacenamientos de coma flotante. |
| `W` | Operando de memoria con direccionamiento indirecto por registro. |

<!-- @item Intel IA-64---@file{config/ia64/ia64.h} -->

###### Intel IA-64

Fuente: [`config/ia64/ia64.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/ia64/ia64.h).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro general de `r0` a `r3` para la instrucción `addl`. |
| `b` | Registro de salto. |
| `c` | Registro de predicado (`c` de «condicional»). |
| `d` | Registro de aplicación de la unidad M. |
| `e` | Registro de aplicación de la unidad I. |
| `f` | Registro de coma flotante. |
| `m` | Operando de memoria. Si se usa junto con `<` o `>`, puede admitir postincremento y postdecremento, que en IA-64 deben emitirse con `%Pn`. |
| `G` | Constante de coma flotante `0.0` o `1.0`. |
| `I` | Constante entera de 14 bits con signo. |
| `J` | Constante entera de 22 bits con signo. |
| `K` | Constante entera de 8 bits con signo para instrucciones lógicas. |
| `L` | Constante entera ajustada de 8 bits con signo para pseudoinstrucciones de comparación. |
| `M` | Constante entera de 6 bits sin signo para recuentos de desplazamiento. |
| `N` | Constante entera de 9 bits con signo para postincrementos de carga y almacenamiento. |
| `O` | Constante cero. |
| `P` | 0 o −1 para la instrucción `dep`. |
| `Q` | Memoria no volátil para cargas y almacenamientos de coma flotante. |
| `R` | Constante entera de 1 a 4 para la instrucción `shladd`. |
| `S` | Operando de memoria, salvo con postincremento y postdecremento. Actualmente equivale aproximadamente a `m` cuando no se usa junto con `<` o `>`. |

<!-- @item M32C---@file{config/m32c/m32c.cc} -->

###### M32C

Fuente: [`config/m32c/m32c.cc`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/m32c/m32c.cc).

| Restricción | Operando admitido |
| --- | --- |
| `Rsp`, `Rfb`, `Rsb` | `$sp`, `$fb` y `$sb`, respectivamente. |
| `Rcr` | Cualquier registro de control si estos son de 16 bits; ninguno si son de 24 bits. |
| `Rcl` | Cualquier registro de control si estos son de 24 bits. |
| `R0w`, `R1w`, `R2w`, `R3w` | `$r0`, `$r1`, `$r2` y `$r3`, respectivamente. |
| `R02` | `$r0` o `$r2`, o `$r2r0` para valores de 32 bits. |
| `R13` | `$r1` o `$r3`, o `$r3r1` para valores de 32 bits. |
| `Rdi` | Registro capaz de contener un valor de 64 bits. |
| `Rhl` | `$r0` o `$r1` (registros con bytes alto y bajo direccionables). |
| `R23` | `$r2` o `$r3`. |
| `Raa` | Registros de direcciones. |
| `Raw` | Registros de direcciones cuando son de 16 bits. |
| `Ral` | Registros de direcciones cuando son de 24 bits. |
| `Rqi` | Registros capaces de contener valores `QI`. |
| `Rad` | Registros utilizables con desplazamientos (`$a0`, `$a1` y `$sb`). |
| `Rsi` | Registros capaces de contener valores de 32 bits. |
| `Rhi` | Registros capaces de contener valores de 16 bits. |
| `Rhc` | Registros capaces de contener valores de 16 bits, incluidos todos los de control. |
| `Rra` | Desde `$r0` hasta `R1`, además de `$a0` y `$a1`. |
| `Rfl` | Registro de indicadores. |
| `Rmm` | Pseudorregistros en memoria `$mem0` a `$mem15`. |
| `Rpi` | Registros que pueden contener punteros: de 16 bits para r8c y m16c; de 24 bits para m32cm y m32c. |
| `Rpa` | Admite varios registros en un `PARALLEL` para formar un registro mayor. Se usa con valores de retorno de funciones. |
| `Is3` | −8 a 7. |
| `IS1` | −128 a 127. |
| `IS2` | −32768 a 32767. |
| `IU2` | 0 a 65535. |
| `In4` | −8 a −1 o 1 a 8. |
| `In5` | −16 a −1 o 1 a 16. |
| `In6` | −32 a −1 o 1 a 32. |
| `IM2` | −65536 a −1. |
| `Ilb` | Valor de 8 bits con exactamente un bit a uno. |
| `Ilw` | Valor de 16 bits con exactamente un bit a uno. |
| `Sd` | Modos habituales de direccionamiento de memoria para fuente y destino. |
| `Sa` | Memoria direccionada mediante `$a0` o `$a1`. |
| `Si` | Memoria direccionada mediante direcciones inmediatas. |
| `Ss` | Memoria direccionada mediante el puntero de pila (`$sp`). |
| `Sf` | Memoria direccionada mediante el registro base del marco (`$fb`). |
| `Ss` | Memoria direccionada mediante el registro de base pequeña (`$sb`). |
| `S1` | `$r1h`. |

<!-- @item LoongArch---@file{config/loongarch/constraints.md} -->

###### LoongArch

Fuente: [`config/loongarch/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/loongarch/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `f` | Registro de coma flotante o vectorial, si está disponible. |
| `k` | Operando de memoria cuya dirección se forma con un registro base y un registro índice, con escala opcional. |
| `l` | Constante de 16 bits con signo. |
| `m` | Operando de memoria con una dirección formada por un registro base y un desplazamiento, apta para instrucciones con el mismo modo de direccionamiento que `st.w` y `ld.w`. |
| `q` | Registro de propósito general distinto de `$r0` y `$r1`, para la instrucción `csrxchg`. |
| `I` | Constante de 12 bits con signo, para instrucciones aritméticas. |
| `K` | Constante de 12 bits sin signo, para instrucciones lógicas. |
| `M` | Constante que no se puede cargar mediante `lui`, `addiu` ni `ori`. |
| `N` | Constante de −65535 a −1, ambos inclusive. |
| `O` | Constante de 15 bits con signo. |
| `P` | Constante de 1 a 65535, ambos inclusive. |
| `R` | Dirección utilizable en una carga o almacenamiento que no sea una macro. |
| `ZB` | Dirección contenida en un registro de propósito general. El desplazamiento es cero. |
| `ZC` | Operando de memoria con una dirección formada por un registro base y un desplazamiento, apta para instrucciones con el mismo modo de direccionamiento que `ll.w` y `sc.w`. |

<!-- @item MicroBlaze---@file{config/microblaze/constraints.md} -->

###### MicroBlaze

Fuente: [`config/microblaze/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/microblaze/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `d` | Registro general (`r0` a `r31`). |
| `z` | Registro de estado (`rmsr`, `$fcc1` a `$fcc7`). |

<!-- @item MIPS---@file{config/mips/constraints.md} -->

###### MIPS

Fuente: [`config/mips/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/mips/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `d` | Registro de propósito general. Equivale a `r`, salvo si se genera código MIPS16, en cuyo caso se usa el juego de registros de MIPS16. |
| `f` | Registro de coma flotante, si está disponible. |
| `h` | Antes designaba el registro `hi`. Esta restricción ya no se admite. |

<!-- Bloque 0242, md.texi 2976–3274 -->

<a id="bloque-0242"></a>

| Restricción | Operando admitido |
| --- | --- |
| `l` | Registro `lo`. Se utiliza para guardar valores que no superen una palabra. |
| `x` | Registros `hi` y `lo` concatenados. Se utilizan para guardar valores de palabra doble. |
| `c` | Registro apropiado para un salto indirecto. Con `-mabicalls`, siempre será `$25`. |
| `v` | Registro `$3`. No debe usarse en código nuevo; solo se conserva por compatibilidad con glibc. |
| `y` | Equivalente a `r`. Se conserva por compatibilidad con versiones anteriores. |
| `z` | Registro de códigos de condición de coma flotante. |
| `I` | Constante de 16 bits con signo, para instrucciones aritméticas. |
| `J` | Cero entero. |
| `K` | Constante de 16 bits sin signo, para instrucciones lógicas. |
| `L` | Constante de 32 bits con signo cuyos 16 bits bajos son cero. Se puede cargar mediante `lui`. |
| `M` | Constante que no se puede cargar mediante `lui`, `addiu` ni `ori`. |
| `N` | Constante de −65535 a −1, ambos inclusive. |
| `O` | Constante de 15 bits con signo. |
| `P` | Constante de 1 a 65535, ambos inclusive. |
| `G` | Cero de coma flotante. |
| `R` | Dirección utilizable en una carga o almacenamiento que no sea una macro. |
| `ZC` | Operando de memoria con una dirección formada por un registro base y un desplazamiento, apta para instrucciones con el mismo modo de direccionamiento que `ll` y `sc`. |
| `ZD` | Dirección apta para `prefetch` u otra instrucción con el mismo modo de direccionamiento. |

<!-- @item Motorola 680x0---@file{config/m68k/constraints.md} -->

###### Motorola 680x0

Fuente: [`config/m68k/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/m68k/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro de direcciones. |
| `d` | Registro de datos. |
| `f` | Registro de coma flotante del 68881, si está disponible. |
| `I` | Entero de 1 a 8. |
| `J` | Número de 16 bits con signo. |
| `K` | Número con signo cuyo valor absoluto es mayor que `0x80`. |
| `L` | Entero de −8 a −1. |
| `M` | Número con signo cuyo valor absoluto es mayor que `0x100`. |
| `N` | Intervalo de 24 a 31: `rotatert:SI` de 8 a 1 expresado como rotación. |
| `O` | 16, para rotar mediante `swap`. |
| `P` | Intervalo de 8 a 15: `rotatert:HI` de 8 a 1 expresado como rotación. |
| `R` | Números admitidos por `mov3q`. |
| `G` | Constante de coma flotante que no es una constante del 68881. |
| `S` | Operandos que satisfacen `m` cuando está activa `-mpcrel`. |
| `T` | Operandos que satisfacen `s` cuando no está activa `-mpcrel`. |
| `Q` | Modo de direccionamiento indirecto por registro de direcciones. |
| `U` | Direccionamiento con desplazamiento respecto de un registro. |
| `W` | `const_call_operand`. |
| `Cs` | `symbol_ref` o `const`. |
| `Ci` | `const_int`. |
| `C0` | `const_int 0`. |
| `Cj` | Intervalo de números con signo que no caben en 16 bits. |
| `Cmvq` | Enteros válidos para `mvq`. |
| `Capsw` | Enteros válidos para `moveq` seguido de `swap`. |
| `Cmvz` | Enteros válidos para `mvz`. |
| `Cmvs` | Enteros válidos para `mvs`. |
| `Ap` | `push_operand`. |
| `Ac` | Operandos que no son registros y se admiten en `clr`. |

<!-- @item Moxie---@file{config/moxie/constraints.md} -->

###### Moxie

Fuente: [`config/moxie/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/moxie/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `A` | Dirección absoluta. |
| `B` | Dirección con desplazamiento. |
| `W` | Operando de memoria con direccionamiento indirecto por registro. |
| `I` | Constante de 0 a 255. |
| `N` | Constante de 0 a −255. |

<!-- @item MSP430--@file{config/msp430/constraints.md} -->

###### MSP430

Fuente: [`config/msp430/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/msp430/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `R12` | Registro `R12`. |
| `R13` | Registro `R13`. |
| `K` | Constante entera 1. |
| `L` | Constante entera en el intervalo `-1^20..1^19` (notación del original). |
| `M` | Constante entera de 1 a 4. |
| `Ya` | Referencias a memoria que no necesitan una instrucción `MOVX` extendida. |
| `Yl` | Referencia a memoria limitada a etiquetas. |
| `Ys` | Referencia a memoria limitada a la pila. |

<!-- @item NDS32---@file{config/nds32/constraints.md} -->

###### NDS32

Fuente: [`config/nds32/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/nds32/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `w` | Clase de registros bajos (LOW), de `$r0` a `$r7`, para las ISA V3 y V3M. |
| `l` | Clase de registros bajos (LOW), de `$r0` a `$r7`. |
| `d` | Clase de registros medios (MIDDLE), de `$r0` a `$r11` y de `$r16` a `$r19`. |
| `h` | Clase de registros altos (HIGH), de `$r12` a `$r14` y de `$r20` a `$r31`. |
| `t` | Registro auxiliar temporal `$ta` (es decir, `$r15`). |
| `k` | Registro de pila `$sp`. |
| `Iu03` | Valor inmediato de 3 bits sin signo. |
| `In03` | Valor inmediato negativo de 3 bits, de −7 a 0. |
| `Iu04` | Valor inmediato de 4 bits sin signo. |
| `Is05` | Valor inmediato de 5 bits con signo. |
| `Iu05` | Valor inmediato de 5 bits sin signo. |
| `In05` | Valor inmediato negativo de 5 bits, de −31 a 0. |
| `Ip05` | Valor inmediato de 5 bits sin signo para la instrucción `movpi45`, de 16 a 47. |
| `Iu06` | Restricción de valor inmediato de 6 bits sin signo para la instrucción `addri36.sp`. |
| `Iu08` | Valor inmediato de 8 bits sin signo. |
| `Iu09` | Valor inmediato de 9 bits sin signo. |
| `Is10` | Valor inmediato de 10 bits con signo. |
| `Is11` | Valor inmediato de 11 bits con signo. |
| `Is15` | Valor inmediato de 15 bits con signo. |
| `Iu15` | Valor inmediato de 15 bits sin signo. |
| `Ic15` | Constante fuera del intervalo `imm15u`, pero válida para `bclr`. |
| `Ie15` | Constante fuera del intervalo `imm15u`, pero válida para `bset`. |
| `It15` | Constante fuera del intervalo `imm15u`, pero válida para `btgl`. |
| `Ii15` | Constante cuyo complemento cae dentro del intervalo `imm15u` y que es válida para `bitci`. |
| `Is16` | Valor inmediato de 16 bits con signo. |
| `Is17` | Valor inmediato de 17 bits con signo. |
| `Is19` | Valor inmediato de 19 bits con signo. |
| `Is20` | Valor inmediato de 20 bits con signo. |
| `Ihig` | Valor inmediato que se puede cargar estableciendo solo los 20 bits altos. |
| `Izeb` | Valor inmediato `0xff`. |
| `Izeh` | Valor inmediato `0xffff`. |
| `Ixls` | Valor inmediato `0x01`. |
| `Ix11` | Valor inmediato `0x7ff`. |
| `Ibms` | Valor inmediato que es una potencia de 2. |
| `Ifex` | Valor inmediato que es una potencia de 2 menos uno. |
| `U33` | Restricción de memoria para el formato 333. |
| `U45` | Restricción de memoria para el formato 45. |
| `U37` | Restricción de memoria para el formato 37. |

<!-- @item OpenRISC---@file{config/or1k/constraints.md} -->

###### OpenRISC

Fuente: [`config/or1k/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/or1k/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `I` | Entero válido como operando inmediato de una instrucción que toma un número de 16 bits con signo. Intervalo de −32768 a 32767. |
| `K` | Entero válido como operando inmediato de una instrucción que toma un número de 16 bits sin signo. Intervalo de 0 a 65535. |
| `M` | Constante de 16 bits con signo desplazada 16 bits a la izquierda. Se usa con `l.movhi`. |
| `O` | Cero. |

<!-- Bloque 0243, md.texi 3279–3380 -->

<a id="bloque-0243"></a>

<!-- @item PDP-11---@file{config/pdp11/constraints.md} -->

###### PDP-11

Fuente: [`config/pdp11/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/pdp11/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registros de coma flotante `AC0` a `AC3`. Se pueden cargar desde memoria o guardar en ella con una sola instrucción. |
| `d` | Registros generales de número impar (`R1`, `R3` y `R5`). Se usan para multiplicaciones de 16 bits. |
| `D` | Referencia a memoria codificada en el código de operación, sin autoincremento ni autodecremento. |
| `f` | Cualquiera de los registros de coma flotante (`AC0` a `AC5`). |
| `G` | Constante de coma flotante 0. |
| `h` | Registros de coma flotante `AC4` y `AC5`. No se pueden cargar desde memoria ni guardar en ella con una sola instrucción. |
| `I` | Constante entera que cabe en 16 bits. |
| `J` | Constante entera cuyos 16 bits bajos son cero. |
| `K` | Constante entera que no satisface las restricciones `I` ni `J`. |
| `L` | Constante entera 1. |
| `M` | Constante entera −1. |
| `N` | Constante entera 0. |
| `O` | Constantes enteras de 0 a 3. Los desplazamientos de estas magnitudes se realizan como varios desplazamientos de un bit, no como uno solo de longitud variable. |
| `Q` | Referencia a memoria que requiere una palabra adicional, de dirección o desplazamiento, después del código de operación. |
| `R` | Referencia a memoria codificada en el código de operación. |

<!-- @item PowerPC and IBM RS6000---@file{config/rs6000/constraints.md} -->

###### PowerPC e IBM RS/6000

Fuente: [`config/rs6000/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/rs6000/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `r` | Registro de propósito general (GPR), de `r0` a `r31`. |
| `b` | Registro base. Como `r`, pero no admite `r0`, por lo que abarca de `r1` a `r31`. |
| `f` | Registro de coma flotante (FPR), de `f0` a `f31`. |
| `d` | Registro de coma flotante. En la actualidad equivale a `f`; históricamente, `f` era para precisión simple y `d` para precisión doble. |
| `v` | Registro vectorial AltiVec (VR), de `v0` a `v31`. |
| `wa` | Registro VSX (VSR), de `vs0` a `vs63`. Es un FPR (`vs0` a `vs31` corresponden a `f0` a `f31`) o un VR (`vs32` a `vs63` corresponden a `v0` a `v31`). |

Con `wa` se debe usar el modificador de salida `%x` para emitir el número correcto de registro. Por ejemplo:

```c
asm ("xvadddp %x0,%x1,%x2"
     : "=wa" (v1)
     : "wa" (v2), "wa" (v3));
```

No debe usarse `%x` con operandos `v`:

```c
asm ("xsaddqp %0,%1,%2"
     : "=v" (v1)
     : "v" (v2), "v" (v3));
```

<!-- Bloque 0244, md.texi 3385–3397 -->

<a id="bloque-0244"></a>

| Restricción | Operando admitido |
| --- | --- |
| `c` | Registro contador `ctr`. |
| `l` | Registro de enlace `lr`. |
| `x` | Campo 0 del registro de condición, `cr0`. |
| `y` | Cualquier campo del registro de condición, de `cr0` a `cr7`. |

<!-- Bloque 0245, md.texi 3448–3461 -->

<a id="bloque-0245"></a>

| Restricción | Operando admitido |
| --- | --- |
| `I` | Constante de 16 bits con signo. |
| `J` | Constante de 16 bits sin signo desplazada 16 bits a la izquierda. Para constantes `SImode`, utilícese `L` en su lugar. |
| `K` | Constante de 16 bits sin signo. |
| `L` | Constante de 16 bits con signo desplazada 16 bits a la izquierda. |

<!-- Bloque 0246, md.texi 3475–3486 -->

<a id="bloque-0246"></a>

| Restricción | Operando admitido |
| --- | --- |
| `eI` | Constante entera de 34 bits con signo si se admiten instrucciones con prefijo. |
| `eP` | Constante escalar de coma flotante o constante vectorial que se puede cargar en un registro VSX con una sola instrucción con prefijo. |
| `eQ` | Constante IEEE de 128 bits que se puede cargar en un registro VSX con la instrucción `lxvkq`. |

<!-- Bloque 0247, md.texi 3496–3518 -->

<a id="bloque-0247"></a>

| Restricción | Operando admitido |
| --- | --- |
| `m` | Operando de memoria. Normalmente, `m` no admite direcciones que actualicen el registro base. Si se usa también la restricción `<` o `>`, sí se admiten. Por ello, en PowerPC solo es seguro usar `m<>` cuando la sentencia `asm` accede al operando exactamente una vez. La sentencia también debe usar `%U<opno>` como marcador para el indicador de actualización en la instrucción de carga o almacenamiento correspondiente. Por ejemplo: |

```c
asm ("st%U0 %1,%0" : "=m<>" (mem) : "r" (val));
```

es correcto, pero:

```c
asm ("st %1,%0" : "=m<>" (mem) : "r" (val));
```

no lo es.

<!-- Bloque 0248, md.texi 3527–3530 -->

<a id="bloque-0248"></a>

| Restricción | Operando admitido |
| --- | --- |
| `Q` | Operando de memoria direccionado únicamente mediante un registro base. |

<!-- Bloque 0249, md.texi 3535–3538 -->

<a id="bloque-0249"></a>

| Restricción | Operando admitido |
| --- | --- |
| `Z` | Operando de memoria con direccionamiento indexado o indirecto. |

<!-- Bloque 0250, md.texi 3543–3546 -->

<a id="bloque-0250"></a>

| Restricción | Operando admitido |
| --- | --- |
| `a` | Dirección indexada o indirecta. |

<!-- Bloque 0251, md.texi 3557–3972 -->

<a id="bloque-0251"></a>

<!-- @item PRU---@file{config/pru/constraints.md} -->

###### PRU

Fuente: [`config/pru/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/pru/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `I` | Constante entera de 8 bits sin signo. |
| `J` | Constante entera de 16 bits sin signo. |
| `L` | Constante entera de 5 bits sin signo, para recuentos de desplazamiento. |
| `T` | Etiqueta constante del segmento de texto (memoria de programa). |
| `Z` | Constante entera cero. |

<!-- @item RL78---@file{config/rl78/constraints.md} -->

###### RL78

Fuente: [`config/rl78/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/rl78/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `Int3` | Constante entera de 1 a 7. |
| `Int8` | Constante entera de 0 a 255. |
| `J` | Constante entera de −255 a 0. |
| `K` | Constante entera 1. |
| `L` | Constante entera −1. |
| `M` | Constante entera 0. |
| `N` | Constante entera 2. |
| `O` | Constante entera −2. |
| `P` | Constante entera de 1 a 15. |
| `Qbi` | Tipos de comparación incorporados: `eq`, `ne`, `gtu`, `ltu`, `geu` y `leu`. |
| `Qsc` | Tipos de comparación sintéticos: `gt`, `lt`, `ge` y `le`. |
| `Wab` | Referencia a memoria con dirección absoluta. |
| `Wbc` | Referencia a memoria con `BC` como registro base y un desplazamiento opcional. |
| `Wca` | Referencia a memoria que usa `AX`, `BC`, `DE` o `HL` como dirección para llamadas. |
| `Wcv` | Referencia a memoria que usa cualquier par de registros de 16 bits como dirección para llamadas. |
| `Wd2` | Referencia a memoria con `DE` como registro base y un desplazamiento opcional. |
| `Wde` | Referencia a memoria con `DE` como registro base, sin desplazamiento. |
| `Wfr` | Cualquier referencia a memoria a una dirección del espacio lejano. |
| `Wh1` | Referencia a memoria con `HL` como registro base y un desplazamiento opcional de un byte. |
| `Whb` | Referencia a memoria con `HL` como registro base y `B` o `C` como registro índice. |
| `Whl` | Referencia a memoria con `HL` como registro base, sin desplazamiento. |
| `Ws1` | Referencia a memoria con `SP` como registro base y un desplazamiento opcional de un byte. |
| `Y` | Cualquier referencia a memoria a una dirección del espacio cercano. |
| `A` | Registro `AX`. |
| `B` | Registro `BC`. |
| `D` | Registro `DE`. |
| `R` | Registros de `A` a `L`. |
| `S` | Registro `SP`. |
| `T` | Registro `HL`. |
| `Z08W` | Registro de 16 bits `R8`. |
| `Z10W` | Registro de 16 bits `R10`. |
| `Zint` | Registros reservados para interrupciones (`R24` a `R31`). |
| `a` | Registro `A`. |
| `b` | Registro `B`. |
| `c` | Registro `C`. |
| `d` | Registro `D`. |
| `e` | Registro `E`. |
| `h` | Registro `H`. |
| `l` | Registro `L`. |
| `v` | Registros virtuales. |
| `w` | Registro `PSW`. |
| `x` | Registro `X`. |

<!-- @item RISC-V---@file{config/riscv/constraints.md} -->

###### RISC-V

Fuente: [`config/riscv/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/riscv/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `f` | Registro de coma flotante, si está disponible. |
| `I` | Inmediato de 12 bits con signo de tipo I. |
| `J` | Cero entero. |
| `K` | Inmediato de 5 bits sin signo para instrucciones de acceso a CSR. |
| `A` | Dirección contenida en un registro de propósito general. |
| `S` | Restricción que admite una dirección simbólica absoluta. |
| `vr` | Registro vectorial, si está disponible. |
| `vd` | Registro vectorial distinto de `v0`, si está disponible. |
| `vm` | Solo el registro vectorial `v0`, si está disponible. |
| `cr` | Registro de propósito general RVC (`x8` a `x15`). |
| `cf` | Registros de coma flotante RVC (`f8` a `f15`), si están disponibles. Con `zfinx` se reutilizan registros de propósito general como registros de coma flotante. |
| `cR` | Par de registros de propósito general RVC, uno par y otro impar. |
| `R` | Par de registros de propósito general, uno par y otro impar. |

<!-- @item RX---@file{config/rx/constraints.md} -->

###### RX

Fuente: [`config/rx/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/rx/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `Q` | Dirección que no usa direccionamiento indirecto por registro ni preincremento, postincremento, predecremento o postdecremento. |
| `Symbol` | Referencia a un símbolo. |
| `Int08` | Constante de −256 a 255, ambos inclusive. |
| `Sint08` | Constante de −128 a 127, ambos inclusive. |
| `Sint16` | Constante de −32768 a 32767, ambos inclusive. |
| `Sint24` | Constante de −8388608 a 8388607, ambos inclusive. |
| `Uint04` | Constante de 0 a 15, ambos inclusive. |

<!-- @item S/390 and zSeries---@file{config/s390/s390.h} -->

###### S/390 y zSeries

Fuente: [`config/s390/s390.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/s390/s390.h).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro de direcciones: cualquier registro de propósito general excepto `r0`. |
| `c` | Registro de códigos de condición. |
| `d` | Registro de datos: cualquier registro de propósito general. |
| `f` | Registro de coma flotante. |
| `I` | Constante de 8 bits sin signo (0 a 255). |
| `J` | Constante de 12 bits sin signo (0 a 4095). |
| `K` | Constante de 16 bits con signo (−32768 a 32767). |
| `L` | Valor apto como desplazamiento.<br>`(0..4095)`: para un desplazamiento corto.<br>`(−524288..524287)`: para un desplazamiento largo. |
| `M` | Constante entera de valor `0x7fffffff`. |
| `N` | Restricción de varias letras seguida de cuatro caracteres de parámetro.<br>`0..9:`: Número de la parte, contando de la más significativa a la menos significativa.<br>`H,Q:`: Modo de la parte.<br>`D,S,H:`: Modo del operando que contiene esa parte.<br>`0,F:`: Valor de las otras partes (`F` indica que todos sus bits están a uno). La restricción se cumple si la parte indicada de una constante tiene un valor distinto del de sus otras partes. |
| `Q` | Referencia a memoria sin registro índice y con desplazamiento corto. |
| `R` | Referencia a memoria con registro índice y desplazamiento corto. |
| `S` | Referencia a memoria sin registro índice pero con desplazamiento largo. |
| `T` | Referencia a memoria con registro índice y desplazamiento largo. |
| `U` | Puntero con desplazamiento corto. |
| `W` | Puntero con desplazamiento largo. |
| `Y` | Operando de recuento de desplazamiento. |

<!-- @need 1000 -->

<!-- @item SPARC---@file{config/sparc/sparc.h} -->

###### SPARC

Fuente: [`config/sparc/sparc.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/sparc/sparc.h).

| Restricción | Operando admitido |
| --- | --- |
| `f` | Registro de coma flotante en SPARC-V8 y registro de coma flotante de la mitad inferior en SPARC-V9. |
| `e` | Registro de coma flotante. En SPARC-V8 equivale a `f`; en SPARC-V9 abarca los registros de coma flotante de ambas mitades. |
| `c` | Registro de códigos de condición de coma flotante. |
| `d` | Registro de coma flotante de la mitad inferior. Solo es válido en SPARC-V9 si está disponible el conjunto de instrucciones VIS. |
| `b` | Registro de coma flotante. Solo es válido en SPARC-V9 si está disponible el conjunto de instrucciones VIS. |
| `h` | Registro global o de salida de 64 bits para SPARC-V8+. |
| `C` | Constante con todos los bits a uno, para coma flotante. |
| `A` | Constante de 5 bits con signo. |
| `D` | Constante vectorial. |
| `I` | Constante de 13 bits con signo. |
| `J` | Cero. |
| `K` | Constante de 32 bits con los 12 bits bajos a cero, que se puede cargar mediante `sethi`. |
| `L` | Constante dentro del intervalo de la instrucción `movcc`: inmediato de 11 bits con signo. |
| `M` | Constante dentro del intervalo de la instrucción `movrcc`: inmediato de 10 bits con signo. |
| `N` | Como `K`, pero comprueba que todos los bits por encima de los 32 inferiores sean cero. Debe usarse en vez de `K` para modos más anchos que `SImode`. |
| `O` | Constante 4096. |
| `G` | Cero de coma flotante. |
| `H` | Constante de 13 bits con signo, extendida con signo a 32 o 64 bits. |
| `P` | Constante −1. |
| `Q` | Constante de coma flotante cuya representación entera se puede cargar en un registro entero mediante una sola instrucción `sethi`. |
| `R` | Constante de coma flotante cuya representación entera se puede cargar en un registro entero mediante una sola instrucción `mov`. |
| `S` | Constante de coma flotante cuya representación entera se puede cargar en un registro entero mediante una secuencia `high/lo_sum`. |
| `T` | Dirección de memoria alineada a 8 bytes. |
| `W` | Dirección de memoria para registros de la restricción `e`. |
| `w` | Dirección de memoria con solo un registro base. |
| `Y` | Cero vectorial. |

<!-- @item TI C6X family---@file{config/c6x/constraints.md} -->

###### TI C6X

Fuente: [`config/c6x/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/c6x/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Banco de registros A (`A0` a `A31`). |
| `b` | Banco de registros B (`B0` a `B31`). |
| `A` | Registros de predicado del banco A: `A0` a `A2` en C64X y posteriores; `A1` y `A2` en los demás. |
| `B` | Registros de predicado del banco B (`B0` a `B2`). |
| `C` | Registro del banco B cuyo valor puede cambiar en una llamada (`B0` a `B9` y `B16` a `B31`). |
| `Da` | Banco de registros A, salvo los registros de predicado: `A3` a `A31`, más `A0` si es anterior a C64X. |
| `Db` | Banco de registros B, salvo los registros de predicado (`B3` a `B31`). |
| `Iu4` | Constante entera de 0 a 15. |
| `Iu5` | Constante entera de 0 a 31. |
| `In5` | Constante entera de −31 a 0. |
| `Is5` | Constante entera de −16 a 15. |
| `I5x` | Constante entera utilizable como operando de `ADDA` o `SUBA`. |
| `IuB` | Constante entera de 0 a 65535. |
| `IsB` | Constante entera de −32768 a 32767. |
| `IsC` | Constante entera de −2²⁰ a 2²⁰ − 1. |
| `Jc` | Constante entera que es una máscara válida para la instrucción `clr`. |
| `Js` | Constante entera que es una máscara válida para la instrucción `set`. |
| `Q` | Ubicación de memoria con un registro base del banco A. |
| `R` | Ubicación de memoria con un registro base del banco B. |

<!-- Bloque 0252, md.texi 3990–4005 -->

<a id="bloque-0252"></a>

| Restricción | Operando admitido |
| --- | --- |
| `Z` | Registro `B14`, también llamado `DP`. |

<!-- @item Visium---@file{config/visium/constraints.md} -->

###### Visium

Fuente: [`config/visium/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/visium/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `b` | Registro EAM `mdb`. |
| `c` | Registro EAM `mdc`. |
| `f` | Registro de coma flotante. |

<!-- Bloque 0253, md.texi 4010–4059 -->

<a id="bloque-0253"></a>

| Restricción | Operando admitido |
| --- | --- |
| `l` | Registro general distinto de `r29`, `r30` y `r31`. |
| `t` | Registro `r1`. |
| `u` | Registro `r2`. |
| `v` | Registro `r3`. |
| `G` | Constante de coma flotante `0.0`. |
| `J` | Constante entera de 0 a 65535 (inmediato de 16 bits). |
| `K` | Constante entera de 1 a 31 (inmediato de 5 bits). |
| `L` | Constante entera de −65535 a −1 (inmediato negativo de 16 bits). |
| `M` | Constante entera −1. |
| `O` | Constante entera 0. |
| `P` | Constante entera 32. |

<!-- @item x86 family---@file{config/i386/constraints.md} -->

###### x86

Fuente: [`config/i386/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/i386/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `R` | Registro clásico: uno de los ocho registros enteros disponibles en todos los procesadores i386 (`a`, `b`, `c`, `d`, `si`, `di`, `bp` y `sp`). |
| `q` | Cualquier registro accesible como `rl`: `a`, `b`, `c` y `d` en modo de 32 bits, o cualquier registro entero en modo de 64 bits. |
| `Q` | Cualquier registro accesible como `rh`: `a`, `b`, `c` y `d`. |

<!-- Bloque 0254, md.texi 4065–4122 -->

<a id="bloque-0254"></a>

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro `a`. |
| `b` | Registro `b`. |
| `c` | Registro `c`. |
| `d` | Registro `d`. |
| `S` | Registro `si`. |
| `D` | Registro `di`. |
| `A` | Registros `a` y `d`. Esta clase se usa para instrucciones que devuelven un resultado de doble palabra en el par `ax:dx`. Los valores de una sola palabra se asignan a `ax` o a `dx`. Por ejemplo, en i386, el código siguiente implementa `rdtsc`: |

```c
unsigned long long rdtsc (void)
{
  unsigned long long tick;
  __asm__ __volatile__("rdtsc":"=A"(tick));
  return tick;
}
```

Esta forma es incorrecta en x86-64, ya que `tick` se asignaría a `ax` o a `dx`. En su lugar se debe usar esta variante:

```c
unsigned long long rdtsc (void)
{
  unsigned int tickl, tickh;
  __asm__ __volatile__("rdtsc":"=a"(tickl),"=d"(tickh));
  return ((unsigned long long)tickh << 32)|tickl;
}
```

| Restricción | Operando admitido |
| --- | --- |
| `U` | Registros enteros que una llamada puede alterar. |
| `f` | Cualquier registro de la pila de coma flotante del 80387. |
| `t` | Cima de la pila de coma flotante del 80387 (`%st(0)`). |
| `u` | Segundo registro desde la cima de la pila de coma flotante del 80387 (`%st(1)`). |

<!-- Bloque 0255, md.texi 4130–4139 -->

<a id="bloque-0255"></a>

| Restricción | Operando admitido |
| --- | --- |
| `y` | Cualquier registro MMX. |
| `x` | Cualquier registro SSE. |
| `v` | Cualquier registro SSE que pueda codificarse con EVEX (`%xmm0-%xmm31`). |

<!-- Bloque 0256, md.texi 4144–4147 -->

<a id="bloque-0256"></a>

| Restricción | Operando admitido |
| --- | --- |
| `Yz` | Primer registro SSE (`%xmm0`). |

<!-- Bloque 0257, md.texi 4213–4232 -->

<a id="bloque-0257"></a>

| Restricción | Operando admitido |
| --- | --- |
| `I` | Constante entera de 0 a 31, para desplazamientos de 32 bits. |
| `J` | Constante entera de 0 a 63, para desplazamientos de 64 bits. |
| `K` | Constante entera de 8 bits con signo. |
| `L` | `0xFF` o `0xFFFF`, para usar `andsi` como movimiento con extensión con ceros. |
| `M` | 0, 1, 2 o 3 (desplazamientos para la instrucción `lea`). |
| `N` | Constante entera de 8 bits sin signo, para las instrucciones `in` y `out`. |

<!-- Bloque 0258, md.texi 4237–4376 -->

<a id="bloque-0258"></a>

| Restricción | Operando admitido |
| --- | --- |
| `G` | Constante estándar de coma flotante del 80387. |
| `C` | Operando constante cero de SSE. |
| `e` | Constante entera de 32 bits con signo o referencia simbólica que se sabe que cabe en ese intervalo, para operandos inmediatos de instrucciones x86-64 que extienden el signo. |
| `We` | Constante entera de 32 bits con signo o referencia simbólica que se sabe que cabe en ese intervalo, para conversiones con extensión de signo que requieren inmediatos de un modo distinto de `VOIDmode`. |
| `Wz` | Constante entera de 32 bits sin signo o referencia simbólica que se sabe que cabe en ese intervalo, para conversiones con extensión con ceros que requieren inmediatos de un modo distinto de `VOIDmode`. |
| `Wd` | Constante entera de 128 bits cuyas palabras alta y baja de 64 bits satisfacen ambas la restricción `e`. |
| `Ws` | Referencia simbólica o a una etiqueta. El modificador `%p` permite emitir el símbolo sin adornos. |
| `Z` | Constante entera de 32 bits sin signo o referencia simbólica que se sabe que cabe en ese intervalo, para operandos inmediatos de instrucciones x86-64 que extienden con ceros. |
| `Tv` | Operando de dirección VSIB. |
| `Ts` | Operando de dirección sin registro de segmento. |

<!-- @item Xstormy16---@file{config/stormy16/stormy16.h} -->

###### Xstormy16

Fuente: [`config/stormy16/stormy16.h`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/stormy16/stormy16.h).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro `r0`. |
| `b` | Registro `r1`. |
| `c` | Registro `r2`. |
| `d` | Registro `r8`. |
| `e` | Registros `r0` a `r7`. |
| `t` | Registros `r0` y `r1`. |
| `y` | Registro de acarreo. |
| `z` | Registros `r8` y `r9`. |
| `I` | Constante de 0 a 3, ambos inclusive. |
| `J` | Constante con exactamente un bit a uno. |
| `K` | Constante con exactamente un bit a cero. |
| `L` | Constante de 0 a 255, ambos inclusive. |
| `M` | Constante de −255 a 0, ambos inclusive. |
| `N` | Constante de −3 a 0, ambos inclusive. |
| `O` | Constante de 1 a 4, ambos inclusive. |
| `P` | Constante de −4 a −1, ambos inclusive. |
| `Q` | Referencia a memoria para apilar un valor. |
| `R` | Referencia a memoria para extraer un valor de la pila. |
| `S` | Referencia a memoria cuya dirección es una constante de valor conocido. |
| `T` | Registro indicado por `Rx` (aún no implementado). |
| `U` | Constante fuera del intervalo de 2 a 15, ambos inclusive. |
| `Z` | Constante 0. |

<!-- @item Xtensa---@file{config/xtensa/constraints.md} -->

###### Xtensa

Fuente: [`config/xtensa/constraints.md`](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/config/xtensa/constraints.md).

| Restricción | Operando admitido |
| --- | --- |
| `a` | Registro de propósito general de 32 bits. |
| `b` | Registro booleano de un bit. |
| `A` | Registro acumulador de 40 bits de MAC16. |
| `I` | Constante entera de 12 bits con signo para instrucciones `MOVI`. |
| `J` | Constante entera de 8 bits con signo para instrucciones `ADDI`. |
| `K` | Constante entera válida para instrucciones `BccI`. |
| `L` | Constante sin signo válida para instrucciones `BccUI`. |

<!-- Bloque 0259, md.texi 4480–4480 -->

<a id="bloque-0259"></a>

<!-- Bloque 0260, md.texi 8787–8790 -->

<a id="bloque-0260"></a>

<!-- @c Each of the following nodes are wrapped in separate -->

<!-- @c "@ifset INTERNALS" to work around memory limits for the default -->

<!-- @c configuration in older tetex distributions.  Known to not work: -->

<!-- @c tetex-1.0.7, known to work: tetex-2.0.2. -->

<!-- Bloque 0261, md.texi 11823–11823 -->

<a id="bloque-0261"></a>

<!-- Bloque 0262, extend.texi 13012–13225 -->

<a id="bloque-0262"></a>

<!-- @raisesections -->

<!-- @node Asm constexprs -->

<!-- @subsection C++11 Constant Expressions instead of String Literals -->

#### 6.11.4. Expresiones constantes de C++11 en lugar de literales de cadena

En C++ con `-std=gnu++11` o posterior, las cadenas de la sintaxis de `asm` (la plantilla de ensamblador, las restricciones y la lista de elementos alterados) se pueden especificar mediante expresiones constantes en tiempo de compilación entre paréntesis o mediante literales de cadena. Los paréntesis que rodean una expresión de este tipo son obligatorios. La expresión constante puede devolver un contenedor con funciones miembro `data ()` y `size ()`, con reglas similares a las del mensaje de `static_assert` de C++26. Las cadenas se convierten al juego de caracteres del código fuente. Cuando esta función está disponible, se predefine la macro del preprocesador `__GXX_CONSTEXPR_ASM__`.

La extensión está disponible tanto en `asm` básico como en `asm` extendido.

```cpp
#include <string>
constexpr std::string_view genfoo() { return "foo"; }

void function()
{
  asm((genfoo()));
}
```

<!-- @node Asm Labels -->

<!-- @subsection Controlling Names Used in Assembler Code -->

#### 6.11.5. Control de los nombres usados en ensamblador

<!-- @cindex assembler names for identifiers -->

<!-- @cindex names used in assembler code -->

<!-- @cindex identifiers, names in assembler code -->

Para especificar el nombre que se usará en ensamblador para una función o variable de C, escríbase `asm` (o `__asm__`) después del declarador. Se debe comprobar que los nombres elegidos no entren en conflicto con otros símbolos del ensamblador ni hagan referencia a registros.

**Nombres de ensamblador para datos**

Este ejemplo muestra cómo indicar el nombre en ensamblador de un dato:

```c
int foo asm ("myfoo") = 2;
```

<!-- @noindent -->

Esto indica que en ensamblador se debe usar `myfoo` como nombre de la variable `foo` en lugar del habitual `_foo`.

En los sistemas que normalmente anteponen un guion bajo al nombre de una variable de C, esta función permite definir para el enlazador nombres que no empiezan por guion bajo.

GCC no admite esta función para variables locales no estáticas, pues no tienen nombre en ensamblador. Si se desea colocar la variable en un registro concreto, véase [Variables en registros específicos](#6116-variables-en-registros-específicos).

**Nombres de ensamblador para funciones**

Para especificar el nombre en ensamblador de una función, escríbase una declaración antes de su definición y póngase `asm` en la declaración, así:

```c
int func (int x, int y) asm ("MYFUNC");
     
int func (int x, int y)
{
   /* ... */
```

> **Nota de edición:** el ejemplo se conserva tal como figura en el Texinfo de GCC 16.1.0, sin llave de cierre.

<!-- @noindent -->

Esto indica que el nombre de la función `func` en ensamblador debe ser `MYFUNC`.

<!-- @node Explicit Register Variables -->

<!-- @subsection Variables in Specified Registers -->

#### 6.11.6. Variables en registros específicos

<!-- @anchor{Explicit Reg Vars} -->

<!-- @cindex explicit register variables -->

<!-- @cindex variables in specified registers -->

<!-- @cindex specified registers -->

GNU C permite asociar registros físicos concretos a variables de C. En casi todos los casos, dejar que el compilador asigne los registros produce el mejor código. En circunstancias poco habituales, no obstante, se necesita un control más fino sobre dónde se almacena una variable.

Se pueden asociar a un registro tanto las variables globales como las locales. Los efectos de esa asociación difieren mucho, como se explica a continuación.

<!--
@menu
* Global Register Variables::   Variables declared at global scope.
* Local Register Variables::    Variables declared within a function.
* Hard Register Constraints::   Operands forced into specific machine registers.
@end menu
-->

- [Variables de registro globales](#61161-definición-de-variables-de-registro-globales)
- [Variables de registro locales](#61162-especificación-de-registros-para-variables-locales)
- [Restricciones de registros físicos](#61163-restricciones-de-registros-físicos)

<!-- @node Global Register Variables -->

<!-- @subsubsection Defining Global Register Variables -->

##### 6.11.6.1. Definición de variables de registro globales

<!-- @anchor{Global Reg Vars} -->

<!-- @cindex global register variables -->

<!-- @cindex registers, global variables in -->

<!-- @cindex registers, global allocation -->

Así se puede definir una variable de registro global y asociarla a un registro concreto:

```c
register int *foo asm ("r12");
```

<!-- @noindent -->

Aquí `r12` es el nombre del registro que se debe usar. La sintaxis es la misma que para una variable de registro local, pero la declaración de una global aparece fuera de una función. La palabra clave `register` es obligatoria y no se puede combinar con `static`. El nombre del registro debe ser válido en la plataforma objetivo.

No se deben utilizar calificadores de tipo como `const` y `volatile`, ya que el resultado puede ser distinto del esperado. En particular, `volatile` no impide del todo que el compilador optimice los accesos al registro.

Los registros son un recurso escaso en la mayoría de los sistemas y suele obtenerse mejor código si el compilador gestiona su uso. En casos especiales puede convenir reservar alguno globalmente. Por ejemplo, puede ser útil en intérpretes de lenguajes de programación que acceden con mucha frecuencia a un par de variables globales.

Tras definir una variable de registro global, en la unidad de compilación actual se cumple lo siguiente:

<!-- @itemize @bullet -->

- **Si el registro se preserva entre llamadas, se altera la ABI de llamada:** después de asignar la variable, el registro no se restaura en los epílogos de las funciones. Por tanto, las funciones no pueden retornar con seguridad a llamantes que supongan la ABI estándar.

- **Si el registro puede alterarse en una llamada:** las llamadas a funciones que usan la ABI estándar pueden perder el contenido de la variable. El compilador puede generar llamadas de este tipo aunque no aparezcan en el programa original, por ejemplo, al usar funciones de `libgcc` para suplir instrucciones no disponibles.

- **Acceso y asignación:** los accesos se pueden optimizar como de costumbre y el registro sigue disponible para asignarse y usarse en cálculos, siempre que no se alteren los valores observables de la variable.

- **Acceso desde ensamblador en línea:** debe comunicarse al compilador mediante [restricciones](#6113-restricciones-de-los-operandos-de-asm). El acceso desde `asm` básico no está admitido.

<!-- @end itemize -->

Estos puntos **solo** se aplican al código compilado con la definición. El comportamiento del código que solo se enlaza, como el procedente de bibliotecas, no cambia.

Para recompilar archivos fuente que no usan la variable global de registro y evitar que empleen el registro para otros fines, no hace falta añadirles la declaración. Basta reservar el registro con la opción [`-ffixed-reg`](03-18-generacion-codigo.md).

**Declaración de la variable**

Las variables de registro globales no pueden tener valores iniciales, pues un archivo ejecutable no tiene un medio de proporcionar el contenido inicial de un registro.

Al elegir un registro, úsese uno que las llamadas a funciones suelan guardar y restaurar en esa máquina. Así, el código que desconoce la reserva, como las rutinas de biblioteca, lo restaurará antes de retornar.

En máquinas con ventanas de registros, el registro global elegido no debe verse afectado implícitamente por el mecanismo de llamada a funciones.

**Uso de la variable**

<!-- @cindex @code{qsort}, and global register variables -->

Al llamar a rutinas que desconocen la reserva, actúese con cuidado si estas llaman a su vez a código que usa los registros reservados. Por ejemplo, `qsort` de la biblioteca del sistema puede alterar los registros mientras se ejecuta. Si se eligieron registros adecuados, los restaurará antes de retornar, pero **no** antes de llamar a su función de comparación. En consecuencia, esta no podrá contar con los valores globales salvo que se recompile el propio `qsort`.

Tampoco es seguro acceder a las variables de registro globales desde manejadores de señales ni desde más de un hilo de ejecución. A menos que se recompilen expresamente para esa tarea, las rutinas de biblioteca pueden usar el registro temporalmente para otros fines. Como no está reservado en exclusiva para la variable, un manejador de señal asíncrona podría observar en él valores temporales ajenos.

<!-- @cindex register variable after @code{longjmp} -->

<!-- @cindex global register after @code{longjmp} -->

<!-- @cindex value after @code{longjmp} -->

<!-- @findex longjmp -->

<!-- @findex setjmp -->

En la mayoría de las máquinas, `longjmp` restaura cada variable de registro global al valor que tenía en el momento de `setjmp`. Sin embargo, en algunas máquinas `longjmp` no cambia dichos valores. Para que el código sea portable, la función que llama a `setjmp` debe guardar esos valores y restaurarlos al volver mediante `longjmp`. Así, el resultado será el mismo independientemente de lo que haga `longjmp`.

<!-- Bloque 0263, extend.texi 13226–13481 -->

<a id="bloque-0263"></a>

<!-- @node Local Register Variables -->

<!-- @subsubsection Specifying Registers for Local Variables -->

##### 6.11.6.2. Especificación de registros para variables locales

<!-- @anchor{Local Reg Vars} -->

<!-- @cindex local variables, specifying registers -->

<!-- @cindex specifying registers for local variables -->

<!-- @cindex registers for local variables -->

Así se puede definir una variable de registro local y asociarla a un registro concreto:

```c
register int *foo asm ("r12");
```

<!-- @noindent -->

Aquí `r12` es el nombre del registro que se debe usar. La sintaxis es la misma que para variables de registro globales, pero la declaración de una local aparece dentro de una función. La palabra clave `register` es obligatoria y no se puede combinar con `static`. El nombre del registro debe ser válido en la plataforma objetivo.

No se deben utilizar calificadores de tipo como `const` y `volatile`, ya que el resultado puede ser distinto del esperado. En particular, con `const` el compilador puede sustituir la variable por su inicializador en sentencias `asm`. Eso puede hacer que el operando aparezca en otro registro.

Como con las variables de registro globales, se recomienda elegir un registro que las llamadas suelan guardar y restaurar en esa máquina, para que las rutinas de biblioteca no lo alteren.

El único uso admitido de esta función es indicar registros para los operandos de entrada y salida de [`asm` extendido](#asm-extendido). Puede ser necesario cuando las restricciones de la máquina no bastan para seleccionar el registro deseado. Para forzar un operando a un registro, créese una variable local e indíquese el nombre del registro tras su declaración. Luego úsese la variable como operando de `asm` y especifíquese una letra de restricción que admita ese registro:

```c
register int *p1 asm ("r0") = ...;
register int *p2 asm ("r1") = ...;
register int *result asm ("r0");
asm ("sysint" : "=r" (result) : "0" (p1), "r" (p2));
```

**Advertencia:** en el ejemplo anterior, el código posterior podría alterar un registro como `r0`, bien mediante llamadas directas, bien mediante llamadas de biblioteca generadas para operadores aritméticos sobre otras variables, por ejemplo al inicializar `p2`. En ese caso, utilícense variables temporales para las expresiones entre asignaciones de registros:

```c
int t1 = ...;
register int *p1 asm ("r0") = ...;
register int *p2 asm ("r1") = t1;
register int *result asm ("r0");
asm ("sysint" : "=r" (result) : "0" (p1), "r" (p2));
```

Definir una variable de registro no reserva el registro. Salvo al invocar el `asm` extendido, no se garantiza el contenido del registro indicado. Por eso los usos siguientes están expresamente **fuera de lo admitido**. Si parecen funcionar, es por casualidad y pueden dejar de hacerlo por cambios en el código circundante que parezcan ajenos, o incluso por pequeños cambios de optimización en una futura versión de GCC:

<!-- @itemize @bullet -->

- Pasar parámetros hacia o desde `asm` básico.

- Pasar parámetros hacia o desde `asm` extendido sin usar operandos de entrada o salida.

- Pasar parámetros hacia o desde rutinas escritas en ensamblador (u otros lenguajes) con convenciones de llamada no estándar.

<!-- @end itemize -->

Algunos desarrolladores usan variables de registro locales para intentar mejorar la asignación de registros de GCC, sobre todo en funciones grandes. En ese caso, el nombre del registro es en esencia una sugerencia al asignador. Aunque en ocasiones se obtiene mejor código, el resultado depende del asignador y los optimizadores. Como no se garantiza que la mejora se mantenga, se desaconseja ese uso.

En MIPS hay un uso relacionado de las variables de registro locales, con características algo distintas. Véase [Particularidades del coprocesador MIPS](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gccint/MIPS-Coprocessors.html).

<!-- @node Hard Register Constraints -->

<!-- @subsubsection Hard Register Constraints -->

##### 6.11.6.3. Restricciones de registros físicos

Las restricciones de registros físicos son otra manera de forzar los operandos de `asm` en línea a registros concretos de la máquina. Se parecen al `asm` de registro, pero no son lo mismo: `asm` de registro vincula una variable a un registro, mientras que la restricción vincula un operando de `asm`. Supóngase que, en cierto objetivo, `r4` es un registro de propósito general, `f5` uno de coma flotante y `v6` uno vectorial.

```c
int x;
int y __attribute__ ((vector_size (16)));
...
asm ("some instructions"
     : "={r4}" (x)
     : "{f5}" (42.0), "{v6}" (y));
```

Para el `asm` en línea, la variable `x` queda vinculada al registro `r4`, `y` se carga en `v6` y la constante `42.0` se carga en el registro de coma flotante `f5`.

Una diferencia importante es que las restricciones de registros físicos se indican justo donde deben aplicarse, en el propio `asm` en línea. Eso puede facilitar la lectura del código.

**Uso**

Cada operando de entrada se carga en el registro indicado por su restricción. Cada registro físico solo puede aparecer una vez entre las entradas de una misma alternativa. Estas restricciones son, por tanto, más estrictas que `asm` de registro, que permite que varias entradas compartan registro, como en:

```c
int x;
register int y asm ("0") = ...;
asm ("" : "=r" (x) : "r" (y), "r" (y));
```

O incluso:

```c
register int x asm ("0") = 42;
register int y asm ("0") = 24;
asm ("" : "=r" (x) : "r" (x), "r" (y));
```

El equivalente con restricciones de registros físicos no es válido, para evitar errores difíciles de detectar.

Del mismo modo, dos salidas no pueden compartir registro en una misma alternativa. Por tanto, este ejemplo no es válido:

```c
int x, y;
asm ("" : "={r4}" (x), "={r4}" (y));  // invalid
```

Esto también se aplica a `asm` de registro. Además, si interviene una restricción de registro físico, cada salida debe referirse a un objeto distinto. Por ejemplo, en el caso siguiente se asignan dos registros al objeto `x`:

```c
int x;
asm ("" : "=r" (x), "=r" (x));
```

Esto no se admite con restricciones de registros físicos para evitar errores difíciles de detectar. Se rechaza el código aunque solo uno de los operandos de salida tenga una restricción de ese tipo, pues la asignación al objeto sigue siendo ambigua.

```c
int x;
asm ("" : "=r" (x), "={1}" (x));  // invalid
```

El registro físico correspondiente debe admitir el tipo del operando.

La restricción puede referirse a cualquier registro general, de coma flotante o vectorial, salvo a un registro fijo como el puntero de pila. El conjunto de registros admitidos depende del objetivo, como en `asm` de registro. El nombre indicado debe ser válido en el objetivo. Algunos objetivos admiten varios nombres para el mismo registro, que indican tamaños diferentes. Por ejemplo, en x86-64 `rcx`, `ecx` y `cx` son nombres del mismo registro con tamaños distintos. Al usar uno de esos nombres en la restricción, el operando determina el tamaño real del registro. Por ejemplo:

```c
long x;
asm ("mov\t$42, %0" : "={ecx}" (x));
```

Aunque la restricción menciona `ecx`, se usará `rcx`, ya que en x86-64 un `long` ocupa 8 bytes en este ejemplo. Esto concuerda con `asm` de registro, donde se podría escribir:

```c
register long x asm ("ecx");
```

**Interacción con `asm` de registro**

Una combinación de ambos mecanismos como la siguiente:

```c
register int x asm ("r4") = 42;
int y;
asm ("" : "={r5}" (y) : "r" (x));
```

es válida.

Si un operando usa `asm` de registro y su restricción indica un registro físico, ambos deben referirse al mismo registro. Por tanto:

```c
register int x asm ("r4");
asm ("" : "={r4}" (x));
```

es válido y

```c
register int x asm ("r4");
asm ("" : "={r5}" (x));  // invalid
```

no es válido.

No solo las llamadas pueden alterar el registro de una variable declarada con `asm` de registro; también puede hacerlo el `asm` en línea en combinación con restricciones de registros físicos. Por ejemplo, en lo siguiente:

```c
register int x asm ("r5") = 42;
int y;
asm ("" : "={r5}" (y));
asm ("" : "+r" (x));
```

la variable `x` se materializa antes del primer `asm` en línea, que escribe en `r5` y por tanto altera `x`. El `asm` posterior lee ese valor.

**Limitaciones**

Por ahora no se admiten registros fijos en estas restricciones. Por tanto, construcciones como:

```c
register void *x asm ("rsp");
asm ("" : "=r" (x));
```

no se admiten. Esta limitación podría levantarse.

Tampoco se admiten varias restricciones de registro físico en una sola alternativa, ni combinar en ella restricciones de registro físico con restricciones de registro ordinarias.

> **Nota de edición:** el manual enuncia la limitación final de este modo, aunque los ejemplos del propio apartado muestran varias restricciones de registro físico en una misma sentencia. Se conserva la redacción del original y se deja el alcance exacto de la limitación para revisión.

<!-- Bloque 0264, extend.texi 13482–13706 -->

<a id="bloque-0264"></a>

<!-- @node Size of an asm -->

<!-- @subsection Size of an @code{asm} -->

#### 6.11.7. Tamaño de una sentencia `asm`

En algunos objetivos, GCC debe llevar la cuenta del tamaño de cada instrucción para generar código correcto. Como solo el ensamblador conoce la longitud final del código producido por una sentencia `asm`, GCC la estima. Para ello, cuenta las instrucciones de su plantilla y multiplica esa cantidad por la longitud de la instrucción más larga que admite el procesador. Al contarlas, supone que cada salto de línea o separador de sentencias admitido por el ensamblador, normalmente `;`, marca el fin de una instrucción.

Normalmente, la estimación basta para generar código correcto. Sin embargo, puede resultar insuficiente si se usan pseudoinstrucciones o macros de ensamblador que se expanden a varias instrucciones reales, o directivas que ocupan más espacio en el archivo objeto que una sola instrucción. En tal caso, el ensamblador puede emitir un diagnóstico indicando que una etiqueta está fuera de alcance.

<!-- @cindex @code{asm inline} -->

El tamaño también se usa para decidir la integración en línea. Si se usa `asm inline` en vez de `asm`, para ese fin se adopta el tamaño mínimo, con independencia de cuántas instrucciones haya estimado GCC.

<!-- @node Syntax Extensions -->

<!-- @section Other Extensions to C Syntax -->

## 6.12. Otras extensiones a la sintaxis de C

GNU C admite tradicionalmente numerosas extensiones a la sintaxis de C estándar. Algunas se crearon por compatibilidad con otros compiladores o para facilitar la compatibilidad con el C tradicional. Otras se han incorporado a versiones posteriores de las normas de C o C++, mientras que algunas siguen siendo específicas de GNU C.

<!--
@menu
* Statement Exprs::     Putting statements and declarations inside expressions.
* Local Labels::        Labels local to a block.
* Labels as Values::    Getting pointers to labels, and computed gotos.
* Nested Functions::    Nested functions in GNU C.
* Typeof::              @code{typeof}: referring to the type of an expression.
* _Countof::            Determining the number of elements of arrays
* _Maxof and _Minof::   The maximum and minimum representable values of a type.
* Offsetof::            Special syntax for @code{offsetof}.
* Alignment::           Determining the alignment of a function, type or variable.
* Enum Extensions::     Forward declarations and specifying the underlying type.
* Boolean Type::	Support for the @code{_Bool} keyword.
* Variadic Macros::     Macros with a variable number of arguments.
* Conditionals::        Omitting the middle operand of a @samp{?:} expression.
* Case Ranges::         `case 1 ... 9' and such.
* Mixed Labels and Declarations::  Mixing declarations, labels and code.
* C++ Comments::        C++ comments are recognized.
* Escaped Newlines::    Slightly looser rules for escaped newlines.
* Hex Floats::          Hexadecimal floating-point constants.
* Binary constants::    Binary constants using the @samp{0b} prefix.
* Dollar Signs::        Dollar sign is allowed in identifiers.
* Character Escapes::   @samp{\e} stands for the character @key{ESC}.
* Raw String Literals::	C++ raw string literals are supported in C.
* Alternate Keywords::  @code{__const__}, @code{__asm__}, etc., for header files.
* Function Names::      Printable strings which are the name of the current
                        function.
@end menu
-->

- [Sentencias y declaraciones en expresiones](#6121-sentencias-y-declaraciones-en-expresiones)
- [Etiquetas declaradas localmente](#6122-etiquetas-declaradas-localmente)
- [Etiquetas como valores](#6123-etiquetas-como-valores)
- [Funciones anidadas](#6124-funciones-anidadas)
- [Referencia a un tipo con `typeof`](#6125-referencia-a-un-tipo-con-typeof)
- [Determinación del número de elementos de un array](#6126-determinación-del-número-de-elementos-de-un-array)
- [Valores máximo y mínimo representables de un tipo](#6127-valores-máximo-y-mínimo-representables-de-un-tipo)
- [Compatibilidad con `offsetof`](#6128-compatibilidad-con-offsetof)
- [Determinación de la alineación de funciones, tipos o variables](#6129-determinación-de-la-alineación-de-funciones-tipos-o-variables)
- [Extensiones a las declaraciones de tipos `enum`](#61210-extensiones-a-las-declaraciones-de-tipos-enum)
- [Compatibilidad con el tipo `_Bool`](#61211-compatibilidad-con-el-tipo-_bool)
- [Macros con un número variable de argumentos](#61212-macros-con-un-número-variable-de-argumentos)
- [Expresiones condicionales con operandos omitidos](#61213-expresiones-condicionales-con-operandos-omitidos)
- [Intervalos en etiquetas `case`](#61214-intervalos-en-etiquetas-case)
- [Combinación de declaraciones, etiquetas y código](#61215-combinación-de-declaraciones-etiquetas-y-código)
- [Comentarios al estilo de C++](#61216-comentarios-al-estilo-de-c)
- [Reglas más flexibles para saltos de línea escapados](#61217-reglas-más-flexibles-para-saltos-de-línea-escapados)
- [Números de coma flotante hexadecimales](#61218-números-de-coma-flotante-hexadecimales)
- [Constantes binarias con el prefijo `0b`](#61219-constantes-binarias-con-el-prefijo-0b)
- [Signos de dólar en nombres de identificadores](#61220-signos-de-dólar-en-nombres-de-identificadores)
- [El carácter `ESC` en las constantes](#61221-el-carácter-esc-en-las-constantes)
- [Literales de cadena sin escapes](#61222-literales-de-cadena-sin-escapes)
- [Palabras clave alternativas](#61223-palabras-clave-alternativas)
- [Nombres de funciones como cadenas](#61224-nombres-de-funciones-como-cadenas)

<!-- @node Statement Exprs -->

<!-- @subsection Statements and Declarations in Expressions -->

### 6.12.1. Sentencias y declaraciones en expresiones

<!-- @cindex statements inside expressions -->

<!-- @cindex declarations inside expressions -->

<!-- @cindex expressions containing statements -->

<!-- @cindex macros, statements in expressions -->

<!-- @c the above section title wrapped and causes an underfull hbox.. i -->

<!-- @c changed it from "within" to "in". --mew 4feb93 -->

En GNU C se puede usar como expresión una sentencia compuesta entre paréntesis. Esto permite incluir bucles, sentencias `switch` y variables locales dentro de una expresión.

Una sentencia compuesta es una secuencia de sentencias entre llaves. En esta construcción, los paréntesis rodean las llaves. Por ejemplo:

```c
({ int y = foo (); int z;
   if (y > 0) z = y;
   else z = - y;
   z; })
```

<!-- @noindent -->

es una expresión válida, aunque algo más compleja de lo necesario, para el valor absoluto de `foo ()`.

La última parte de la sentencia compuesta debe ser una expresión seguida de punto y coma. El valor de esa subexpresión es el de toda la construcción. Si dentro de las llaves se termina con otro tipo de sentencia, la construcción tiene tipo `void` y, por tanto, no produce ningún valor.

Esto sirve en especial para definir macros «seguras», en el sentido de que evalúan cada operando exactamente una vez. Por ejemplo, en C estándar es habitual definir el máximo mediante esta macro:

```c
#define max(a,b) ((a) > (b) ? (a) : (b))
```

<!-- @noindent -->

<!-- @cindex side effects, macro argument -->

Pero esa definición calcula `a` o `b` dos veces, lo que da malos resultados si el operando tiene efectos secundarios. En GNU C, si se conoce el tipo de los operandos (aquí `int`), se puede evitar el problema definiendo la macro así:

```c
#define maxint(a,b) \
  ({int _a = (a), _b = (b); _a > _b ? _a : _b; })
```

Las declaraciones de variables introducidas por una macro, como en `maxint`, pueden ocultar otras variables. Por ello, este ejemplo con `max` da el resultado correcto:

```c
int _a = 1, _b = 2, c;
c = max (_a, _b);
```

<!-- @noindent -->

pero este otro con `maxint` no:

```c
int _a = 1, _b = 2, c;
c = maxint (_a, _b);
```

El problema puede aparecer, por ejemplo, al usar el patrón recursivamente:

```c
#define maxint3(a, b, c) \
  ({int _a = (a), _b = (b), _c = (c); maxint (maxint (_a, _b), _c); })
```

Las sentencias incrustadas no se admiten en expresiones constantes, como el valor de una constante de enumeración, el ancho de un campo de bits o el valor inicial de una variable estática.

Si no se conoce de antemano el tipo del operando, también se puede aplicar esta técnica, pero debe usarse [`typeof` o `__auto_type`](#6125-referencia-a-un-tipo-con-typeof).

En G++, el resultado de una expresión con sentencias convierte los arrays y las funciones en punteros y se devuelve por valor a la expresión envolvente. Por ejemplo, si `A` es una clase,

```c
        A a;

        ({a;}).Foo ()
```

<!-- @noindent -->

construye un objeto temporal de tipo `A` que contiene el resultado de la expresión con sentencias y se utiliza para invocar `Foo`. Por ello, el puntero `this` que ve `Foo` no es la dirección de `a`.

En una expresión con sentencias, los temporales creados dentro de una sentencia se destruyen al final de esa sentencia. Por ello, una macro de este tipo difiere ligeramente de una llamada a función. En una llamada, los temporales creados al evaluar argumentos se destruyen al final de la sentencia que contiene la llamada. En cambio, los temporales de la expresión con sentencias se destruyen dentro de ella. Por ejemplo:

```c
#define macro(a)  ({__typeof__(a) b = (a); b + 3; })
template<typename T> T function(T a) { T b = a; return b + 3; }

void foo ()
{
  macro (X ());
  function (X ());
}
```

<!-- @noindent -->

Los temporales se destruyen en lugares distintos. Con `macro`, el temporal de tipo `X` se destruye justo después de inicializar `b`. En el caso de `function`, se destruye cuando la función retorna.

Por estas razones, probablemente no convenga usar expresiones con sentencias de este tipo en cabeceras destinadas a C++. Algunas versiones de la biblioteca de C de GNU incluían cabeceras con expresiones con sentencias que daban lugar precisamente a este problema.

No se permite entrar en una expresión con sentencias mediante `goto`, ni usar un `switch` externo con una etiqueta `case` o `default` dentro de ella. Entrar mediante un [`goto` calculado](#6123-etiquetas-como-valores) tiene comportamiento indefinido. Sí se puede saltar fuera de la expresión; si forma parte de otra mayor, no se especifica qué otras subexpresiones se han evaluado, salvo cuando el lenguaje exige evaluarlas antes o después. Si una expresión con sentencias aparece en la condición de un `while`, `do`, `for` o `switch`, o en la inicialización o incremento de un `for`, un `break` o `continue` en su interior salta a un bucle o `switch` exterior, si existe; si no, es un error. No se aplica al bucle o `switch` en cuya condición, inicialización o incremento aparece. En todo caso, como en una llamada a función, la evaluación de la expresión con sentencias no se intercala con la de otras partes de la expresión que la contiene. Por ejemplo:

```c
  foo (), (({ bar1 (); goto a; 0; }) + bar2 ()), baz();
```

<!-- @noindent -->

llama a `foo` y `bar1` y no llama a `baz`, pero puede llamar o no a `bar2`. Si llama a `bar2`, lo hace después de `foo` y antes de `bar1`.

<!-- Bloque 0265, extend.texi 13707–13988 -->

<a id="bloque-0265"></a>

<!-- @node Local Labels -->

<!-- @subsection Locally Declared Labels -->

### 6.12.2. Etiquetas declaradas localmente

<!-- @cindex local labels -->

<!-- @cindex macros, local labels -->

GCC permite declarar **etiquetas locales** en cualquier bloque anidado. Una etiqueta local es como una ordinaria, pero solo se puede referenciar, mediante `goto` o tomando su dirección, dentro del bloque en que se declara.

Una declaración de etiqueta local tiene este aspecto:

```c
__label__ label;
```

<!-- @noindent -->

o bien:

```c
__label__ label1, label2, /* ... */;
```

Las declaraciones de etiquetas locales deben ir al principio del bloque, antes de las declaraciones o sentencias ordinarias.

La declaración define el **nombre** de la etiqueta, pero no la etiqueta misma. Esta debe definirse como de costumbre, con `label:`, entre las sentencias de la expresión.

Las etiquetas locales sirven para macros complejas. Si una macro contiene bucles anidados, un `goto` puede facilitar la salida. No vale usar una etiqueta ordinaria de ámbito de función: si la macro se expande varias veces en una misma función, la etiqueta se define más de una vez. Una etiqueta local evita el problema. Por ejemplo:

```c
#define SEARCH(value, array, target)              \
do {                                              \
  __label__ found;                                \
  typeof (target) _SEARCH_target = (target);      \
  typeof (*(array)) *_SEARCH_array = (array);     \
  int i, j;                                       \
  int value;                                      \
  for (i = 0; i < max; i++)                       \
    for (j = 0; j < max; j++)                     \
      if (_SEARCH_array[i][j] == _SEARCH_target)  \
        { (value) = i; goto found; }              \
  (value) = -1;                                   \
 found:;                                          \
} while (0)
```

También se podría escribir con una expresión con sentencias:

```c
#define SEARCH(array, target)                     \
({                                                \
  __label__ found;                                \
  typeof (target) _SEARCH_target = (target);      \
  typeof (*(array)) *_SEARCH_array = (array);     \
  int i, j;                                       \
  int value;                                      \
  for (i = 0; i < max; i++)                       \
    for (j = 0; j < max; j++)                     \
      if (_SEARCH_array[i][j] == _SEARCH_target)  \
        { value = i; goto found; }                \
  value = -1;                                     \
 found:                                           \
  value;                                          \
})
```

Al declarar etiquetas locales también se hacen visibles para las funciones anidadas, si las hay. Véase [Funciones anidadas](#6124-funciones-anidadas).

<!-- @node Labels as Values -->

<!-- @subsection Labels as Values -->

### 6.12.3. Etiquetas como valores

<!-- @cindex labels as values -->

<!-- @cindex computed gotos -->

<!-- @cindex goto with computed label -->

<!-- @cindex address of a label -->

Con el operador unario `&&` se puede obtener la dirección de una etiqueta definida en la función actual o en una que la contiene. El valor es de tipo `void *` y es constante, por lo que se puede usar donde sea válida una constante de ese tipo. Por ejemplo:

```c
void *ptr;
/* ... */
ptr = &&foo;
```

Para usar esos valores hay que poder saltar a uno de ellos. Esto se hace con un salto calculado, `goto *exp;`.[^goto-calculado-fortran] Por ejemplo:

```c
goto *ptr;
```

<!-- @noindent -->

Se admite cualquier expresión de tipo `void *`.

Un uso de estas constantes es inicializar un array estático que haga de tabla de saltos:

```c
static void *array[] = { &&foo, &&bar, &&hack };
```

<!-- @noindent -->

Después se puede seleccionar una etiqueta por su índice:

```c
goto *array[i];
```

<!-- @noindent -->

Esto no comprueba que el índice esté dentro del intervalo. En C, indexar un array nunca realiza esa comprobación.

Un array de valores de etiquetas cumple una función parecida a `switch`. Como `switch` es más claro, conviene usarlo en lugar del array salvo si el problema no encaja bien en una sentencia `switch`.

Otro uso es un intérprete de código encadenado. Las direcciones de las etiquetas de la función del intérprete se pueden guardar en el propio código encadenado para acelerar mucho el despacho.

No se debe usar este mecanismo para saltar a código de otra función: el resultado es impredecible. La mejor forma de evitarlo es guardar las direcciones solo en variables automáticas y no pasarlas como argumentos.

Otra manera de escribir el ejemplo anterior es:

```c
static const int array[] = { &&foo - &&foo, &&bar - &&foo,
                             &&hack - &&foo };
goto *(&&foo + array[i]);
```

<!-- @noindent -->

Esto resulta más adecuado para el código de bibliotecas compartidas, porque reduce las reubicaciones dinámicas necesarias y permite que los datos sean de solo lectura. La variante con diferencias de etiquetas no se admite en AVR; en ese objetivo debe usarse la primera forma.

Las expresiones `&&foo` para una misma etiqueta pueden tener valores distintos si la función que la contiene se integra en línea o se clona. Si el programa depende de que sean siempre iguales, debe usarse `__attribute__((__noinline__,__noclone__))` para impedirlo. Si `&&foo` se usa para inicializar una variable estática, no se permiten la integración en línea ni la clonación.

A diferencia de un `goto` normal, en GNU C++ un salto calculado no llama a los destructores de los objetos que salen de ámbito.

<!-- @node Nested Functions -->

<!-- @subsection Nested Functions -->

### 6.12.4. Funciones anidadas

<!-- @cindex nested functions -->

<!-- @cindex downward funargs -->

<!-- @cindex thunks -->

Una **función anidada** es una función definida dentro de otra. GNU C las admite como extensión; GNU C++ no las admite.

El nombre de la función anidada es local al bloque donde se define. Por ejemplo, aquí se define `square` y se llama dos veces:

```c
foo (double a, double b)
{
  double square (double z) { return z * z; }

  return square (a) + square (b);
}
```

La función anidada puede acceder a todas las variables de la función que la contiene que sean visibles en su punto de definición. Se denomina **ámbito léxico**. El siguiente ejemplo muestra una función anidada que utiliza una variable heredada, `offset`:

```c
bar (int *array, int offset, int size)
{
  int access (int *array, int index)
    { return array[index + offset]; }
  int i;
  /* ... */
  for (i = 0; i < size; i++)
    /* ... */ access (array, i) /* ... */
}
```

Se pueden definir funciones anidadas en los mismos lugares que variables dentro de una función: en cualquier bloque, junto con las demás declaraciones y sentencias.

Se puede llamar a la función anidada desde fuera del ámbito de su nombre si se guarda su dirección o se pasa a otra función:

```c
hack (int *array, int size)
{
  void store (int index, int value)
    { array[index] = value; }

  intermediate (store, size);
}
```

Aquí `intermediate` recibe la dirección de `store` como argumento. Si llama a `store`, los argumentos que facilite se usan para almacenar valores en `array`. Esto solo funciona mientras no haya terminado la función que la contiene, `hack` en el ejemplo.

Llamar a la función anidada por su dirección después de que termine la función que la contiene produce resultados impredecibles. Si se llama después de salir de un ámbito envolvente y la función hace referencia a variables que ya no están en ámbito, puede funcionar por casualidad, pero no conviene confiar en ello. Si no hace referencia a nada que haya salido de ámbito, no debería haber problema.

GCC implementa la toma de la dirección de una función anidada mediante **trampolines**. Thomas M. Breuel describió la técnica en *Lexical Closures for C++* (actas de la conferencia USENIX C++, 17–21 de octubre de 1988).

Una función anidada puede saltar a una etiqueta de la función que la contiene si esta la declaró explícitamente. Véanse las [etiquetas declaradas localmente](#6122-etiquetas-declaradas-localmente). El salto devuelve el control de inmediato a la función que la contiene y sale tanto de la función anidada que hizo el `goto` como de las intermedias. Por ejemplo:

```c
bar (int *array, int offset, int size)
{
  __label__ failure;
  int access (int *array, int index)
    {
      if (index > size)
        goto failure;
      return array[index + offset];
    }
  int i;
  /* ... */
  for (i = 0; i < size; i++)
    /* ... */ access (array, i) /* ... */
  /* ... */
  return 0;

 /* Control comes here from access
    if it detects an error.  */
 failure:
  return -1;
}
```

Una función anidada carece siempre de enlace. Declararla con `extern` o `static` es un error. Si se necesita declararla antes de definirla, úsese `auto`, que no tiene otro significado en declaraciones de funciones.

<!-- Bloque 0266, extend.texi 13989–14278 -->

<a id="bloque-0266"></a>

```c
bar (int *array, int offset, int size)
{
  __label__ failure;
  auto int access (int *, int);
  /* ... */
  int access (int *array, int index)
    {
      if (index > size)
        goto failure;
      return array[index + offset];
    }
  /* ... */
}
```

<!-- @node Typeof -->

<!-- @subsection Referring to a Type with @code{typeof} -->

### 6.12.5. Referencia a un tipo con `typeof`

<!-- @findex typeof -->

<!-- @findex sizeof -->

<!-- @cindex macros, types of arguments -->

Otra forma de referirse al tipo de una expresión es `typeof`. La sintaxis se parece a la de `sizeof`, pero la construcción se comporta como un nombre de tipo definido con `typedef`.

El argumento de `typeof` se puede escribir de dos maneras: como expresión o como tipo. Este ejemplo usa una expresión:

```c
typeof (x[0](1))
```

<!-- @noindent -->

Se supone que `x` es un array de punteros a funciones; el tipo que se describe es el de los valores que devuelven esas funciones.

Este ejemplo usa un nombre de tipo como argumento:

```c
typeof (int *)
```

<!-- @noindent -->

Aquí se describe el tipo formado por punteros a `int`.

Si se escribe una cabecera que debe funcionar en programas ISO C, úsese `__typeof__` en lugar de `typeof`. Véanse las [palabras clave alternativas](#61223-palabras-clave-alternativas).

Una construcción `typeof` se puede usar donde se pueda usar un nombre definido mediante `typedef`: por ejemplo, en una declaración, en una conversión explícita o dentro de `sizeof` o `typeof`.

El operando de `typeof` se evalúa por sus efectos secundarios si y solo si es una expresión de tipo modificado de forma variable o el nombre de un tipo de esa clase.

`typeof` resulta útil junto con las [expresiones con sentencias](#6121-sentencias-y-declaraciones-en-expresiones). A continuación se combinan ambas extensiones para definir una macro «segura» de máximo que funciona con cualquier tipo aritmético y evalúa cada argumento una sola vez:

```c
#define max(a,b) \
  ({ typeof (a) _a = (a); \
      typeof (b) _b = (b); \
    _a > _b ? _a : _b; })
```

<!-- @cindex underscores in variables in macros -->

<!-- @cindex @samp{_} in variables in macros -->

<!-- @cindex local variables in macros -->

<!-- @cindex variables, local, in macros -->

<!-- @cindex macros, local variables in -->

Los nombres de las variables locales empiezan por guiones bajos para evitar conflictos con nombres que puedan aparecer en las expresiones sustituidas por `a` y `b`. En el futuro se espera diseñar una sintaxis de declaración en la que el ámbito de las variables solo empiece después de sus inicializadores. Sería una forma más fiable de evitar esos conflictos.

<!-- @noindent -->

Otros ejemplos de `typeof`:

- Declara `y` con el tipo de aquello a lo que apunta `x`.

  ```c
  typeof (*x) y;
  ```

- Declara `y` como un array de elementos de ese tipo.

  ```c
  typeof (*x) y[4];
  ```

- Declara `y` como un array de punteros a caracteres:

  ```c
  typeof (typeof (char *)[4]) y;
  ```

  <!-- @noindent -->

  Equivale a esta declaración en C tradicional:

  ```c
  char *y[4];
  ```

  Para ver qué significa la declaración con `typeof` y por qué puede resultar útil escribirla así, se puede reescribir con estas macros:

  ```c
  #define pointer(T)  typeof(T *)
  #define array(T, N) typeof(T [N])
  ```

  <!-- @noindent -->

  La declaración pasa entonces a escribirse así:

  ```c
  array (pointer (char), 4) y;
  ```

  <!-- @noindent -->

  Por tanto, `array (pointer (char), 4)` es el tipo de los arrays de cuatro punteros a `char`.

El operador de ISO C23 `typeof_unqual` está disponible en el modo ISO C23 y devuelve la versión no atómica y sin calificadores del tipo que devuelve `typeof`. La grafía alternativa `__typeof_unqual__` está disponible en todos los modos de C y devuelve la versión no atómica y sin calificadores del resultado de `__typeof__`. Véanse las [palabras clave alternativas](#61223-palabras-clave-alternativas).

<!-- @cindex @code{__auto_type} in GNU C -->

En GNU C, pero no en GNU C++, también se puede declarar el tipo de una variable como `__auto_type`. La declaración debe contener una sola variable, el declarador ha de ser un identificador sin más y la variable debe llevar inicializador, que determina su tipo. El nombre no entra en ámbito hasta después del inicializador. En C++ debe usarse `auto` de C++11 para este fin. La macro de máximo anterior se podría escribir así:

```c
#define max(a,b) \
  ({ __auto_type _a = (a); \
      __auto_type _b = (b); \
    _a > _b ? _a : _b; })
```

Usar `__auto_type` en vez de `typeof` tiene dos ventajas:

- Cada argumento aparece una sola vez en la expansión de la macro. De este modo, el tamaño de la expansión no crece exponencialmente cuando se anidan llamadas de este tipo en sus propios argumentos.

- Si el argumento tiene un tipo modificado de forma variable, se evalúa una sola vez con `__auto_type`, pero dos veces con `typeof`.

<!-- @node _Countof -->

<!-- @subsection Determining the Number of Elements of Arrays -->

### 6.12.6. Determinación del número de elementos de un array

<!-- @findex _Countof -->

<!-- @findex number of elements -->

La palabra clave `_Countof` determina el número de elementos de un operando de tipo array. Su sintaxis se parece a la de `sizeof`. El operando debe ser un nombre de tipo array completo entre paréntesis o una expresión de ese tipo. Por ejemplo:

```c
int a[n];
_Countof (a);  // returns n
_Countof (int [7][3]);  // returns 7
```

El resultado del operador es una expresión constante entera, salvo si el array tiene un número variable de elementos. El operando solo se evalúa en ese último caso. Por ejemplo:

```c
_Countof (int [7][n++]);  // integer constant expression
_Countof (int [n++][7]);  // run-time value; n++ is evaluated
```

<!-- @node _Maxof and _Minof -->

<!-- @subsection The maximum and minimum representable values of a type -->

### 6.12.7. Valores máximo y mínimo representables de un tipo

<!-- @findex _Maxof -->

<!-- @findex _Minof -->

Las palabras clave `_Maxof` y `_Minof` determinan el máximo y el mínimo representables de un tipo entero. Su sintaxis se parece a la de `sizeof` y el operando debe ser un tipo entero entre paréntesis. El resultado es una expresión constante entera del mismo tipo que el operando. Por ejemplo:

```c
_Maxof (int);    // returns '(int) INT_MAX'
_Minof (short);  // returns '(short) SHRT_MIN'
```

<!-- @node Offsetof -->

<!-- @subsection Support for @code{offsetof} -->

### 6.12.8. Compatibilidad con `offsetof`

<!-- @findex __builtin_offsetof -->

GCC implementa en C y C++ una extensión sintáctica que permite definir la macro `offsetof`.

```c
primary:
        "__builtin_offsetof" "(" typename "," offsetof_member_designator ")"

offsetof_member_designator:
          identifier
        | offsetof_member_designator "." identifier
        | offsetof_member_designator "[" expr "]"
```

La extensión basta para que

```c
#define offsetof(type, member)  __builtin_offsetof (type, member)
```

<!-- @noindent -->

sea una definición adecuada de la macro `offsetof`. En C++, `type` puede ser dependiente. En ambos lenguajes, `member` puede ser un solo identificador o una secuencia de accesos a miembros y referencias a elementos de arrays.

<!-- @node Alignment -->

<!-- @subsection Determining the Alignment of Functions, Types or Variables -->

### 6.12.9. Determinación de la alineación de funciones, tipos o variables

<!-- @cindex alignment -->

<!-- @cindex type alignment -->

<!-- @cindex variable alignment -->

La palabra clave `__alignof__` determina el requisito de alineación de una función, un objeto o un tipo, o la alineación mínima que suele requerir un tipo. Su sintaxis es igual a la de `sizeof` y `_Alignof` de C11.

Por ejemplo, si la máquina objetivo exige que un `double` se alinee a 8 bytes, `__alignof__ (double)` vale 8. Esto sucede en muchas máquinas RISC. En diseños más tradicionales, `__alignof__ (double)` vale 4 o incluso 2.

Algunas máquinas no exigen alineación: permiten referirse a cualquier tipo de dato incluso en direcciones impares. Para ellas, `__alignof__` devuelve la menor alineación que GCC da al tipo, normalmente la que establece la ABI del objetivo.

Si el operando de `__alignof__` es un valor de la izquierda (lvalue) y no un tipo, el resultado es la alineación requerida por su tipo, teniendo en cuenta el mínimo impuesto por el atributo `aligned` si lo hay; véase [Atributos comunes](#atributos-comunes). Por ejemplo, después de esta declaración:

```c
struct foo { int x; char y; } foo1;
```

<!-- @noindent -->

`__alignof__ (foo1.y)` vale 1, aunque su alineación efectiva probablemente sea 2 o 4, igual a la de `__alignof__ (int)`. Consultar la alineación de un tipo incompleto distinto de `void` es un error.

Si el operando de `__alignof__` es una función, la expresión da la alineación de la función, que se puede indicar con el atributo `aligned`. Véase [Atributos comunes](#atributos-comunes).

<!-- Bloque 0267, extend.texi 14279–14544 -->

<a id="bloque-0267"></a>

<!-- @node Enum Extensions -->

<!-- @subsection Extensions to @code{enum} Type Declarations -->

### 6.12.10. Extensiones a las declaraciones de tipos `enum`

<!-- @anchor{Incomplete Enums} -->

<!-- @cindex @code{enum} extensions -->

<!-- @cindex base type of an @code{enum} -->

<!-- @cindex underlying type of an @code{enum} -->

<!-- @cindex forward declaration of an @code{enum} -->

<!-- @cindex opaque @code{enum} types -->

<!-- @cindex incomplete @code{enum} types -->

C23 y C++11 añadieron sintaxis para indicar el tipo subyacente de un `enum`. Por ejemplo:

```c
enum pet : unsigned char { CAT, DOG, ROCK };
```

GCC también admite esta función como extensión en todos los dialectos anteriores de C y C++. En dialectos de C++ anteriores a C++11, úsese `-Wno-c++11-extensions` para silenciar las advertencias correspondientes.

También se puede declarar por adelantado un tipo `enum` sin indicar sus valores posibles. Se proporcionan los enumeradores en una redeclaración posterior, cuyo tipo subyacente debe coincidir con el de la primera declaración.

```c
enum pet : unsigned char;
static enum pet my_pet;
...
enum pet : unsigned char { CAT, DOG, ROCK };
```

La declaración adelantada de un `enum` con tipo subyacente explícito también es una característica de C++11 que GCC admite como extensión en todos los dialectos de C. Sin embargo, no está disponible en los dialectos de C anteriores a C++11, según reza el original.[^enum-dialectos]

La norma de C++ denomina **tipo opaco** a un `enum` declarado por adelantado con tipo subyacente explícito. No es un tipo incompleto: ya se conoce su tamaño. Por ello, antes de redeclararlo no solo se pueden usar punteros a ese tipo, sino también declarar variables y asignar almacenamiento para él.

GCC también ha admitido tradicionalmente declaraciones adelantadas de `enum` sin un tipo subyacente explícito. El resultado es un tipo incompleto, parecido al que se obtiene al escribir `struct foo` sin describir sus elementos. Mientras sea incompleto, no se puede usar para definir variables ni para asignar almacenamiento, pero sí se pueden usar punteros a él.

La declaración adelantada de un `enum` incompleto sin tipo subyacente explícito se admite como extensión en todos los dialectos de GNU C y no se admite en GNU C++.

<!-- @node Boolean Type -->

<!-- @subsection Support for the @code{_Bool} Type -->

### 6.12.11. Compatibilidad con el tipo `_Bool`

<!-- @cindex boolean type -->

<!-- @cindex @code{_Bool} keyword -->

C99 añadió `_Bool` a C como palabra clave del tipo booleano. GNU C también la reconoce como extensión en modo C90, además de con `-std=c99` y versiones posteriores.

C23 añadió `bool` como nombre preferido del tipo booleano. `_Bool` sigue siendo una palabra clave estándar y GCC la admite como tal con `-std=c23`.

GNU C++ no admite `_Bool` como palabra clave, pero al incluir `<stdbool.h>` se define como macro en términos del tipo `bool` de C++ estándar.

<!-- @node Variadic Macros -->

<!-- @subsection Macros with a Variable Number of Arguments. -->

### 6.12.12. Macros con un número variable de argumentos

<!-- @cindex variable number of arguments -->

<!-- @cindex macro with variable arguments -->

<!-- @cindex rest argument (in macro) -->

<!-- @cindex variadic macros -->

La norma ISO C de 1999 permite declarar una macro que acepte un número variable de argumentos, de modo parecido a una función. La sintaxis de la definición también se parece a la de una función. Por ejemplo:

```c
#define debug(format, ...) fprintf (stderr, format, __VA_ARGS__)
```

<!-- @noindent -->

Aquí `...` representa un **argumento variable**. En una invocación representa los cero o más elementos léxicos que siguen hasta el paréntesis de cierre, incluidas las comas. Esa secuencia sustituye todas las apariciones del identificador `__VA_ARGS__` en el cuerpo de la macro. Véase el [manual del preprocesador](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/cpp/Variadic-Macros.html).

Desde hace tiempo, GCC admite macros variádicas con otra sintaxis, en la que se da un nombre a los argumentos variables como al resto de los argumentos. Por ejemplo:

```c
#define debug(format, args...) fprintf (stderr, format, args)
```

<!-- @noindent -->

Es equivalente en todo al ejemplo de ISO C anterior, aunque cabe considerarlo más descriptivo y legible.

GNU CPP ofrece dos extensiones adicionales para macros variádicas y permite usarlas con cualquiera de esas dos formas de definirlas.

C estándar no permite omitir del todo el argumento variable, aunque sí pasar uno vacío. Por ejemplo, esta invocación no es válida en ISO C porque falta la coma después de la cadena:

```c
debug ("A message")
```

GNU CPP sí permite omitir por completo los argumentos variables de esta forma. No obstante, en los ejemplos anteriores el compilador emitiría un diagnóstico porque la expansión aún contiene la coma sobrante después de la cadena de formato.

Para resolverlo, CPP trata de modo especial los argumentos variables usados con el operador de concatenación de elementos léxicos `##`. Si, en lugar de lo anterior, se escribe

```c
#define debug(format, ...) fprintf (stderr, format, ## __VA_ARGS__)
```

<!-- @noindent -->

y los argumentos variables se omiten o están vacíos, `##` hace que el preprocesador elimine la coma anterior. Si la invocación sí incluye argumentos variables, GNU CPP no objeta a la concatenación y los coloca después de la coma. Como cualquier otro argumento de macro sujeto a concatenación, esos argumentos no se expanden.

<!-- @node Conditionals -->

<!-- @subsection Conditionals with Omitted Operands -->

### 6.12.13. Expresiones condicionales con operandos omitidos

<!-- @cindex conditional expressions, extensions -->

<!-- @cindex omitted middle-operands -->

<!-- @cindex middle-operands, omitted -->

<!-- @cindex extensions, @code{?:} -->

<!-- @cindex @code{?:} extensions -->

En una expresión condicional se puede omitir el operando central. Entonces, si el primero no es cero, su valor es el de toda la expresión condicional.

Por tanto, la expresión

```c
x ? : y
```

<!-- @noindent -->

tiene el valor de `x` si no es cero y, en caso contrario, el de `y`.

Este ejemplo equivale exactamente a

```c
x ? x : y
```

<!-- @cindex side effect in @code{?:} -->

<!-- @cindex @code{?:} side effect -->

<!-- @noindent -->

En este caso sencillo, omitir el operando central no resulta especialmente útil. Sí lo es cuando el primero tiene o podría tener efectos secundarios, como puede ocurrir si es un argumento de macro. Repetirlo en el centro produciría el efecto dos veces. Omitirlo reutiliza el valor ya calculado sin los efectos indeseados de volver a calcularlo.

<!-- @node Case Ranges -->

<!-- @subsection Case Ranges -->

### 6.12.14. Intervalos en etiquetas `case`

<!-- @cindex case ranges -->

<!-- @cindex ranges in case statements -->

En una sola etiqueta `case` se puede indicar un intervalo de valores consecutivos así:

```c
case low ... high:
```

<!-- @noindent -->

El efecto es el mismo que escribir las etiquetas `case` individuales correspondientes, una por cada entero entre `low` y `high`, ambos inclusive.

La extensión es especialmente útil en intervalos de códigos de caracteres ASCII:

```c
case 'A' ... 'Z':
```

**Atención:** deben dejarse espacios alrededor de `...`; de lo contrario, al usarlo con enteros puede analizarse mal. Por ejemplo, escríbase

```c
case 1 ... 5:
```

<!-- @noindent -->

en vez de

```c
case 1...5:
```

<!-- @node Mixed Labels and Declarations -->

<!-- @subsection Mixed Declarations, Labels and Code -->

### 6.12.15. Combinación de declaraciones, etiquetas y código

<!-- @cindex mixed declarations and code -->

<!-- @cindex declarations, mixed with code -->

<!-- @cindex code, mixed with declarations -->

ISO C99 e ISO C++ permiten combinar libremente declaraciones y código dentro de sentencias compuestas. ISO C23 permite colocar etiquetas antes de declaraciones y al final de sentencias compuestas. Como extensión, GNU C también lo permite en modo C90. Por ejemplo:

```c
int i;
/* ... */
i++;
int j = i + 2;
```

Cada identificador es visible desde su declaración hasta el final del bloque que lo contiene.

<!-- @node C++ Comments -->

<!-- @subsection C++ Style Comments -->

### 6.12.16. Comentarios al estilo de C++

<!-- @cindex @code{//} -->

<!-- @cindex C++ comments -->

<!-- @cindex comments, C++ style -->

GNU C admite comentarios al estilo de C++, que empiezan por `//` y continúan hasta el fin de la línea. Muchas otras implementaciones de C los permiten y la norma de C de 1999 los incluye. Sin embargo, no se reconocen si se usa una opción `-std` para una versión ISO C anterior a C99 o `-ansi`, equivalente aquí a `-std=c90`.

<!-- @node Escaped Newlines -->

<!-- @subsection Slightly Looser Rules for Escaped Newlines -->

### 6.12.17. Reglas más flexibles para saltos de línea escapados

<!-- @cindex escaped newlines -->

<!-- @cindex newlines (escaped) -->

El preprocesador es más flexible con los saltos de línea escapados que C90, que exige que el salto siga inmediatamente a la barra inversa. GCC admite entre ambos espacios, tabulaciones horizontales, tabulaciones verticales y saltos de página. El preprocesador emite una advertencia, pero trata la secuencia como un salto escapado válido y combina las dos líneas en una línea lógica. Esto funciona dentro y entre comentarios y elementos léxicos. Para esta excepción, los comentarios **no** cuentan como espacio en blanco, pues aún no se han sustituido por espacios.

<!-- Bloque 0268, extend.texi 14545–14840 -->

<a id="bloque-0268"></a>

<!-- @node Hex Floats -->

<!-- @subsection Hex Floats -->

### 6.12.18. Números de coma flotante hexadecimales

<!-- @cindex hex floats -->

ISO C99 e ISO C++17 admiten números de coma flotante tanto en la notación decimal habitual, como `1.55e1`, como en hexadecimal, por ejemplo `0x1.fp3`. Como extensión GNU, GCC los admite en modo C90, salvo en algunos casos de conformidad estricta, y en los modos C++98, C++11 y C++14. En hexadecimal son obligatorios el prefijo `0x` y el campo de exponente con `p` o `P`. El exponente es un número decimal que indica la potencia de 2 por la que se multiplica el significando. Así, `0x1.f` representa 1 + 15/16; `p3` lo multiplica por 8 y el valor de `0x1.fp3` es el mismo que el de `1.55e1`.

A diferencia de la notación decimal de coma flotante, la hexadecimal siempre requiere un exponente. De lo contrario, el compilador no podría resolver, por ejemplo, la ambigüedad de `0x1.f`: podría significar `1.0f` o `1.9375`, porque `f` es también el sufijo de las constantes de coma flotante de tipo `float`.

<!-- @node Binary constants -->

<!-- @subsection Binary Constants using the @samp{0b} Prefix -->

### 6.12.19. Constantes binarias con el prefijo `0b`

<!-- @cindex Binary constants using the @samp{0b} prefix -->

Las constantes enteras se pueden escribir en binario como una secuencia de ceros y unos precedida de `0b` o `0B`. Esto resulta especialmente útil en entornos que manipulan muchos bits, como los microcontroladores.

Las siguientes sentencias son idénticas:

```c
i =       42;
i =     0x2a;
i =      052;
i = 0b101010;
```

El tipo de estas constantes sigue las mismas reglas que las octales o hexadecimales, por lo que se pueden aplicar sufijos como `L` o `UL`.

<!-- @node Dollar Signs -->

<!-- @subsection Dollar Signs in Identifier Names -->

### 6.12.20. Signos de dólar en nombres de identificadores

<!-- @cindex $ -->

<!-- @cindex dollar signs in identifier names -->

<!-- @cindex identifier names, dollar signs in -->

GNU C normalmente permite usar signos de dólar en nombres de identificadores, como muchas implementaciones tradicionales de C. Sin embargo, algunos objetivos no los admiten, por lo general porque su ensamblador no los acepta.

<!-- @node Character Escapes -->

<!-- @subsection The Character @key{ESC} in Constants -->

### 6.12.21. El carácter `ESC` en las constantes

En una constante de cadena o de carácter, se puede usar la secuencia `\e` para representar el carácter ASCII `ESC`.

<!-- @node Raw String Literals -->

<!-- @subsection Raw String Literals -->

### 6.12.22. Literales de cadena sin escapes

<!-- @cindex raw string literals -->

<!-- @cindex string literals, raw -->

C++11 añadió la sintaxis de literales de cadena sin escapes, con el prefijo `R`. Permite usar una secuencia delimitadora arbitraria en vez de escapar caracteres especiales dentro de la cadena. Por ejemplo, estas constantes de cadena son equivalentes:

```c
const char *s1 = "\\";
const char *s2 = R"(\)";
const char *s3 = R"foo(\)foo";
```

Como extensión, GCC también acepta literales de cadena sin escapes en C con `-std=gnu99` o posterior.

<!-- @node Alternate Keywords -->

<!-- @subsection Alternate Keywords -->

### 6.12.23. Palabras clave alternativas

<!-- @cindex alternate keywords -->

<!-- @cindex keywords, alternate -->

`-ansi` y las distintas opciones `-std` deshabilitan ciertas palabras clave que son extensiones de GNU C. En particular, `asm`, `typeof` e `inline` no están disponibles en programas compilados con `-ansi` o con una opción `-std=` que seleccione una norma ISO que no defina la palabra clave. Esto causa problemas en cabeceras que deban poder incluirse en programas compilados con esas opciones.

La solución es poner `__` al principio y al final de cada palabra clave problemática. Por ejemplo, úsese `__asm__` en lugar de `asm` y `__inline__` en lugar de `inline`.

Otros compiladores de C no aceptan estas palabras clave alternativas. Si se desea compilar con otro compilador, se pueden definir como macros que se sustituyan por las palabras clave habituales, así:

```c
#ifndef __GNUC__
#define __asm__ asm
#endif
```

<!-- @findex __extension__ -->

<!-- @opindex pedantic -->

`-pedantic` y otras opciones provocan advertencias para muchas extensiones de GNU C. Se pueden suprimir con `__extension__`, en particular:

- Escribir `__extension__` antes de una expresión impide que se emitan advertencias sobre extensiones dentro de ella.

- En C, escribir

  ```c
  [[__extension__ ...]]
  ```

  suprime las advertencias por usar atributos `[[]]` en versiones de C anteriores a C23.

Aparte de esto, `__extension__` no tiene efecto.

<!-- @node Function Names -->

<!-- @subsection Function Names as Strings -->

### 6.12.24. Nombres de funciones como cadenas

<!-- @cindex @code{__func__} identifier -->

<!-- @cindex @code{__FUNCTION__} identifier -->

<!-- @cindex @code{__PRETTY_FUNCTION__} identifier -->

GCC proporciona tres constantes especiales que contienen el nombre de la función actual como cadena. En los modos C++11 y posteriores se tratan como expresiones constantes y se pueden usar en contextos `constexpr`. La primera es `__func__`, que forma parte de C99:

El traductor declara implícitamente el identificador `__func__` como si, justo después de la llave de apertura de toda definición de función, apareciera la declaración

```c
static const char __func__[] = "function-name";
```

<!-- @noindent -->

donde `function-name` es el nombre de la función que contiene léxicamente la declaración, sin calificadores ni firma. Como extensión, en ámbito de archivo, o de espacio de nombres en C++, `__func__` se evalúa como la cadena vacía.

`__FUNCTION__` es otro nombre para `__func__`, conservado por compatibilidad con versiones antiguas de GCC.

En C, `__PRETTY_FUNCTION__` es otro nombre para `__func__`, salvo que, en ámbito de archivo, o de espacio de nombres en C++, da la cadena `"top level"`. Además, en C++, `__PRETTY_FUNCTION__` contiene la firma de la función además de su nombre simple. Por ejemplo, este programa:

```c
extern "C" int printf (const char *, ...);

class a {
 public:
  void sub (int i)
    {
      printf ("__FUNCTION__ = %s\n", __FUNCTION__);
      printf ("__PRETTY_FUNCTION__ = %s\n", __PRETTY_FUNCTION__);
    }
};

int
main (void)
{
  a ax;
  ax.sub (0);
  return 0;
}
```

<!-- @noindent -->

produce esta salida:

```text
__FUNCTION__ = sub
__PRETTY_FUNCTION__ = void a::sub(int)
```

Estos identificadores son variables, no macros del preprocesador. No se pueden usar para inicializar arrays de `char` ni concatenarse con literales de cadena.

<!-- @node Semantic Extensions -->

<!-- @section Extensions to C Semantics -->

## 6.13. Extensiones a la semántica de C

GNU C define un comportamiento útil para algunas construcciones que C estándar no permite o cuyo comportamiento no define bien.

<!--
@menu
* Function Prototypes::    Prototype declarations and old-style definitions.
* Pointer Arith::          Arithmetic on @code{void}-pointers and function pointers.
* Variadic Pointer Args::  Pointer arguments to variadic functions.
* Pointers to Arrays::     Pointers to arrays with qualifiers work as expected.
* Const and Volatile Functions:: GCC interprets these specially in C.
@end menu
-->

- [Prototipos y definiciones de funciones al estilo antiguo](#6131-prototipos-y-definiciones-de-funciones-al-estilo-antiguo)
- [Aritmética de punteros a `void` y a funciones](#6132-aritmética-de-punteros-a-void-y-a-funciones)
- [Argumentos de tipo puntero en funciones variádicas](#6133-argumentos-de-tipo-puntero-en-funciones-variádicas)
- [Punteros a arrays con calificadores](#6134-punteros-a-arrays-con-calificadores)
- [Funciones `const` y `volatile`](#6135-funciones-const-y-volatile)

<!-- @node Function Prototypes -->

<!-- @subsection Prototypes and Old-Style Function Definitions -->

### 6.13.1. Prototipos y definiciones de funciones al estilo antiguo

<!-- @cindex function prototype declarations -->

<!-- @cindex old-style function definitions -->

<!-- @cindex promotion of formal parameters -->

GNU C amplía ISO C de modo que un prototipo de función puede prevalecer sobre una definición posterior sin prototipo, escrita al estilo antiguo. Considérese este ejemplo:

```c
/* Use prototypes unless the compiler is old-fashioned.  */
#ifdef __STDC__
#define P(x) x
#else
#define P(x) ()
#endif

/* Prototype function declaration.  */
int isroot P((uid_t));

/* Old-style function definition.  */
int
isroot (x)   /* ??? lossage here ??? */
     uid_t x;
{
  return x == 0;
}
```

Supóngase que `uid_t` es de tipo `short`. ISO C no admite el ejemplo, pues los argumentos más estrechos que una palabra se promocionan en las definiciones al estilo antiguo. Por tanto, en el ejemplo el argumento de la definición sería realmente `int`, que no coincide con el `short` del prototipo.

Esta restricción de ISO C dificulta escribir código portable a compiladores de C tradicionales, porque quien programa no sabe si `uid_t` es `short`, `int` o `long`. En estos casos, GNU C permite que un prototipo prevalezca sobre una definición posterior al estilo antiguo. Más precisamente, el tipo de argumento del prototipo prevalece sobre el de una definición posterior de ese estilo si ambos coinciden antes de la promoción. Así, en GNU C el ejemplo anterior equivale al siguiente:

```c
int isroot (uid_t);

int
isroot (uid_t x)
{
  return x == 0;
}
```

<!-- @noindent -->

GNU C++ no admite definiciones de funciones al estilo antiguo, por lo que esta extensión no se aplica.

<!-- @node Pointer Arith -->

<!-- @subsection Arithmetic on @code{void}- and Function-Pointers -->

### 6.13.2. Aritmética de punteros a `void` y a funciones

<!-- @cindex void pointers, arithmetic -->

<!-- @cindex void, size of pointer to -->

<!-- @cindex function pointers, arithmetic -->

<!-- @cindex function, size of pointer to -->

GNU C admite sumar y restar punteros a `void` y punteros a funciones. Para ello, trata el tamaño de `void` o de una función como 1.

Como consecuencia, también se admite `sizeof` sobre `void` y sobre tipos de función, y devuelve 1.

<!-- @opindex Wpointer-arith -->

`-Wpointer-arith` solicita una advertencia si se usan estas extensiones.

<!-- Bloque 0269, extend.texi 14841–14911 -->

<a id="bloque-0269"></a>

<!-- @node Variadic Pointer Args -->

<!-- @subsection Pointer Arguments in Variadic Functions -->

### 6.13.3. Argumentos de tipo puntero en funciones variádicas

<!-- @cindex pointer arguments in variadic functions -->

<!-- @cindex variadic functions, pointer arguments -->

En C estándar, los tipos de puntero usados con `va_arg` en funciones con un número variable de argumentos deben ser compatibles con el del argumento real, salvo que uno sea un puntero a `void` y el otro a un tipo carácter. GNU C implementa la extensión XSI de POSIX, que además permite usar `va_arg` con un tipo de puntero para recibir argumentos de cualquier otro tipo de puntero.

En particular, en GNU C se puede usar con seguridad `va_arg (ap, void *)` para consumir un argumento de cualquier tipo de puntero.

<!-- @node Pointers to Arrays -->

<!-- @subsection Pointers to Arrays with Qualifiers Work as Expected -->

### 6.13.4. Punteros a arrays con calificadores

<!-- @cindex pointers to arrays -->

<!-- @cindex const qualifier -->

En GNU C, los punteros a arrays con calificadores se comportan de forma parecida a otros punteros a tipos calificados. Por ejemplo, un valor de tipo `int (*)[5]` puede inicializar una variable de tipo `const int (*)[5]`. En ISO C esos tipos son incompatibles, porque formalmente `const` se aplica al tipo del elemento y no al propio array.

```c
extern void
transpose (int N, int M, double out[M][N], const double in[N][M]);
double x[3][2];
double y[2][3];
...
transpose(3, 2, y, x);
```

<!-- @node Const and Volatile Functions -->

<!-- @subsection Const and Volatile Functions -->

### 6.13.5. Funciones `const` y `volatile`

<!-- @cindex @code{const} applied to function -->

<!-- @cindex @code{volatile} applied to function -->

La norma de C deja expresamente indefinido el comportamiento de `const` y `volatile` aplicados a tipos de función. Estas construcciones solo pueden surgir mediante `typedef`. Como extensión, GCC da a `const` en este uso el mismo significado que al atributo de función `const`, y hace que `volatile` equivalga al atributo `noreturn`. Véanse los [atributos comunes](#atributos-comunes).

Por ejemplo:

```c

/* Equivalent to:
   void fatal () __attribute__ ((noreturn));  */
typedef void voidfn ();
volatile voidfn fatal;

/* Equivalent to:
   extern int square (int) __attribute__ ((const));  */
typedef int intfn (int);
extern const intfn square;
```

En general, se prefiere usar atributos de función: dejan explícitas tanto la intención del código como su dependencia de una extensión GNU. Además, el uso de `const` y `volatile` de esta forma es específico de GNU C y no funciona en GNU C++.

[^goto-calculado-fortran]: En Fortran, la función análoga se denomina salto asignado (*assigned goto*). El nombre resulta poco apropiado en C, donde se puede hacer algo más que guardar direcciones de etiquetas en variables.

[^enum-dialectos]: El Texinfo dice que la declaración adelantada se admite en todos los dialectos de C y a continuación alude a dialectos de C anteriores a C++11. Se conserva esa discrepancia para revisión.

**Fin del capítulo 6.** La traducción continúa en el [capítulo 7: Funciones integradas de GCC](07-funciones-integradas.md), desde el bloque `0270`.


---

[Anterior: capítulo 5, Comportamiento de C++ definido por la implementación](05-comportamiento-cpp.md) · [Índice](README.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
