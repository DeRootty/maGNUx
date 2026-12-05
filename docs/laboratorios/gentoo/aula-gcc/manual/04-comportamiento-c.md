# 4. Comportamiento de C definido por la implementación

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción completa según la cola Texinfo, bloques 0171–0174; pendiente de revisión humana. [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/C-Implementation.html).
**Original:** [implement-c.texi, líneas 1–852](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/implement-c.texi#L1-L852), blob `0439d88fcc9d6a41e22f14d205940002bf619dff`.
Copyright © 2001–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0171, implement-c.texi 1–241 -->

<!-- @c Copyright (C) 2001-2026 Free Software Foundation, Inc.
@c This is part of the GCC manual.
@c For copying conditions, see the file gcc.texi. -->

<!-- @node C Implementation
@chapter C Implementation-Defined Behavior
@cindex implementation-defined behavior, C language -->

Una implementación conforme con ISO C debe documentar el comportamiento que ha elegido en cada uno de los ámbitos que la norma designa como «definidos por la implementación». A continuación se enumeran todos esos ámbitos, con las secciones correspondientes de las normas ISO/IEC 9899:1990, ISO/IEC 9899:1999, ISO/IEC 9899:2011 e ISO/IEC 9899:2024. Algunos se definen por la implementación en una sola versión de la norma.

Algunas decisiones dependen de la interfaz binaria de aplicaciones (ABI) fijada externamente para la plataforma, incluidas las codificaciones de caracteres estándar, y GCC se ajusta a ella. Más abajo se indican como «Determinado por la ABI». Véanse la [compatibilidad binaria](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Compatibility.html) y las [referencias de GCC](https://gcc.gnu.org/readings.html). Otras decisiones se documentan en el manual del preprocesador. Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html). Algunas corresponden a la biblioteca y al sistema operativo, o a otro entorno cuando se compila para un entorno independiente. Consúltese su documentación para más detalles.

<!-- @menu
* Translation implementation::
* Environment implementation::
* Identifiers implementation::
* Characters implementation::
* Integers implementation::
* Floating point implementation::
* Constant expressions implementation::
* Arrays and pointers implementation::
* Hints implementation::
* Structures unions enumerations and bit-fields implementation::
* Qualifiers implementation::
* Types implementation::
* Declarators implementation::
* Statements implementation::
* Preprocessing directives implementation::
* Library functions implementation::
* Architecture implementation::
* Locale-specific behavior implementation::
@end menu -->

- [4.1. Traducción](#41-traducción)
- [4.2. Entorno](#42-entorno)
- [4.3. Identificadores](#43-identificadores)
- [4.4. Caracteres](#44-caracteres)
- [4.5. Enteros](#45-enteros)
- [4.6. Coma flotante](#46-coma-flotante)
- [4.7. Expresiones constantes](#47-expresiones-constantes)
- [4.8. Arrays y punteros](#48-arrays-y-punteros)
- [4.9. Indicaciones al compilador](#49-indicaciones-al-compilador)
- [4.10. Estructuras, uniones, enumeraciones y campos de bits](#410-estructuras-uniones-enumeraciones-y-campos-de-bits)
- [4.11. Calificadores](#411-calificadores)
- [4.12. Tipos](#412-tipos)
- [4.13. Declaradores](#413-declaradores)
- [4.14. Sentencias](#414-sentencias)
- [4.15. Directivas del preprocesador](#415-directivas-del-preprocesador)
- [4.16. Funciones de biblioteca](#416-funciones-de-biblioteca)
- [4.17. Arquitectura](#417-arquitectura)
- [4.18. Comportamiento dependiente de la configuración regional](#418-comportamiento-dependiente-de-la-configuración-regional)

<!-- @node Translation implementation
@section Translation -->

## 4.1. Traducción

<!-- @itemize @bullet -->

- **Cómo se identifica un diagnóstico** (C90 3.7, C99 y C11 3.10, C23 3.13, C90, C99 y C11 5.1.1.3, C23 5.2.1.3).

  Los diagnósticos comprenden toda la salida que GCC envía a `stderr`.

- **Si cada secuencia no vacía de caracteres de espacio en blanco distintos del salto de línea se conserva o se sustituye por un solo espacio durante la fase 3 de traducción** (C90, C99 y C11 5.1.1.2, C23 5.2.1.2).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

<!-- @end itemize -->

<!-- @node Environment implementation
@section Environment -->

## 4.2. Entorno

El comportamiento en la mayoría de estos puntos depende de la implementación de la biblioteca de C; no lo define GCC.

<!-- @itemize @bullet -->

- **La correspondencia entre los caracteres multibyte del archivo fuente físico y el juego de caracteres fuente durante la fase 1 de traducción** (C90, C99 y C11 5.1.1.2, C23 5.2.1.2).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

<!-- @end itemize -->

<!-- @node Identifiers implementation
@section Identifiers -->

## 4.3. Identificadores

<!-- @itemize @bullet -->

- **Qué caracteres multibyte adicionales pueden aparecer en los identificadores y su correspondencia con los nombres universales de caracteres** (C99 y C11 6.4.2, C23 6.4.3).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

- **El número de caracteres iniciales significativos de un identificador** (C90 6.1.2, C90, C99 y C11 5.2.4.1, C23 5.3.5.2, C99 y C11 6.4.2, C23 6.4.3).

  En los nombres internos, todos los caracteres son significativos. En los externos, el enlazador determina el número de caracteres significativos; en casi todos los objetivos, lo son todos.

- **Si la distinción entre mayúsculas y minúsculas es significativa en un identificador con enlace externo** (C90 6.1.2).

  Esto es una propiedad del enlazador. C99 y las versiones posteriores exigen que la distinción entre mayúsculas y minúsculas sea siempre significativa en los identificadores con enlace externo. GCC no admite sistemas que no tengan esa propiedad.

<!-- @end itemize -->

<!-- @node Characters implementation
@section Characters -->

## 4.4. Caracteres

<!-- @itemize @bullet -->

- **El número de bits de un byte** (C90 3.4, C99 y C11 3.6, C23 3.7).

  Determinado por la ABI.

- **Los valores de los elementos del juego de caracteres de ejecución** (C90, C99 y C11 5.2.1, C23 5.3.1).

  Determinado por la ABI.

- **El valor único del elemento del juego de caracteres de ejecución producido por cada secuencia de escape alfabética estándar** (C90, C99 y C11 5.2.2, C23 5.3.3).

  Determinado por la ABI.

- **El valor de un objeto `char` en el que se ha almacenado un carácter que no pertenece al juego básico de caracteres de ejecución** (C90 6.1.2.5, C99, C11 y C23 6.2.5).

  Determinado por la ABI.

- **Cuál de los tipos `signed char` y `unsigned char` tiene el mismo rango, representación y comportamiento que `char` a secas** (C90 6.1.2.5, C90 6.2.1.1, C99, C11 y C23 6.2.5, C99 y C11 6.3.1.1, C23 6.3.2.1).

  <!-- @opindex fsigned-char
  @opindex funsigned-char -->

  Determinado por la ABI. Las opciones `-funsigned-char` y `-fsigned-char` cambian el valor predeterminado. Véase [carácter con o sin signo](03-04-dialecto-c.md).

- **La codificación literal, que establece la correspondencia entre los caracteres del juego de caracteres de ejecución y los valores de una constante de carácter o un literal de cadena** (C23 6.2.9, C23 6.4.5.5).

  Determinado por la ABI.

- **La codificación de literales anchos, que establece la correspondencia entre los caracteres del juego de caracteres de ejecución y los valores de una constante de carácter `wchar_t` o un literal de cadena `wchar_t`** (C23 6.2.9, C23 6.4.5.5).

  Determinado por la ABI.

- **La correspondencia entre los elementos del juego de caracteres fuente (en constantes de carácter y literales de cadena) y los elementos del juego de caracteres de ejecución** (C90 6.1.3.4, C99 y C11 6.4.4.4, C23 6.4.5.5, C90, C99 y C11 5.1.1.2, C23 5.2.1.2).

  Determinado por la ABI.

- **El valor de una constante entera de carácter que contiene más de un carácter o que contiene un carácter o una secuencia de escape que no corresponde a un carácter de ejecución de un solo byte** (C90 6.1.3.4, C99 y C11 6.4.4.4, C23 6.4.5.5).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

- **El valor de una constante de carácter ancho que contiene más de un carácter multibyte, un solo carácter multibyte que corresponde a varios elementos del juego de caracteres de ejecución extendido, o un carácter multibyte o una secuencia de escape que no está representado en ese juego** (C90 6.1.3.4, C99 y C11 6.4.4.4, C23 6.4.5.5).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

- **La configuración regional vigente que se utiliza para convertir una constante de carácter ancho formada por un único carácter multibyte, que corresponde a un elemento del juego de caracteres de ejecución extendido, en el código de carácter ancho correspondiente** (C90 6.1.3.4, C99 y C11 6.4.4.4, C23 6.4.5.5).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

- **Si se pueden concatenar tokens de literales de cadena ancha con distintos prefijos y, en tal caso, cómo se trata la secuencia de caracteres multibyte resultante** (C11 6.4.5).

  No se pueden concatenar dichos tokens.

- **La configuración regional vigente que se utiliza para convertir un literal de cadena ancha en los códigos de caracteres anchos correspondientes** (C90 6.1.4, C99 y C11 6.4.5, C23 6.4.6).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

- **El valor de un literal de cadena que contiene un carácter multibyte o una secuencia de escape no representados en el juego de caracteres de ejecución** (C90 6.1.4, C99 y C11 6.4.5, C23 6.4.6).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html).

- **La codificación de `wchar_t`, `char16_t` o `char32_t` cuando no está definida la macro de codificación estándar correspondiente (`__STDC_ISO_10646__`, `__STDC_UTF_16__` o `__STDC_UTF_32__`)** (C11 6.10.8.2, C23 6.10.10.3).

  Véase [Comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html). Los literales `char16_t` y `char32_t` se codifican siempre en UTF-16 y UTF-32, respectivamente.

<!-- @end itemize -->

<!-- Bloque 0172, implement-c.texi 242–514 -->

<!-- @node Integers implementation
@section Integers -->

## 4.5. Enteros

<!-- @itemize @bullet -->

- **Los tipos enteros extendidos que existan en la implementación** (C99, C11 y C23 6.2.5).

  GCC no admite tipos enteros extendidos.

  <!-- @c The __mode__ attribute might create types of precisions not
  @c otherwise supported, but the syntax isn't right for use everywhere
  @c the standard type names might be used.  Predefined typedefs should
  @c be used if any extended integer types are to be defined.  The
  @c __int128_t and __uint128_t typedefs are not extended integer types
  @c as they are generally longer than the ABI-specified intmax_t. -->

- **Si los tipos enteros con signo se representan en signo y magnitud, complemento a dos o complemento a uno, y si el valor extraordinario es una representación trampa o un valor ordinario** (C99 y C11 6.2.6.2).

  GCC solo admite tipos enteros en complemento a dos y todos los patrones de bits son valores ordinarios. C23 exige que los tipos enteros con signo se representen en complemento a dos.

- **El rango de conversión de un tipo entero extendido respecto de otro de igual precisión** (C99 y C11 6.3.1.1, C23 6.3.2.1).

  GCC no admite tipos enteros extendidos.

  <!-- @c If it did, there would only be one of each precision and signedness. -->

- **El resultado de convertir un entero a un tipo entero con signo cuando el valor no es representable en un objeto de ese tipo, o la señal que se genera** (C90 6.2.1.2, C99 y C11 6.3.1.3, C23 6.3.2.3).

  En la conversión a un tipo de anchura `N`, el valor se reduce módulo 2<sup>N</sup> para que quede dentro del rango del tipo. No se genera ninguna señal.

- **Los resultados de algunas operaciones bit a bit con enteros con signo** (C90 6.3, C99 y C11 6.5, C23 6.5.1).

  Los operadores bit a bit actúan sobre la representación del valor, incluidos el bit de signo y los bits de valor. Se considera que el bit de signo está inmediatamente por encima del bit de valor más significativo. En los números negativos, `>>` con signo actúa mediante extensión de signo.

  Como extensión del lenguaje C, GCC no aprovecha la libertad que le conceden C99 y versiones posteriores para tratar como indefinidos ciertos aspectos de `<<` con signo. No obstante, `-fsanitize=shift` y `-fsanitize=undefined` diagnostican esos casos. También se diagnostican cuando se requieren expresiones constantes.

- **El signo del resto de una división entera** (C90 6.3.5).

  GCC se ajusta siempre al requisito de C99 y versiones posteriores de truncar hacia cero el resultado de la división.

<!-- @end itemize -->

<!-- @node Floating point implementation
@section Floating Point -->

## 4.6. Coma flotante

<!-- @itemize @bullet -->

- **La exactitud de las operaciones de coma flotante y de las funciones de biblioteca de `<math.h>` y `<complex.h>` que devuelven resultados en coma flotante** (C90, C99 y C11 5.2.4.2.2, C23 5.3.5.3.3).

  Se desconoce la exactitud.

- **Los comportamientos de redondeo caracterizados por valores no estándar de `FLT_ROUNDS`** (C90, C99 y C11 5.2.4.2.2, C23 5.3.5.3.3).

  GCC no utiliza esos valores.

- **Los métodos de evaluación caracterizados por valores negativos no estándar de `FLT_EVAL_METHOD`** (C99 y C11 5.2.4.2.2, C23 5.3.5.3.3).

  GCC no utiliza esos valores.

- **Los métodos de evaluación caracterizados por valores negativos no estándar de `DEC_EVAL_METHOD`** (C23 5.3.5.3.4).

  GCC no utiliza esos valores.

- **Si se admiten los tipos de coma flotante decimal** (C23 6.2.5).

  Solo se admiten para determinados objetivos AArch64, i386, x86-64, PowerPC y S/390.

- **La dirección del redondeo al convertir un entero en un número de coma flotante que no puede representar exactamente el valor original** (C90 6.2.1.3, C99 y C11 6.3.1.4, C23 6.3.2.4).

  Se sigue el anexo F de C99.

- **La dirección del redondeo al convertir un número de coma flotante a un tipo de coma flotante de menor amplitud** (C90 6.2.1.4, C99 y C11 6.3.1.5, C23 6.3.2.5).

  Se sigue el anexo F de C99.

- **Cómo se elige, para ciertas constantes de coma flotante, el valor representable más próximo o el valor representable inmediatamente superior o inferior a este** (C90 6.1.3.1, C99 y C11 6.4.4.2, C23 6.4.5.3).

  Se sigue el anexo F de C99.

- **Si se contraen las expresiones de coma flotante y cómo se contraen cuando la directiva `FP_CONTRACT` no lo prohíbe** (C99 y C11 6.5, C23 6.5.1).

  Por ahora solo se contraen las expresiones si se utiliza `-ffp-contract=fast`, `-funsafe-math-optimizations` o `-ffast-math`. Esto puede cambiar.

- **El estado predeterminado de la directiva `FENV_ACCESS`** (C99 y C11 7.6.1, C23 7.6.2).

  Esta directiva no está implementada, pero el estado predeterminado es «desactivado», salvo que se utilice `-frounding-math` y no se utilice `-fno-trapping-math`; en ese caso es «activado».

- **Las excepciones, los modos de redondeo, los entornos y las clasificaciones adicionales de coma flotante, y los nombres de sus macros** (C99, C11 y C23 7.6, C99, C11 y C23 7.12).

  Esto depende de la implementación de la biblioteca de C; no lo define GCC.

- **El estado predeterminado de la directiva `FP_CONTRACT`** (C99 y C11 7.12.2, C23 7.12.3).

  Esta directiva no está implementada. Por ahora solo se contraen las expresiones si se utiliza `-ffp-contract=fast`, `-funsafe-math-optimizations` o `-ffast-math`. Esto puede cambiar.

- **Si puede producirse la excepción de coma flotante «inexacto» cuando el resultado redondeado coincide con el resultado matemático en una implementación conforme con IEC 60559** (C99 F.9).

  Esto depende de la implementación de la biblioteca de C; no lo define GCC.

- **Si puede producirse la excepción de coma flotante «subdesbordamiento» (y «inexacto») cuando un resultado es diminuto, pero no inexacto, en una implementación conforme con IEC 60559** (C99 F.9).

  Esto depende de la implementación de la biblioteca de C; no lo define GCC.

<!-- @end itemize -->

<!-- @node Constant expressions implementation
@section Constant expressions -->

## 4.7. Expresiones constantes

<!-- @itemize @bullet -->

- **Si una expresión no admitida explícitamente por esta norma es una expresión constante extendida, si se puede utilizar en los mismos contextos que las expresiones previstas por la norma y si puede ocasionar cambios semánticos potencialmente detectables en el programa** (C23 6.6).

  Las únicas expresiones constantes extendidas son las que emplean otras extensiones GNU del lenguaje C. Entre ellas hay expresiones constantes enteras y expresiones constantes aritméticas.

<!-- @end itemize -->

<!-- @node Arrays and pointers implementation
@section Arrays and Pointers -->

## 4.8. Arrays y punteros

<!-- @itemize @bullet -->

- **El resultado de convertir un puntero en un entero o viceversa** (C90 6.3.4, C99 y C11 6.3.2.3, C23 6.3.3.3).

  Una conversión explícita de puntero a entero descarta los bits más significativos si la representación del puntero es mayor que la del tipo entero. Si es menor, extiende el signo;[^extension-signo] en caso contrario, no cambia los bits.

  <!-- @c ??? We've always claimed that pointers were unsigned entities.
  @c Shouldn't we therefore be doing zero-extension?  If so, the bug
  @c is in convert_to_integer, where we call type_for_size and request
  @c a signed integral type.  On the other hand, it might be most useful
  @c for the target if we extend according to POINTERS_EXTEND_UNSIGNED. -->

  Una conversión explícita de entero a puntero descarta los bits más significativos si la representación del puntero es menor que la del tipo entero. Si es mayor, la extensión se realiza según si el entero tiene signo o no; en caso contrario, no cambian los bits.

  Al convertir un puntero en entero y de nuevo en puntero, el puntero resultante debe referirse al mismo objeto que el original; en otro caso, el comportamiento es indefinido. Es decir, no se puede utilizar la aritmética de enteros para eludir las reglas de comportamiento indefinido de la aritmética de punteros establecidas en C99 y C11 6.5.6/8.

- **El tamaño del resultado de restar dos punteros a elementos del mismo array** (C90 6.3.6, C99 y C11 6.5.6, C23 6.5.7).

  El valor es el indicado en la norma y el tipo viene determinado por la ABI.

<!-- @end itemize -->

<!-- @node Hints implementation
@section Hints -->

## 4.9. Indicaciones al compilador

<!-- @itemize @bullet -->

- **Hasta qué punto son efectivas las sugerencias hechas mediante el especificador de clase de almacenamiento `register`** (C90 6.5.1, C99 y C11 6.7.1, C23 6.7.2).

  El especificador `register` solo afecta a la generación de código de las siguientes formas:

  <!-- @itemize @bullet -->

  - Cuando se utiliza como parte de la extensión de variables de registro, véase [Variables de registro explícitas](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Explicit-Register-Variables.html).

  - Cuando se utiliza `-O0`, el compilador asigna espacio separado en la pila a todas las variables sin el especificador de clase de almacenamiento `register`. Si se indica `register`, la variable puede durar menos de lo que indica el código y puede no llegar a almacenarse en memoria.

  - En algunos objetivos x86 poco habituales, `setjmp` no guarda los registros en todas las circunstancias. En tales casos, GCC no asigna variables a registros salvo que estén marcadas con `register`.

  <!-- @end itemize -->

- **Hasta qué punto son efectivas las sugerencias hechas mediante el especificador de función `inline`** (C99 y C11 6.7.4, C23 6.7.5).

  GCC no integra ninguna función en línea si se utiliza `-fno-inline` o `-O0`. En los demás casos, puede haber muchos motivos por los que GCC no pueda integrar una función. Se puede utilizar `-Winline` para averiguar si una función no se ha integrado en línea y por qué.

<!-- @end itemize -->

<!-- Bloque 0173, implement-c.texi 515–796 -->

<!-- @node Structures unions enumerations and bit-fields implementation
@section Structures, Unions, Enumerations, and Bit-Fields -->

## 4.10. Estructuras, uniones, enumeraciones y campos de bits

<!-- @itemize @bullet -->

- **El acceso a un miembro de un objeto de tipo unión mediante un miembro de un tipo distinto** (C90 6.3.2.3).

  Los bytes pertinentes de la representación del objeto se tratan como un objeto del tipo utilizado para el acceso. Véase [Reinterpretación de tipos](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Optimize-Options.html#Type-punning). Puede tratarse de una representación trampa.

- **Si un campo de bits de tipo `int` a secas se trata como campo de bits de tipo `signed int` o `unsigned int`** (C90 6.5.2, C90 6.5.2.1, C99 y C11 6.7.2, C23 6.7.3, C99 y C11 6.7.2.1, C23 6.7.3.2).

  <!-- @opindex funsigned-bitfields -->

  De forma predeterminada se trata como `signed int`, pero el comportamiento se puede cambiar con `-funsigned-bitfields`.

- **Qué tipos se permiten para los campos de bits aparte de `_Bool`, `signed int` y `unsigned int`** (C99 y C11 6.7.2.1, C23 6.7.3.2).

  Se permiten otros tipos enteros, como `long int`, y los tipos enumerados, incluso en modo de conformidad estricta.

- **Si se permiten los tipos atómicos en los campos de bits** (C11 6.7.2.1, C23 6.7.3.2).

  No se permiten tipos atómicos en los campos de bits.

- **Si un campo de bits puede atravesar el límite de una unidad de almacenamiento** (C90 6.5.2.1, C99 y C11 6.7.2.1, C23 6.7.3.2).

  Determinado por la ABI.

- **El orden de asignación de los campos de bits dentro de una unidad** (C90 6.5.2.1, C99 y C11 6.7.2.1, C23 6.7.3.2).

  Determinado por la ABI.

- **La alineación de los miembros de una estructura que no son campos de bits** (C90 6.5.2.1, C99 y C11 6.7.2.1, C23 6.7.3.2).

  Determinado por la ABI.

- **El tipo entero compatible con cada tipo enumerado** (C90 6.5.2.2, C99 y C11 6.7.2.2, C23 6.7.3.3).

  <!-- @opindex fshort-enums -->

  Normalmente, el tipo es `unsigned int` si no hay valores negativos en la enumeración; de lo contrario, es `int`. Si se indica `-fshort-enums` y hay valores negativos, se utiliza el primero de `signed char`, `short` e `int` que pueda representar todos los valores. Si no los hay, se utiliza el primero de `unsigned char`, `unsigned short` y `unsigned int` que pueda representar todos los valores.

  <!-- @c On a few unusual targets with 64-bit int, this doesn't agree with
  @c the code and one of the types accessed via mode attributes (which
  @c are not currently considered extended integer types) may be used.
  @c If these types are made extended integer types, it would still be
  @c the case that -fshort-enums stops the implementation from
  @c conforming to C90 on those targets. -->

  En algunos objetivos, `-fshort-enums` es la opción predeterminada; lo determina la ABI.

<!-- @end itemize -->

<!-- @node Qualifiers implementation
@section Qualifiers -->

## 4.11. Calificadores

<!-- @itemize @bullet -->

- **Qué constituye un acceso a un objeto cuyo tipo tiene el calificador `volatile`** (C90 6.5.3, C99 y C11 6.7.3, C23 6.7.4).

  Normalmente se accede a estos objetos mediante punteros y se utilizan para acceder al hardware. En la mayoría de las expresiones es evidente qué constituye una lectura y qué constituye una escritura. Por ejemplo:

  ```c
  volatile int *dst = somevalue;
  volatile int *src = someothervalue;
  *dst = *src;
  ```

  Esto provoca una lectura del objeto volátil al que apunta `src` y almacena el valor en el objeto volátil al que apunta `dst`. No se garantiza que estas lecturas y escrituras sean atómicas, sobre todo para objetos mayores que `int`.

  Sin embargo, si no se modifica el almacenamiento volátil ni se utiliza el valor almacenado, la situación es menos clara. Por ejemplo:

  ```c
  volatile int *src = somevalue;
  *src;
  ```

  Según la norma de C, esta expresión es un valor derecho (rvalue) cuyo tipo es la versión sin calificadores de su tipo original, es decir, `int`. De este tipo depende que GCC lo interprete como una lectura del objeto volátil apuntado o solo como una petición de evaluar la expresión por sus efectos secundarios.

  Si es un tipo escalar o, en la mayoría de los objetivos, un tipo agregado cuyo único objeto miembro sea de tipo escalar o un tipo unión cuyos objetos miembros sean escalares, GCC interpreta la expresión como una lectura del objeto volátil. En los demás casos, la expresión solo se evalúa por sus efectos secundarios.

  Cuando un objeto de tipo agregado, con el mismo tamaño y alineación que un tipo escalar `S`, es objeto de un acceso volátil mediante una expresión de asignación o una función atómica, se accede a él como si su tipo declarado fuera `volatile S`.

<!-- @end itemize -->

<!-- @node Types implementation
@section Types -->

## 4.12. Tipos

<!-- @itemize @bullet -->

- **La formación, en un programa, del tipo compuesto de un tipo enumerado y un tipo entero que no es enumerado** (C23 6.2.7).

  El tipo compuesto es el tipo enumerado.

- **Si se admite que una declaración cuyo tipo se infiere contenga un declarador de puntero, array o función** (C23 6.7.10).

  No se admite.

- **Si se admite que una declaración cuyo tipo se infiere no contenga ningún declarador o contenga más de uno** (C23 6.7.10).

  No se admite.

<!-- @end itemize -->

<!-- @node Declarators implementation
@section Declarators -->

## 4.13. Declaradores

<!-- @itemize @bullet -->

- **El número máximo de declaradores que pueden modificar un tipo aritmético, de estructura o de unión** (C90 6.5.4).

  GCC solo está limitado por la memoria disponible.

<!-- @end itemize -->

<!-- @node Statements implementation
@section Statements -->

## 4.14. Sentencias

<!-- @itemize @bullet -->

- **El número máximo de valores `case` en una sentencia `switch`** (C90 6.6.4.2).

  GCC solo está limitado por la memoria disponible.

<!-- @end itemize -->

<!-- @node Preprocessing directives implementation
@section Preprocessing Directives -->

## 4.15. Directivas del preprocesador

Consúltese el [comportamiento definido por la implementación en el preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Implementation-defined-behavior.html) para más detalles sobre estos aspectos.

<!-- @itemize @bullet -->

- **Las posiciones dentro de las directivas `#pragma` en las que se reconocen tokens de preprocesamiento de nombre de cabecera** (C11 y C23 6.4, C11 6.4.7, C23 6.4.8).

- **Cómo se hacen corresponder las secuencias de ambas formas de nombres de cabecera con cabeceras o nombres de archivos fuente externos** (C90 6.1.7, C99 y C11 6.4.7, C23 6.4.8).

- **Si el valor de una constante de carácter en una expresión constante que controla la inclusión condicional coincide con el de la misma constante en el juego de caracteres de ejecución** (C90 6.8.1, C99 y C11 6.10.1, C23 6.10.2).

- **Si una constante de carácter de un solo carácter puede tener un valor negativo en una expresión constante que controla la inclusión condicional** (C90 6.8.1, C99 y C11 6.10.1, C23 6.10.2).

- **Dónde se busca una cabecera incluida y delimitada por `<>`, y cómo se indican los lugares de búsqueda o se identifica la cabecera** (C90 6.8.2, C99 y C11 6.10.2, C23 6.10.3).

- **Cómo se busca el archivo fuente indicado en una inclusión de cabecera delimitada por `""`** (C90 6.8.2, C99 y C11 6.10.2, C23 6.10.3).

- **Cómo se busca el archivo de recurso indicado en un nombre de recurso incrustado delimitado por `""`** (C23 6.10.4).

- **El método con el que los tokens de preprocesamiento de una directiva `#include`, posiblemente resultantes de la expansión de macros, se combinan para formar un nombre de cabecera** (C90 6.8.2, C99 y C11 6.10.2, C23 6.10.3).

- **El límite de anidamiento en el procesamiento de `#include`** (C90 6.8.2, C99 y C11 6.10.2, C23 6.10.3).

- **El método con el que los tokens de preprocesamiento de una directiva `#embed`, posiblemente resultantes de la expansión de macros, se combinan para formar un nombre de recurso** (C23 6.10.4).

- **La correspondencia entre los datos de un recurso y los valores de las expresiones constantes enteras, si las hay, en el reemplazo de una directiva `#embed`** (C23 6.10.4).

- **La anchura de un recurso localizado mediante la directiva `#embed`** (C23 6.10.4).

- **Si el operador `#` inserta un carácter `\` antes del carácter `\` que da comienzo a un nombre universal de carácter en una constante de carácter o un literal de cadena** (C99 y C11 6.10.3.2, C23 6.10.5.3).

- **El comportamiento de cada directiva reconocida que no sea `STDC #pragma`** (C90 6.8.6, C99 y C11 6.10.6, C23 6.10.8).

  Para las directivas pragma que GCC admite en todos los objetivos, véase [Directivas pragma del preprocesador](https://gcc.gnu.org/onlinedocs/cpp/Pragmas.html). Para las específicas del objetivo, véase [Directivas pragma aceptadas por GCC](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Pragmas.html).

- **Las definiciones de `__DATE__` y `__TIME__` cuando no están disponibles, respectivamente, la fecha y la hora de traducción** (C90 6.8.8, C99 6.10.8, C11 6.10.8.1, C23 6.10.10.2).

<!-- @end itemize -->

<!-- @node Library functions implementation
@section Library Functions -->

## 4.16. Funciones de biblioteca

El comportamiento en la mayoría de estos puntos depende de la implementación de la biblioteca de C; no lo define GCC.

<!-- @itemize @bullet -->

- **La constante de puntero nulo en la que se expande la macro `NULL`** (C90 7.1.6, C99 7.17, C11 7.19, C23 7.21).

  En `<stddef.h>`, `NULL` se expande a `((void *)0)`. GCC no proporciona las demás cabeceras que definen `NULL` y algunas implementaciones de la biblioteca pueden utilizar otras definiciones en ellas.

<!-- @end itemize -->

<!-- Bloque 0174, implement-c.texi 797–852 -->

<!-- @node Architecture implementation
@section Architecture -->

## 4.17. Arquitectura

<!-- @itemize @bullet -->

- **Los valores o las expresiones que se asignan a las macros especificadas en las cabeceras `<float.h>`, `<limits.h>` y `<stdint.h>`** (C90, C99 y C11 5.2.4.2, C23 5.3.5.3, C99 7.18.2, C99 7.18.3, C11 7.20.2, C11 7.20.3, C23 7.22).

  Determinado por la ABI.

- **El resultado de intentar acceder indirectamente a un objeto con duración de almacenamiento automática o de hilo desde un hilo distinto del hilo al que está asociado** (C11 y C23 6.2.4).

  Estos accesos se admiten con los mismos requisitos de sincronización que se aplican al acceso concurrente a cualquier objeto.

- **El número, el orden y la codificación de los bytes de un objeto cuando esta norma internacional no los especifique explícitamente** (C99, C11 y C23 6.2.6.1).

  Determinado por la ABI.

- **Si se admiten alineaciones extendidas y en qué contextos se admiten** (C11 y C23 6.2.8).

  Se admiten alineaciones extendidas de hasta 2<sup>28</sup> bytes para los objetos con duración de almacenamiento automática. Vienen determinadas por la ABI para los objetos con duración de almacenamiento estática y de hilo.

- **Los valores válidos de alineación, si los hay, distintos de los devueltos por una expresión `_Alignof` para los tipos fundamentales** (C11 y C23 6.2.8).

  Las alineaciones válidas son potencias de 2 hasta 2<sup>28</sup>, inclusive.

- **El valor del resultado de los operadores `sizeof` y `_Alignof`** (C90 6.3.3.4, C99 y C11 6.5.3.4, C23 6.5.4.5).

  Determinado por la ABI.

<!-- @end itemize -->

<!-- @node Locale-specific behavior implementation
@section Locale-Specific Behavior -->

## 4.18. Comportamiento dependiente de la configuración regional

El comportamiento en estos puntos depende de la implementación de la biblioteca de C; no lo define GCC.

[^extension-signo]: En futuras versiones, GCC puede extender rellenando con ceros o utilizar un patrón `ptr_extend` definido por el objetivo. No se debe depender de la extensión de signo.

---

[Anterior: capítulo 3, Módulos de C++](03-23-modulos-cpp.md) · [Índice](README.md) · [Siguiente: capítulo 5](05-comportamiento-cpp.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
