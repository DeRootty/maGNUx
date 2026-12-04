# 7. Funciones integradas de GCC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción parcial, bloques 0270–0277 (apartados 7.1–7.6). Traducción no oficial asistida por IA, pendiente de revisión humana. [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Built-in-Functions.html).  
**Original:** [extend.texi, líneas 14912–16730](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/extend.texi#L14912-L16730), blob `47e0865c676c76377e411543cf44cea5270b6176`.  
Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior; véase [avisos y licencia](00-edicion-y-licencia.md).

<!-- Bloque 0270, extend.texi 14912–15390 -->

<a id="bloque-0270"></a>

<!-- @node Built-in Functions -->

<!-- @chapter Built-in Functions Provided by GCC -->

<!-- @cindex Built-in Functions -->

GCC proporciona un gran número de funciones integradas declaradas implícitamente, que el compilador suele expandir en línea. Algunas se corresponden directamente con rutinas de la biblioteca estándar. Otras son de uso interno para procesar excepciones o listas de argumentos de longitud variable y no se documentan aquí porque pueden cambiar de vez en cuando; se desaconseja su uso general.

Las demás funciones sirven para optimizar o para exponer operaciones de bajo nivel necesarias para implementar funciones de biblioteca u otros mecanismos de enlace entre GCC y otros lenguajes o bibliotecas. Algunas dependen del objetivo y dan acceso directo a instrucciones sin equivalente directo en C, sin necesidad de escribir ensamblador. También hay funciones integradas para diversas comprobaciones de errores en tiempo de ejecución.

El nombre de la mayoría empieza por `__builtin_`, aunque no todas siguen esa convención. Salvo indicación en contrario, todas están disponibles en cualquiera de los lenguajes de la familia C que admite GCC.

Salvo las que tienen un equivalente en una biblioteca, como las [funciones de la biblioteca de C](#71-funciones-integradas-de-la-biblioteca-de-c), y las que se expanden a llamadas de biblioteca, las funciones integradas de GCC siempre se expanden en línea. Por tanto, no tienen un punto de entrada correspondiente ni se puede obtener su dirección. Usarlas en una expresión que no sea una llamada a función produce un error de compilación.

<!--
@menu
* Library Builtins::	Built-in equivalents for C library functions.
* Numeric Builtins::	Additional builtins for numeric and bit operations.
* Stack Allocation::	Built-in alloca variants.
* Nonlocal Gotos::      Built-ins for nonlocal gotos.
* Constructing Calls::  Built-ins for dispatching a call to another function.
* Return Address::      Getting the return or frame address of a function.
* Stack Scrubbing::     Stack scrubbing internal interfaces.
* Vector Extensions::   Using vector instructions through built-in functions.
* Atomic Memory Access:: __atomic and __sync builtins.
* Object Size Checking:: Built-in functions for limited buffer overflow
                        checking.
* New/Delete Builtins:: Built-in functions for C++ allocations and deallocations.
* Other Builtins::      Other built-in functions.
* Target Builtins::     Built-in functions specific to particular targets.
@end menu
-->

- [7.1. Funciones integradas de la biblioteca de C](#71-funciones-integradas-de-la-biblioteca-de-c)
- [7.2. Funciones integradas adicionales para operaciones numéricas](#72-funciones-integradas-adicionales-para-operaciones-numéricas)
- [7.3. Funciones integradas para asignar espacio en la pila](#73-funciones-integradas-para-asignar-espacio-en-la-pila)
- [7.4. Saltos no locales](#74-saltos-no-locales)
- [7.5. Construcción de llamadas a funciones](#75-construcción-de-llamadas-a-funciones)
- [7.6. Direcciones de retorno y de marco de una función](#76-direcciones-de-retorno-y-de-marco-de-una-función)

<!-- @node Library Builtins -->

<!-- @section Builtins for C Library Functions -->

## 7.1. Funciones integradas de la biblioteca de C

<!-- @cindex built-in library functions -->

<!-- @cindex library function builtins -->

<!-- @cindex C library function builtins -->

<!-- @findex __builtin_iseqsig -->

<!-- @findex __builtin_isfinite -->

<!-- @findex __builtin_isnormal -->

<!-- @findex __builtin_isgreater -->

<!-- @findex __builtin_isgreaterequal -->

<!-- @findex __builtin_isunordered -->

<!-- @findex __builtin_speculation_safe_value -->

<!-- @findex _Exit -->

<!-- @findex _exit -->

<!-- @findex abort -->

<!-- @findex abs -->

<!-- @findex acos -->

<!-- @findex acosf -->

<!-- @findex acosh -->

<!-- @findex acoshf -->

<!-- @findex acoshl -->

<!-- @findex acosl -->

<!-- @findex acospi -->

<!-- @findex acospif -->

<!-- @findex acospil -->

<!-- @findex alloca -->

<!-- @findex asin -->

<!-- @findex asinf -->

<!-- @findex asinh -->

<!-- @findex asinhf -->

<!-- @findex asinhl -->

<!-- @findex asinl -->

<!-- @findex asinpi -->

<!-- @findex asinpif -->

<!-- @findex asinpil -->

<!-- @findex atan -->

<!-- @findex atan2 -->

<!-- @findex atan2f -->

<!-- @findex atan2l -->

<!-- @findex atan2pi -->

<!-- @findex atan2pif -->

<!-- @findex atan2pil -->

<!-- @findex atanf -->

<!-- @findex atanh -->

<!-- @findex atanhf -->

<!-- @findex atanhl -->

<!-- @findex atanl -->

<!-- @findex atanpi -->

<!-- @findex atanpif -->

<!-- @findex atanpil -->

<!-- @findex bcmp -->

<!-- @findex bzero -->

<!-- @findex cabs -->

<!-- @findex cabsf -->

<!-- @findex cabsl -->

<!-- @findex cacos -->

<!-- @findex cacosf -->

<!-- @findex cacosh -->

<!-- @findex cacoshf -->

<!-- @findex cacoshl -->

<!-- @findex cacosl -->

<!-- @findex calloc -->

<!-- @findex carg -->

<!-- @findex cargf -->

<!-- @findex cargl -->

<!-- @findex casin -->

<!-- @findex casinf -->

<!-- @findex casinh -->

<!-- @findex casinhf -->

<!-- @findex casinhl -->

<!-- @findex casinl -->

<!-- @findex catan -->

<!-- @findex catanf -->

<!-- @findex catanh -->

<!-- @findex catanhf -->

<!-- @findex catanhl -->

<!-- @findex catanl -->

<!-- @findex cbrt -->

<!-- @findex cbrtf -->

<!-- @findex cbrtl -->

<!-- @findex ccos -->

<!-- @findex ccosf -->

<!-- @findex ccosh -->

<!-- @findex ccoshf -->

<!-- @findex ccoshl -->

<!-- @findex ccosl -->

<!-- @findex ceil -->

<!-- @findex ceilf -->

<!-- @findex ceill -->

<!-- @findex cexp -->

<!-- @findex cexpf -->

<!-- @findex cexpl -->

<!-- @findex cimag -->

<!-- @findex cimagf -->

<!-- @findex cimagl -->

<!-- @findex clog -->

<!-- @findex clogf -->

<!-- @findex clogl -->

<!-- @findex clog10 -->

<!-- @findex clog10f -->

<!-- @findex clog10l -->

<!-- @findex conj -->

<!-- @findex conjf -->

<!-- @findex conjl -->

<!-- @findex copysign -->

<!-- @findex copysignf -->

<!-- @findex copysignl -->

<!-- @findex cos -->

<!-- @findex cosf -->

<!-- @findex cosh -->

<!-- @findex coshf -->

<!-- @findex coshl -->

<!-- @findex cosl -->

<!-- @findex cospi -->

<!-- @findex cospif -->

<!-- @findex cospil -->

<!-- @findex cpow -->

<!-- @findex cpowf -->

<!-- @findex cpowl -->

<!-- @findex cproj -->

<!-- @findex cprojf -->

<!-- @findex cprojl -->

<!-- @findex creal -->

<!-- @findex crealf -->

<!-- @findex creall -->

<!-- @findex csin -->

<!-- @findex csinf -->

<!-- @findex csinh -->

<!-- @findex csinhf -->

<!-- @findex csinhl -->

<!-- @findex csinl -->

<!-- @findex csqrt -->

<!-- @findex csqrtf -->

<!-- @findex csqrtl -->

<!-- @findex ctan -->

<!-- @findex ctanf -->

<!-- @findex ctanh -->

<!-- @findex ctanhf -->

<!-- @findex ctanhl -->

<!-- @findex ctanl -->

<!-- @findex dcgettext -->

<!-- @findex dgettext -->

<!-- @findex drem -->

<!-- @findex dremf -->

<!-- @findex dreml -->

<!-- @findex erf -->

<!-- @findex erfc -->

<!-- @findex erfcf -->

<!-- @findex erfcl -->

<!-- @findex erff -->

<!-- @findex erfl -->

<!-- @findex exit -->

<!-- @findex exp -->

<!-- @findex exp10 -->

<!-- @findex exp10f -->

<!-- @findex exp10l -->

<!-- @findex exp2 -->

<!-- @findex exp2f -->

<!-- @findex exp2l -->

<!-- @findex expf -->

<!-- @findex expl -->

<!-- @findex expm1 -->

<!-- @findex expm1f -->

<!-- @findex expm1l -->

<!-- @findex fabs -->

<!-- @findex fabsf -->

<!-- @findex fabsl -->

<!-- @findex fdim -->

<!-- @findex fdimf -->

<!-- @findex fdiml -->

<!-- @findex ffs -->

<!-- @findex floor -->

<!-- @findex floorf -->

<!-- @findex floorl -->

<!-- @findex fma -->

<!-- @findex fmaf -->

<!-- @findex fmal -->

<!-- @findex fmax -->

<!-- @findex fmaxf -->

<!-- @findex fmaxl -->

<!-- @findex fmin -->

<!-- @findex fminf -->

<!-- @findex fminl -->

<!-- @findex fmod -->

<!-- @findex fmodf -->

<!-- @findex fmodl -->

<!-- @findex fprintf -->

<!-- @findex fprintf_unlocked -->

<!-- @findex fputs -->

<!-- @findex fputs_unlocked -->

<!-- @findex free -->

<!-- @findex frexp -->

<!-- @findex frexpf -->

<!-- @findex frexpl -->

<!-- @findex fscanf -->

<!-- @findex gamma -->

<!-- @findex gammaf -->

<!-- @findex gammal -->

<!-- @findex gamma_r -->

<!-- @findex gammaf_r -->

<!-- @findex gammal_r -->

<!-- @findex gettext -->

<!-- @findex hypot -->

<!-- @findex hypotf -->

<!-- @findex hypotl -->

<!-- @findex ilogb -->

<!-- @findex ilogbf -->

<!-- @findex ilogbl -->

<!-- @findex imaxabs -->

<!-- @findex index -->

<!-- @findex isalnum -->

<!-- @findex isalpha -->

<!-- @findex isascii -->

<!-- @findex isblank -->

<!-- @findex iscntrl -->

<!-- @findex isdigit -->

<!-- @findex isgraph -->

<!-- @findex islower -->

<!-- @findex isprint -->

<!-- @findex ispunct -->

<!-- @findex isspace -->

<!-- @findex isupper -->

<!-- @findex iswalnum -->

<!-- @findex iswalpha -->

<!-- @findex iswblank -->

<!-- @findex iswcntrl -->

<!-- @findex iswdigit -->

<!-- @findex iswgraph -->

<!-- @findex iswlower -->

<!-- @findex iswprint -->

<!-- @findex iswpunct -->

<!-- @findex iswspace -->

<!-- @findex iswupper -->

<!-- @findex iswxdigit -->

<!-- @findex isxdigit -->

<!-- @findex j0 -->

<!-- @findex j0f -->

<!-- @findex j0l -->

<!-- @findex j1 -->

<!-- @findex j1f -->

<!-- @findex j1l -->

<!-- @findex jn -->

<!-- @findex jnf -->

<!-- @findex jnl -->

<!-- @findex labs -->

<!-- @findex ldexp -->

<!-- @findex ldexpf -->

<!-- @findex ldexpl -->

<!-- @findex lgamma -->

<!-- @findex lgammaf -->

<!-- @findex lgammal -->

<!-- @findex lgamma_r -->

<!-- @findex lgammaf_r -->

<!-- @findex lgammal_r -->

<!-- @findex llabs -->

<!-- @findex llrint -->

<!-- @findex llrintf -->

<!-- @findex llrintl -->

<!-- @findex llround -->

<!-- @findex llroundf -->

<!-- @findex llroundl -->

<!-- @findex log -->

<!-- @findex log10 -->

<!-- @findex log10f -->

<!-- @findex log10l -->

<!-- @findex log1p -->

<!-- @findex log1pf -->

<!-- @findex log1pl -->

<!-- @findex log2 -->

<!-- @findex log2f -->

<!-- @findex log2l -->

<!-- @findex logb -->

<!-- @findex logbf -->

<!-- @findex logbl -->

<!-- @findex logf -->

<!-- @findex logl -->

<!-- @findex lrint -->

<!-- @findex lrintf -->

<!-- @findex lrintl -->

<!-- @findex lround -->

<!-- @findex lroundf -->

<!-- @findex lroundl -->

<!-- @findex malloc -->

<!-- @findex memchr -->

<!-- @findex memcmp -->

<!-- @findex memcpy -->

<!-- @findex mempcpy -->

<!-- @findex memset -->

<!-- @findex modf -->

<!-- @findex modff -->

<!-- @findex modfl -->

<!-- @findex nearbyint -->

<!-- @findex nearbyintf -->

<!-- @findex nearbyintl -->

<!-- @findex nextafter -->

<!-- @findex nextafterf -->

<!-- @findex nextafterl -->

<!-- @findex nexttoward -->

<!-- @findex nexttowardf -->

<!-- @findex nexttowardl -->

<!-- @findex pow -->

<!-- @findex pow10 -->

<!-- @findex pow10f -->

<!-- @findex pow10l -->

<!-- @findex powf -->

<!-- @findex powl -->

<!-- @findex printf -->

<!-- @findex printf_unlocked -->

<!-- @findex putchar -->

<!-- @findex puts -->

<!-- @findex realloc -->

<!-- @findex remainder -->

<!-- @findex remainderf -->

<!-- @findex remainderl -->

<!-- @findex remquo -->

<!-- @findex remquof -->

<!-- @findex remquol -->

<!-- @findex rindex -->

<!-- @findex rint -->

<!-- @findex rintf -->

<!-- @findex rintl -->

<!-- @findex round -->

<!-- @findex roundf -->

<!-- @findex roundl -->

<!-- @findex scalb -->

<!-- @findex scalbf -->

<!-- @findex scalbl -->

<!-- @findex scalbln -->

<!-- @findex scalblnf -->

<!-- @findex scalblnf -->

<!-- @findex scalbn -->

<!-- @findex scalbnf -->

<!-- @findex scanfnl -->

<!-- @findex signbit -->

<!-- @findex signbitf -->

<!-- @findex signbitl -->

<!-- @findex signbitd32 -->

<!-- @findex signbitd64 -->

<!-- @findex signbitd128 -->

<!-- @findex significand -->

<!-- @findex significandf -->

<!-- @findex significandl -->

<!-- @findex sin -->

<!-- @findex sincos -->

<!-- @findex sincosf -->

<!-- @findex sincosl -->

<!-- @findex sinf -->

<!-- @findex sinh -->

<!-- @findex sinhf -->

<!-- @findex sinhl -->

<!-- @findex sinl -->

<!-- @findex sinpi -->

<!-- @findex sinpif -->

<!-- @findex sinpil -->

<!-- @findex snprintf -->

<!-- @findex sprintf -->

<!-- @findex sqrt -->

<!-- @findex sqrtf -->

<!-- @findex sqrtl -->

<!-- @findex sscanf -->

<!-- @findex stpcpy -->

<!-- @findex stpncpy -->

<!-- @findex strcasecmp -->

<!-- @findex strcat -->

<!-- @findex strchr -->

<!-- @findex strcmp -->

<!-- @findex strcpy -->

<!-- @findex strcspn -->

<!-- @findex strdup -->

<!-- @findex strfmon -->

<!-- @findex strftime -->

<!-- @findex strlen -->

<!-- @findex strncasecmp -->

<!-- @findex strncat -->

<!-- @findex strncmp -->

<!-- @findex strncpy -->

<!-- @findex strndup -->

<!-- @findex strnlen -->

<!-- @findex strpbrk -->

<!-- @findex strrchr -->

<!-- @findex strspn -->

<!-- @findex strstr -->

<!-- @findex tan -->

<!-- @findex tanf -->

<!-- @findex tanh -->

<!-- @findex tanhf -->

<!-- @findex tanhl -->

<!-- @findex tanl -->

<!-- @findex tanpi -->

<!-- @findex tanpif -->

<!-- @findex tanpil -->

<!-- @findex tgamma -->

<!-- @findex tgammaf -->

<!-- @findex tgammal -->

<!-- @findex toascii -->

<!-- @findex tolower -->

<!-- @findex toupper -->

<!-- @findex towlower -->

<!-- @findex towupper -->

<!-- @findex trunc -->

<!-- @findex truncf -->

<!-- @findex truncl -->

<!-- @findex vfprintf -->

<!-- @findex vfscanf -->

<!-- @findex vprintf -->

<!-- @findex vscanf -->

<!-- @findex vsnprintf -->

<!-- @findex vsprintf -->

<!-- @findex vsscanf -->

<!-- @findex y0 -->

<!-- @findex y0f -->

<!-- @findex y0l -->

<!-- @findex y1 -->

<!-- @findex y1f -->

<!-- @findex y1l -->

<!-- @findex yn -->

<!-- @findex ynf -->

<!-- @findex ynl -->

<!-- @opindex fno-builtin -->

GCC incorpora versiones integradas de muchas funciones de la biblioteca estándar de C. Se presentan en dos formas: con el prefijo `__builtin_` y sin él. Ambas tienen el mismo tipo (incluido el prototipo), la misma dirección cuando se toma y el mismo significado que sus equivalentes en la biblioteca de C, incluso con `-fno-builtin` (véanse las [opciones del dialecto de C](03-04-dialecto-c.md)). Muchas solo se optimizan en determinadas circunstancias; si no se optimizan en un caso concreto, se emite una llamada a la función de biblioteca.

<!-- Bloque 0271, extend.texi 15391–15543 -->

<a id="bloque-0271"></a>

<!-- @opindex ansi -->

<!-- @opindex std -->

Fuera de los modos ISO C estrictos (`-ansi`, `-std=c90`, `-std=c99` o `-std=c11`), estas funciones se pueden tratar como integradas: `_exit`, `alloca`, `acospi`, `acospif`, `acospil`, `asinpi`, `asinpif`, `asinpil`, `atan2pi`, `atan2pif`, `atan2pil`, `atanpi`, `atanpif`, `atanpil`, `bcmp`, `bzero`, `cospi`, `cospif`, `cospil`, `dcgettext`, `dgettext`, `dremf`, `dreml`, `drem`, `exp10f`, `exp10l`, `exp10`, `ffsll`, `ffsl`, `ffs`, `fprintf_unlocked`, `fputs_unlocked`, `gammaf`, `gammal`, `gamma`, `gammaf_r`, `gammal_r`, `gamma_r`, `gettext`, `index`, `isascii`, `j0f`, `j0l`, `j0`, `j1f`, `j1l`, `j1`, `jnf`, `jnl`, `jn`, `lgammaf_r`, `lgammal_r`, `lgamma_r`, `mempcpy`, `pow10f`, `pow10l`, `pow10`, `printf_unlocked`, `rindex`, `roundeven`, `roundevenf`, `roundevenl`, `scalbf`, `scalbl`, `scalb`, `signbit`, `signbitf`, `signbitl`, `signbitd32`, `signbitd64`, `signbitd128`, `significandf`, `significandl`, `significand`, `sincosf`, `sincosl`, `sincos`, `sinpif`, `sinpil`, `sinpi`, `stpcpy`, `stpncpy`, `strcasecmp`, `strdup`, `strfmon`, `strncasecmp`, `strndup`, `strnlen`, `tanpif`, `tanpil`, `tanpi`, `toascii`, `y0f`, `y0l`, `y0`, `y1f`, `y1l`, `y1`, `ynf`, `ynl` y `yn`. Todas tienen una versión con el prefijo `__builtin_`, utilizable incluso en modo C90 estricto.

Estas funciones de ISO C99 se tratan como integradas salvo en modo ISO C90 estricto (`-ansi` o `-std=c90`): `_Exit`, `acoshf`, `acoshl`, `acosh`, `asinhf`, `asinhl`, `asinh`, `atanhf`, `atanhl`, `atanh`, `cabsf`, `cabsl`, `cabs`, `cacosf`, `cacoshf`, `cacoshl`, `cacosh`, `cacosl`, `cacos`, `cargf`, `cargl`, `carg`, `casinf`, `casinhf`, `casinhl`, `casinh`, `casinl`, `casin`, `catanf`, `catanhf`, `catanhl`, `catanh`, `catanl`, `catan`, `cbrtf`, `cbrtl`, `cbrt`, `ccosf`, `ccoshf`, `ccoshl`, `ccosh`, `ccosl`, `ccos`, `cexpf`, `cexpl`, `cexp`, `cimagf`, `cimagl`, `cimag`, `clogf`, `clogl`, `clog`, `conjf`, `conjl`, `conj`, `copysignf`, `copysignl`, `copysign`, `cpowf`, `cpowl`, `cpow`, `cprojf`, `cprojl`, `cproj`, `crealf`, `creall`, `creal`, `csinf`, `csinhf`, `csinhl`, `csinh`, `csinl`, `csin`, `csqrtf`, `csqrtl`, `csqrt`, `ctanf`, `ctanhf`, `ctanhl`, `ctanh`, `ctanl`, `ctan`, `erfcf`, `erfcl`, `erfc`, `erff`, `erfl`, `erf`, `exp2f`, `exp2l`, `exp2`, `expm1f`, `expm1l`, `expm1`, `fdimf`, `fdiml`, `fdim`, `fmaf`, `fmal`, `fmaxf`, `fmaxl`, `fmax`, `fma`, `fminf`, `fminl`, `fmin`, `hypotf`, `hypotl`, `hypot`, `ilogbf`, `ilogbl`, `ilogb`, `imaxabs`, `isblank`, `iswblank`, `lgammaf`, `lgammal`, `lgamma`, `llabs`, `llrintf`, `llrintl`, `llrint`, `llroundf`, `llroundl`, `llround`, `log1pf`, `log1pl`, `log1p`, `log2f`, `log2l`, `log2`, `logbf`, `logbl`, `logb`, `lrintf`, `lrintl`, `lrint`, `lroundf`, `lroundl`, `lround`, `nearbyintf`, `nearbyintl`, `nearbyint`, `nextafterf`, `nextafterl`, `nextafter`, `nexttowardf`, `nexttowardl`, `nexttoward`, `remainderf`, `remainderl`, `remainder`, `remquof`, `remquol`, `remquo`, `rintf`, `rintl`, `rint`, `roundf`, `roundl`, `round`, `scalblnf`, `scalblnl`, `scalbln`, `scalbnf`, `scalbnl`, `scalbn`, `snprintf`, `tgammaf`, `tgammal`, `tgamma`, `truncf`, `truncl`, `trunc`, `vfscanf`, `vscanf`, `vsnprintf` y `vsscanf`.

También hay versiones integradas de las siguientes funciones de ISO C99: `acosf`, `acosl`, `asinf`, `asinl`, `atan2f`, `atan2l`, `atanf`, `atanl`, `ceilf`, `ceill`, `cosf`, `coshf`, `coshl`, `cosl`, `expf`, `expl`, `fabsf`, `fabsl`, `floorf`, `floorl`, `fmodf`, `fmodl`, `frexpf`, `frexpl`, `ldexpf`, `ldexpl`, `log10f`, `log10l`, `logf`, `logl`, `modfl`, `modff`, `powf`, `powl`, `sinf`, `sinhf`, `sinhl`, `sinl`, `sqrtf`, `sqrtl`, `tanf`, `tanhf`, `tanhl` y `tanl`. Se reconocen en cualquier modo porque ISO C90 reserva esos nombres para el uso que les da ISO C99. Todas tienen versiones con el prefijo `__builtin_`.

Las funciones integradas `__builtin_fabsfn`, `__builtin_fabsfnx`, `__builtin_copysignfn` y `__builtin_copysignfnx` se corresponden con `fabsfn`, `fabsfnx`, `copysignfn` y `copysignfnx` de TS 18661-3 para los tipos admitidos `_Floatn` y `_Floatnx`.

También se incluyen las extensiones GNU `clog10`, `clog10f` y `clog10l`, cuyos nombres reserva ISO C99 para usos futuros. Las tres tienen versiones con el prefijo `__builtin_`.

Estas funciones de ISO C94 se tratan como integradas salvo en modo ISO C90 estricto (`-ansi` o `-std=c90`): `iswalnum`, `iswalpha`, `iswcntrl`, `iswdigit`, `iswgraph`, `iswlower`, `iswprint`, `iswpunct`, `iswspace`, `iswupper`, `iswxdigit`, `towlower` y `towupper`.

Estas funciones de ISO C90 se reconocen como integradas salvo si se especifica `-fno-builtin`, o `-fno-builtin-function` para una función concreta: `abort`, `abs`, `acos`, `asin`, `atan2`, `atan`, `calloc`, `ceil`, `cosh`, `cos`, `exit`, `exp`, `fabs`, `floor`, `fmod`, `fprintf`, `fputs`, `free`, `frexp`, `fscanf`, `isalnum`, `isalpha`, `iscntrl`, `isdigit`, `isgraph`, `islower`, `isprint`, `ispunct`, `isspace`, `isupper`, `isxdigit`, `tolower`, `toupper`, `labs`, `ldexp`, `log10`, `log`, `malloc`, `memchr`, `memcmp`, `memcpy`, `memset`, `modf`, `pow`, `printf`, `putchar`, `puts`, `realloc`, `scanf`, `sinh`, `sin`, `snprintf`, `sprintf`, `sqrt`, `sscanf`, `strcat`, `strchr`, `strcmp`, `strcpy`, `strcspn`, `strlen`, `strncat`, `strncmp`, `strncpy`, `strpbrk`, `strrchr`, `strspn`, `strstr`, `tanh`, `tan`, `vfprintf`, `vprintf` y `vsprintf`. Todas tienen una versión con el prefijo `__builtin_`.

GCC proporciona versiones integradas de las macros de comparación de coma flotante de ISO C99 que evitan provocar excepciones con operandos no ordenados. Se llaman `isgreater`, `isgreaterequal`, `isless`, `islessequal`, `islessgreater` e `isunordered`, con el prefijo `__builtin_`. De ese modo, una biblioteca puede usar `#define` para asociar cada macro estándar con su equivalente integrado. GCC también proporciona `fpclassify`, `iseqsig`, `isfinite`, `isinf_sign`, `isnormal` y `signbit` con ese prefijo. `isinf` e `isnan` existen con el prefijo y sin él. Con la opción `-ffinite-math-only`, las funciones integradas `isinf` e `isnan` siempre devuelven 0.

GCC incorpora versiones de las funciones de ISO C99 de redondeo y tratamiento de excepciones de coma flotante `fegetround`, `feclearexcept` y `feraiseexcept`. Pueden no estar disponibles en todos los objetivos ni con todas sus bibliotecas de C, pues necesitan interactuar con valores internos de libc. En esos casos se recurre a llamadas a libc. Existen con el prefijo `__builtin_` y sin él.

<!-- Bloque 0272, extend.texi 15544–15760 -->

<a id="bloque-0272"></a>

<!-- @node Numeric Builtins -->

<!-- @section Additional Builtins for Numeric Operations -->

## 7.2. Funciones integradas adicionales para operaciones numéricas

<!-- @cindex built-in numeric functions -->

<!-- @cindex numeric builtins -->

GCC proporciona numerosas funciones integradas para el conjunto ampliado de tipos de coma flotante y enteros que admite (véase [Tipos numéricos adicionales](06-extensiones-c.md)). Entre las funciones de coma flotante hay algunas para construir y comprobar infinitos y NaN. Para tipos enteros hay operaciones adicionales sobre bits, inversión del orden de bytes y CRC.

Muchas son genéricas respecto del tipo y pueden operar sobre cualquier operando de coma flotante o entero.

<!--
@menu
* Floating-Point Format Builtins:: Huge values, infinities, and NaNs.
* Bit Operation Builtins::         Counting bits and similar functions.
* Byte-Swapping Builtins::         Reversing byte order.
* CRC Builtins::                   Compute cyclic redundancy checks.
* Integer Overflow Builtins::      Built-in functions to perform arithmetics
                                   and arithmetic overflow checking.
@end menu
-->

- [7.1. Funciones integradas de la biblioteca de C](#71-funciones-integradas-de-la-biblioteca-de-c)
- [7.2. Funciones integradas adicionales para operaciones numéricas](#72-funciones-integradas-adicionales-para-operaciones-numéricas)
- [7.3. Funciones integradas para asignar espacio en la pila](#73-funciones-integradas-para-asignar-espacio-en-la-pila)
- [7.4. Saltos no locales](#74-saltos-no-locales)
- [7.5. Construcción de llamadas a funciones](#75-construcción-de-llamadas-a-funciones)
- [7.6. Direcciones de retorno y de marco de una función](#76-direcciones-de-retorno-y-de-marco-de-una-función)

<!-- @node Floating-Point Format Builtins -->

<!-- @subsection Floating-Point Format Builtins -->

### 7.2.1. Funciones integradas para formatos de coma flotante

<!-- @cindex floating-point format builtins -->

<!-- @cindex NaN builtins -->

<!-- @cindex infinity builtins -->

<!-- @cindex huge value builtins -->

<!-- @defbuiltin{double __builtin_huge_val (void)} -->

**`double __builtin_huge_val (void)`**

Devuelve infinito positivo si el formato de coma flotante lo admite; si no, devuelve `DBL_MAX`. Es adecuada para implementar la macro `HUGE_VAL` de ISO C.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{float __builtin_huge_valf (void)} -->

**`float __builtin_huge_valf (void)`**

Similar a `__builtin_huge_val`, pero el tipo del resultado es `float`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{long double} __builtin_huge_vall (void)} -->

**`long double __builtin_huge_vall (void)`**

Similar a `__builtin_huge_val`, pero el tipo del resultado es `long double`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n} __builtin_huge_valf@var{n} (void)} -->

**`_Floatn __builtin_huge_valfn (void)`**

Similar a `__builtin_huge_val`, pero el tipo del resultado es `_Floatn`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n}x __builtin_huge_valf@var{n}x (void)} -->

**`_Floatnx __builtin_huge_valfnx (void)`**

Similar a `__builtin_huge_val`, pero el tipo del resultado es `_Floatnx`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_fpclassify (int, int, int, int, int, ...)} -->

**`int __builtin_fpclassify (int, int, int, int, int, ...)`**

Implementa la funcionalidad de `fpclassify` de C99. Los cinco primeros argumentos de tipo `int` deben representar las categorías de coma flotante de la biblioteca del objetivo y sirven como valores de retorno. Deben ser constantes y aparecer en este orden: `FP_NAN`, `FP_INFINITE`, `FP_NORMAL`, `FP_SUBNORMAL` y `FP_ZERO`. Los puntos suspensivos representan exactamente un valor de coma flotante que se debe clasificar. GCC trata ese último argumento como genérico respecto del tipo: no aplica la promoción predeterminada de `float` a `double`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{double __builtin_inf (void)} -->

**`double __builtin_inf (void)`**

Similar a `__builtin_huge_val`, pero emite una advertencia si el formato de coma flotante del objetivo no admite infinitos.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal32 __builtin_infd32 (void)} -->

**`_Decimal32 __builtin_infd32 (void)`**

Similar a `__builtin_inf`, pero el tipo del resultado es `_Decimal32`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal64 __builtin_infd64 (void)} -->

**`_Decimal64 __builtin_infd64 (void)`**

Similar a `__builtin_inf`, pero el tipo del resultado es `_Decimal64`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal128 __builtin_infd128 (void)} -->

**`_Decimal128 __builtin_infd128 (void)`**

Similar a `__builtin_inf`, pero el tipo del resultado es `_Decimal128`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{float __builtin_inff (void)} -->

**`float __builtin_inff (void)`**

Similar a `__builtin_inf`, pero devuelve `float`. Es adecuada para implementar la macro `INFINITY` de ISO C.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{long double} __builtin_infl (void)} -->

**`long double __builtin_infl (void)`**

Similar a `__builtin_inf`, pero el tipo del resultado es `long double`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n} __builtin_inff@var{n} (void)} -->

**`_Floatn __builtin_inffn (void)`**

Similar a `__builtin_inf`, pero el tipo del resultado es `_Floatn`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n} __builtin_inff@var{n}x (void)} -->

**`_Floatn __builtin_inffnx (void)`**

Similar a `__builtin_inf`, pero el tipo del resultado es `_Floatnx`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_isinf_sign (...)} -->

**`int __builtin_isinf_sign (...)`**

Similar a `isinf`, pero devuelve −1 con `-Inf` y 1 con `+Inf`. Aunque la lista de parámetros usa puntos suspensivos, solo acepta un argumento de coma flotante. GCC lo trata como genérico respecto del tipo y no aplica la promoción predeterminada de `float` a `double`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{double __builtin_nan (const char *@var{str})} -->

**`double __builtin_nan (const char *str)`**

Implementa la función `nan` de ISO C99.

ISO C99 define la función en términos de `strtod`, que GCC no implementa, por lo que conviene explicar cómo se analiza la cadena. Se analiza como en `strtol`: la base se reconoce por los prefijos `0` o `0x`. El número leído se coloca en el significando haciendo coincidir sus bits menos significativos. Si no cabe en el campo del significando, se trunca. El significando se ajusta para obtener un NaN silencioso.

Si se le pasa un literal de cadena que `strtol` consumiría por completo, la función se evalúa lo bastante pronto para que se la considere una constante en tiempo de compilación.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal32 __builtin_nand32 (const char *@var{str})} -->

**`_Decimal32 __builtin_nand32 (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `_Decimal32`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal64 __builtin_nand64 (const char *@var{str})} -->

**`_Decimal64 __builtin_nand64 (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `_Decimal64`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal128 __builtin_nand128 (const char *@var{str})} -->

**`_Decimal128 __builtin_nand128 (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `_Decimal128`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{float __builtin_nanf (const char *@var{str})} -->

**`float __builtin_nanf (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `float`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{long double} __builtin_nanl (const char *@var{str})} -->

**`long double __builtin_nanl (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `long double`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n} __builtin_nanf@var{n} (const char *@var{str})} -->

**`_Floatn __builtin_nanfn (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `_Floatn`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n}x __builtin_nanf@var{n}x (const char *@var{str})} -->

**`_Floatnx __builtin_nanfnx (const char *str)`**

Similar a `__builtin_nan`, pero el tipo del resultado es `_Floatnx`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{double __builtin_nans (const char *@var{str})} -->

**`double __builtin_nans (const char *str)`**

Similar a `__builtin_nan`, pero el significando se ajusta para obtener un NaN señalizante. La función `nans` se propone en [WG14 N965](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n965.htm).

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal32 __builtin_nansd32 (const char *@var{str})} -->

**`_Decimal32 __builtin_nansd32 (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `_Decimal32`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal64 __builtin_nansd64 (const char *@var{str})} -->

**`_Decimal64 __builtin_nansd64 (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `_Decimal64`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Decimal128 __builtin_nansd128 (const char *@var{str})} -->

**`_Decimal128 __builtin_nansd128 (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `_Decimal128`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{float __builtin_nansf (const char *@var{str})} -->

**`float __builtin_nansf (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `float`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{long double} __builtin_nansl (const char *@var{str})} -->

**`long double __builtin_nansl (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `long double`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n} __builtin_nansf@var{n} (const char *@var{str})} -->

**`_Floatn __builtin_nansfn (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `_Floatn`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{_Float@var{n}x __builtin_nansf@var{n}x (const char *@var{str})} -->

**`_Floatnx __builtin_nansfnx (const char *str)`**

Similar a `__builtin_nans`, pero el tipo del resultado es `_Floatnx`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_issignaling (...)} -->

**`int __builtin_issignaling (...)`**

Devuelve un valor distinto de cero si el argumento es un NaN señalizante, y cero si no lo es. Aunque la lista de parámetros usa puntos suspensivos, solo acepta un argumento de coma flotante. GCC lo trata como genérico respecto del tipo y no aplica la promoción predeterminada de `float` a `double`. La función puede funcionar sin la opción no predeterminada `-fsignaling-nans`, aunque es más seguro usarla si, en la unidad de traducción actual, se calcula, almacena o pasa un NaN señalizante a una función distinta de esta. Con `-ffinite-math-only`, siempre devuelve 0.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{double __builtin_powi (double, int)} -->

**`double __builtin_powi (double, int)`**

<!-- @defbuiltinx{float __builtin_powif (float, int)} -->

**`float __builtin_powif (float, int)`**

<!-- @defbuiltinx{{long double} __builtin_powil (long double, int)} -->

**`long double __builtin_powil (long double, int)`**

Devuelve el primer argumento elevado a la potencia del segundo. A diferencia de `pow`, no ofrece garantías sobre la precisión ni el redondeo.

<!-- @enddefbuiltin -->

<!-- Bloque 0273, extend.texi 15761–15991 -->

<a id="bloque-0273"></a>

<!-- @node Bit Operation Builtins -->

<!-- @subsection Bit Operation Builtins -->

### 7.2.2. Funciones integradas para operaciones de bits

<!-- @cindex bit operation builtins -->

<!-- @defbuiltin{int __builtin_ffs (int @var{x})} -->

**`int __builtin_ffs (int x)`**

Devuelve uno más el índice del bit a uno menos significativo de `x`, o cero si `x` es cero.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clz (unsigned int @var{x})} -->

**`int __builtin_clz (unsigned int x)`**

Devuelve el número de ceros iniciales de `x`, contando desde la posición más significativa. Si `x` es cero, el resultado es indefinido.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ctz (unsigned int @var{x})} -->

**`int __builtin_ctz (unsigned int x)`**

Devuelve el número de ceros finales de `x`, contando desde la posición menos significativa. Si `x` es cero, el resultado es indefinido.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clrsb (int @var{x})} -->

**`int __builtin_clrsb (int x)`**

Devuelve el número de bits de signo iniciales redundantes de `x`: los bits que siguen al más significativo y son iguales a él. No hay un caso especial para cero ni para otros valores.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_popcount (unsigned int @var{x})} -->

**`int __builtin_popcount (unsigned int x)`**

Devuelve el número de bits a uno de `x`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_parity (unsigned int @var{x})} -->

**`int __builtin_parity (unsigned int x)`**

Devuelve la paridad de `x`, es decir, el número de bits a uno módulo 2.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ffsl (long)} -->

**`int __builtin_ffsl (long)`**

Similar a `__builtin_ffs`, pero el tipo del argumento es `long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clzl (unsigned long)} -->

**`int __builtin_clzl (unsigned long)`**

Similar a `__builtin_clz`, pero el tipo del argumento es `unsigned long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ctzl (unsigned long)} -->

**`int __builtin_ctzl (unsigned long)`**

Similar a `__builtin_ctz`, pero el tipo del argumento es `unsigned long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clrsbl (long)} -->

**`int __builtin_clrsbl (long)`**

Similar a `__builtin_clrsb`, pero el tipo del argumento es `long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_popcountl (unsigned long)} -->

**`int __builtin_popcountl (unsigned long)`**

Similar a `__builtin_popcount`, pero el tipo del argumento es `unsigned long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_parityl (unsigned long)} -->

**`int __builtin_parityl (unsigned long)`**

Similar a `__builtin_parity`, pero el tipo del argumento es `unsigned long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ffsll (long long)} -->

**`int __builtin_ffsll (long long)`**

Similar a `__builtin_ffs`, pero el tipo del argumento es `long long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clzll (unsigned long long)} -->

**`int __builtin_clzll (unsigned long long)`**

Similar a `__builtin_clz`, pero el tipo del argumento es `unsigned long long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ctzll (unsigned long long)} -->

**`int __builtin_ctzll (unsigned long long)`**

Similar a `__builtin_ctz`, pero el tipo del argumento es `unsigned long long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clrsbll (long long)} -->

**`int __builtin_clrsbll (long long)`**

Similar a `__builtin_clrsb`, pero el tipo del argumento es `long long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_popcountll (unsigned long long)} -->

**`int __builtin_popcountll (unsigned long long)`**

Similar a `__builtin_popcount`, pero el tipo del argumento es `unsigned long long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_parityll (unsigned long long)} -->

**`int __builtin_parityll (unsigned long long)`**

Similar a `__builtin_parity`, pero el tipo del argumento es `unsigned long long`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ffsg (...)} -->

**`int __builtin_ffsg (...)`**

Similar a `__builtin_ffs`, pero acepta un entero con signo genérico respecto del tipo, sea estándar, extendido o de precisión en bits. No se aplican promociones enteras al argumento.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clzg (...)} -->

**`int __builtin_clzg (...)`**

Similar a `__builtin_clz`, pero el primer argumento acepta cualquier entero sin signo, ya sea estándar, extendido o de precisión en bits, y puede haber un segundo argumento opcional de tipo `int`. No se aplican promociones enteras al primero. Si se indican dos argumentos y el primero es cero, se devuelve el segundo. Si solo se indica uno y es cero, el resultado es indefinido.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_ctzg (...)} -->

**`int __builtin_ctzg (...)`**

Similar a `__builtin_ctz`, pero el primer argumento acepta cualquier entero sin signo, ya sea estándar, extendido o de precisión en bits, y puede haber un segundo argumento opcional de tipo `int`. No se aplican promociones enteras al primero. Si se indican dos argumentos y el primero es cero, se devuelve el segundo. Si solo se indica uno y es cero, el resultado es indefinido.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_clrsbg (...)} -->

**`int __builtin_clrsbg (...)`**

Similar a `__builtin_clrsb`, pero acepta un entero con signo genérico respecto del tipo, sea estándar, extendido o de precisión en bits. No se aplican promociones enteras al argumento.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_popcountg (...)} -->

**`int __builtin_popcountg (...)`**

Similar a `__builtin_popcount`, pero acepta un entero sin signo genérico respecto del tipo, sea estándar, extendido o de precisión en bits. No se aplican promociones enteras al argumento.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_parityg (...)} -->

**`int __builtin_parityg (...)`**

Similar a `__builtin_parity`, pero acepta un entero sin signo genérico respecto del tipo, sea estándar, extendido o de precisión en bits. No se aplican promociones enteras al argumento.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_stdc_bit_ceil (@var{type} @var{arg})} -->

**`type __builtin_stdc_bit_ceil (type arg)`**

`__builtin_stdc_bit_ceil` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `arg <= 1 ? (type) 1 : (type) 2 << (prec - 1 - __builtin_clzg ((type) (arg - 1)))`, donde `prec` es el ancho en bits de `type`, salvo que los efectos secundarios de `arg` solo se evalúan una vez.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_stdc_bit_floor (@var{type} @var{arg})} -->

**`type __builtin_stdc_bit_floor (type arg)`**

`__builtin_stdc_bit_floor` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `arg == 0 ? (type) 0 : (type) 1 << (prec - 1 - __builtin_clzg (arg))`, donde `prec` es el ancho en bits de `type`, salvo que los efectos secundarios de `arg` solo se evalúan una vez.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_bit_width (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_bit_width (type arg)`**

`__builtin_stdc_bit_width` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) (prec - __builtin_clzg (arg, prec))`, donde `prec` es el ancho en bits de `type`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_count_ones (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_count_ones (type arg)`**

`__builtin_stdc_count_ones` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) __builtin_popcountg (arg)`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_count_zeros (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_count_zeros (type arg)`**

`__builtin_stdc_count_zeros` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) __builtin_popcountg ((type) ~arg)`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_first_leading_one (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_first_leading_one (type arg)`**

`__builtin_stdc_first_leading_one` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `__builtin_clzg (arg, -1) + 1U`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_first_leading_zero (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_first_leading_zero (type arg)`**

`__builtin_stdc_first_leading_zero` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `__builtin_clzg ((type) ~arg, -1) + 1U`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_first_trailing_one (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_first_trailing_one (type arg)`**

`__builtin_stdc_first_trailing_one` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `__builtin_ctzg (arg, -1) + 1U`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_first_trailing_zero (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_first_trailing_zero (type arg)`**

`__builtin_stdc_first_trailing_zero` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `__builtin_ctzg ((type) ~arg, -1) + 1U`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_has_single_bit (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_has_single_bit (type arg)`**

`__builtin_stdc_has_single_bit` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(_Bool) (__builtin_popcountg (arg) == 1)`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_leading_ones (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_leading_ones (type arg)`**

`__builtin_stdc_leading_ones` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) __builtin_clzg ((type) ~arg, prec)`.

<!-- @enddefbuiltin -->

<!-- Bloque 0274, extend.texi 15992–16179 -->

<a id="bloque-0274"></a>

<!-- @defbuiltin{{unsigned int} __builtin_stdc_leading_zeros (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_leading_zeros (type arg)`**

`__builtin_stdc_leading_zeros` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) __builtin_clzg (arg, prec)`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_trailing_ones (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_trailing_ones (type arg)`**

`__builtin_stdc_trailing_ones` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) __builtin_ctzg ((type) ~arg, prec)`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_stdc_trailing_zeros (@var{type} @var{arg})} -->

**`unsigned int __builtin_stdc_trailing_zeros (type arg)`**

`__builtin_stdc_trailing_zeros` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits, sin aplicarle promociones enteras. Equivale a `(unsigned int) __builtin_ctzg (arg, prec)`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type1} __builtin_stdc_rotate_left (@var{type1} @var{arg1}, @var{type2} @var{arg2})} -->

**`type1 __builtin_stdc_rotate_left (type1 arg1, type2 arg2)`**

`__builtin_stdc_rotate_left` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits como primer argumento, y cualquier entero con o sin signo o `char` como segundo. No se aplican promociones enteras a los argumentos. Equivale a `(type1) ((arg1 << (arg2 % prec)) | (arg1 >> ((-(unsigned type2) arg2) % prec)))`, donde `prec` es el ancho en bits de `type1`, salvo que los efectos secundarios de `arg1` y `arg2` solo se evalúan una vez. Si `arg2` es negativo, el comportamiento es indefinido.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type1} __builtin_stdc_rotate_right (@var{type1} @var{arg1}, @var{type2} @var{arg2})} -->

**`type1 __builtin_stdc_rotate_right (type1 arg1, type2 arg2)`**

`__builtin_stdc_rotate_right` solo está disponible en C. Es genérica respecto del tipo: acepta cualquier entero sin signo estándar, extendido o de precisión en bits como primer argumento, y cualquier entero con o sin signo o `char` como segundo. No se aplican promociones enteras a los argumentos. Equivale a `(type1) ((arg1 >> (arg2 % prec)) | (arg1 << ((-(unsigned type2) arg2) % prec)))`, donde `prec` es el ancho en bits de `type1`, salvo que los efectos secundarios de `arg1` y `arg2` solo se evalúan una vez. Si `arg2` es negativo, el comportamiento es indefinido.

<!-- @enddefbuiltin -->

<!-- @node Byte-Swapping Builtins -->

<!-- @subsection Byte-Swapping Builtins -->

### 7.2.3. Funciones integradas para invertir el orden de los bytes

<!-- @cindex byte-swapping builtins -->

<!-- @defbuiltin{uint16_t __builtin_bswap16 (uint16_t @var{x})} -->

**`uint16_t __builtin_bswap16 (uint16_t x)`**

Devuelve `x` con el orden de los bytes invertido. Por ejemplo, `0xabcd` pasa a `0xcdab`. Aquí un byte siempre tiene exactamente 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_bswap32 (uint32_t @var{x})} -->

**`uint32_t __builtin_bswap32 (uint32_t x)`**

Similar a `__builtin_bswap16`, pero el argumento y el resultado son de 32 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_bswap64 (uint64_t @var{x})} -->

**`uint64_t __builtin_bswap64 (uint64_t x)`**

Similar a `__builtin_bswap32`, pero el argumento y el resultado son de 64 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint128_t __builtin_bswap128 (uint128_t @var{x})} -->

**`uint128_t __builtin_bswap128 (uint128_t x)`**

Similar a `__builtin_bswap64`, pero el argumento y el resultado son de 128 bits. Solo está disponible en objetivos que admiten tipos de 128 bits.

<!-- @enddefbuiltin -->

<!-- @node CRC Builtins -->

<!-- @subsection CRC Builtins -->

### 7.2.4. Funciones integradas para CRC

<!-- @cindex CRC builtins -->

<!-- @defbuiltin{uint8_t __builtin_rev_crc8_data8 (uint8_t @var{crc}, uint8_t @var{data}, uint8_t @var{poly})} -->

**`uint8_t __builtin_rev_crc8_data8 (uint8_t crc, uint8_t data, uint8_t poly)`**

Devuelve un CRC de 8 bits calculado en orden de bits inverso a partir del CRC inicial, los datos y el polinomio, todos de 8 bits. `crc` es el CRC inicial; `data`, los datos; y `poly`, el polinomio sin su uno inicial. `poly` debe ser una constante en tiempo de compilación. Según la arquitectura del objetivo, el cálculo puede usar tablas o una multiplicación sin acarreo (`clmul`).

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint16_t __builtin_rev_crc16_data16 (uint16_t @var{crc}, uint16_t @var{data}, uint16_t @var{poly})} -->

**`uint16_t __builtin_rev_crc16_data16 (uint16_t crc, uint16_t data, uint16_t poly)`**

Similar a `__builtin_rev_crc8_data8`, pero los tipos de los argumentos y del resultado son de 16 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint16_t __builtin_rev_crc16_data8 (uint16_t @var{crc}, uint8_t @var{data}, uint16_t @var{poly})} -->

**`uint16_t __builtin_rev_crc16_data8 (uint16_t crc, uint8_t data, uint16_t poly)`**

Similar a `__builtin_rev_crc16_data16`, pero el argumento `data` es de 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_rev_crc32_data32 (uint32_t @var{crc}, uint32_t @var{data}, uint32_t @var{poly})} -->

**`uint32_t __builtin_rev_crc32_data32 (uint32_t crc, uint32_t data, uint32_t poly)`**

Similar a `__builtin_rev_crc8_data8`, pero los tipos de los argumentos y del resultado son de 32 bits. Según el objetivo y el polinomio, el cálculo puede usar también una instrucción de máquina `crc*`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_rev_crc32_data8 (uint32_t @var{crc}, uint8_t @var{data}, uint32_t @var{poly})} -->

**`uint32_t __builtin_rev_crc32_data8 (uint32_t crc, uint8_t data, uint32_t poly)`**

Similar a `__builtin_rev_crc32_data32`, pero el argumento `data` es de 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_rev_crc32_data16 (uint32_t @var{crc}, uint16_t @var{data}, uint32_t @var{poly})} -->

**`uint32_t __builtin_rev_crc32_data16 (uint32_t crc, uint16_t data, uint32_t poly)`**

Similar a `__builtin_rev_crc32_data32`, pero el argumento `data` es de 16 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_rev_crc64_data64 (uint64_t @var{crc}, uint64_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_rev_crc64_data64 (uint64_t crc, uint64_t data, uint64_t poly)`**

Similar a `__builtin_rev_crc8_data8`, pero los tipos de los argumentos y del resultado son de 64 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_rev_crc64_data8 (uint64_t @var{crc}, uint8_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_rev_crc64_data8 (uint64_t crc, uint8_t data, uint64_t poly)`**

Similar a `__builtin_rev_crc64_data64`, pero el argumento `data` es de 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_rev_crc64_data16 (uint64_t @var{crc}, uint16_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_rev_crc64_data16 (uint64_t crc, uint16_t data, uint64_t poly)`**

Similar a `__builtin_rev_crc64_data64`, pero el argumento `data` es de 16 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_rev_crc64_data32 (uint64_t @var{crc}, uint32_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_rev_crc64_data32 (uint64_t crc, uint32_t data, uint64_t poly)`**

Similar a `__builtin_rev_crc64_data64`, pero el argumento `data` es de 32 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint8_t __builtin_crc8_data8 (uint8_t @var{crc}, uint8_t @var{data}, uint8_t @var{poly})} -->

**`uint8_t __builtin_crc8_data8 (uint8_t crc, uint8_t data, uint8_t poly)`**

Devuelve un CRC de 8 bits calculado en orden de bits directo a partir del CRC inicial, los datos y el polinomio, todos de 8 bits. `crc` es el CRC inicial; `data`, los datos; y `poly`, el polinomio sin su uno inicial. `poly` debe ser una constante en tiempo de compilación. Según la arquitectura del objetivo, el cálculo puede usar tablas o una multiplicación sin acarreo (`clmul`).

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint16_t __builtin_crc16_data16 (uint16_t @var{crc}, uint16_t @var{data}, uint16_t @var{poly})} -->

**`uint16_t __builtin_crc16_data16 (uint16_t crc, uint16_t data, uint16_t poly)`**

Similar a `__builtin_crc8_data8`, pero los tipos de los argumentos y del resultado son de 16 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint16_t __builtin_crc16_data8 (uint16_t @var{crc}, uint8_t @var{data}, uint16_t @var{poly})} -->

**`uint16_t __builtin_crc16_data8 (uint16_t crc, uint8_t data, uint16_t poly)`**

Similar a `__builtin_crc16_data16`, pero el argumento `data` es de 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_crc32_data32 (uint32_t @var{crc}, uint32_t @var{data}, uint32_t @var{poly})} -->

**`uint32_t __builtin_crc32_data32 (uint32_t crc, uint32_t data, uint32_t poly)`**

Similar a `__builtin_crc8_data8`, pero los tipos de los argumentos y del resultado son de 32 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_crc32_data8 (uint32_t @var{crc}, uint8_t @var{data}, uint32_t @var{poly})} -->

**`uint32_t __builtin_crc32_data8 (uint32_t crc, uint8_t data, uint32_t poly)`**

Similar a `__builtin_crc32_data32`, pero el argumento `data` es de 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint32_t __builtin_crc32_data16 (uint32_t @var{crc}, uint16_t @var{data}, uint32_t @var{poly})} -->

**`uint32_t __builtin_crc32_data16 (uint32_t crc, uint16_t data, uint32_t poly)`**

Similar a `__builtin_crc32_data32`, pero el argumento `data` es de 16 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_crc64_data64 (uint64_t @var{crc}, uint64_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_crc64_data64 (uint64_t crc, uint64_t data, uint64_t poly)`**

Similar a `__builtin_crc8_data8`, pero los tipos de los argumentos y del resultado son de 64 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_crc64_data8 (uint64_t @var{crc}, uint8_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_crc64_data8 (uint64_t crc, uint8_t data, uint64_t poly)`**

Similar a `__builtin_crc64_data64`, pero el argumento `data` es de 8 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_crc64_data16 (uint64_t @var{crc}, uint16_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_crc64_data16 (uint64_t crc, uint16_t data, uint64_t poly)`**

Similar a `__builtin_crc64_data64`, pero el argumento `data` es de 16 bits.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint64_t __builtin_crc64_data32 (uint64_t @var{crc}, uint32_t @var{data}, uint64_t @var{poly})} -->

**`uint64_t __builtin_crc64_data32 (uint64_t crc, uint32_t data, uint64_t poly)`**

Similar a `__builtin_crc64_data64`, pero el argumento `data` es de 32 bits.

<!-- @enddefbuiltin -->

<!-- Bloque 0275, extend.texi 16180–16330 -->

<a id="bloque-0275"></a>

<!-- @node Integer Overflow Builtins -->

<!-- @subsection Built-in Functions to Perform Arithmetic with Overflow Checking -->

### 7.2.5. Aritmética con comprobación de desbordamiento

<!-- @cindex overflow checking builtins -->

<!-- @cindex integer arithmetic overflow checking builtins -->

<!-- @cindex builtins for arithmetic overflow checking -->

Las siguientes funciones integradas permiten realizar operaciones aritméticas sencillas y comprobar si se ha producido un desbordamiento.

<!-- @defbuiltin{bool __builtin_add_overflow (@var{type1} @var{a}, @var{type2} @var{b}, @var{type3} *@var{res})} -->

**`bool __builtin_add_overflow (type1 a, type2 b, type3 *res)`**

<!-- @defbuiltinx{bool __builtin_sadd_overflow (int @var{a}, int @var{b}, int *@var{res})} -->

**`bool __builtin_sadd_overflow (int a, int b, int *res)`**

<!-- @defbuiltinx{bool __builtin_saddl_overflow (long int @var{a}, long int @var{b}, long int *@var{res})} -->

**`bool __builtin_saddl_overflow (long int a, long int b, long int *res)`**

<!-- @defbuiltinx{bool __builtin_saddll_overflow (long long int @var{a}, long long int @var{b}, long long int *@var{res})} -->

**`bool __builtin_saddll_overflow (long long int a, long long int b, long long int *res)`**

<!-- @defbuiltinx{bool __builtin_uadd_overflow (unsigned int @var{a}, unsigned int @var{b}, unsigned int *@var{res})} -->

**`bool __builtin_uadd_overflow (unsigned int a, unsigned int b, unsigned int *res)`**

<!-- @defbuiltinx{bool __builtin_uaddl_overflow (unsigned long int @var{a}, unsigned long int @var{b}, unsigned long int *@var{res})} -->

**`bool __builtin_uaddl_overflow (unsigned long int a, unsigned long int b, unsigned long int *res)`**

<!-- @defbuiltinx{bool __builtin_uaddll_overflow (unsigned long long int @var{a}, unsigned long long int @var{b}, unsigned long long int *@var{res})} -->

**`bool __builtin_uaddll_overflow (unsigned long long int a, unsigned long long int b, unsigned long long int *res)`**

Estas funciones promueven los dos primeros operandos a un tipo con signo de precisión infinita y los suman. Luego convierten el resultado al tipo al que apunta el tercer argumento y lo almacenan allí. Si el valor almacenado coincide con el de precisión infinita, devuelven `false`; si no, `true`. Como la suma se realiza con signo y precisión infinita, el comportamiento está definido para todos los valores de los argumentos.

La primera función acepta operandos de tipos enteros arbitrarios; el resultado se entrega mediante un puntero a un tipo entero que no sea de enumeración ni booleano. Las demás funciones tienen tipos enteros explícitos.

Cuando es posible, el compilador intenta implementar estas funciones con instrucciones de máquina, como un salto condicional por desbordamiento después de sumar o por acarreo.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __builtin_sub_overflow (@var{type1} @var{a}, @var{type2} @var{b}, @var{type3} *@var{res})} -->

**`bool __builtin_sub_overflow (type1 a, type2 b, type3 *res)`**

<!-- @defbuiltinx{bool __builtin_ssub_overflow (int @var{a}, int @var{b}, int *@var{res})} -->

**`bool __builtin_ssub_overflow (int a, int b, int *res)`**

<!-- @defbuiltinx{bool __builtin_ssubl_overflow (long int @var{a}, long int @var{b}, long int *@var{res})} -->

**`bool __builtin_ssubl_overflow (long int a, long int b, long int *res)`**

<!-- @defbuiltinx{bool __builtin_ssubll_overflow (long long int @var{a}, long long int @var{b}, long long int *@var{res})} -->

**`bool __builtin_ssubll_overflow (long long int a, long long int b, long long int *res)`**

<!-- @defbuiltinx{bool __builtin_usub_overflow (unsigned int @var{a}, unsigned int @var{b}, unsigned int *@var{res})} -->

**`bool __builtin_usub_overflow (unsigned int a, unsigned int b, unsigned int *res)`**

<!-- @defbuiltinx{bool __builtin_usubl_overflow (unsigned long int @var{a}, unsigned long int @var{b}, unsigned long int *@var{res})} -->

**`bool __builtin_usubl_overflow (unsigned long int a, unsigned long int b, unsigned long int *res)`**

<!-- @defbuiltinx{bool __builtin_usubll_overflow (unsigned long long int @var{a}, unsigned long long int @var{b}, unsigned long long int *@var{res})} -->

**`bool __builtin_usubll_overflow (unsigned long long int a, unsigned long long int b, unsigned long long int *res)`**

Son similares a las funciones de suma con comprobación de desbordamiento, pero en lugar de sumar restan el segundo argumento del primero.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __builtin_mul_overflow (@var{type1} @var{a}, @var{type2} @var{b}, @var{type3} *@var{res})} -->

**`bool __builtin_mul_overflow (type1 a, type2 b, type3 *res)`**

<!-- @defbuiltinx{bool __builtin_smul_overflow (int @var{a}, int @var{b}, int *@var{res})} -->

**`bool __builtin_smul_overflow (int a, int b, int *res)`**

<!-- @defbuiltinx{bool __builtin_smull_overflow (long int @var{a}, long int @var{b}, long int *@var{res})} -->

**`bool __builtin_smull_overflow (long int a, long int b, long int *res)`**

<!-- @defbuiltinx{bool __builtin_smulll_overflow (long long int @var{a}, long long int @var{b}, long long int *@var{res})} -->

**`bool __builtin_smulll_overflow (long long int a, long long int b, long long int *res)`**

<!-- @defbuiltinx{bool __builtin_umul_overflow (unsigned int @var{a}, unsigned int @var{b}, unsigned int *@var{res})} -->

**`bool __builtin_umul_overflow (unsigned int a, unsigned int b, unsigned int *res)`**

<!-- @defbuiltinx{bool __builtin_umull_overflow (unsigned long int @var{a}, unsigned long int @var{b}, unsigned long int *@var{res})} -->

**`bool __builtin_umull_overflow (unsigned long int a, unsigned long int b, unsigned long int *res)`**

<!-- @defbuiltinx{bool __builtin_umulll_overflow (unsigned long long int @var{a}, unsigned long long int @var{b}, unsigned long long int *@var{res})} -->

**`bool __builtin_umulll_overflow (unsigned long long int a, unsigned long long int b, unsigned long long int *res)`**

Son similares a las funciones de suma con comprobación de desbordamiento, pero multiplican en vez de sumar.

<!-- @enddefbuiltin -->

Las siguientes funciones integradas comprueban si una operación aritmética sencilla se desbordaría.

<!-- @defbuiltin{bool __builtin_add_overflow_p (@var{type1} @var{a}, @var{type2} @var{b}, @var{type3} @var{c})} -->

**`bool __builtin_add_overflow_p (type1 a, type2 b, type3 c)`**

<!-- @defbuiltinx{bool __builtin_sub_overflow_p (@var{type1} @var{a}, @var{type2} @var{b}, @var{type3} @var{c})} -->

**`bool __builtin_sub_overflow_p (type1 a, type2 b, type3 c)`**

<!-- @defbuiltinx{bool __builtin_mul_overflow_p (@var{type1} @var{a}, @var{type2} @var{b}, @var{type3} @var{c})} -->

**`bool __builtin_mul_overflow_p (type1 a, type2 b, type3 c)`**

Son similares a `__builtin_add_overflow`, `__builtin_sub_overflow` y `__builtin_mul_overflow`, pero no almacenan el resultado. El último argumento no es un puntero, sino una expresión de tipo entero que no puede ser de enumeración ni booleano.

Las funciones promueven los dos primeros operandos a un tipo con signo de precisión infinita y realizan la operación correspondiente. Luego convierten el resultado al tipo del tercer argumento. Si coincide con el resultado de precisión infinita, devuelven `false`; si no, `true`. Se ignora el valor del tercer argumento, pero se evalúan sus efectos secundarios y no se aplican promociones enteras a ese argumento. Si es un campo de bits, se emplean la precisión y el carácter con o sin signo del campo para convertir el resultado, no los de su tipo subyacente.

Por ejemplo, la siguiente macro permite comprobar de forma portable, en tiempo de compilación, si al sumar dos constantes enteras habría desbordamiento. La suma solo se efectúa si se sabe que no desbordará ni provocará una advertencia `-Woverflow`.

```c
#define INT_ADD_OVERFLOW_P(a, b) \
   __builtin_add_overflow_p (a, b, (__typeof__ ((a) + (b))) 0)

enum {
    A = INT_MAX, B = 3,
    C = INT_ADD_OVERFLOW_P (A, B) ? 0 : A + B,
    D = __builtin_add_overflow_p (1, SCHAR_MAX, (signed char) 0)
};
```

Cuando es posible, el compilador intenta implementar estas funciones con instrucciones de máquina, como un salto condicional por desbordamiento después de sumar o por acarreo.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_addc (unsigned int @var{a}, unsigned int @var{b}, unsigned int @var{carry_in}, unsigned int *@var{carry_out})} -->

**`unsigned int __builtin_addc (unsigned int a, unsigned int b, unsigned int carry_in, unsigned int *carry_out)`**

<!-- @defbuiltinx{{unsigned long int} __builtin_addcl (unsigned long int @var{a}, unsigned long int @var{b}, unsigned int @var{carry_in}, unsigned long int *@var{carry_out})} -->

**`unsigned long int __builtin_addcl (unsigned long int a, unsigned long int b, unsigned int carry_in, unsigned long int *carry_out)`**

<!-- @defbuiltinx{{unsigned long long int} __builtin_addcll (unsigned long long int @var{a}, unsigned long long int @var{b}, unsigned long long int @var{carry_in}, unsigned long long int *@var{carry_out})} -->

**`unsigned long long int __builtin_addcll (unsigned long long int a, unsigned long long int b, unsigned long long int carry_in, unsigned long long int *carry_out)`**

Estas funciones son equivalentes a:

```c
  ({ __typeof__ (a) s; \
      __typeof__ (a) c1 = __builtin_add_overflow (a, b, &s); \
      __typeof__ (a) c2 = __builtin_add_overflow (s, carry_in, &s); \
      *(carry_out) = c1 | c2; \
      s; })
```

Es decir, suman tres valores sin signo, guardan 1 en la ubicación señalada por el último argumento si cualquiera de las dos sumas se desbordó (o 0 si no) y devuelven la suma de esos tres valores. Aunque los tres primeros argumentos pueden tomar valores arbitrarios, se genera mejor código si uno de ellos, preferiblemente el tercero, solo vale 0 o 1, como acarreo de entrada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_subc (unsigned int @var{a}, unsigned int @var{b}, unsigned int @var{carry_in}, unsigned int *@var{carry_out})} -->

**`unsigned int __builtin_subc (unsigned int a, unsigned int b, unsigned int carry_in, unsigned int *carry_out)`**

<!-- @defbuiltinx{{unsigned long int} __builtin_subcl (unsigned long int @var{a}, unsigned long int @var{b}, unsigned int @var{carry_in}, unsigned long int *@var{carry_out})} -->

**`unsigned long int __builtin_subcl (unsigned long int a, unsigned long int b, unsigned int carry_in, unsigned long int *carry_out)`**

<!-- @defbuiltinx{{unsigned long long int} __builtin_subcll (unsigned long long int @var{a}, unsigned long long int @var{b}, unsigned long long int @var{carry_in}, unsigned long long int *@var{carry_out})} -->

**`unsigned long long int __builtin_subcll (unsigned long long int a, unsigned long long int b, unsigned long long int carry_in, unsigned long long int *carry_out)`**

Estas funciones son equivalentes a:

```c
  ({ __typeof__ (a) s; \
      __typeof__ (a) c1 = __builtin_sub_overflow (a, b, &s); \
      __typeof__ (a) c2 = __builtin_sub_overflow (s, carry_in, &s); \
      *(carry_out) = c1 | c2; \
      s; })
```

Es decir, restan dos valores sin signo del primero, guardan 1 en la ubicación señalada por el último argumento si cualquiera de las dos restas se desbordó (o 0 si no) y devuelven el resultado. Aunque los tres primeros argumentos pueden tomar valores arbitrarios, se genera mejor código si uno de ellos, preferiblemente el tercero, solo vale 0 o 1 (el acarreo de entrada, en la terminología del original).

<!-- @enddefbuiltin -->

<!-- Bloque 0276, extend.texi 16331–16543 -->

<a id="bloque-0276"></a>

<!-- @node Stack Allocation -->

<!-- @section Builtins for Stack Allocation -->

## 7.3. Funciones integradas para asignar espacio en la pila

<!-- @cindex stack allocation builtins -->

<!-- @cindex builtins for stack allocation -->

<!-- @defbuiltin{{void *} __builtin_alloca (size_t @var{size})} -->

**`void * __builtin_alloca (size_t size)`**

`__builtin_alloca` debe invocarse en ámbito de bloque. Asigna un objeto de `size` bytes en la pila de la función llamante. El objeto recibe la alineación de pila predeterminada del objetivo, determinada por la macro `__BIGGEST_ALIGNMENT__`. La función devuelve un puntero al primer byte del objeto. Su tiempo de vida termina justo antes de que la función llamante retorne a quien la llamó, incluso si `__builtin_alloca` se invocó dentro de un bloque anidado.

Por ejemplo, la siguiente función asigna ocho objetos de `n` bytes en la pila y guarda un puntero a cada uno en posiciones consecutivas del array `a`. Luego pasa el array a `g`, que puede usar con seguridad el almacenamiento al que apunta cada elemento.

```c
void f (unsigned n)
{
  void *a [8];
  for (int i = 0; i != 8; ++i)
    a [i] = __builtin_alloca (n);

  g (a, n);   // safe
}
```

`__builtin_alloca` no valida su argumento: corresponde a quien la llama asegurarse de que no exceda el límite de tamaño de la pila. La función permite asignar en la pila arrays de bytes con un límite superior calculable en tiempo de ejecución. Como los arrays de longitud variable de C99 ofrecen una función similar con una interfaz portable, más cómoda y más segura, se recomienda usarlos tanto en C99 como en programas C++, donde GCC los admite como extensión. Véanse los [arrays de longitud variable](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Variable-Length.html).

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_alloca_with_align (size_t @var{size}, size_t @var{alignment})} -->

**`void * __builtin_alloca_with_align (size_t size, size_t alignment)`**

`__builtin_alloca_with_align` debe invocarse en ámbito de bloque. Asigna un objeto de `size` bytes en la pila de la función llamante, alineado según el argumento `alignment`, expresado en bits, no en bytes. `size` debe ser positivo y no exceder el límite de la pila. `alignment` debe ser una expresión constante entera cuyo valor sea una potencia de 2, mayor o igual que `CHAR_BIT` y menor que un máximo no especificado. Las llamadas con otros valores se rechazan con un error que indica los límites válidos. La función devuelve un puntero al primer byte. El tiempo de vida del objeto termina al final del bloque donde se hizo la llamada. El almacenamiento se libera, a más tardar, justo antes del retorno de la función llamante, pero se puede liberar al final del bloque donde se hizo la llamada.

Por ejemplo, la llamada siguiente a `g` no es segura: si `overalign` no es cero, el espacio asignado por `__builtin_alloca_with_align` puede haberse liberado ya al final de la sentencia `if` donde se hizo la llamada.

```c
void f (unsigned n, bool overalign)
{
  void *p;
  if (overalign)
    p = __builtin_alloca_with_align (n, 64 /* bits */);
  else
    p = __builtin_alloc (n);

  g (p, n);   // unsafe
}
```

`__builtin_alloca_with_align` no valida `size`, de modo que corresponde a quien la llama asegurarse de no superar el límite de la pila. Permite asignar arrays de bytes en la pila con una alineación superior a la habitual y un límite superior calculable en tiempo de ejecución. Como los arrays de longitud variable de C99 ofrecen la misma funcionalidad mediante una interfaz portable, más cómoda y más segura, se recomienda usarlos tanto en C99 como en programas C++, donde GCC los admite como extensión. Véanse los [arrays de longitud variable](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Variable-Length.html).

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_alloca_with_align_and_max (size_t @var{size}, size_t @var{alignment}, size_t @var{max_size})} -->

**`void * __builtin_alloca_with_align_and_max (size_t size, size_t alignment, size_t max_size)`**

Similar a `__builtin_alloca_with_align`, pero acepta otro argumento que indica un límite superior de `size` por si este no puede calcularse en tiempo de compilación. Lo usan `-fstack-usage`, `-Wstack-usage` y `-Walloca-larger-than`. `max_size` debe ser una expresión constante entera; no afecta a la generación de código y no se comprueba su compatibilidad con `size`.

<!-- @enddefbuiltin -->

<!-- @node Nonlocal Gotos -->

<!-- @section Nonlocal Gotos -->

## 7.4. Saltos no locales

<!-- @cindex nonlocal gotos -->

GCC proporciona `__builtin_setjmp` y `__builtin_longjmp`, similares a `setjmp` y `longjmp` de la biblioteca de C, pero no intercambiables con ellas. Las bibliotecas de GCC usan las versiones integradas internamente para implementar el tratamiento de excepciones en algunos objetivos. En código de usuario deben emplearse las funciones de la biblioteca de C estándar declaradas en `<setjmp.h>`.

Las versiones integradas usan los mecanismos habituales de GCC para guardar y restaurar registros en la pila al entrar en una función y al salir de ella. El búfer de salto `buf` solo contiene lo necesario para restaurar el marco de pila, no todos los valores de registros guardados.

Es importante que GCC solo guarde y restaure los registros conocidos por la variante de arquitectura para la que se compila. En algunos casos esto puede hacer que `__builtin_setjmp` y `__builtin_longjmp` sean más eficientes que sus equivalentes de biblioteca, pero también puede dar lugar a comportamientos incorrectos y difíciles de explicar si se mezclan con código que usa el conjunto completo de registros.

El búfer de salto `buf` de las funciones integradas debe declararse así:

```c
#include <stdint.h>
intptr_t buf[5];
```

<!-- @defbuiltin{{int} __builtin_setjmp (intptr_t *@var{buf})} -->

**`int __builtin_setjmp (intptr_t *buf)`**

Guarda en `buf` el contexto actual de la pila. `__builtin_setjmp` devuelve 0 si retorna directamente y 1 si el retorno procede de `__builtin_longjmp` con el mismo `buf`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void} __builtin_longjmp (intptr_t *@var{buf}, int @var{val})} -->

**`void __builtin_longjmp (intptr_t *buf, int val)`**

Restaura el contexto de la pila guardado en `buf` por una llamada previa a `__builtin_setjmp`. Cuando `__builtin_longjmp` termina, la ejecución continúa como si la llamada correspondiente a `__builtin_setjmp` devolviera el valor `val`, que debe ser 1.

Como `__builtin_longjmp` depende del mecanismo de retorno de funciones para restaurar el contexto de la pila, no puede llamarse desde la misma función que usa `__builtin_setjmp` para inicializar `buf`. Solo puede llamarse desde una función invocada, directa o indirectamente, por la que llamó a `__builtin_setjmp`.

<!-- @enddefbuiltin -->

<!-- @node Constructing Calls -->

<!-- @section Constructing Function Calls -->

## 7.5. Construcción de llamadas a funciones

<!-- @cindex constructing calls -->

<!-- @cindex forwarding calls -->

Con las funciones integradas que se describen a continuación se pueden registrar los argumentos recibidos por una función y llamar a otra con los mismos argumentos, sin saber cuántos son ni de qué tipos.

También se puede registrar el valor devuelto por esa llamada y devolverlo más adelante sin saber de qué tipo es, siempre que el llamante espere ese tipo.

Sin embargo, estas funciones pueden interactuar mal con características complejas u otras extensiones del lenguaje. Por ello, no se recomienda usarlas más que en funciones muy sencillas que se limiten a reenviar argumentos.

<!-- @defbuiltin{{void *} __builtin_apply_args ()} -->

**`void * __builtin_apply_args ()`**

Devuelve un puntero a los datos que describen cómo hacer una llamada con los mismos argumentos que recibió la función actual.

Guarda el registro puntero a los argumentos, la dirección del valor de estructura y todos los registros que se pueden usar para pasar argumentos en un bloque de memoria de la pila. A continuación devuelve la dirección de ese bloque.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_apply (void (*@var{function})(), void *@var{arguments}, size_t @var{size})} -->

**`void * __builtin_apply (void (*function)(), void *arguments, size_t size)`**

Invoca `function` con una copia de los parámetros descritos por `arguments` y `size`.

`arguments` debe ser el valor devuelto por `__builtin_apply_args`. `size` indica cuántos bytes ocupan los argumentos que se pasan en la pila.

Devuelve un puntero a datos que describen cómo retornar el valor devuelto por `function`. Los datos se guardan en un bloque de memoria asignado en la pila.

No siempre es sencillo calcular `size` correctamente. `__builtin_apply` usa su valor para calcular cuántos datos debe copiar del área de argumentos entrantes y colocar en la pila.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void} __builtin_return (void *@var{result})} -->

**`void __builtin_return (void *result)`**

Hace que la función que la contiene devuelva el valor descrito por `result`. Debe pasarse como `result` un valor devuelto por `__builtin_apply`.

<!-- @enddefbuiltin -->

<!-- Bloque 0277, extend.texi 16544–16730 -->

<a id="bloque-0277"></a>

<!-- @defbuiltin{{} __builtin_va_arg_pack ()} -->

**`__builtin_va_arg_pack ()`**

Representa todos los argumentos anónimos de una función en línea. Solo puede usarse en funciones que siempre se integran en línea y nunca se compilan por separado, como las que usan `__attribute__ ((__always_inline__))` o las funciones `extern inline` con `__attribute__ ((__gnu_inline__))`. Solo debe pasarse como último argumento a otra función variádica. Sirve para escribir pequeñas funciones envolventes en línea para funciones variádicas cuando no conviene usar macros del preprocesador. Por ejemplo:

```c
extern int myprintf (FILE *f, const char *format, ...);
extern inline __attribute__ ((__gnu_inline__)) int
myprintf (FILE *f, const char *format, ...)
{
  int r = fprintf (f, "myprintf: ");
  if (r < 0)
    return r;
  int s = fprintf (f, format, __builtin_va_arg_pack ());
  if (s < 0)
    return s;
  return r + s;
}
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_va_arg_pack_len ()} -->

**`int __builtin_va_arg_pack_len ()`**

Devuelve el número de argumentos anónimos de una función en línea. Solo puede usarse en funciones que siempre se integran en línea y nunca se compilan por separado, como las que usan `__attribute__ ((__always_inline__))` o las funciones `extern inline` con `__attribute__ ((__gnu_inline__))`. Por ejemplo, el código siguiente comprueba los argumentos de `open` en tiempo de enlace o de ejecución cuando se compila con optimización:

```c
#ifdef __OPTIMIZE__
extern inline __attribute__((__gnu_inline__)) int
myopen (const char *path, int oflag, ...)
{
  if (__builtin_va_arg_pack_len () > 1)
    warn_open_too_many_arguments ();

  if (__builtin_constant_p (oflag))
    {
      if ((oflag & O_CREAT) != 0 && __builtin_va_arg_pack_len () < 1)
        {
          warn_open_missing_mode ();
          return __open_2 (path, oflag);
        }
      return open (path, oflag, __builtin_va_arg_pack ());
    }

  if (__builtin_va_arg_pack_len () < 1)
    return __open_2 (path, oflag);

  return open (path, oflag, __builtin_va_arg_pack ());
}
#endif
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_call_with_static_chain (@var{call_exp}, @var{pointer_exp})} -->

**`type __builtin_call_with_static_chain (call_exp, pointer_exp)`**

La expresión `call_exp` debe ser una llamada a función y `pointer_exp` debe ser un puntero. `pointer_exp` se pasa en la ubicación de la cadena estática que define el objetivo. La función integrada devuelve el resultado de la llamada.

**Nota:** esta función integrada solo está disponible en C. Permite llamar desde C a clausuras de Go.

<!-- @enddefbuiltin -->

<!-- @node Return Address -->

<!-- @section Getting the Return or Frame Address of a Function -->

## 7.6. Direcciones de retorno y de marco de una función

Estas funciones permiten obtener información sobre la cadena de llamadas de una función.

<!-- @defbuiltin{{void *} __builtin_return_address (unsigned int @var{level})} -->

**`void * __builtin_return_address (unsigned int level)`**

Devuelve la dirección de retorno de la función actual o de una que la llamó. `level` indica cuántos marcos se recorren hacia arriba en la pila de llamadas. Con `0` se obtiene la dirección de retorno de la función actual; con `1`, la de quien la llamó, y así sucesivamente. Si se integra en línea, devuelve la dirección a la que retornaría la función que contiene el código integrado. Para evitar este comportamiento, úsese el atributo de función `noinline`.

`level` debe ser una constante entera.

En algunas máquinas puede ser imposible determinar la dirección de retorno de funciones distintas de la actual. En esos casos, o si se llega al extremo superior de la pila, el resultado no se especifica. También se puede usar `__builtin_frame_address` para determinar si se alcanzó ese extremo.

Puede ser necesario procesar adicionalmente el valor devuelto; véase `__builtin_extract_return_addr`.

La representación de la dirección de retorno guardada en memoria puede diferir de la que devuelve `__builtin_return_address`. En AArch64, por ejemplo, la dirección guardada puede estar modificada por la firma de direcciones de retorno, mientras que la devuelta por la función no lo está.

Invocar esta función con un argumento distinto de cero puede tener efectos impredecibles, incluido el cierre inesperado del programa llamante. Por ello, las llamadas consideradas inseguras generan un diagnóstico con `-Wframe-address`. Solo deben hacerse durante la depuración.

En los objetivos en los que las direcciones de código se pueden representar como `void *`,

```c
void *addr = __builtin_extract_return_addr (__builtin_return_address (0));
```

da la dirección de código a la que retornaría la función actual. Se puede usar, por ejemplo, con `dladdr` u otras interfaces que trabajen con direcciones de código.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_extract_return_addr (void *@var{addr})} -->

**`void * __builtin_extract_return_addr (void *addr)`**

Puede ser necesario pasar a esta función el valor devuelto por `__builtin_return_address` para obtener la dirección efectiva. Por ejemplo, en S/390 de 31 bits se debe enmascarar el bit más significativo y en SPARC puede ser necesario sumar un desplazamiento para obtener la dirección de la siguiente instrucción real.

Si no hace falta corregirla, la función devuelve `addr` sin cambiarla.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_frob_return_addr (void *@var{addr})} -->

**`void * __builtin_frob_return_addr (void *addr)`**

Realiza la operación inversa a `__builtin_extract_return_addr`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_frame_address (unsigned int @var{level})} -->

**`void * __builtin_frame_address (unsigned int level)`**

Similar a `__builtin_return_address`, pero devuelve la dirección del marco de la función en lugar de su dirección de retorno. Con `__builtin_frame_address` y `0` se obtiene la dirección del marco actual; con `1`, la del marco de quien llamó a la función, y así sucesivamente.

El marco es la zona de la pila que contiene las variables locales y los registros guardados. Su dirección suele ser la de la primera palabra que la función apiló. La definición exacta depende del procesador y de la convención de llamada. Si hay un registro dedicado al puntero de marco y la función tiene marco, `__builtin_frame_address` devuelve el valor de ese registro.

En algunas máquinas puede ser imposible determinar la dirección del marco de otra función que no sea la actual. En esos casos, o al llegar al extremo superior de la pila, devuelve `0` si el código de inicio inicializó correctamente el primer puntero de marco.

Invocar esta función con un argumento distinto de cero puede tener efectos impredecibles, incluido el cierre inesperado del programa llamante. Por ello, las llamadas consideradas inseguras generan un diagnóstico con `-Wframe-address`. Solo deben hacerse durante la depuración.

<!-- @enddefbuiltin -->

<!-- @deftypefn {Built-in Function} {void *} __builtin_stack_address () -->

**`void * __builtin_stack_address ()`**

Devuelve el valor del registro del puntero de pila, ajustado en `STACK_ADDRESS_OFFSET` si está definido.

Conceptualmente, la dirección devuelta separa la zona de la pila asignada al llamante de la zona que puede modificar una llamada a función. El llamante podría poner a cero esta última de forma segura antes o después de la secuencia de llamada, pero no durante ella.

Según el objetivo, los argumentos de una función llamada pueden preasignarse en el marco del llamante o reservarse en cada llamada, por lo que pueden estar a uno u otro lado del límite.

Aunque el puntero de pila tenga un sesgo, el resultado no lo tiene. En SPARC, la zona de guardado de registros se considera modificable por las llamadas, en lugar de asignada al llamante, porque nunca se utiliza mientras se ejecuta la propia función llamante.

Las zonas rojas que solo pueden usar funciones hoja también se consideran modificables por una llamada, no asignadas al llamante. Esto es teórico porque las funciones hoja no hacen llamadas, pero un desplazamiento constante hace más predecible el resultado de esta función.

<!-- @end deftypefn -->

**Punto de continuación:** bloque `0278`, a partir de la línea 16731 de `extend.texi`, interfaces internas para el borrado de la pila (`strub`).

---

[Anterior: capítulo 6, Extensiones de la familia del lenguaje C](06-extensiones-c.md) · [Índice](README.md)
