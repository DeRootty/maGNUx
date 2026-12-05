# 7. Funciones integradas de GCC

> [Índice del manual](README.md) · [Aula de integración](../README.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Estado:** traducción directa completa según la cola Texinfo, bloques 0270–0337 (apartados 7.1–7.13). Traducción no oficial asistida por IA, pendiente de revisión humana. [HTML oficial de GCC 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/Built-in-Functions.html).  
**Original:** [extend.texi, líneas 14912–30576](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/extend.texi#L14912-L30576), blob `47e0865c676c76377e411543cf44cea5270b6176`.  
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
- [7.7. Interfaces internas para el borrado de la pila](#77-interfaces-internas-para-el-borrado-de-la-pila)
- [7.8. Uso de instrucciones vectoriales mediante funciones integradas](#78-uso-de-instrucciones-vectoriales-mediante-funciones-integradas)
- [7.9. Funciones integradas para el acceso atómico a memoria](#79-funciones-integradas-para-el-acceso-atómico-a-memoria)
- [7.10. Comprobación del tamaño de objetos](#710-comprobación-del-tamaño-de-objetos)
- [7.11. Funciones integradas de asignación y desasignación en C++](#711-funciones-integradas-de-asignación-y-desasignación-en-c)
- [7.12. Otras funciones integradas de GCC](#712-otras-funciones-integradas-de-gcc)
- [7.13. Funciones integradas específicas del objetivo](#713-funciones-integradas-específicas-del-objetivo)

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

<!-- Bloque 0278, extend.texi 16731–16953 -->

<a id="bloque-0278"></a>

<!-- @node Stack Scrubbing -->

<!-- @section Stack scrubbing internal interfaces -->

## 7.7. Interfaces internas para el borrado de la pila

El borrado de la pila requiere la cooperación entre un contexto `strub`, es decir, una función cuyo marco de pila se pone a cero, y las funciones que lo llaman. El llamante inicializa una marca de pila, el contexto `strub` la actualiza según la pila que use y el llamante pone a cero la zona correspondiente cuando recupera el control, tanto si la función retorna como si se produce una excepción.

Cada paso se realiza mediante una llamada a una función integrada distinta. GCC inserta esas llamadas automáticamente en respuesta a los atributos `strub` y a las opciones de la línea de órdenes. No está previsto invocarlas explícitamente en el código fuente.

Las funciones que implementan estas operaciones están en libgcc. Según el nivel de optimización, se expanden internamente, se ajustan al integrar funciones en línea y, a veces, se combinan o se aplazan. Por ejemplo, se puede pasar a las funciones llamadas la marca que proporcionó el llamante u omitir el borrado de zonas que borrará este. Así se permiten llamadas en cola y se reduce el tamaño del código.

<!-- @deftypefn {Built-in Function} {void} __builtin___strub_enter (void **@var{wmptr}) -->

**`void __builtin___strub_enter (void **wmptr)`**

Inicializa una variable `watermark` con la cima actual de la pila. Se inserta una llamada antes de entrar en un contexto `strub`. Si la optimización está desactivada, permanece como llamada a función.

<!-- @end deftypefn -->

<!-- @deftypefn {Built-in Function} {void} __builtin___strub_update (void **@var{wmptr}) -->

**`void __builtin___strub_update (void **wmptr)`**

Actualiza la variable `watermark` con la cima actual de la pila si esta rebasa la marca anterior. Se inserta dentro de contextos `strub` cada vez que se pueda haber usado más espacio de pila. En niveles de optimización inferiores a 2 permanece como llamada a función.

<!-- @end deftypefn -->

<!-- @deftypefn {Built-in Function} {void} __builtin___strub_leave (void **@var{wmptr}) -->

**`void __builtin___strub_leave (void **wmptr)`**

Sobrescribe la zona de memoria entre la cima actual de la pila y la dirección que indica `watermark`. Se inserta una llamada después de salir de un contexto `strub`. En niveles de optimización inferiores a 3 permanece como llamada a función; en el nivel 2 se ejecuta bajo una condición.

<!-- @end deftypefn -->

<!-- @node Vector Extensions -->

<!-- @section Using Vector Instructions through Built-in Functions -->

## 7.8. Uso de instrucciones vectoriales mediante funciones integradas

En algunos objetivos, el repertorio de instrucciones incluye instrucciones vectoriales SIMD, que operan a la vez sobre varios valores contenidos en un registro grande. Por ejemplo, en x86 se pueden usar así las extensiones MMX, 3DNow! y SSE.

El primer paso para usar estas extensiones es proporcionar los tipos de datos necesarios mediante un `typedef` adecuado:

```c
typedef int v4si __attribute__ ((vector_size (16)));
```

<!-- @noindent -->

`int` especifica el **tipo base**, que también puede indicarse mediante un `typedef`. El atributo especifica el tamaño del vector en bytes. En el ejemplo, el compilador asigna a `v4si` un modo de 16 bytes dividido en unidades de tamaño `int`. Con un `int` de 32 bits, resulta un vector de cuatro elementos de cuatro bytes, y el modo de `foo` es `V4SI`.

El atributo `vector_size` solo se aplica a tipos escalares enteros y de coma flotante, aunque con esta construcción se permiten arrays, punteros y valores de retorno de funciones. Actualmente solo se admiten tamaños cuyo cociente con el tamaño del tipo base sea una potencia de dos positiva.

Todos los tipos enteros básicos se pueden usar como tipos base, con signo o sin él: `char`, `short`, `int`, `long` y `long long`. También se pueden construir tipos vectoriales de coma flotante con `float` y `double`.

Si la combinación no es válida para la arquitectura, GCC sintetiza las instrucciones usando un modo más estrecho. Por ejemplo, si la arquitectura no admite ese tipo SIMD concreto, para una variable `V4SI` se genera código que usa cuatro valores `SI`.

Con estos tipos se admite un subconjunto de las operaciones normales de C. Actualmente pueden usarse `+`, `-`, `*`, `/`, el menos unario, `^`, `|`, `&`, `~` y `%`.

Las operaciones se comportan como en los `valarray` de C++. La suma se define como la suma de los elementos correspondientes de los operandos. En el código siguiente, cada uno de los cuatro elementos de `a` se suma al correspondiente de `b` y el vector resultante se guarda en `c`.

```c
typedef int v4si __attribute__ ((vector_size (16)));

v4si a, b, c;

c = a + b;
```

La resta, la multiplicación, la división y las operaciones lógicas funcionan de forma parecida. Con el menos unario o el complemento, cada elemento del vector resultante es el negativo o el complemento de su elemento correspondiente en el operando.

Los operadores de desplazamiento `<<` y `>>` se pueden usar en vectores de enteros. La operación se define como `{a0, a1, ..., an} >> {b0, b1, ..., bn} == {a0 >> b0, a1 >> b1, ..., an >> bn}`. A diferencia de OpenCL, los valores de `b` no se reducen implícitamente módulo el ancho en bits `B` del tipo base. El comportamiento es indefinido si algún `bi` es mayor o igual que `B`.

A diferencia de las operaciones escalares de C y C++, los operandos de operaciones vectoriales enteras no sufren promociones enteras.

Los operandos de las operaciones vectoriales binarias deben tener el mismo número de elementos.

Por comodidad, una operación vectorial binaria admite un operando escalar. En ese caso, el compilador lo transforma en un vector cuyos elementos tienen todos el valor escalar. Solo lo hace si el escalar se puede convertir con seguridad al tipo de los elementos del vector. Considérese este código:

```c
typedef int v4si __attribute__ ((vector_size (16)));

v4si a, b, c;
long l;

a = b + 1;    /* a = b + {1,1,1,1}; */
a = 2 * b;    /* a = {2,2,2,2} * b; */

a = l + a;    /* Error, cannot convert long to int. */
```

Se puede indexar un vector como si fuera un array con el mismo número de elementos y tipo base. Un acceso fuera de los límites provoca comportamiento indefinido en tiempo de ejecución. `-Warray-bounds` permite advertir de esos accesos en vectores.

Los vectores se pueden comparar con los operadores habituales `==`, `!=`, `<`, `<=`, `>` y `>=`. Los operandos pueden ser expresiones vectoriales de tipos enteros o reales, pero no se admite mezclar ambos tipos en la misma comparación. El resultado tiene el mismo ancho y número de elementos que los operandos y un tipo de elemento entero con signo.

La comparación se hace elemento a elemento. Produce 0 si es falsa y −1 si es verdadera, es decir, una constante del tipo adecuado con todos los bits a uno. Considérese este ejemplo:

```c
typedef int v4si __attribute__ ((vector_size (16)));

v4si a = {1,2,3,4};
v4si b = {3,2,1,4};
v4si c;

c = a >  b;     /* The result would be {0, 0,-1, 0}  */
c = a == b;     /* The result would be {0,-1, 0,-1}  */
```

En C++ se admite el operador ternario `?:`. En `a?b:c`, si `b` y `c` son vectores del mismo tipo y `a` es un vector entero con el mismo número de elementos del mismo tamaño, se evalúan los tres argumentos y se obtiene `{a[0]?b[0]:c[0], a[1]?b[1]:c[1], ...}`. A diferencia de OpenCL, `a` se interpreta como `a != 0`, no como `a < 0`. Como en las operaciones binarias, se admite que uno de `b` o `c` sea un escalar, que se transforma en vector. Si ambos son escalares y el tipo de `true?b:c` tiene el mismo tamaño que el elemento de `a`, se convierten en vectores con elementos de ese tipo y con el mismo número de elementos que `a`.

En C++ se admiten para vectores los operadores lógicos `!`, `&&` y `||`. `!v` equivale a `v == 0`; `a && b`, a `a!=0 & b!=0`; y `a || b`, a `a!=0 | b!=0`. Si se mezcla un escalar `s` con un vector `v`, `s && v` equivale a `s?v!=0:0`, con evaluación en cortocircuito, y `v && s` equivale a `v!=0 & (s?-1:0)`.

<!-- @findex __builtin_shuffle -->

Las funciones `__builtin_shuffle (vec, mask)` y `__builtin_shuffle (vec0, vec1, mask)` permiten permutar elementos de uno o dos vectores. Devuelven un vector del mismo tipo que los vectores de entrada. `mask` es un vector entero con el mismo ancho (`W`) y número de elementos (`N`) que el vector de salida.

Los elementos se numeran en orden de memoria: los de `vec0` desde cero y los de `vec1` desde `N`. Los elementos de `mask` se toman módulo `N` con un solo vector y módulo `2*N` con dos.

Considérese el siguiente ejemplo:

```c
typedef int v4si __attribute__ ((vector_size (16)));

v4si a = {1,2,3,4};
v4si b = {5,6,7,8};
v4si mask1 = {0,1,1,3};
v4si mask2 = {0,4,2,5};
v4si res;

res = __builtin_shuffle (a, mask1);       /* res is {1,2,2,4}  */
res = __builtin_shuffle (a, b, mask2);    /* res is {1,5,3,6}  */
```

`__builtin_shuffle` es intencionadamente compatible en semántica con `shuffle` y `shuffle2` de OpenCL.

<!-- Bloque 0279, extend.texi 16954–17172 -->

<a id="bloque-0279"></a>

Se pueden declarar variables y usarlas en llamadas, retornos, asignaciones y algunas conversiones explícitas. Los tipos vectoriales pueden ser tipos de retorno o de argumento de una función. Se permiten conversiones explícitas entre vectores del mismo tamaño y, de hecho, también entre un vector y otros tipos de datos de igual tamaño.

No se pueden combinar en una operación vectores de distinta longitud o distinto carácter con o sin signo sin una conversión explícita.

<!-- @findex __builtin_shufflevector -->

También se pueden permutar vectores mediante `__builtin_shufflevector (vec1, vec2, index...)`. `vec1` y `vec2` deben ser expresiones de tipo vectorial con tipos de elemento compatibles. El resultado tiene su mismo tipo de elemento y tantos elementos como índices se indiquen.

Los argumentos `index` son enteros que seleccionan qué elementos de los dos primeros vectores se extraen para producir el nuevo vector. Se numeran de forma continua desde el primer vector hasta el segundo. Un índice de −1 indica que el valor del elemento de salida es indiferente: GCC puede elegirlo libremente para optimizar la secuencia de instrucciones de la permutación.

Considérese este ejemplo:

```c
typedef int v4si __attribute__ ((vector_size (16)));
typedef int v8si __attribute__ ((vector_size (32)));

v8si a = {1,-2,3,-4,5,-6,7,-8};
v4si b = __builtin_shufflevector (a, a, 0, 2, 4, 6); /* b is {1,3,5,7} */
v4si c = {-2,-4,-6,-8};
v8si d = __builtin_shufflevector (c, b, 4, 0, 5, 1, 6, 2, 7, 3); /* d is a */
```

<!-- @findex __builtin_convertvector -->

`__builtin_convertvector (vec, vectype)` convierte vectores. `vec` debe ser una expresión vectorial entera o de coma flotante y `vectype`, un tipo vectorial entero o de coma flotante con el mismo número de elementos. El resultado es de tipo `vectype` y equivale a convertir explícitamente en C cada elemento de `vec` al tipo de elemento de `vectype`.

Considérese este ejemplo:

```c
typedef int v4si __attribute__ ((vector_size (16)));
typedef float v4sf __attribute__ ((vector_size (16)));
typedef double v4df __attribute__ ((vector_size (32)));
typedef unsigned long long v4di __attribute__ ((vector_size (32)));

v4si a = {1,-2,3,-4};
v4sf b = {1.5f,-2.5f,3.f,7.f};
v4di c = {1ULL,5ULL,0ULL,10ULL};
v4sf d = __builtin_convertvector (a, v4sf); /* d is {1.f,-2.f,3.f,-4.f} */
/* Equivalent of:
   v4sf d = { (float)a[0], (float)a[1], (float)a[2], (float)a[3] }; */
v4df e = __builtin_convertvector (a, v4df); /* e is {1.,-2.,3.,-4.} */
v4df f = __builtin_convertvector (b, v4df); /* f is {1.5,-2.5,3.,7.} */
v4si g = __builtin_convertvector (f, v4si); /* g is {1,-2,3,7} */
v4si h = __builtin_convertvector (c, v4si); /* h is {1,5,0,10} */
```

<!-- @cindex vector types, using with x86 intrinsics -->

A veces conviene combinar operaciones vectoriales genéricas, para mayor claridad, con funciones intrínsecas de una máquina que dan acceso a instrucciones no expuestas por las funciones integradas genéricas. En x86, las intrínsecas de vectores enteros suelen usar siempre `__m128i`, sea cual sea la interpretación del vector. Por ello, hay que convertir sus argumentos y resultados desde o hacia otros tipos vectoriales. En C puede usarse una `union`:

<!-- @c In C++ such type punning via a union is not allowed by the language -->

```c
#include <immintrin.h>

typedef unsigned char u8x16 __attribute__ ((vector_size (16)));
typedef unsigned int  u32x4 __attribute__ ((vector_size (16)));

typedef union {
        __m128i mm;
        u8x16   u8;
        u32x4   u32;
} v128;
```

<!-- @noindent -->

para variables que sirvan tanto con operadores integrados como con funciones intrínsecas de x86:

```c
v128 x, y = { 0 };
memcpy (&x, ptr, sizeof x);
y.u8  += 0x80;
x.mm  = _mm_adds_epu8 (x.mm, y.mm);
x.u32 &= 0xffffff;

/* Instead of a variable, a compound literal may be used to pass the
   return value of an intrinsic call to a function expecting the union: */
v128 foo (v128);
x = foo ((v128) {_mm_adds_epu8 (x.mm, y.mm)});
@c This could be done implicitly with __attribute__((transparent_union)),
@c but GCC does not accept it for unions of vector types (PR 88955).
```

<!-- @node Atomic Memory Access -->

<!-- @section Builtins for Atomic Memory Access -->

## 7.9. Funciones integradas para el acceso atómico a memoria

<!-- @cindex atomic memory access builtins -->

<!-- @cindex builtins for atomic memory access -->

GCC admite dos familias de funciones integradas para el acceso atómico a memoria. Las `__atomic` proporcionan el soporte subyacente a la biblioteca de operaciones atómicas de C++11 y son la interfaz recomendada si no se puede usar directamente esa biblioteca. Las `__sync` implementan la especificación de la pSABI de Intel IA-64 y se conservan sobre todo para código antiguo.

<!--
@menu
* __atomic Builtins::   Atomic built-in functions with memory model.
* __sync Builtins::     Legacy built-in functions for atomic memory access.
@end menu
-->

<!-- @node __atomic Builtins -->

<!-- @subsection Built-in Functions for Memory Model Aware Atomic Operations -->

### 7.9.1. Funciones integradas para operaciones atómicas con modelo de memoria

<!-- @cindex C++11 memory model -->

<!-- @cindex __atomic builtins -->

Estas funciones se ajustan aproximadamente a los requisitos del modelo de memoria de C++11. Todas llevan el prefijo `__atomic` y la mayoría están sobrecargadas para trabajar con varios tipos.

Están destinadas a sustituir a `__sync`. La diferencia principal es que el orden de memoria solicitado se pasa como parámetro. En código nuevo se debe usar siempre `__atomic` en lugar de `__sync`.

Las funciones `__atomic` suponen que el programa se ajusta al modelo de memoria de C++11 y, en particular, que no tiene carreras de datos. Para los requisitos exactos, véase la norma C++11.

`__atomic` admite tipos escalares enteros y de puntero de 1, 2, 4 u 8 bytes. También admite enteros de 16 bytes si la arquitectura admite [`__int128`](06-extensiones-c.md).

Las cuatro funciones no aritméticas (carga, almacenamiento, intercambio y comparación e intercambio) tienen una versión genérica que admite cualquier tipo. Si el tamaño concreto lo permite, usan una función integrada sin bloqueos; si no, dejan una llamada externa que se resuelve en tiempo de ejecución. La llamada conserva el formato y añade al principio un parámetro `size_t` que indica el tamaño del objeto apuntado. Todos los objetos deben tener el mismo tamaño.

Se pueden especificar seis órdenes de memoria, correspondientes a los de igual nombre en C++11. Para la definición detallada, consúltese la norma o la [wiki de sincronización atómica de GCC](https://gcc.gnu.org/wiki/Atomic/GCCMM/AtomicSync). Algunos objetivos admiten además órdenes específicos de su arquitectura; véase su documentación.

Una operación atómica puede restringir la reordenación del código y traducirse en instrucciones de sincronización entre hilos, como una barrera. El grado depende del orden de memoria, que se enumera aquí aproximadamente de menor a mayor fuerza. Estas descripciones solo ilustran los efectos: la semántica precisa es la del modelo de memoria de C++11.

<!-- @table  @code -->

<!-- @item __ATOMIC_RELAXED -->

**`__ATOMIC_RELAXED`**

No impone restricciones de orden entre hilos.

<!-- @item __ATOMIC_CONSUME -->

**`__ATOMIC_CONSUME`**

Actualmente se implementa con el orden más fuerte `__ATOMIC_ACQUIRE`, debido a una carencia en la semántica de `memory_order_consume` de C++11.

<!-- @item __ATOMIC_ACQUIRE -->

**`__ATOMIC_ACQUIRE`**

Establece una relación de precedencia entre hilos desde el almacenamiento con semántica de liberación, o más fuerte, hasta esta carga con adquisición. Puede impedir que se adelante código a antes de la operación.

<!-- @item __ATOMIC_RELEASE -->

**`__ATOMIC_RELEASE`**

Establece una relación de precedencia entre hilos hasta las cargas con semántica de adquisición, o más fuerte, que leen de este almacenamiento con liberación. Puede impedir que se retrase código a después de la operación.

<!-- @item __ATOMIC_ACQ_REL -->

**`__ATOMIC_ACQ_REL`**

Combina los efectos de `__ATOMIC_ACQUIRE` y `__ATOMIC_RELEASE`.

<!-- @item __ATOMIC_SEQ_CST -->

**`__ATOMIC_SEQ_CST`**

Impone un orden total con todas las demás operaciones `__ATOMIC_SEQ_CST`.

<!-- @end table -->

En el modelo de memoria de C++11, las **barreras**, como `__atomic_thread_fence`, surten efecto en combinación con otras operaciones atómicas sobre ubicaciones concretas de memoria, como cargas atómicas. Las operaciones sobre una ubicación concreta no necesariamente afectan a las demás de la misma manera.

Se recomienda que cada arquitectura aporte sus propios patrones para las funciones atómicas. Si el objetivo no proporciona un patrón, se recurre a las funciones originales `__sync`, que no incorporan el modelo de memoria, y se añaden las barreras de sincronización que hagan falta para obtener el comportamiento correcto. Se aplican entonces las mismas restricciones que a esas funciones.

Si no hay patrón o mecanismo para generar una secuencia sin bloqueos, se llama a una rutina externa con los mismos parámetros, que se resuelve en tiempo de ejecución.

Al implementar los patrones se puede ignorar el parámetro de orden si el patrón siempre aplica el orden más estricto, `__ATOMIC_SEQ_CST`. Esto satisface los demás órdenes, aunque puede ser menos eficiente que implementar específicamente sus requisitos menos estrictos.

<!-- Bloque 0280, extend.texi 17173–17395 -->

<a id="bloque-0280"></a>

C++11 permite determinar el orden de memoria en tiempo de ejecución en lugar de hacerlo al compilar. Estas funciones convierten cualquier valor determinado en ejecución a `__ATOMIC_SEQ_CST`, en vez de llamar a una biblioteca en ejecución o insertar un `switch`. Es conforme a la norma, seguro y, por ahora, lo más sencillo.

El parámetro es un `int` con signo. Solo sus 16 bits bajos se reservan al orden de memoria. El resto se reserva al objetivo y debe valer cero. Los valores atómicos predefinidos garantizan el uso correcto.

<a id="hle-x86-referencia"></a>

<!-- @anchor{x86 specific memory model extensions for transactional memory} -->

<!-- @cindex x86 transactional memory extensions -->

<!-- @cindex transactional memory extensions for x86 -->

x86 admite modificadores adicionales de orden de memoria para marcar secciones críticas que pueden elidir bloqueos en hardware. Se pueden combinar con un orden estándar mediante OR bit a bit.

<!-- @table @code -->

<!-- @item __ATOMIC_HLE_ACQUIRE -->

**`__ATOMIC_HLE_ACQUIRE`**

Inicia la elisión de bloqueo sobre una variable de bloqueo. El orden debe ser `__ATOMIC_ACQUIRE` o más fuerte.

<!-- @item __ATOMIC_HLE_RELEASE -->

**`__ATOMIC_HLE_RELEASE`**

Termina la elisión sobre una variable de bloqueo. El orden debe ser `__ATOMIC_RELEASE` o más fuerte.

<!-- @end table -->

Si falla la adquisición del bloqueo, es importante para el rendimiento abortar pronto la transacción, por ejemplo mediante `_mm_pause`.

```c
#include <immintrin.h> // For _mm_pause

int lockvar;

/* Acquire lock with lock elision */
while (__atomic_exchange_n(&lockvar, 1, __ATOMIC_ACQUIRE|__ATOMIC_HLE_ACQUIRE))
    _mm_pause(); /* Abort failed transaction */
...
/* Free lock with lock elision */
__atomic_store_n(&lockvar, 0, __ATOMIC_RELEASE|__ATOMIC_HLE_RELEASE);
```

<!-- @defbuiltin{@var{type} __atomic_load_n (@var{type} *@var{ptr}, int @var{memorder})} -->

**`type __atomic_load_n (type *ptr, int memorder)`**

Realiza una carga atómica. Devuelve el contenido de `*ptr`.

Los órdenes válidos son `__ATOMIC_RELAXED`, `__ATOMIC_SEQ_CST`, `__ATOMIC_ACQUIRE` y `__ATOMIC_CONSUME`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_load (@var{type} *@var{ptr}, @var{type} *@var{ret}, int @var{memorder})} -->

**`void __atomic_load (type *ptr, type *ret, int memorder)`**

Versión genérica de la carga atómica. Deja en `*ret` el contenido de `*ptr`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_store_n (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`void __atomic_store_n (type *ptr, type val, int memorder)`**

Realiza un almacenamiento atómico. Escribe `val` en `*ptr`.

Los órdenes válidos son `__ATOMIC_RELAXED`, `__ATOMIC_SEQ_CST` y `__ATOMIC_RELEASE`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_store (@var{type} *@var{ptr}, @var{type} *@var{val}, int @var{memorder})} -->

**`void __atomic_store (type *ptr, type *val, int memorder)`**

Versión genérica del almacenamiento atómico. Escribe en `*ptr` el valor de `*val`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __atomic_exchange_n (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_exchange_n (type *ptr, type val, int memorder)`**

Realiza un intercambio atómico. Escribe `val` en `*ptr` y devuelve su contenido anterior.

Son válidos todos los órdenes de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_exchange (@var{type} *@var{ptr}, @var{type} *@var{val}, @var{type} *@var{ret}, int @var{memorder})} -->

**`void __atomic_exchange (type *ptr, type *val, type *ret, int memorder)`**

Versión genérica del intercambio atómico. Copia el contenido de `*val` a `*ptr` y el valor anterior de `*ptr` a `*ret`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __atomic_compare_exchange_n (@var{type} *@var{ptr}, @var{type} *@var{expected}, @var{type} @var{desired}, bool @var{weak}, int @var{success_memorder}, int @var{failure_memorder})} -->

**`bool __atomic_compare_exchange_n (type *ptr, type *expected, type desired, bool weak, int success_memorder, int failure_memorder)`**

Realiza una comparación y un intercambio atómicos. Compara los contenidos de `*ptr` y `*expected`. Si coinciden, realiza una operación de **lectura, modificación y escritura**, escribiendo `desired` en `*ptr`. Si no coinciden, realiza una **lectura** y copia el contenido actual de `*ptr` a `*expected`. `weak` vale `true` para la variante débil, que puede fallar espuriamente, y `false` para la fuerte, que no falla de ese modo. Muchos objetivos solo ofrecen la fuerte e ignoran el parámetro. En caso de duda, úsese la fuerte.

Si se escribe `desired` en `*ptr`, se devuelve `true` y se aplica `success_memorder`. Aquí se admite cualquier orden de memoria.

De lo contrario, se devuelve `false` y se aplica `failure_memorder`. Este orden no puede ser `__ATOMIC_RELEASE` ni `__ATOMIC_ACQ_REL`, ni más fuerte que `success_memorder`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __atomic_compare_exchange (@var{type} *@var{ptr}, @var{type} *@var{expected}, @var{type} *@var{desired}, bool @var{weak}, int @var{success_memorder}, int @var{failure_memorder})} -->

**`bool __atomic_compare_exchange (type *ptr, type *expected, type *desired, bool weak, int success_memorder, int failure_memorder)`**

Versión genérica de `__atomic_compare_exchange`. Es prácticamente idéntica a `__atomic_compare_exchange_n`, pero el valor deseado también se pasa como puntero.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __atomic_add_fetch (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_add_fetch (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_sub_fetch (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_sub_fetch (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_and_fetch (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_and_fetch (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_xor_fetch (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_xor_fetch (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_or_fetch (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_or_fetch (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_nand_fetch (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_nand_fetch (type *ptr, type val, int memorder)`**

Realizan la operación que indica su nombre y devuelven el resultado. Si trabajan con punteros, las operaciones se hacen como si los operandos fueran de tipo `uintptr_t`, sin ajustar la escala al tamaño del tipo apuntado.

```c
{ *ptr op= val; return *ptr; }
{ *ptr = ~(*ptr & val); return *ptr; } // nand
```

El primer argumento debe apuntar a un objeto entero o puntero, no booleano. Son válidos todos los órdenes de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __atomic_fetch_add (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_fetch_add (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_fetch_sub (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_fetch_sub (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_fetch_and (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_fetch_and (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_fetch_xor (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_fetch_xor (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_fetch_or (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_fetch_or (type *ptr, type val, int memorder)`**

<!-- @defbuiltinx{@var{type} __atomic_fetch_nand (@var{type} *@var{ptr}, @var{type} @var{val}, int @var{memorder})} -->

**`type __atomic_fetch_nand (type *ptr, type val, int memorder)`**

Realizan la operación que indica su nombre, pero devuelven el contenido anterior de `*ptr`. Las operaciones con punteros se hacen como si los operandos fueran de tipo `uintptr_t`, sin ajustar la escala al tamaño del tipo apuntado.

```c
{ tmp = *ptr; *ptr op= val; return tmp; }
{ tmp = *ptr; *ptr = ~(*ptr & val); return tmp; } // nand
```

Las restricciones de los argumentos son las mismas que en las correspondientes `__atomic_op_fetch`. Son válidos todos los órdenes de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __atomic_test_and_set (void *@var{ptr}, int @var{memorder})} -->

**`bool __atomic_test_and_set (void *ptr, int memorder)`**

Realiza una operación atómica de comprobación y activación sobre el byte de `*ptr`. Pone el byte a un valor no nulo, definido por la implementación, que indica que estaba activado; devuelve `true` si y solo si el contenido anterior ya lo estaba. Solo debe usarse con `bool` o `char`. Con otros tipos, puede modificar solo parte del valor.

Son válidos todos los órdenes de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_clear (bool *@var{ptr}, int @var{memorder})} -->

**`void __atomic_clear (bool *ptr, int memorder)`**

Pone atómicamente a cero `*ptr`. Solo debe usarse con `bool` o `char` y en combinación con `__atomic_test_and_set`. Con otros tipos puede borrar solo parte del valor. Si el tipo no es `bool`, se prefiere `__atomic_store`.

Los órdenes válidos son `__ATOMIC_RELAXED`, `__ATOMIC_SEQ_CST` y `__ATOMIC_RELEASE`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_thread_fence (int @var{memorder})} -->

**`void __atomic_thread_fence (int memorder)`**

Actúa como barrera de sincronización entre hilos según el orden de memoria especificado.

Son válidos todos los órdenes de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __atomic_signal_fence (int @var{memorder})} -->

**`void __atomic_signal_fence (int memorder)`**

Actúa como barrera de sincronización entre un hilo y los manejadores de señales de ese mismo hilo.

Son válidos todos los órdenes de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __atomic_always_lock_free (size_t @var{size},  void *@var{ptr})} -->

**`bool __atomic_always_lock_free (size_t size, void *ptr)`**

Devuelve `true` si para objetos de `size` bytes siempre se generan instrucciones atómicas sin bloqueos en el objetivo. `size` debe ser una constante en tiempo de compilación y el resultado también lo es.

`ptr` es un puntero opcional al objeto que se puede usar para determinar su alineación. El valor cero indica que debe usarse la alineación habitual. El compilador también puede ignorarlo.

<!-- Bloque 0281, extend.texi 17396–17558 -->

<a id="bloque-0281"></a>

```c
if (__atomic_always_lock_free (sizeof (long long), 0))
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __atomic_is_lock_free (size_t @var{size}, void *@var{ptr})} -->

**`bool __atomic_is_lock_free (size_t size, void *ptr)`**

Devuelve `true` si para objetos de `size` bytes siempre se generan instrucciones atómicas sin bloqueos en el objetivo. Si no se sabe que la operación esté libre de bloqueos, se llama a la rutina de ejecución `__atomic_is_lock_free`.

`ptr` es un puntero opcional al objeto que se puede usar para determinar su alineación. El valor cero indica que debe usarse la alineación habitual. El compilador también puede ignorarlo.

<!-- @enddefbuiltin -->

<!-- @node __sync Builtins -->

<!-- @subsection Legacy @code{__sync} Built-in Functions for Atomic Memory Access -->

### 7.9.2. Funciones integradas heredadas `__sync`

<!-- @cindex legacy builtins for atomic memory access -->

<!-- @cindex IA64 atomic memory access builtins -->

<!-- @cindex __sync builtins -->

Estas funciones se diseñaron para ser compatibles con las descritas en el apartado 7.4 de la *Intel Itanium Processor-specific Application Binary Interface*. Se apartan de la práctica habitual de GCC: no llevan `__builtin_` y están sobrecargadas para trabajar con varios tipos.

La documentación de Intel solo permite `int`, `long` y `long long` o sus equivalentes sin signo. GCC permite cualquier tipo escalar de 1, 2, 4 u 8 bytes salvo `_Bool` de C y `bool` de C++. Las operaciones con punteros se hacen como si los operandos fueran de tipo `uintptr_t`, sin ajustar la escala al tamaño del tipo apuntado.

Estas funciones se implementan con las funciones [`__atomic`](#791-funciones-integradas-para-operaciones-atómicas-con-modelo-de-memoria). En código nuevo se debe usar `__atomic` en lugar de ellas.

No todos los procesadores objetivo admiten todas las operaciones. Si no se puede implementar una operación en el procesador, se genera una llamada externa. Su nombre es el de la función integrada con el sufijo `_n`, donde `n` es el tamaño del tipo de dato.

Por lo general, estas funciones se consideran una **barrera completa**: ningún operando de memoria cruza la operación, ni hacia delante ni hacia atrás. Se emiten además las instrucciones necesarias para impedir que el procesador especule con cargas a través de la operación o encole almacenamientos después de ella.

Intel documenta para todas las rutinas una lista opcional de variables protegidas por la barrera. No está claro si la lista restringe la protección a esas variables o añade otras a la protección. GCC ignora la lista y la trata como vacía, lo que interpreta como protección de todas las variables accesibles globalmente.

<!-- @defbuiltin{@var{type} __sync_fetch_and_add (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_fetch_and_add (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_fetch_and_sub (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_fetch_and_sub (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_fetch_and_or (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_fetch_and_or (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_fetch_and_and (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_fetch_and_and (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_fetch_and_xor (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_fetch_and_xor (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_fetch_and_nand (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_fetch_and_nand (type *ptr, type value, ...)`**

Realizan la operación que indica su nombre y devuelven el valor que había antes en memoria. Las operaciones sobre operandos enteros tienen la semántica que se muestra a continuación. Las operaciones con punteros se hacen como si fueran de tipo `uintptr_t`: no se escalan según el tamaño del tipo apuntado.

```c
{ tmp = *ptr; *ptr op= value; return tmp; }
{ tmp = *ptr; *ptr = ~(tmp & value); return tmp; }   // nand
```

El primer argumento debe apuntar a un objeto entero o puntero, no booleano.

**Nota:** desde GCC 4.4, `__sync_fetch_and_nand` se implementa como `*ptr = ~(tmp & value)`, no como `*ptr = ~tmp & value`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __sync_add_and_fetch (@var{type} *@var{ptr}, @ @var{type} @var{value}, ...)} -->

**`type __sync_add_and_fetch (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_sub_and_fetch (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_sub_and_fetch (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_or_and_fetch (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_or_and_fetch (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_and_and_fetch (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_and_and_fetch (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_xor_and_fetch (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_xor_and_fetch (type *ptr, type value, ...)`**

<!-- @defbuiltinx{@var{type} __sync_nand_and_fetch (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_nand_and_fetch (type *ptr, type value, ...)`**

Realizan la operación que indica su nombre y devuelven el nuevo valor. Las operaciones sobre operandos enteros tienen la semántica que se muestra a continuación. Los operandos de puntero se tratan como si fueran de tipo `uintptr_t`.

```c
{ *ptr op= value; return *ptr; }
{ *ptr = ~(*ptr & value); return *ptr; }   // nand
```

Se aplican las mismas restricciones de argumentos que para las correspondientes funciones integradas `__sync_op_and_fetch`.

**Nota:** desde GCC 4.4, `__sync_nand_and_fetch` se implementa como `*ptr = ~(*ptr & value)`, no como `*ptr = ~*ptr & value`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __sync_bool_compare_and_swap (@var{type} *@var{ptr}, @var{type} @var{oldval}, @var{type} @var{newval}, ...)} -->

**`bool __sync_bool_compare_and_swap (type *ptr, type oldval, type newval, ...)`**

<!-- @defbuiltinx{@var{type} __sync_val_compare_and_swap (@var{type} *@var{ptr}, @var{type} @var{oldval}, @var{type} @var{newval}, ...)} -->

**`type __sync_val_compare_and_swap (type *ptr, type oldval, type newval, ...)`**

Realizan una comparación y un intercambio atómicos. Si el valor actual de `*ptr` es `oldval`, escriben `newval` en `*ptr`.

La variante `bool` devuelve `true` si la comparación tiene éxito y se escribe `newval`. La variante `val` devuelve el contenido que tenía `*ptr` antes de la operación.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __sync_synchronize (...)} -->

**`void __sync_synchronize (...)`**

Emite una barrera completa de memoria.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __sync_lock_test_and_set (@var{type} *@var{ptr}, @var{type} @var{value}, ...)} -->

**`type __sync_lock_test_and_set (type *ptr, type value, ...)`**

Tal como la describe Intel, no es una operación tradicional de comprobación y activación, sino un intercambio atómico. Escribe `value` en `*ptr` y devuelve su contenido anterior.

Muchos objetivos tienen soporte mínimo para estos bloqueos y no permiten un intercambio completo. En ese caso pueden admitir una variante reducida cuyo único valor válido sea la constante inmediata 1. La implementación define qué valor se almacena realmente en `*ptr`.

No es una barrera completa sino una **barrera de adquisición**. Las referencias posteriores no pueden moverse ni ejecutarse especulativamente antes de la operación, pero los almacenamientos anteriores aún pueden no ser visibles globalmente y las lecturas anteriores pueden seguir pendientes.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __sync_lock_release (@var{type} *@var{ptr}, ...)} -->

**`void __sync_lock_release (type *ptr, ...)`**

Libera el bloqueo adquirido mediante `__sync_lock_test_and_set`. Normalmente escribe la constante 0 en `*ptr`.

No es una barrera completa sino una **barrera de liberación**. Todos los almacenamientos anteriores son visibles globalmente y todas las lecturas anteriores se han completado, pero esto no impide que se especulen lecturas posteriores antes de la barrera.

<!-- @enddefbuiltin -->

<!-- Bloque 0282, extend.texi 17559–17763 -->

<a id="bloque-0282"></a>

<!-- @node Object Size Checking -->

<!-- @section Object Size Checking -->

## 7.10. Comprobación del tamaño de objetos

<!-- @subsection Object Size Checking Built-in Functions -->

### 7.10.1. Funciones integradas para comprobar el tamaño de objetos

<!-- @findex __builtin___memcpy_chk -->

<!-- @findex __builtin___mempcpy_chk -->

<!-- @findex __builtin___memmove_chk -->

<!-- @findex __builtin___memset_chk -->

<!-- @findex __builtin___strcpy_chk -->

<!-- @findex __builtin___stpcpy_chk -->

<!-- @findex __builtin___strncpy_chk -->

<!-- @findex __builtin___strcat_chk -->

<!-- @findex __builtin___strncat_chk -->

GCC aplica una protección limitada contra desbordamientos de búfer. Puede impedir algunos ataques al determinar el tamaño de los objetos en los que se va a escribir y evitar la escritura si no cabe. Las siguientes funciones integradas dan mejores resultados cuando se usan conjuntamente y con optimización. Por ejemplo, para detectar tamaños a través de límites de funciones o seguir asignaciones de punteros en flujos de control no triviales dependen de varias pasadas que activa `-O2`. También sirven en cierta medida sin optimización.

<!-- @defbuiltin{size_t __builtin_object_size (const void * @var{ptr}, int @var{type})} -->

**`size_t __builtin_object_size (const void * ptr, int type)`**

Devuelve como constante el número de bytes desde `ptr` hasta el final del objeto al que apunta, si se conoce al compilar. Para los objetos asignados dinámicamente, depende de que las funciones de asignación se hayan declarado con el atributo `alloc_size`; véanse los [atributos comunes](06-extensiones-c.md#atributos-comunes). `__builtin_object_size` nunca evalúa los efectos secundarios de sus argumentos. Si los hay, devuelve `(size_t) -1` para `type` 0 o 1, y `(size_t) 0` para `type` 2 o 3. Si `ptr` puede apuntar a varios objetos conocidos al compilar, devuelve el máximo de bytes restantes si `type & 2` es cero y el mínimo si no lo es. Si no se pueden determinar los posibles objetos al compilar, devuelve `(size_t) -1` para `type` 0 o 1 y `(size_t) 0` para `type` 2 o 3.

`type` es una constante entera de 0 a 3. Si su bit menos significativo está a cero, los objetos son variables completas. Si está a uno, se considera el subobjeto envolvente más próximo. El segundo bit determina si se calcula el máximo o el mínimo de bytes restantes.

```c
struct V { char buf1[10]; int b; char buf2[10]; } var;
char *p = &var.buf1[1];
int *q = &var.b;

/* Here the object p points to is var.  */
assert (__builtin_object_size (p, 0) == sizeof (var) - 1);
/* The subobject p points to is var.buf1.  */
assert (__builtin_object_size (p, 1) == sizeof (var.buf1) - 1);
/* The object q points to is var.  */
assert (__builtin_object_size (q, 0)
        == (char *) (&var + 1) - (char *) &var.b);
/* The subobject q points to is var.b.  */
assert (__builtin_object_size (q, 1) == sizeof (var.b));
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{size_t} __builtin_dynamic_object_size (const void * @var{ptr}, int @var{type})} -->

**`size_t __builtin_dynamic_object_size (const void * ptr, int type)`**

Como `__builtin_object_size`, devuelve el número de bytes desde `ptr` hasta el final del objeto apuntado, pero el resultado puede no ser constante. Esto permite estimar el tamaño en más casos y con mayor precisión, a costa de un posible cálculo adicional en tiempo de ejecución. La semántica de `type` y el valor que se devuelve si no se conocen al compilar los objetos a los que apunta `ptr` son los mismos que en `__builtin_object_size`.

<!-- @enddefbuiltin -->

<!-- @subsection Object Size Checking and Source Fortification -->

### 7.10.2. Comprobación del tamaño y refuerzo del código fuente

Un uso principal de estas funciones es reforzar las llamadas mediante `_FORTIFY_SOURCE`. Para facilitar ese refuerzo y mejorar la optimización y los diagnósticos, hay funciones integradas para muchas operaciones habituales sobre cadenas. Por ejemplo, para `memcpy` se ofrece `__builtin___memcpy_chk`. Su último argumento adicional es el número de bytes restantes en el objeto al que apunta `dest`, o `(size_t) -1` si el tamaño se desconoce.

Las funciones integradas se simplifican a llamadas normales como `memcpy` si el último argumento es `(size_t) -1` o si al compilar se puede saber que no se desbordará el objeto de destino. Si se sabe al compilar que siempre se desbordará, se emite una advertencia.

Un ejemplo del uso previsto:

```c
#undef memcpy
#define bos0(dest) __builtin_object_size (dest, 0)
#define memcpy(dest, src, n) \
  __builtin___memcpy_chk (dest, src, n, bos0 (dest))

char *volatile p;
char buf[10];
/* It is unknown what object p points to, so this is optimized
   into plain memcpy - no checking is possible.  */
memcpy (p, "abcde", n);
/* Destination is known and length too.  It is known at compile
   time there will be no overflow.  */
memcpy (&buf[5], "abcde", 5);
/* Destination is known, but the length is not known at compile time.
   This will result in __memcpy_chk call that can check for overflow
   at run time.  */
memcpy (&buf[5], "abcde", n);
/* Destination is known and it is known at compile time there will
   be overflow.  There will be a warning and __memcpy_chk call that
   will abort the program at run time.  */
memcpy (&buf[6], "abcde", 5);
```

Se proporcionan funciones de este tipo para `memcpy`, `mempcpy`, `memmove`, `memset`, `strcpy`, `stpcpy`, `strncpy`, `strcat` y `strncat`.

<!-- @subsubsection Formatted Output Function Checking -->

#### Comprobación de funciones de salida con formato

<!-- @defbuiltin{int __builtin___sprintf_chk @ (char *@var{s}, int @var{flag}, size_t @var{os}, @ const char *@var{fmt}, ...)} -->

**`int __builtin___sprintf_chk (char *s, int flag, size_t os, const char *fmt, ...)`**

<!-- @defbuiltinx{int __builtin___snprintf_chk @ (char *@var{s}, size_t @var{maxlen}, int @var{flag}, @ size_t @var{os}, const char *@var{fmt}, ...)} -->

**`int __builtin___snprintf_chk (char *s, size_t maxlen, int flag, size_t os, const char *fmt, ...)`**

<!-- @defbuiltinx{int __builtin___vsprintf_chk @ (char *@var{s}, int @var{flag}, size_t @var{os}, @ const char *@var{fmt}, va_list @var{ap})} -->

**`int __builtin___vsprintf_chk (char *s, int flag, size_t os, const char *fmt, va_list ap)`**

<!-- @defbuiltinx{int __builtin___vsnprintf_chk @ (char *@var{s}, size_t @var{maxlen}, int @var{flag}, @ size_t @var{os}, const char *@var{fmt}, @ va_list @var{ap})} -->

**`int __builtin___vsnprintf_chk (char *s, size_t maxlen, int flag, size_t os, const char *fmt, va_list ap)`**

El argumento adicional `flag` se pasa sin cambios a `__sprintf_chk` y a las demás funciones de comprobación. Puede llevar indicadores propios de la implementación para medidas de seguridad adicionales, por ejemplo un tratamiento distinto de `%n`.

`os` es el tamaño del objeto apuntado por `s`, como en las otras funciones integradas. Hay una diferencia: si `os` vale `(size_t) -1`, solo se simplifica a la función sin comprobación cuando `flag` es cero. En otro caso se llama a la función de comprobación con `os` igual a `(size_t) -1`.

También están `__builtin___printf_chk`, `__builtin___vprintf_chk`, `__builtin___fprintf_chk` y `__builtin___vfprintf_chk`. Solo tienen un argumento adicional, `flag`, justo antes de `fmt`. Si GCC puede simplificarlas a `fputc` u otras funciones, lo hace. Si no, llama a la función de comprobación y le pasa `flag`.

<!-- @enddefbuiltin -->

<!-- @node New/Delete Builtins -->

<!-- @section Built-in functions for C++ allocations and deallocations -->

## 7.11. Funciones integradas de asignación y desasignación en C++

<!-- @cindex builtins for C++ @code{new} and @code{delete} operators -->

<!-- @cindex @code{new} and @code{delete} builtins -->

GNU C++ proporciona funciones integradas equivalentes a llamar a `::operator new` o `::operator delete` con los mismos argumentos. Es un error si la sobrecarga seleccionada no es un operador global reemplazable. Para optimizar, las parejas de llamadas se pueden omitir si se elimina el acceso a la memoria asignada, se pueden sustituir por un búfer en la pila proporcionado por la implementación, o se pueden reunir varias asignaciones en una sola. En C++, normalmente solo se permiten esas optimizaciones con llamadas a operadores globales reemplazables que proceden de expresiones `new` y `delete`.

```cpp
void foo () {
  int *a = new int;
  delete a; // This pair of allocation/deallocation operators can be omitted
	    // or replaced with int _temp; int *a = &_temp; etc.@:
  void *b = ::operator new (32);
  ::operator delete (b); // This one cannnot.
  void *c = __builtin_operator_new (32);
  __builtin_operator_delete (c); // This one can.
}
```

Estas funciones integradas solo están disponibles en C++.

<!-- @defbuiltin{{void *} __builtin_operator_new (std::size_t @var{size}, ...)} -->

**`void * __builtin_operator_new (std::size_t size, ...)`**

Forma integrada de `operator new`. Admite las mismas formas de argumentos que una función de asignación habitual, según la norma C++.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_operator_delete (void * @var{ptr}, ...)} -->

**`void __builtin_operator_delete (void * ptr, ...)`**

Forma integrada de `operator delete`. Admite las mismas formas de argumentos que una función de desasignación habitual, según la norma C++.

<!-- @enddefbuiltin -->

<!-- Bloque 0283, extend.texi 17764–17998 -->

<a id="bloque-0283"></a>

<!-- @node Other Builtins -->

<!-- @section Other Built-in Functions Provided by GCC -->

## 7.12. Otras funciones integradas de GCC

Este apartado documenta otras funciones integradas de GCC.

<!-- @defbuiltin{bool __builtin_has_attribute (@var{type-or-expression}, @var{attribute})} -->

**`bool __builtin_has_attribute (type-or-expression, attribute)`**

`__builtin_has_attribute` produce una expresión constante entera igual a `true` si el símbolo o tipo al que se refiere `type-or-expression` fue declarado con el `attribute` indicado por el segundo argumento. Si el primer argumento no designa un símbolo, se considera su tipo, pues los atributos no se aplican a expresiones. No se evalúa ninguno de los argumentos. `type-or-expression` tiene las mismas restricciones que el argumento de [`typeof`](06-extensiones-c.md#6125-referencia-a-un-tipo-con-typeof). `attribute` es un nombre de atributo, seguido opcionalmente de argumentos entre paréntesis y separados por comas. Se reconoce con o sin dobles guiones bajos al principio y al final; véase la [sintaxis de atributos](06-extensiones-c.md#sintaxis-de-atributos-gnu). Si el atributo espera argumentos y no se indica ninguno, devuelve `true` cuando está presente, con independencia de sus valores. Si se proporcionan argumentos, se validan y cotejan hasta el número indicado, y el resultado es `true` si todos coinciden. En el ejemplo, la primera llamada da `true` porque `x` tiene `aligned`; la segunda da `false` porque `x` tiene `aligned (8)`, no `aligned (4)`.

```c
__attribute__ ((aligned (8))) int x;
_Static_assert (__builtin_has_attribute (x, aligned), "aligned");
_Static_assert (!__builtin_has_attribute (x, aligned (4)), "aligned (4)");
```

Por una limitación, `__builtin_has_attribute` devuelve `false` para `mode` incluso si el tipo o la variable designados por `type-or-expression` lo tienen. Tampoco admite etiquetas ni, en C, enumeradores.

A diferencia del operador de preprocesador `__has_attribute`, que se puede usar en directivas `#if`, `__builtin_has_attribute` es una función intrínseca que no se reconoce en ese contexto.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_speculation_safe_value (@var{type} @var{val}, @var{type} @var{failval})} -->

**`type __builtin_speculation_safe_value (type val, type failval)`**

Esta función integrada ayuda a mitigar la ejecución especulativa insegura. `type` puede ser cualquier tipo entero o de puntero.

1. Si el procesador no ejecuta el código especulativamente, se devuelve `val`.

2. Si lo ejecuta de forma especulativa, pueden ocurrir dos cosas:

   - La ejecución se puede detener hasta saber que el código ya no se ejecuta especulativamente; entonces se puede devolver `val` como en el caso anterior.

   - La función puede usar información de seguimiento de la especulación propia del objetivo para devolver `failval` si detecta que se predijo mal un salto condicional.

El segundo argumento, `failval`, es opcional; si se omite, vale cero.

GCC define la macro `__HAVE_BUILTIN_SPECULATION_SAFE_VALUE` en los objetivos que ofrecen esta función integrada.

La función se puede usar donde una variable parece utilizarse de forma segura pero el procesador puede ignorar temporalmente la comprobación de límites por la ejecución especulativa. Considérese la función siguiente:

```c
int array[500];
int f (unsigned untrusted_index)
{
  if (untrusted_index < 500)
    return array[untrusted_index];
  return 0;
}
```

Si se llama repetidamente con `untrusted_index` por debajo de 500, el predictor aprenderá que se ejecuta el bloque que devuelve un elemento de `array`. Si después llega un índice fuera del intervalo, el procesador puede empezar a ejecutar ese bloque de manera especulativa y descartar las operaciones incorrectas cuando descubre el error. Dependiendo de cómo se use el resultado, pueden quedar indicios en la caché que revelen datos situados fuera del array. Se puede mitigar esa fuga cambiando el código así:

```c
int array[500];
int f (unsigned untrusted_index)
{
  if (untrusted_index < 500)
    return array[__builtin_speculation_safe_value (untrusted_index)];
  return 0;
}
```

La función integrada hace que la ejecución se detenga hasta resolver por completo el salto condicional, o puede permitir que continúe especulativamente usando 0 en vez de `untrusted_value` si supera el límite.

Si cualquier acceso a memoria puede ser inseguro cuando la especulación es incorrecta, se puede reescribir el código así:

```c
int array[500];
int f (unsigned untrusted_index)
{
  if (untrusted_index < 500)
    return *__builtin_speculation_safe_value (&array[untrusted_index], NULL);
  return 0;
}
```

Así, para el caso inseguro se usará un puntero `NULL`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_types_compatible_p (@var{type1}, @var{type2})} -->

**`int __builtin_types_compatible_p (type1, type2)`**

`__builtin_types_compatible_p` permite comprobar si dos tipos son compatibles.

Devuelve 1 si los tipos `type1` y `type2`, que son tipos y no expresiones, son compatibles al quitar sus calificadores; de lo contrario, devuelve 0. El resultado se puede usar en expresiones constantes enteras.

Ignora los calificadores del nivel superior, como `const` y `volatile`. Por ejemplo, `int` equivale a `const int`.

`int[]` e `int[5]` son compatibles. Por otro lado, `int` y `char *` son incompatibles incluso si miden lo mismo en la arquitectura. También se tiene en cuenta el número de niveles de indirección: `short *` no equivale a `short **`. Dos tipos nombrados mediante `typedef` se consideran compatibles si lo son sus tipos subyacentes.

Dos tipos `enum` distintos no se consideran compatibles aunque ambos sean compatibles con el mismo tipo entero, tal como especifica C. Por ejemplo, `enum {foo, bar}` no equivale a `enum {hot, dog}`.

Se suele usar esta función cuando la ejecución depende de los tipos de los argumentos. Por ejemplo:

```c
#define foo(x)                                                  \
  ({                                                           \
    typeof (x) tmp = (x);                                       \
    if (__builtin_types_compatible_p (typeof (x), long double)) \
      tmp = foo_long_double (tmp);                              \
    else if (__builtin_types_compatible_p (typeof (x), double)) \
      tmp = foo_double (tmp);                                   \
    else if (__builtin_types_compatible_p (typeof (x), float))  \
      tmp = foo_float (tmp);                                    \
    else                                                        \
      abort ();                                                 \
    tmp;                                                        \
  })
```

**Nota:** esta construcción solo está disponible en C.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_choose_expr (@var{const_exp}, @var{exp1}, @var{exp2})} -->

**`type __builtin_choose_expr (const_exp, exp1, exp2)`**

`__builtin_choose_expr` permite evaluar código según una expresión constante. Devuelve `exp1` si `const_exp`, una expresión constante entera, es distinta de cero. Si no, devuelve `exp2`.

Como el operador `? :`, no evalúa la expresión que no se elige. Si `const_exp` es `true`, no se evalúa `exp2` aunque tenga efectos secundarios. A diferencia de `? :`, el primer operando debe ser constante en tiempo de compilación y los demás no están sujetos a sus restricciones y promociones de tipo.

Puede devolver un valor de la izquierda (lvalue) si el argumento elegido es un valor de la izquierda.

Si devuelve `exp1`, el tipo del resultado es el de `exp1`. Si devuelve `exp2`, es el de `exp2`.

Ejemplo:

```c
#define foo(x)                                                    \
  __builtin_choose_expr (                                         \
    __builtin_types_compatible_p (typeof (x), double),            \
    foo_double (x),                                               \
    __builtin_choose_expr (                                       \
      __builtin_types_compatible_p (typeof (x), float),           \
      foo_float (x),                                              \
      /* The void expression results in a compile-time error  \
         when assigning the result to something.  */          \
      (void)0))
```

**Nota:** esta construcción solo está disponible en C. La expresión que no se usa (`exp1` o `exp2`, según `const_exp`) todavía puede producir errores de sintaxis. Esto podría cambiar en futuras revisiones.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_tgmath (@var{functions}, @var{arguments})} -->

**`type __builtin_tgmath (functions, arguments)`**

<!-- Bloque 0284, extend.texi 17999–18231 -->

<a id="bloque-0284"></a>

`__builtin_tgmath`, disponible solo en C y Objective-C, llama a una función seleccionada según las reglas de las macros de `<tgmath.h>`. Está pensada para implementar esa cabecera de modo que cada macro expanda sus argumentos una sola vez, evitando problemas cuando sus llamadas se anidan dentro de argumentos de otras macros de la misma clase. Además, produce mejores diagnósticos para llamadas no válidas que las implementaciones basadas en otras extensiones de GNU C. Por ejemplo, la macro `pow` genérica respecto del tipo se podría definir así:

```c
#define pow(a, b) __builtin_tgmath (powf, pow, powl, \
                                    cpowf, cpow, cpowl, a, b)
```

Se pasan a `__builtin_tgmath` al menos dos punteros a funciones, seguidos de los argumentos de la macro genérica, que se pasarán a la función elegida. Los punteros deben apuntar a funciones con prototipo, sin argumentos variádicos y con el mismo número de parámetros. El número de parámetros de la primera determina cuántos argumentos se interpretan como punteros a funciones y cuántos se pasan a la función llamada.

Los tipos de las funciones deben ser todos distintos, pero relacionados como en un conjunto de funciones seleccionables por una macro de `<tgmath.h>`. Es decir, las funciones se parametrizan mediante un tipo de coma flotante `t` distinto para cada una. Los tipos de retorno pueden ser todos iguales, ser `t` en cada función, o ser el tipo real correspondiente a `t` cuando algunos `t` son complejos. Igualmente, en cada posición de los parámetros, el tipo puede ser siempre el mismo, ser `t` en cada función (debe ocurrir en al menos una posición), o ser el tipo real correspondiente a `t`.

Se aplican las reglas de `<tgmath.h>` para encontrar un tipo común `u` a partir de los argumentos de los parámetros cuyo tipo varía de una función a otra. Los tipos enteros complejos, extensión GNU, se tratan como el tipo complejo asociado al tipo de coma flotante real que se elegiría para el entero real correspondiente. Si los tipos de retorno varían o todos son el mismo entero, se llama a la función cuyo `t` sea `u`, y es un error que no exista. Si todos los retornos son del mismo tipo de coma flotante, la macro se interpreta como una de TS 18661 que redondea a un tipo más estrecho: se llama primero a la función cuyo `t` sea `u`, si existe. De lo contrario, se llama a la primera cuyo `t` tenga al menos el rango y la precisión de `u`. Si no hay ninguna, es un error.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_constant_p (@var{exp})} -->

**`int __builtin_constant_p (exp)`**

`__builtin_constant_p` determina si se sabe al compilar que `exp` es constante y, por tanto, si GCC puede simplificar expresiones que usen ese valor mediante plegado de constantes. La expresión que se comprueba no se evalúa y se descartan sus efectos secundarios. La función devuelve 1 si se sabe al compilar que el argumento es constante y 0 si no se sabe. Si la expresión tiene efectos secundarios devuelve 0. Un 0 no significa que la expresión **no** sea constante: solo indica que GCC no puede demostrarlo con las opciones de optimización activas.

Suele usarse en aplicaciones integradas donde la memoria es escasa. Ante un cálculo complejo, puede interesar plegarlo si opera sobre constantes y llamar a una función si no. Por ejemplo:

```c
#define Scale_Value(X)      \
  (__builtin_constant_p (X) \
  ? ((X) * SCALE + OFFSET) : Scale (X))
```

Se puede usar en una macro o una función en línea. Sin embargo, si se usa dentro de una función integrada en línea y se pasa uno de sus argumentos a la función integrada, GCC nunca devuelve 1 para una constante de cadena o un literal compuesto pasado a la función en línea. Tampoco devuelve 1 para una constante numérica si no se especifica `-O`. Véanse los [literales compuestos](06-extensiones-c.md).

`__builtin_constant_p` también se puede usar al inicializar datos estáticos. Por ejemplo:

```c
static const int table[] = {
   __builtin_constant_p (EXPRESSION) ? (EXPRESSION) : -1,
   /* ... */
};
```

<!-- @noindent -->

Es un inicializador válido incluso si `EXPRESSION` no es una expresión constante, incluido el caso en que `__builtin_constant_p` devuelve 1 porque se puede plegar a una constante, pero contiene operandos que de otro modo no se admitirían en un inicializador estático, como `0 && foo ()`. En este contexto GCC debe ser más conservador al evaluar la función integrada, pues no puede aplicar optimizaciones.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{bool __builtin_is_constant_evaluated (void)} -->

**`bool __builtin_is_constant_evaluated (void)`**

`__builtin_is_constant_evaluated` solo está disponible en C++. Está pensada para implementar `std::is_constant_evaluated`. Los programas deben usar esta última en lugar de invocar directamente la función integrada.

Su uso principal es saber si una función `constexpr` se invoca en un contexto `constexpr`. Una llamada da como resultado una expresión constante básica con valor `true` si y solo si se produce al evaluar una expresión o conversión en un contexto manifiestamente evaluado como constante, según define la norma C++. Se incluyen las expresiones constantes, las condiciones de `constexpr if`, las expresiones de restricción y los inicializadores de variables utilizables en expresiones constantes. Para más detalles, véase la última revisión de la norma C++.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_counted_by_ref (@var{ptr})} -->

**`type __builtin_counted_by_ref (ptr)`**

`__builtin_counted_by_ref` comprueba si el array apuntado por `ptr` tiene asociado un objeto que representa su número de elementos mediante el atributo `counted_by`, es decir, su objeto contador. Si existe, devuelve un puntero a ese objeto. Si no, devuelve un puntero nulo.

De momento solo está disponible en C.

`ptr` debe ser un puntero a un array flexible o un puntero dentro de una estructura. El resultado tiene un tipo puntero al tipo del objeto contador correspondiente, o puntero a `void` si se devuelve un puntero nulo.

Por ejemplo:

```c
struct foo1 {
  int counter;
  struct bar1 array[] __attribute__((counted_by (counter)));
} *p;

struct foo2 {
  struct bar2 *pointer __attribute__((counted_by (counter2)));
  int counter2;
} *p2;

struct foo3 {
  int other;
  struct bar3 array[];
} *p3;
```

<!-- @noindent -->

la llamada siguiente a la función integrada

```c
__builtin_counted_by_ref (p->array)
```

<!-- @noindent -->

devuelve:

```text
&p->counter with type int *.
```

```c
__builtin_counted_by_ref (p2->pointer)
```

<!-- @noindent -->

devuelve:

```text
&p2->counter2 with type int *.
```

<!-- @noindent -->

En cambio, la siguiente llamada a la función integrada

```c
__builtin_counted_by_ref (p3->array)
```

<!-- @noindent -->

devuelve un puntero nulo a `void`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_clear_padding (@var{ptr})} -->

**`void __builtin_clear_padding (ptr)`**

`__builtin_clear_padding` pone a cero los bits de relleno de la representación del objeto apuntado por `ptr`, que ha de ser un puntero. No cambia la representación del valor del objeto. Se supone que el objeto tiene el tipo del destino del puntero. En una unión solo pone a cero los bits que son relleno para todos sus miembros.

Es útil cuando los bits de relleno pueden tener valores indeterminados y la representación se debe comparar bit a bit con la de otro objeto, por ejemplo, en operaciones atómicas.

En C++, `ptr` debe apuntar a un tipo copiable de forma trivial, salvo que el argumento sea la dirección de una variable o de un parámetro. De lo contrario, no se puede saber si el tipo solo representa una clase base cuyo relleno se reutiliza o se distribuye de forma distinta en una clase derivada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_bit_cast (@var{type}, @var{arg})} -->

**`type __builtin_bit_cast (type, arg)`**

`__builtin_bit_cast` solo está disponible en C++. Está pensada para implementar la plantilla `std::bit_cast`. Los programas deben usar esta última en vez de invocar directamente la función integrada.

Reinterpreta los bits de `arg` como si fueran del tipo `type`. Ambos tipos deben ser copiables de forma trivial y tener el mismo tamaño. En un contexto manifiestamente evaluado como constante, realiza las comprobaciones adicionales de `std::bit_cast` y devuelve una expresión constante si `arg` es una expresión constante. Para más detalles, véase la última revisión de la norma C++.

<!-- @enddefbuiltin -->

<!-- Bloque 0285, extend.texi 18232–18499 -->

<a id="bloque-0285"></a>

<!-- @defbuiltin{long __builtin_expect (long @var{exp}, long @var{c})} -->

**`long __builtin_expect (long exp, long c)`**

<!-- @opindex fprofile-arcs -->

`__builtin_expect` aporta al compilador información sobre la predicción de saltos. En general conviene usar datos reales de perfil (`-fprofile-arcs`), pues es fácil equivocarse al estimar cómo se ejecutará un programa. En algunas aplicaciones, no obstante, cuesta obtener esos datos.

Devuelve el valor de `exp`, que debe ser una expresión entera. La función indica que se espera que `exp == c`. Por ejemplo:

```c
if (__builtin_expect (x, 0))
  foo ();
```

<!-- @noindent -->

indica que no se espera llamar a `foo`, pues se espera que `x` valga cero. Como `exp` se limita a expresiones enteras, se deben usar construcciones como

```c
if (__builtin_expect (ptr != NULL, 1))
  foo (*ptr);
```

<!-- @noindent -->

al comprobar punteros o valores de coma flotante.

Para las optimizaciones de predicción de saltos, la probabilidad de que una expresión `__builtin_expect` sea `true` está controlada por el parámetro de GCC `builtin-expect-probability`, que vale 90 % por defecto.

`__builtin_expect_with_probability` también permite asignar explícitamente una probabilidad a cada expresión. En un bucle, ese valor influye en el número de iteraciones que esperan las optimizaciones de bucles.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{long __builtin_expect_with_probability} (long @var{exp}, long @var{c}, double @var{probability}) -->

**`long __builtin_expect_with_probability (long exp, long c, double probability)`**

Tiene la misma semántica que `__builtin_expect`, pero el llamante facilita la probabilidad esperada de que `exp == c`. El último argumento, `probability`, debe ser una expresión constante de coma flotante entre 0.0 y 1.0, ambos inclusive.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_trap (void)} -->

**`void __builtin_trap (void)`**

Provoca que el programa termine de forma anormal. GCC puede usar un mecanismo propio del objetivo, como ejecutar deliberadamente una instrucción no válida, o llamar a `abort`. El mecanismo puede variar entre versiones, por lo que no se debe depender de una implementación concreta.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_unreachable (void)} -->

**`void __builtin_unreachable (void)`**

Si el flujo de control llega a `__builtin_unreachable`, el comportamiento del programa es indefinido. Es útil si el compilador no puede deducir que el código es inalcanzable.

Un caso es justo después de una sentencia `asm` que no termina o que transfiere el control a otro sitio y no vuelve. En el siguiente ejemplo, sin `__builtin_unreachable` GCC advierte de que el control alcanza el final de una función cuyo retorno no es `void` y genera código de retorno después de `asm`.

```c
int f (int c, int v)
{
  if (c)
    {
      return v;
    }
  else
    {
      asm("jmp error_handler");
      __builtin_unreachable ();
    }
}
```

<!-- @noindent -->

Como `asm` transfiere incondicionalmente el control fuera de la función, nunca se llega al final de su cuerpo. `__builtin_unreachable` es realmente inalcanzable y se lo comunica al compilador.

También sirve después de llamar a una función que nunca retorna pero no está declarada con `__attribute__((noreturn))`, como en este ejemplo:

```c
void function_that_never_returns (void);

int g (int c)
{
  if (c)
    {
      return 1;
    }
  else
    {
      function_that_never_returns ();
      __builtin_unreachable ();
    }
}
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_assoc_barrier (@var{type} @var{expr})} -->

**`type __builtin_assoc_barrier (type expr)`**

Impide reasociar la expresión de coma flotante `expr` con las expresiones que consumen el valor que devuelve la función integrada. Se puede reordenar la propia `expr` y colocar la expresión completa en otro orden respecto de operandos situados después de la barrera. Esta barrera es relevante con `-fassociative-math`.

```c
float x0 = a + b - b;
float x1 = __builtin_assoc_barrier(a + b) - b;
```

<!-- @noindent -->

significa que, con `-fassociative-math`, `x0` se puede optimizar a `x0 = a`, pero `x1` no.

También es relevante con `-ffp-contract=fast`, pues impide la contracción entre expresiones.

```c
float x0 = a * b + c;
float x1 = __builtin_assoc_barrier (a * b) + c;
```

<!-- @noindent -->

significa que, con `-ffp-contract=fast`, `x0` puede usar una instrucción de multiplicación y suma fusionadas, pero `x1` no.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{void *} __builtin_assume_aligned (const void *@var{exp}, size_t @var{align}, ...)} -->

**`void * __builtin_assume_aligned (const void *exp, size_t align, ...)`**

Devuelve el primer argumento y permite que el compilador suponga que el puntero devuelto tiene una alineación de al menos `align` bytes. Admite dos o tres argumentos. El tercero debe ser entero y, si no es cero, indica un desplazamiento respecto de la dirección alineada. Por ejemplo:

```c
void *x = __builtin_assume_aligned (arg, 16);
```

<!-- @noindent -->

permite al compilador suponer que `x`, al que se asigna `arg`, está alineado a 16 bytes como mínimo, mientras que

```c
void *x = __builtin_assume_aligned (arg, 32, 8);
```

<!-- @noindent -->

permite suponer que `(char *) x - 8` está alineado a 32 bytes.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_LINE ()} -->

**`int __builtin_LINE ()`**

Equivale a la macro de preprocesador `__LINE__` y devuelve una expresión constante entera con el número de línea donde se invocó la función integrada. Como argumento predeterminado de una función `F` en C++, devuelve el número de línea de la llamada a `F`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{const char *} __builtin_FUNCTION ()} -->

**`const char * __builtin_FUNCTION ()`**

Equivale al símbolo `__FUNCTION__`. Devuelve una constante de dirección que apunta al nombre de la función desde la que se invocó, o la cadena vacía si se invocó fuera de ámbito de función. Como argumento predeterminado de una función `F` en C++, devuelve el nombre de quien llama a `F` o la cadena vacía si la llamada no se hizo en ámbito de función.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{const char *} __builtin_FILE ()} -->

**`const char * __builtin_FILE ()`**

Equivale a la macro de preprocesador `__FILE__`. Devuelve una constante de dirección que apunta al nombre del archivo donde se invocó, o la cadena vacía si la invocación se hizo fuera de ámbito de función. Como argumento predeterminado de una función `F` en C++, devuelve el nombre del archivo de la llamada a `F`, o la cadena vacía si la llamada no se hizo en ámbito de función.

En el ejemplo, cada llamada a `foo` imprime una línea semejante a `"file.c:123: foo: message"`, con el nombre del archivo y el número de línea de la llamada a `printf`, el nombre de la función `foo` y la palabra `message`.

```cpp
const char*
function (const char *func = __builtin_FUNCTION ())
{
  return func;
}

void foo (void)
{
  printf ("%s:%i: %s: message\n", file (), line (), function ());
}
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin___clear_cache (void *@var{begin}, void *@var{end})} -->

**`void __builtin___clear_cache (void *begin, void *end)`**

Vacía la caché de instrucciones del procesador para la región de memoria entre `begin`, incluido, y `end`, excluido. Algunos objetivos exigen vaciar esa caché después de modificar memoria que contiene código para obtener un comportamiento determinista.

Si el objetivo no requiere vaciar la caché de instrucciones, `__builtin___clear_cache` no tiene efecto. De lo contrario, emite instrucciones en línea para vaciarla o llama a `__clear_cache` de libgcc.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_prefetch (const void *@var{addr}, ...)} -->

**`void __builtin_prefetch (const void *addr, ...)`**

Reduce la latencia de los fallos de caché al cargar datos en ella antes de que se acceda a ellos. Se pueden insertar llamadas a `__builtin_prefetch` cuando se conocen las direcciones de datos que probablemente se usarán pronto. Si el objetivo admite instrucciones de precarga, se generan. Si se hace la precarga con suficiente antelación, los datos estarán en caché al acceder a ellos.

`addr` es la dirección de memoria que se va a precargar. Hay dos argumentos opcionales: `rw` y `locality`. `rw` es una constante en tiempo de compilación con valor 0, 1 o 2: 1 prepara una escritura; 2, una lectura compartida, para datos que se espera que al menos otro procesador lea antes de que se escriban, si llegan a escribirse; y 0, el valor predeterminado, prepara una lectura. `locality` debe ser una constante entera en tiempo de compilación de 0 a 3. Con 0, los datos carecen de localidad temporal y no hace falta retenerlos en caché después del acceso. Con 3, la localidad es alta y conviene mantenerlos en tantos niveles de caché como sea posible. Los valores 1 y 2 indican localidad baja o moderada, respectivamente. El valor predeterminado es 3.

```c
for (i = 0; i < n; i++)
  {
    a[i] = a[i] + b[i];
    __builtin_prefetch (&a[i+j], 1, 1);
    __builtin_prefetch (&b[i+j], 0, 1);
    /* ... */
  }
```

La precarga no genera un fallo si `addr` no es válida, pero la propia expresión de dirección debe ser válida. Por ejemplo, precargar `p->next` no falla si ese valor no es una dirección válida, pero la evaluación sí falla si `p` no es una dirección válida.

<!-- Bloque 0286, extend.texi 18500–18776 -->

<a id="bloque-0286"></a>

Si el objetivo no admite la precarga de datos, la expresión de dirección se evalúa si tiene efectos secundarios, pero no se genera ningún otro código ni se emite una advertencia.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_classify_type (@var{arg})} -->

**`int __builtin_classify_type (arg)`**

<!-- @defbuiltinx{int __builtin_classify_type (@var{type})} -->

**`int __builtin_classify_type (type)`**

`__builtin_classify_type` devuelve un entero pequeño que identifica la categoría del tipo de `arg`: `void`, entero, enumeración, booleano, puntero, referencia, desplazamiento, real, complejo, función, método, registro, unión, array, cadena, entero de precisión en bits, vector, etc. Si el argumento es una expresión, por compatibilidad con versiones anteriores se somete a las mismas promociones que los argumentos de `...` en una función variádica. Por ello, en ciertos lenguajes nunca devuelve algunas categorías. Como alternativa, se puede pasar un nombre de tipo, por ejemplo, un especificador `typeof`.

```c
int a[2];
__builtin_classify_type (a) == __builtin_classify_type (int[5]);
__builtin_classify_type (a) == __builtin_classify_type (void*);
__builtin_classify_type (typeof (a)) == __builtin_classify_type (int[5]);
```

La primera comparación nunca es verdadera, porque `a` se convierte implícitamente en puntero. Las otras dos sí lo son: la segunda clasifica punteros y la última, arrays.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{Pmode __builtin_extend_pointer (void * @var{x})} -->

**`Pmode __builtin_extend_pointer (void * x)`**

En objetivos donde los punteros visibles para el usuario tienen un tamaño menor que una dirección de hardware, devuelve el puntero de usuario extendido. Es el caso del modo ILP32 en x86-64 o AArch64. Resulta útil sobre todo para escribir ensamblador en línea.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_goacc_parlevel_id (int @var{x})} -->

**`int __builtin_goacc_parlevel_id (int x)`**

Devuelve el identificador de `gang`, `worker` o `vector` de OpenACC, según `x` valga 0, 1 o 2.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_goacc_parlevel_size (int @var{x})} -->

**`int __builtin_goacc_parlevel_size (int x)`**

Devuelve el tamaño de `gang`, `worker` o `vector` de OpenACC, según `x` valga 0, 1 o 2.

<!-- @enddefbuiltin -->

<!-- @node Target Builtins -->

<!-- @section Built-in Functions Specific to Particular Target Machines -->

## 7.13. Funciones integradas específicas del objetivo

En algunos objetivos, GCC admite numerosas funciones integradas específicas de la máquina. Normalmente generan instrucciones concretas de máquina, pero permiten que el compilador planifique su emisión.

<!--
@menu
* AArch64 Built-in Functions::
* Alpha Built-in Functions::
* ARC Built-in Functions::
* ARC SIMD Built-in Functions::
* Arm C Language Extensions (ACLE)::
* ARM Floating Point Status and Control Intrinsics::
* ARM ARMv8-M Security Extensions::
* AVR Built-in Functions::
* Blackfin Built-in Functions::
* BPF Built-in Functions::
* FR-V Built-in Functions::
* LoongArch Base Built-in Functions::
* LoongArch SX Vector Intrinsics::
* LoongArch ASX Vector Intrinsics::
* MIPS DSP Built-in Functions::
* MIPS Paired-Single Support::
* MIPS Loongson Built-in Functions::
* MIPS SIMD Architecture (MSA) Support::
* Other MIPS Built-in Functions::
* MSP430 Built-in Functions::
* NDS32 Built-in Functions::
* Nvidia PTX Built-in Functions::
* Basic PowerPC Built-in Functions::
* PowerPC AltiVec/VSX Built-in Functions::
* PowerPC Hardware Transactional Memory Built-in Functions::
* PowerPC Atomic Memory Operation Functions::
* PowerPC Matrix-Multiply Assist Built-in Functions::
* PRU Built-in Functions::
* RISC-V Built-in Functions::
* RISC-V Vector Intrinsics::
* CORE-V Built-in Functions::
* RX Built-in Functions::
* S/390 System z Built-in Functions::
* SH Built-in Functions::
* SPARC VIS Built-in Functions::
* TI C6X Built-in Functions::
* x86 Built-in Functions::
* x86 transactional memory intrinsics::
* x86 control-flow protection intrinsics::
@end menu
-->

- [7.13.1. Funciones integradas de AArch64](#7131-funciones-integradas-de-aarch64)
- [7.13.2. Funciones integradas de Alpha](#7132-funciones-integradas-de-alpha)
- [7.13.3. Funciones integradas de ARC](#7133-funciones-integradas-de-arc)
- [7.13.4. Funciones integradas SIMD de ARC](#7134-funciones-integradas-simd-de-arc)
- [7.13.5. Extensiones del lenguaje C de Arm (ACLE)](#7135-extensiones-del-lenguaje-c-de-arm-acle)
- [7.13.6. Intrínsecas de estado y control de coma flotante de ARM](#7136-intrínsecas-de-estado-y-control-de-coma-flotante-de-arm)
- [7.13.7. Extensiones de seguridad de ARMv8-M](#7137-extensiones-de-seguridad-de-armv8-m)
- [7.13.8. Funciones integradas de AVR](#7138-funciones-integradas-de-avr)
- [7.13.9. Funciones integradas de Blackfin](#7139-funciones-integradas-de-blackfin)
- [7.13.10. Funciones integradas de BPF](#71310-funciones-integradas-de-bpf)
- [7.13.11. Funciones integradas de FR-V](#71311-funciones-integradas-de-fr-v)
- [7.13.12. Funciones integradas básicas de LoongArch](#71312-funciones-integradas-básicas-de-loongarch)
- [7.13.13. Intrínsecas vectoriales SX de LoongArch](#71313-intrínsecas-vectoriales-sx-de-loongarch)
- [7.13.14. Intrínsecas vectoriales ASX de LoongArch](#71314-intrínsecas-vectoriales-asx-de-loongarch)
- [7.13.15. Funciones integradas DSP de MIPS](#71315-funciones-integradas-dsp-de-mips)
- [7.13.16. Compatibilidad con pares de precisión simple en MIPS](#71316-compatibilidad-con-pares-de-precisión-simple-en-mips)
- [7.13.17. Funciones integradas de MIPS Loongson](#71317-funciones-integradas-de-mips-loongson)
- [7.13.18. Compatibilidad con la arquitectura SIMD de MIPS (MSA)](#71318-compatibilidad-con-la-arquitectura-simd-de-mips-msa)
- [7.13.19. Otras funciones integradas de MIPS](#71319-otras-funciones-integradas-de-mips)
- [7.13.20. Funciones integradas de MSP430](#71320-funciones-integradas-de-msp430)
- [7.13.21. Funciones integradas de NDS32](#71321-funciones-integradas-de-nds32)
- [7.13.22. Funciones integradas de Nvidia PTX](#71322-funciones-integradas-de-nvidia-ptx)
- [7.13.23. Funciones integradas básicas de PowerPC](#71323-funciones-integradas-básicas-de-powerpc)
- [7.13.24. Funciones integradas AltiVec/VSX de PowerPC](#71324-funciones-integradas-altivecvsx-de-powerpc)
- [7.13.25. Funciones integradas de memoria transaccional por hardware de PowerPC](#71325-funciones-integradas-de-memoria-transaccional-por-hardware-de-powerpc)
- [7.13.26. Funciones de operaciones atómicas sobre memoria de PowerPC](#71326-funciones-de-operaciones-atómicas-sobre-memoria-de-powerpc)
- [7.13.27. Funciones integradas de asistencia a la multiplicación de matrices de PowerPC](#71327-funciones-integradas-de-asistencia-a-la-multiplicación-de-matrices-de-powerpc)
- [7.13.28. Funciones integradas de PRU](#71328-funciones-integradas-de-pru)
- [7.13.29. Funciones integradas de RISC-V](#71329-funciones-integradas-de-risc-v)
- [7.13.30. Intrínsecas vectoriales de RISC-V](#71330-intrínsecas-vectoriales-de-risc-v)
- [7.13.31. Funciones integradas de CORE-V](#71331-funciones-integradas-de-core-v)
- [7.13.32. Funciones integradas de RX](#71332-funciones-integradas-de-rx)
- [7.13.33. Funciones integradas de S/390 System z](#71333-funciones-integradas-de-s390-system-z)
- [7.13.34. Funciones integradas de SH](#71334-funciones-integradas-de-sh)
- [7.13.35. Funciones integradas SPARC VIS](#71335-funciones-integradas-sparc-vis)
- [7.13.36. Funciones integradas de TI C6X](#71336-funciones-integradas-de-ti-c6x)
- [7.13.37. Funciones integradas de x86](#71337-funciones-integradas-de-x86)
- [7.13.38. Intrínsecas de memoria transaccional de x86](#71338-intrínsecas-de-memoria-transaccional-de-x86)
- [7.13.39. Intrínsecas de protección del flujo de control de x86](#71339-intrínsecas-de-protección-del-flujo-de-control-de-x86)

<!-- @node AArch64 Built-in Functions -->

<!-- @subsection AArch64 Built-in Functions -->

### 7.13.1. Funciones integradas de AArch64

Estas funciones integradas están disponibles para la familia de procesadores AArch64.

```c
unsigned int __builtin_aarch64_get_fpcr ();
void __builtin_aarch64_set_fpcr (unsigned int);
unsigned int __builtin_aarch64_get_fpsr ();
void __builtin_aarch64_set_fpsr (unsigned int);

unsigned long long __builtin_aarch64_get_fpcr64 ();
void __builtin_aarch64_set_fpcr64 (unsigned long long);
unsigned long long __builtin_aarch64_get_fpsr64 ();
void __builtin_aarch64_set_fpsr64 (unsigned long long);
```

<!-- @node Alpha Built-in Functions -->

<!-- @subsection Alpha Built-in Functions -->

### 7.13.2. Funciones integradas de Alpha

Estas funciones integradas están disponibles para la familia Alpha según las opciones de la línea de órdenes.

Las funciones siguientes están siempre disponibles. Cada una genera la instrucción de máquina que figura en su nombre.

```c
long __builtin_alpha_implver (void);
long __builtin_alpha_rpcc (void);
long __builtin_alpha_amask (long);
long __builtin_alpha_cmpbge (long, long);
long __builtin_alpha_extbl (long, long);
long __builtin_alpha_extwl (long, long);
long __builtin_alpha_extll (long, long);
long __builtin_alpha_extql (long, long);
long __builtin_alpha_extwh (long, long);
long __builtin_alpha_extlh (long, long);
long __builtin_alpha_extqh (long, long);
long __builtin_alpha_insbl (long, long);
long __builtin_alpha_inswl (long, long);
long __builtin_alpha_insll (long, long);
long __builtin_alpha_insql (long, long);
long __builtin_alpha_inswh (long, long);
long __builtin_alpha_inslh (long, long);
long __builtin_alpha_insqh (long, long);
long __builtin_alpha_mskbl (long, long);
long __builtin_alpha_mskwl (long, long);
long __builtin_alpha_mskll (long, long);
long __builtin_alpha_mskql (long, long);
long __builtin_alpha_mskwh (long, long);
long __builtin_alpha_msklh (long, long);
long __builtin_alpha_mskqh (long, long);
long __builtin_alpha_umulh (long, long);
long __builtin_alpha_zap (long, long);
long __builtin_alpha_zapnot (long, long);
```

Las siguientes están disponibles con `-mmax` o con `-mcpu=cpu` si `cpu` es `pca56` o posterior. Cada una genera la instrucción de máquina que figura en su nombre.

```c
long __builtin_alpha_pklb (long);
long __builtin_alpha_pkwb (long);
long __builtin_alpha_unpkbl (long);
long __builtin_alpha_unpkbw (long);
long __builtin_alpha_minub8 (long, long);
long __builtin_alpha_minsb8 (long, long);
long __builtin_alpha_minuw4 (long, long);
long __builtin_alpha_minsw4 (long, long);
long __builtin_alpha_maxub8 (long, long);
long __builtin_alpha_maxsb8 (long, long);
long __builtin_alpha_maxuw4 (long, long);
long __builtin_alpha_maxsw4 (long, long);
long __builtin_alpha_perr (long, long);
```

Las siguientes están disponibles con `-mcix` o con `-mcpu=cpu` si `cpu` es `ev67` o posterior. Cada una genera la instrucción de máquina que figura en su nombre.

```c
long __builtin_alpha_cttz (long);
long __builtin_alpha_ctlz (long);
long __builtin_alpha_ctpop (long);
```

Las siguientes están disponibles en sistemas que usan el PALcode de OSF/1. Normalmente invocan las llamadas PAL `rduniq` y `wruniq`, pero con `-mtls-kernel` invocan `rdval` y `wrval`.

```c
void *__builtin_thread_pointer (void);
void __builtin_set_thread_pointer (void *);
```

<!-- @node ARC Built-in Functions -->

<!-- @subsection ARC Built-in Functions -->

### 7.13.3. Funciones integradas de ARC

GCC proporciona las siguientes funciones integradas para objetivos ARC. Generan las instrucciones de ensamblador correspondientes. En los ejemplos, el código generado suele requerir que un operando o el resultado esté en un registro. Si hace falta, GCC genera código adicional para garantizarlo, aunque por brevedad no se indica en cada caso.

**Nota:** usar una función integrada para generar una instrucción que no admite el objetivo puede causar problemas. Actualmente no se garantiza que GCC detecte ese uso incorrecto, y se puede producir un error interno del compilador.

<!-- @defbuiltin{int __builtin_arc_aligned (void *@var{val}, int @var{alignval})} -->

**`int __builtin_arc_aligned (void *val, int alignval)`**

Devuelve 1 si se sabe que `val` está alineado al límite de `alignval` bytes, o 0 en caso contrario. No equivale a:

```c
__alignof__(*(char *)val) >= alignval
```

porque `__alignof__` solo considera el tipo de la expresión que desreferencia el puntero. En cambio, `__builtin_arc_align` usa información de alineación tanto del puntero como del tipo apuntado. La información disponible depende del nivel de optimización.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_brk (void)} -->

**`void __builtin_arc_brk (void)`**

Genera:

```asm
brk
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_arc_core_read (unsigned int @var{regno})} -->

**`unsigned int __builtin_arc_core_read (unsigned int regno)`**

El operando es el número del registro que se quiere leer. Genera:

```asm
mov  dest, rregno
```

El valor en `dest` es el resultado que devuelve la función integrada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_core_write (unsigned int @var{regno}, unsigned int @var{val})} -->

**`void __builtin_arc_core_write (unsigned int regno, unsigned int val)`**

El primer operando es el número del registro que se quiere escribir; el segundo, una constante en tiempo de compilación que se escribe en ese registro. Genera:

```asm
mov  rregno, val
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_arc_divaw (int @var{a}, int @var{b})} -->

**`int __builtin_arc_divaw (int a, int b)`**

Solo está disponible con `-mcpu=ARC700` o `-meA`. Genera:

```asm
divaw  dest, a, b
```

El valor en `dest` es el resultado que devuelve la función integrada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_flag (unsigned int @var{a})} -->

**`void __builtin_arc_flag (unsigned int a)`**

Genera:

```asm
flag  a
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_arc_lr (unsigned int @var{auxr})} -->

**`unsigned int __builtin_arc_lr (unsigned int auxr)`**

El operando `auxv` es la dirección de un registro auxiliar y debe ser una constante en tiempo de compilación. Genera:

```asm
lr  dest, [auxr]
```

El valor en `dest` es el resultado que devuelve la función integrada.

<!-- @enddefbuiltin -->

<!-- Bloque 0287, extend.texi 18777–19080 -->

<a id="bloque-0287"></a>

<!-- @defbuiltin{void __builtin_arc_mul64 (int @var{a}, int @var{b})} -->

**`void __builtin_arc_mul64 (int a, int b)`**

Solo está disponible con `-mmul64`. Genera:

```asm
mul64  a, b
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_mulu64 (unsigned int @var{a}, unsigned int @var{b})} -->

**`void __builtin_arc_mulu64 (unsigned int a, unsigned int b)`**

Solo está disponible con `-mmul64`. Genera:

```asm
mulu64  a, b
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_nop (void)} -->

**`void __builtin_arc_nop (void)`**

Genera:

```asm
nop
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_arc_norm (int @var{src})} -->

**`int __builtin_arc_norm (int src)`**

Solo es válida si `norm` está disponible mediante `-mnorm` o por defecto con `-mcpu=ARC700`. Genera:

```asm
norm  dest, src
```

El valor en `dest` es el resultado que devuelve la función integrada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{short int} __builtin_arc_normw (short int @var{src})} -->

**`short int __builtin_arc_normw (short int src)`**

Solo es válida si `normw` está disponible mediante `-mnorm` o por defecto con `-mcpu=ARC700`. Genera:

```asm
normw  dest, src
```

El valor en `dest` es el resultado que devuelve la función integrada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_rtie (void)} -->

**`void __builtin_arc_rtie (void)`**

Genera:

```asm
rtie
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_sleep (int @var{a}} -->

**`void __builtin_arc_sleep (int a`**

Genera:

```asm
sleep  a
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_sr (unsigned int @var{val}, unsigned int @var{auxr})} -->

**`void __builtin_arc_sr (unsigned int val, unsigned int auxr)`**

El primer argumento, `val`, es una constante en tiempo de compilación que se escribe en el registro; el segundo, `auxr`, es la dirección de un registro auxiliar. Genera:

```asm
sr  val, [auxr]
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{int __builtin_arc_swap (int @var{src})} -->

**`int __builtin_arc_swap (int src)`**

Solo es válida con `-mswap`. Genera:

```asm
swap  dest, src
```

El valor en `dest` es el resultado que devuelve la función integrada.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_swi (void)} -->

**`void __builtin_arc_swi (void)`**

Genera:

```asm
swi
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_sync (void)} -->

**`void __builtin_arc_sync (void)`**

Solo está disponible con `-mcpu=ARC700`. Genera:

```asm
sync
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_trap_s (unsigned int @var{c})} -->

**`void __builtin_arc_trap_s (unsigned int c)`**

Solo está disponible con `-mcpu=ARC700`. Genera:

```asm
trap_s  c
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_arc_unimp_s (void)} -->

**`void __builtin_arc_unimp_s (void)`**

Solo está disponible con `-mcpu=ARC700`. Genera:

```asm
unimp_s
```

<!-- @enddefbuiltin -->

Las instrucciones que generan las siguientes funciones no son candidatas a la planificación. El compilador no las reordena durante esa fase, por lo que cabe esperar que aparezcan donde se sitúan en el código C:

```c
__builtin_arc_brk()
__builtin_arc_core_read()
__builtin_arc_core_write()
__builtin_arc_flag()
__builtin_arc_lr()
__builtin_arc_sleep()
__builtin_arc_sr()
__builtin_arc_swi()
```

Las siguientes funciones integradas están disponibles para la familia ARCv2.

```c
int __builtin_arc_clri ();
void __builtin_arc_kflag (unsigned);
void __builtin_arc_seti (int);
```

Las siguientes funciones integradas están disponibles para la familia ARCv2 y usan `-mnorm`.

```c
int __builtin_arc_ffs (int);
int __builtin_arc_fls (int);
```

<!-- @node ARC SIMD Built-in Functions -->

<!-- @subsection ARC SIMD Built-in Functions -->

### 7.13.4. Funciones integradas SIMD de ARC

Estas funciones integradas SIMD generan instrucciones vectoriales. El apartado describe las que están disponibles y cómo se usan. Con `-msimd`, el compilador proporciona tipos vectoriales de 128 bits que se pueden especificar mediante `vector_size`. Al incluir la cabecera `arc-simd.h` se pueden usar los tipos predefinidos siguientes:

```c
typedef int __v4si   __attribute__((vector_size(16)));
typedef short __v8hi __attribute__((vector_size(16)));
```

Con estos tipos se pueden definir variables de 128 bits. Las funciones listadas en el siguiente apartado operan sobre esas variables para generar operaciones vectoriales.

Para cada función `__builtin_arc_someinsn`, la cabecera `arc-simd.h` proporciona una macro equivalente `_someinsn` para facilitar su uso y mejorar la legibilidad. También proporciona estas macros de control de DMA:

```c
#define _setup_dma_in_channel_reg _vdiwr
#define _setup_dma_out_channel_reg _vdowr
```

A continuación se enumeran todas las funciones integradas SIMD de ARC, agrupadas por firma.

Las siguientes aceptan dos argumentos `__v8hi` y devuelven un resultado `__v8hi`:

```c
__v8hi __builtin_arc_vaddaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vaddw (__v8hi, __v8hi);
__v8hi __builtin_arc_vand (__v8hi, __v8hi);
__v8hi __builtin_arc_vandaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vavb (__v8hi, __v8hi);
__v8hi __builtin_arc_vavrb (__v8hi, __v8hi);
__v8hi __builtin_arc_vbic (__v8hi, __v8hi);
__v8hi __builtin_arc_vbicaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vdifaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vdifw (__v8hi, __v8hi);
__v8hi __builtin_arc_veqw (__v8hi, __v8hi);
__v8hi __builtin_arc_vh264f (__v8hi, __v8hi);
__v8hi __builtin_arc_vh264ft (__v8hi, __v8hi);
__v8hi __builtin_arc_vh264fw (__v8hi, __v8hi);
__v8hi __builtin_arc_vlew (__v8hi, __v8hi);
__v8hi __builtin_arc_vltw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmaxaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmaxw (__v8hi, __v8hi);
__v8hi __builtin_arc_vminaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vminw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr1aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr1w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr2aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr2w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr3aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr3w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr4aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr4w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr5aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr5w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr6aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr6w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr7aw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmr7w (__v8hi, __v8hi);
__v8hi __builtin_arc_vmrb (__v8hi, __v8hi);
__v8hi __builtin_arc_vmulaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmulfaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmulfw (__v8hi, __v8hi);
__v8hi __builtin_arc_vmulw (__v8hi, __v8hi);
__v8hi __builtin_arc_vnew (__v8hi, __v8hi);
__v8hi __builtin_arc_vor (__v8hi, __v8hi);
__v8hi __builtin_arc_vsubaw (__v8hi, __v8hi);
__v8hi __builtin_arc_vsubw (__v8hi, __v8hi);
__v8hi __builtin_arc_vsummw (__v8hi, __v8hi);
__v8hi __builtin_arc_vvc1f (__v8hi, __v8hi);
__v8hi __builtin_arc_vvc1ft (__v8hi, __v8hi);
__v8hi __builtin_arc_vxor (__v8hi, __v8hi);
__v8hi __builtin_arc_vxoraw (__v8hi, __v8hi);
```

Las siguientes aceptan un argumento `__v8hi` y uno `int` y devuelven un resultado `__v8hi`:

```c
__v8hi __builtin_arc_vbaddw (__v8hi, int);
__v8hi __builtin_arc_vbmaxw (__v8hi, int);
__v8hi __builtin_arc_vbminw (__v8hi, int);
__v8hi __builtin_arc_vbmulaw (__v8hi, int);
__v8hi __builtin_arc_vbmulfw (__v8hi, int);
__v8hi __builtin_arc_vbmulw (__v8hi, int);
__v8hi __builtin_arc_vbrsubw (__v8hi, int);
__v8hi __builtin_arc_vbsubw (__v8hi, int);
```

Las siguientes aceptan un argumento `__v8hi` y uno `int` que debe ser una constante de 3 bits en tiempo de compilación e indicar un registro de I0 a I7. Devuelven un resultado `__v8hi`.

```c
__v8hi __builtin_arc_vasrw (__v8hi, const int);
__v8hi __builtin_arc_vsr8 (__v8hi, const int);
__v8hi __builtin_arc_vsr8aw (__v8hi, const int);
```

Las siguientes aceptan un argumento `__v8hi` y uno `int` que debe ser una constante de 6 bits en tiempo de compilación. Devuelven un resultado `__v8hi`.

```c
__v8hi __builtin_arc_vasrpwbi (__v8hi, const int);
__v8hi __builtin_arc_vasrrpwbi (__v8hi, const int);
__v8hi __builtin_arc_vasrrwi (__v8hi, const int);
__v8hi __builtin_arc_vasrsrwi (__v8hi, const int);
__v8hi __builtin_arc_vasrwi (__v8hi, const int);
__v8hi __builtin_arc_vsr8awi (__v8hi, const int);
__v8hi __builtin_arc_vsr8i (__v8hi, const int);
```

Las siguientes aceptan un argumento `__v8hi` y uno `int` que debe ser una constante de 8 bits en tiempo de compilación. Devuelven un resultado `__v8hi`.

```c
__v8hi __builtin_arc_vd6tapf (__v8hi, const int);
__v8hi __builtin_arc_vmvaw (__v8hi, const int);
__v8hi __builtin_arc_vmvw (__v8hi, const int);
__v8hi __builtin_arc_vmvzw (__v8hi, const int);
```

Las siguientes aceptan dos argumentos `int`, el segundo de los cuales debe ser una constante de 8 bits en tiempo de compilación. Devuelven un resultado `__v8hi`:

```c
__v8hi __builtin_arc_vmovaw (int, const int);
__v8hi __builtin_arc_vmovw (int, const int);
__v8hi __builtin_arc_vmovzw (int, const int);
```

Las siguientes aceptan un único argumento `__v8hi` y devuelven un resultado `__v8hi`:

```c
__v8hi __builtin_arc_vabsaw (__v8hi);
__v8hi __builtin_arc_vabsw (__v8hi);
__v8hi __builtin_arc_vaddsuw (__v8hi);
__v8hi __builtin_arc_vexch1 (__v8hi);
__v8hi __builtin_arc_vexch2 (__v8hi);
__v8hi __builtin_arc_vexch4 (__v8hi);
__v8hi __builtin_arc_vsignw (__v8hi);
__v8hi __builtin_arc_vupbaw (__v8hi);
__v8hi __builtin_arc_vupbw (__v8hi);
__v8hi __builtin_arc_vupsbaw (__v8hi);
__v8hi __builtin_arc_vupsbw (__v8hi);
```

Las siguientes aceptan dos argumentos `int` y no devuelven ningún valor:

```c
void __builtin_arc_vdirun (int, int);
void __builtin_arc_vdorun (int, int);
```

Las siguientes aceptan dos argumentos `int` y no devuelven ningún valor. El primero debe ser una constante de 3 bits en tiempo de compilación que indique uno de los canales de configuración DMA de DR0 a DR7:

```c
void __builtin_arc_vdiwr (const int, int);
void __builtin_arc_vdowr (const int, int);
```

<!-- Bloque 0288, extend.texi 19081–19336 -->

<a id="bloque-0288"></a>

Las siguientes aceptan un argumento `int` y no devuelven ningún valor:

```c
void __builtin_arc_vendrec (int);
void __builtin_arc_vrec (int);
void __builtin_arc_vrecrun (int);
void __builtin_arc_vrun (int);
```

Las siguientes aceptan un argumento `__v8hi` y dos `int` y devuelven un resultado `__v8hi`. El segundo debe ser una constante de 3 bits en tiempo de compilación que indique un registro de I0 a I7, y el tercero, una constante de 8 bits en tiempo de compilación.

**Nota:** aunque las instrucciones de hardware equivalentes no toman un registro SIMD como operando, estas funciones sobrescriben los bits pertinentes del registro `__v8hi` del primer argumento con el valor cargado desde la posición `[Ib, u8]` de la SDM.

```c
__v8hi __builtin_arc_vld32 (__v8hi, const int, const int);
__v8hi __builtin_arc_vld32wh (__v8hi, const int, const int);
__v8hi __builtin_arc_vld32wl (__v8hi, const int, const int);
__v8hi __builtin_arc_vld64 (__v8hi, const int, const int);
```

Las siguientes aceptan dos argumentos `int` y devuelven un resultado `__v8hi`. El primero debe ser una constante de 3 bits en tiempo de compilación que indique un registro de I0 a I7, y el segundo, una constante de 8 bits en tiempo de compilación.

```c
__v8hi __builtin_arc_vld128 (const int, const int);
__v8hi __builtin_arc_vld64w (const int, const int);
```

Las siguientes aceptan un argumento `__v8hi` y dos `int` y no devuelven ningún valor. El segundo debe ser una constante de 3 bits en tiempo de compilación que indique un registro de I0 a I7, y el tercero, una constante de 8 bits en tiempo de compilación.

```c
void __builtin_arc_vst128 (__v8hi, const int, const int);
void __builtin_arc_vst64 (__v8hi, const int, const int);
```

Las siguientes aceptan un argumento `__v8hi` y tres `int` y no devuelven ningún valor. El segundo debe ser una constante de 3 bits en tiempo de compilación que identifique el subregistro de 16 bits que se quiere almacenar; el tercero, una constante de 3 bits que indique un registro de I0 a I7; y el cuarto, una constante de 8 bits. Todos deben conocerse al compilar.

```c
void __builtin_arc_vst16_n (__v8hi, const int, const int, const int);
void __builtin_arc_vst32_n (__v8hi, const int, const int, const int);
```

Las siguientes funciones integradas están disponibles en sistemas que usan `-mmpy-option=6` o superior.

```c
__v2hi __builtin_arc_dmach (__v2hi, __v2hi);
__v2hi __builtin_arc_dmachu (__v2hi, __v2hi);
__v2hi __builtin_arc_dmpyh (__v2hi, __v2hi);
__v2hi __builtin_arc_dmpyhu (__v2hi, __v2hi);
__v2hi __builtin_arc_vaddsub2h (__v2hi, __v2hi);
__v2hi __builtin_arc_vsubadd2h (__v2hi, __v2hi);
```

Las siguientes funciones integradas están disponibles en sistemas que usan `-mmpy-option=7` o superior.

```c
__v2si __builtin_arc_vmac2h (__v2hi, __v2hi);
__v2si __builtin_arc_vmac2hu (__v2hi, __v2hi);
__v2si __builtin_arc_vmpy2h (__v2hi, __v2hi);
__v2si __builtin_arc_vmpy2hu (__v2hi, __v2hi);
```

Las siguientes funciones integradas están disponibles en sistemas que usan `-mmpy-option=8` o superior.

```c
long long __builtin_arc_qmach (__v4hi, __v4hi);
long long __builtin_arc_qmachu (__v4hi, __v4hi);
long long __builtin_arc_qmpyh (__v4hi, __v4hi);
long long __builtin_arc_qmpyhu (__v4hi, __v4hi);
long long __builtin_arc_dmacwh (__v2si, __v2hi);
long long __builtin_arc_dmacwhu (__v2si, __v2hi);
_v2si __builtin_arc_vaddsub (__v2si, __v2si);
_v2si __builtin_arc_vsubadd (__v2si, __v2si);
_v4hi __builtin_arc_vaddsub4h (__v4hi, __v4hi);
_v4hi __builtin_arc_vsubadd4h (__v4hi, __v4hi);
```

<!-- @node Arm C Language Extensions (ACLE) -->

<!-- @subsection Arm C Language Extensions (ACLE) -->

### 7.13.5. Extensiones del lenguaje C de Arm (ACLE)

GCC implementa extensiones para C y C++ descritas en la [especificación Arm C Language Extensions (ACLE)](https://arm-software.github.io/acle/main/).

Como parte de ACLE, GCC implementa las extensiones vectoriales descritas en la especificación. La [lista completa de funciones intrínsecas de las extensiones vectoriales de Arm](https://arm-software.github.io/acle/main/) está en la propia especificación. Las funciones están disponibles al habilitar la extensión correspondiente.

No se admiten todos los aspectos de ACLE. Las macros `__ARM_FEATURE_X` indican si se admite cada característica.

Véanse las opciones de [ARM](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/ARM-Options.html) y [AArch64](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/AArch64-Options.html) para conocer la disponibilidad de extensiones.

<!-- @node ARM Floating Point Status and Control Intrinsics -->

<!-- @subsection ARM Floating Point Status and Control Intrinsics -->

### 7.13.6. Intrínsecas de estado y control de coma flotante de ARM

Estas funciones integradas están disponibles para la familia de procesadores ARM con unidad de coma flotante.

```c
unsigned int __builtin_arm_get_fpscr ();
void __builtin_arm_set_fpscr (unsigned int);
```

<!-- @node ARM ARMv8-M Security Extensions -->

<!-- @subsection ARM ARMv8-M Security Extensions -->

### 7.13.7. Extensiones de seguridad de ARMv8-M

GCC implementa las extensiones de seguridad ARMv8-M descritas en la [especificación de requisitos para herramientas de desarrollo de Arm](https://developer.arm.com/documentation/ecm0359818/latest/).

Dentro de esas extensiones, GCC implementa dos atributos nuevos de función: `cmse_nonsecure_entry` y `cmse_nonsecure_call`.

GCC implementa las intrínsecas siguientes como parte de las extensiones de seguridad. Aquí `FPTR` representa cualquier tipo puntero a función.

```c
cmse_address_info_t cmse_TT (void *);
cmse_address_info_t cmse_TT_fptr (FPTR);
cmse_address_info_t cmse_TTT (void *);
cmse_address_info_t cmse_TTT_fptr (FPTR);
cmse_address_info_t cmse_TTA (void *);
cmse_address_info_t cmse_TTA_fptr (FPTR);
cmse_address_info_t cmse_TTAT (void *);
cmse_address_info_t cmse_TTAT_fptr (FPTR);
void * cmse_check_address_range (void *, size_t, int);
typeof(p) cmse_nsfptr_create (FPTR p);
intptr_t cmse_is_nsfptr (FPTR);
int cmse_nonsecure_caller (void);
```

<!-- @node AVR Built-in Functions -->

<!-- @subsection AVR Built-in Functions -->

### 7.13.8. Funciones integradas de AVR

Para cada función integrada de AVR se define una macro integrada del mismo nombre en mayúsculas. Así se puede comprobar si está implementada. Por ejemplo, si `__builtin_avr_nop` está disponible, `__BUILTIN_AVR_NOP` se define como `1`; si no, queda sin definir.

<!-- @defbuiltin{void __builtin_avr_nop (void)} -->

**`void __builtin_avr_nop (void)`**

<!-- @defbuiltinx{void __builtin_avr_sei (void)} -->

**`void __builtin_avr_sei (void)`**

<!-- @defbuiltinx{void __builtin_avr_cli (void)} -->

**`void __builtin_avr_cli (void)`**

<!-- @defbuiltinx{void __builtin_avr_sleep (void)} -->

**`void __builtin_avr_sleep (void)`**

<!-- @defbuiltinx{void __builtin_avr_wdr (void)} -->

**`void __builtin_avr_wdr (void)`**

<!-- @defbuiltinx{uint8_t __builtin_avr_swap (uint8_t)} -->

**`uint8_t __builtin_avr_swap (uint8_t)`**

<!-- @defbuiltinx{uint16_t __builtin_avr_fmul (uint8_t, uint8_t)} -->

**`uint16_t __builtin_avr_fmul (uint8_t, uint8_t)`**

<!-- @defbuiltinx{int16_t __builtin_avr_fmuls (int8_t, int8_t)} -->

**`int16_t __builtin_avr_fmuls (int8_t, int8_t)`**

<!-- @defbuiltinx{int16_t __builtin_avr_fmulsu (int8_t, uint8_t)} -->

**`int16_t __builtin_avr_fmulsu (int8_t, uint8_t)`**

Las funciones se corresponden con las instrucciones de máquina `nop`, `sei`, `cli`, `sleep`, `wdr`, `swap`, `fmul`, `fmuls` y `fmulsu`, respectivamente. Si no hay multiplicador por hardware, las tres funciones `fmul*` se implementan con llamadas de biblioteca.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_avr_delay_cycles (uint32_t @var{ticks})} -->

**`void __builtin_avr_delay_cycles (uint32_t ticks)`**

Retrasa la ejecución `ticks` ciclos. No tiene en cuenta las interrupciones, que pueden alargar el retraso. `ticks` debe ser una constante entera en tiempo de compilación; no se admite un número variable de ciclos.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint8_t __builtin_avr_insert_bits (uint32_t @var{map}, uint8_t @var{bits}, uint8_t @var{val})} -->

**`uint8_t __builtin_avr_insert_bits (uint32_t map, uint8_t bits, uint8_t val)`**

Inserta bits de `bits` en `val` y devuelve el resultado. Los grupos de cuatro bits de `map` indican cómo se hace la inserción. Sea `X` el enésimo grupo de cuatro bits de `map`:

1. Si `X` es `0xf`, el enésimo bit de `val` se devuelve sin cambios.

2. Si `X` está entre 0 y 7, el enésimo bit del resultado se toma del bit `X` de `bits`.

3. Si `X` está entre 8 y `0xe`, el enésimo bit del resultado queda indefinido.

<!-- @noindent -->

Un uso habitual es ajustar valores de entrada y salida a disposiciones no contiguas de los bits de un puerto. Ejemplos:

```c
// same as val, bits is unused
__builtin_avr_insert_bits (0xffffffff, bits, val);
```

```c
// same as bits, val is unused
__builtin_avr_insert_bits (0x76543210, bits, val);
```

```c
// same as rotating bits by 4
__builtin_avr_insert_bits (0x32107654, bits, 0);
```

```c
// high nibble of result is the high nibble of val
// low nibble of result is the low nibble of bits
__builtin_avr_insert_bits (0xffff3210, bits, val);
```

```c
// reverse the bit order of bits
__builtin_avr_insert_bits (0x01234567, bits, 0);
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{uint8_t __builtin_avr_mask1 (uint8_t @var{mask}, uint8_t @var{offs})} -->

**`uint8_t __builtin_avr_mask1 (uint8_t mask, uint8_t offs)`**

Rota la constante de 8 bits `mask` un desplazamiento de `offs` posiciones, donde `mask` pertenece al conjunto `{0x01, 0xfe, 0x7f, 0x80}`. Puede sustituir expresiones de 8 bits como `1 << offs` cuando sean demasiado costosas y se sepa que `offs` está entre 0 y 7.

```c
__builtin_avr_mask1 (1, offs)      // same like  1 << offs
__builtin_avr_mask1 (~1, offs)     // same like  ~(1 << offs)
__builtin_avr_mask1 (0x80, offs)   // same like  0x80 >> offs
__builtin_avr_mask1 (~0x80, offs)  // same like  ~(0x80 >> offs)
```

Las versiones escritas directamente en C tardan al menos `5 + 4 * offs` ciclos y usan 5 instrucciones. La función integrada usa 7 ciclos e instrucciones, u 8 en el caso `mask = 0x7f`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{void __builtin_avr_nops (uint16_t @var{count})} -->

**`void __builtin_avr_nops (uint16_t count)`**

Inserta `count` instrucciones `NOP`. La cantidad de instrucciones debe ser una constante entera en tiempo de compilación.

<!-- @enddefbuiltin -->

<!-- Bloque 0289, extend.texi 19337–19573 -->

<a id="bloque-0289"></a>

**Todas las funciones integradas siguientes solo están disponibles en GNU C.**

<!-- @defbuiltin{int8_t __builtin_avr_flash_segment (const __memx void*)} -->

**`int8_t __builtin_avr_flash_segment (const __memx void*)`**

Recibe una dirección de byte del [espacio de direcciones con nombre](06-extensiones-c.md) de 24 bits `__memx` y devuelve el número del segmento de memoria flash al que apunta, en bloques de 64 KiB. La numeración empieza en `0`. Si la dirección no apunta a memoria flash, devuelve `-1`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{size_t __builtin_avr_strlen_flash (const __flash char*)} -->

**`size_t __builtin_avr_strlen_flash (const __flash char*)`**

<!-- @defbuiltinx{size_t __builtin_avr_strlen_flashx (const __flashx char*)} -->

**`size_t __builtin_avr_strlen_flashx (const __flashx char*)`**

<!-- @defbuiltinx{size_t __builtin_avr_strlen_memx (const __memx char*)} -->

**`size_t __builtin_avr_strlen_memx (const __memx char*)`**

Devuelven la longitud de una cadena situada en los espacios de direcciones con nombre `__flash`, `__flashx` y `__memx`, respectivamente. Sirven, por ejemplo, para implementar `strlen_F` de la cabecera `avr/flash.h` de [AVR-LibC](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/).

<!-- @enddefbuiltin -->

<!-- @noindent -->

Hay muchas otras funciones integradas de AVR para implementar las funciones de punto fijo de «Embedded C», ISO/IEC TR 18037, apartado 7.18a.6. No hace falta usarlas directamente: utilícense las declaraciones de la cabecera `stdfix.h` con GNU C99:

```c
#include <stdfix.h>

// Re-interpret the bit representation of unsigned 16-bit
// integer uval as Q-format 0.16 value.
unsigned fract get_bits (uint_ur_t uval)
{
    return urbits (uval);
}
```

<!-- @node Blackfin Built-in Functions -->

<!-- @subsection Blackfin Built-in Functions -->

### 7.13.9. Funciones integradas de Blackfin

Actualmente hay dos funciones integradas específicas de Blackfin. Generan las instrucciones `CSYNC` y `SSYNC` sin usar ensamblador en línea, de modo que el compilador puede añadir automáticamente soluciones a erratas del hardware que las afecten. Se llaman:

```c
void __builtin_bfin_csync (void);
void __builtin_bfin_ssync (void);
```

<!-- @node BPF Built-in Functions -->

<!-- @subsection BPF Built-in Functions -->

### 7.13.10. Funciones integradas de BPF

Las siguientes funciones integradas están disponibles para objetivos eBPF.

<!-- @defbuiltin{{unsigned long long} __builtin_bpf_load_byte (unsigned long long @var{offset})} -->

**`unsigned long long __builtin_bpf_load_byte (unsigned long long offset)`**

Carga y devuelve un byte de los datos del paquete de la estructura `struct sk_buff` a la que apunta el registro `%r6`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned long long} __builtin_bpf_load_half (unsigned long long @var{offset})} -->

**`unsigned long long __builtin_bpf_load_half (unsigned long long offset)`**

Carga y devuelve 16 bits de los datos del paquete de la estructura `struct sk_buff` a la que apunta el registro `%r6`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned long long} __builtin_bpf_load_word (unsigned long long @var{offset})} -->

**`unsigned long long __builtin_bpf_load_word (unsigned long long offset)`**

Carga y devuelve 32 bits de los datos del paquete de la estructura `struct sk_buff` a la que apunta el registro `%r6`.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{@var{type} __builtin_preserve_access_index (@var{type} @var{expr})} -->

**`type __builtin_preserve_access_index (type expr)`**

Compatibilidad con BPF CO-RE (*Compile Once, Run Everywhere*). Pide a GCC que genere registros de reubicación CO-RE para los accesos a tipos agregados (`struct`, `union` y arrays) en `expr`. En lo demás es transparente: `expr` puede ser de cualquier tipo y se devuelve su valor. Si `-mco-re` no está activa, explícita o implícitamente, no tiene efecto.

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_preserve_field_info (@var{expr}, unsigned int @var{kind})} -->

**`unsigned int __builtin_preserve_field_info (expr, unsigned int kind)`**

Compatibilidad con BPF CO-RE. Extrae información para facilitar reubicaciones de estructuras o uniones. `expr` es un acceso a un campo de una estructura o unión. La información devuelta depende de `kind`. Si `-mco-re` está activa, se registra una reubicación CO-RE del tipo `kind` para el acceso de `expr`.

Se admiten los siguientes valores de `kind`:

<!-- @table @code -->

<!-- @item FIELD_BYTE_OFFSET = 0 -->

**`FIELD_BYTE_OFFSET = 0`**

Devuelve el desplazamiento del campo, en bytes, desde el comienzo de la estructura que lo contiene. En campos de bits, devuelve el desplazamiento en bytes de la palabra que los contiene.

<!-- @item FIELD_BYTE_SIZE = 1 -->

**`FIELD_BYTE_SIZE = 1`**

Devuelve el tamaño del campo en bytes. En campos de bits, devuelve el tamaño en bytes de la palabra que los contiene.

<!-- @item FIELD_EXISTENCE = 2 -->

**`FIELD_EXISTENCE = 2`**

Devuelve 1 si el campo existe y 0 si no. En tiempo de compilación siempre devuelve 1.

<!-- @item FIELD_SIGNEDNESS = 3 -->

**`FIELD_SIGNEDNESS = 3`**

Devuelve 1 si el campo tiene signo y 0 si no.

<!-- @item FIELD_LSHIFT_U64 = 4 -->

**`FIELD_LSHIFT_U64 = 4`**

<!-- @itemx FIELD_RSHIFT_U64 = 5 -->

**`FIELD_RSHIFT_U64 = 5`**

Devuelve el número de bits que hay que desplazar a la izquierda o a la derecha, respectivamente, para recuperar el valor original del campo tras leer `FIELD_BYTE_SIZE` bytes en un valor sin signo de 64 bits. Es útil sobre todo para leer campos de bits de estructuras que pueden cambiar entre versiones del kernel.

<!-- @end table -->

El valor devuelto es una constante conocida al compilar. Con un desplazamiento variable no se admiten `FIELD_BYTE_OFFSET`, `FIELD_LSHIFT_U64` ni `FIELD_RSHIFT_U64`. Con un tamaño variable no se admiten `FIELD_BYTE_SIZE`, `FIELD_LSHIFT_U64` ni `FIELD_RSHIFT_U64`.

Por ejemplo, `__builtin_preserve_field_info` permite extraer de forma fiable valores de campos de bits de una estructura que puede cambiar entre versiones del kernel:

```c
struct S
{
  short a;
  int x:7;
  int y:5;
};

int
read_y (struct S *arg)
{
  unsigned long long val;
  unsigned int offset
    = __builtin_preserve_field_info (arg->y, FIELD_BYTE_OFFSET);
  unsigned int size
    = __builtin_preserve_field_info (arg->y, FIELD_BYTE_SIZE);

  /* Read size bytes from arg + offset into val.  */
  bpf_probe_read (&val, size, arg + offset);

  val <<= __builtin_preserve_field_info (arg->y, FIELD_LSHIFT_U64);

  if (__builtin_preserve_field_info (arg->y, FIELD_SIGNEDNESS))
    val = ((long long) val
           >> __builtin_preserve_field_info (arg->y, FIELD_RSHIFT_U64));
  else
    val >>= __builtin_preserve_field_info (arg->y, FIELD_RSHIFT_U64);

  return val;
}
```

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_preserve_enum_value (@var{type}, @var{enum}, unsigned int @var{kind})} -->

**`unsigned int __builtin_preserve_enum_value (type, enum, unsigned int kind)`**

Compatibilidad con BPF CO-RE. Recopila información de enumeración y crea una reubicación CO-RE para `enum`, que debe ser de tipo `type`. `kind` indica la acción.

Se admiten los siguientes valores de `kind`:

<!-- @table @code -->

<!-- @item ENUM_VALUE_EXISTS = 0 -->

**`ENUM_VALUE_EXISTS = 0`**

Devuelve 1 si el valor de enumeración existe en el objetivo y 0 si no.

<!-- @item ENUM_VALUE = 1 -->

**`ENUM_VALUE = 1`**

Devuelve el valor de enumeración en el kernel objetivo.

<!-- @end table -->

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_btf_type_id (@var{type}, unsigned int @var{kind})} -->

**`unsigned int __builtin_btf_type_id (type, unsigned int kind)`**

Compatibilidad con BPF CO-RE. Obtiene el identificador de tipo BTF del `type` indicado. Según `kind`, devuelve el identificador de la información BTF local o el identificador de tipo BTF en el kernel objetivo.

Se admiten los siguientes valores de `kind`:

<!-- @table @code -->

<!-- @item BTF_TYPE_ID_LOCAL = 0 -->

**`BTF_TYPE_ID_LOCAL = 0`**

Devuelve el identificador de tipo BTF local. Siempre tiene éxito.

<!-- @item BTF_TYPE_ID_TARGET = 1 -->

**`BTF_TYPE_ID_TARGET = 1`**

Devuelve el identificador de tipo BTF del objetivo. Si `type` no existe allí, devuelve 0.

<!-- @end table -->

<!-- @enddefbuiltin -->

<!-- @defbuiltin{{unsigned int} __builtin_preserve_type_info (@var{type}, unsigned int @var{kind})} -->

**`unsigned int __builtin_preserve_type_info (type, unsigned int kind)`**

Compatibilidad con BPF CO-RE. Realiza comprobaciones de tipos con nombre (`struct`, `union`, `enum` y `typedef`). La comprobación depende de `kind`. Si `type` no existe en el kernel objetivo, siempre devuelve 0.

Se admiten los siguientes valores de `kind`:

<!-- @table @code -->

<!-- @item BTF_TYPE_EXISTS = 0 -->

**`BTF_TYPE_EXISTS = 0`**

Comprueba si `type` existe en el objetivo.

<!-- @item BTF_TYPE_MATCHES = 1 -->

**`BTF_TYPE_MATCHES = 1`**

Comprueba si `type` coincide con la definición local en el kernel objetivo.

<!-- @item BTF_TYPE_SIZE = 2 -->

**`BTF_TYPE_SIZE = 2`**

Devuelve el tamaño de `type` en el objetivo.

<!-- @end table -->

<!-- @enddefbuiltin -->

<!-- @node FR-V Built-in Functions -->

<!-- @subsection FR-V Built-in Functions -->

### 7.13.11. Funciones integradas de FR-V

GCC proporciona muchas funciones integradas específicas de FR-V. En general, están pensadas para ser compatibles con las del *FR-V Family, Softune C/C++ Compiler Manual (V6)*, de Fujitsu Semiconductor. Las excepciones son `__MDUNPACKH` y `__MBTOHE`: las versiones de GCC pasan los valores de 128 bits por puntero en vez de por valor.

La mayoría toma el nombre de una instrucción concreta de FR-V. Se dice que esas funciones se corresponden directamente con las instrucciones. Se resumen a continuación en tablas.

<!--
@menu
* Argument Types::
* Directly-mapped Integer Functions::
* Directly-mapped Media Functions::
* Raw read/write Functions::
* Other Built-in Functions::
@end menu
-->

<!-- Bloque 0290, extend.texi 19574–19811 -->

<a id="bloque-0290"></a>

<!-- @node Argument Types -->

<!-- @subsubsection Argument Types -->

#### Tipos de argumentos de FR-V

Los argumentos de las funciones integradas se dividen en tres grupos: números de registro, constantes en tiempo de compilación y valores en tiempo de ejecución. Para que la clasificación se vea de un vistazo, se usan estos pseudotipos en los argumentos y los resultados:

| Pseudotipo | Tipo real de C | ¿Constante? | Descripción |
| --- | --- | --- | --- |
| `uh` | `unsigned short` | No | media palabra sin signo |
| `uw1` | `unsigned int` | No | palabra sin signo |
| `sw1` | `int` | No | palabra con signo |
| `uw2` | `unsigned long long` | No | palabra doble sin signo |
| `sw2` | `long long` | No | palabra doble con signo |
| `const` | `int` | Sí | constante entera |
| `acc` | `int` | Sí | número de registro ACC |
| `iacc` | `int` | Sí | número de registro IACC |

GCC no define estos pseudotipos: son una notación de este manual.

Los argumentos `uh`, `uw1`, `sw1`, `uw2` y `sw2` se evalúan en tiempo de ejecución. Corresponden a operandos de registro en las instrucciones FR-V subyacentes.

Los argumentos `const` representan operandos inmediatos en esas instrucciones. Deben ser constantes en tiempo de compilación.

Los argumentos `acc` se evalúan en tiempo de compilación e indican el número de un registro acumulador. Por ejemplo, un `acc` de 2 selecciona ACC2.

Los argumentos `iacc` son similares, pero identifican un registro IACC. Véanse las [otras funciones integradas de FR-V](#otras-funciones-integradas-de-fr-v).

<!-- @node Directly-mapped Integer Functions -->

<!-- @subsubsection Directly-Mapped Integer Functions -->

#### Funciones enteras de correspondencia directa

Las funciones enumeradas a continuación se corresponden directamente con instrucciones de tipo I de FR-V.

| Prototipo de función | Ejemplo de uso | Salida en ensamblador |
| --- | --- | --- |
| `sw1 __ADDSS (sw1, sw1)` | `c = __ADDSS (a, b)` | `ADDSS a,b,c` |
| `sw1 __SCAN (sw1, sw1)` | `c = __SCAN (a, b)` | `SCAN a,b,c` |
| `sw1 __SCUTSS (sw1)` | `b = __SCUTSS (a)` | `SCUTSS a,b` |
| `sw1 __SLASS (sw1, sw1)` | `c = __SLASS (a, b)` | `SLASS a,b,c` |
| `void __SMASS (sw1, sw1)` | `__SMASS (a, b)` | `SMASS a,b` |
| `void __SMSSS (sw1, sw1)` | `__SMSSS (a, b)` | `SMSSS a,b` |
| `void __SMU (sw1, sw1)` | `__SMU (a, b)` | `SMU a,b` |
| `sw2 __SMUL (sw1, sw1)` | `c = __SMUL (a, b)` | `SMUL a,b,c` |
| `sw1 __SUBSS (sw1, sw1)` | `c = __SUBSS (a, b)` | `SUBSS a,b,c` |
| `uw2 __UMUL (uw1, uw1)` | `c = __UMUL (a, b)` | `UMUL a,b,c` |

<!-- @node Directly-mapped Media Functions -->

<!-- @subsubsection Directly-Mapped Media Functions -->

#### Funciones multimedia de correspondencia directa

Las funciones enumeradas a continuación se corresponden directamente con instrucciones de tipo M de FR-V.

| Prototipo de función | Ejemplo de uso | Salida en ensamblador |
| --- | --- | --- |
| `uw1 __MABSHS (sw1)` | `b = __MABSHS (a)` | `MABSHS a,b` |
| `void __MADDACCS (acc, acc)` | `__MADDACCS (b, a)` | `MADDACCS a,b` |
| `sw1 __MADDHSS (sw1, sw1)` | `c = __MADDHSS (a, b)` | `MADDHSS a,b,c` |
| `uw1 __MADDHUS (uw1, uw1)` | `c = __MADDHUS (a, b)` | `MADDHUS a,b,c` |
| `uw1 __MAND (uw1, uw1)` | `c = __MAND (a, b)` | `MAND a,b,c` |
| `void __MASACCS (acc, acc)` | `__MASACCS (b, a)` | `MASACCS a,b` |
| `uw1 __MAVEH (uw1, uw1)` | `c = __MAVEH (a, b)` | `MAVEH a,b,c` |
| `uw2 __MBTOH (uw1)` | `b = __MBTOH (a)` | `MBTOH a,b` |
| `void __MBTOHE (uw1 *, uw1)` | `__MBTOHE (&b, a)` | `MBTOHE a,b` |
| `void __MCLRACC (acc)` | `__MCLRACC (a)` | `MCLRACC a` |
| `void __MCLRACCA (void)` | `__MCLRACCA ()` | `MCLRACCA` |
| `uw1 __Mcop1 (uw1, uw1)` | `c = __Mcop1 (a, b)` | `Mcop1 a,b,c` |
| `uw1 __Mcop2 (uw1, uw1)` | `c = __Mcop2 (a, b)` | `Mcop2 a,b,c` |
| `uw1 __MCPLHI (uw2, const)` | `c = __MCPLHI (a, b)` | `MCPLHI a,#b,c` |
| `uw1 __MCPLI (uw2, const)` | `c = __MCPLI (a, b)` | `MCPLI a,#b,c` |
| `void __MCPXIS (acc, sw1, sw1)` | `__MCPXIS (c, a, b)` | `MCPXIS a,b,c` |
| `void __MCPXIU (acc, uw1, uw1)` | `__MCPXIU (c, a, b)` | `MCPXIU a,b,c` |
| `void __MCPXRS (acc, sw1, sw1)` | `__MCPXRS (c, a, b)` | `MCPXRS a,b,c` |
| `void __MCPXRU (acc, uw1, uw1)` | `__MCPXRU (c, a, b)` | `MCPXRU a,b,c` |
| `uw1 __MCUT (acc, uw1)` | `c = __MCUT (a, b)` | `MCUT a,b,c` |
| `uw1 __MCUTSS (acc, sw1)` | `c = __MCUTSS (a, b)` | `MCUTSS a,b,c` |
| `void __MDADDACCS (acc, acc)` | `__MDADDACCS (b, a)` | `MDADDACCS a,b` |
| `void __MDASACCS (acc, acc)` | `__MDASACCS (b, a)` | `MDASACCS a,b` |
| `uw2 __MDCUTSSI (acc, const)` | `c = __MDCUTSSI (a, b)` | `MDCUTSSI a,#b,c` |
| `uw2 __MDPACKH (uw2, uw2)` | `c = __MDPACKH (a, b)` | `MDPACKH a,b,c` |
| `uw2 __MDROTLI (uw2, const)` | `c = __MDROTLI (a, b)` | `MDROTLI a,#b,c` |
| `void __MDSUBACCS (acc, acc)` | `__MDSUBACCS (b, a)` | `MDSUBACCS a,b` |
| `void __MDUNPACKH (uw1 *, uw2)` | `__MDUNPACKH (&b, a)` | `MDUNPACKH a,b` |
| `uw2 __MEXPDHD (uw1, const)` | `c = __MEXPDHD (a, b)` | `MEXPDHD a,#b,c` |
| `uw1 __MEXPDHW (uw1, const)` | `c = __MEXPDHW (a, b)` | `MEXPDHW a,#b,c` |
| `uw1 __MHDSETH (uw1, const)` | `c = __MHDSETH (a, b)` | `MHDSETH a,#b,c` |
| `sw1 __MHDSETS (const)` | `b = __MHDSETS (a)` | `MHDSETS #a,b` |
| `uw1 __MHSETHIH (uw1, const)` | `b = __MHSETHIH (b, a)` | `MHSETHIH #a,b` |
| `sw1 __MHSETHIS (sw1, const)` | `b = __MHSETHIS (b, a)` | `MHSETHIS #a,b` |
| `uw1 __MHSETLOH (uw1, const)` | `b = __MHSETLOH (b, a)` | `MHSETLOH #a,b` |
| `sw1 __MHSETLOS (sw1, const)` | `b = __MHSETLOS (b, a)` | `MHSETLOS #a,b` |
| `uw1 __MHTOB (uw2)` | `b = __MHTOB (a)` | `MHTOB a,b` |
| `void __MMACHS (acc, sw1, sw1)` | `__MMACHS (c, a, b)` | `MMACHS a,b,c` |
| `void __MMACHU (acc, uw1, uw1)` | `__MMACHU (c, a, b)` | `MMACHU a,b,c` |
| `void __MMRDHS (acc, sw1, sw1)` | `__MMRDHS (c, a, b)` | `MMRDHS a,b,c` |
| `void __MMRDHU (acc, uw1, uw1)` | `__MMRDHU (c, a, b)` | `MMRDHU a,b,c` |
| `void __MMULHS (acc, sw1, sw1)` | `__MMULHS (c, a, b)` | `MMULHS a,b,c` |
| `void __MMULHU (acc, uw1, uw1)` | `__MMULHU (c, a, b)` | `MMULHU a,b,c` |
| `void __MMULXHS (acc, sw1, sw1)` | `__MMULXHS (c, a, b)` | `MMULXHS a,b,c` |
| `void __MMULXHU (acc, uw1, uw1)` | `__MMULXHU (c, a, b)` | `MMULXHU a,b,c` |
| `uw1 __MNOT (uw1)` | `b = __MNOT (a)` | `MNOT a,b` |
| `uw1 __MOR (uw1, uw1)` | `c = __MOR (a, b)` | `MOR a,b,c` |
| `uw1 __MPACKH (uh, uh)` | `c = __MPACKH (a, b)` | `MPACKH a,b,c` |
| `sw2 __MQADDHSS (sw2, sw2)` | `c = __MQADDHSS (a, b)` | `MQADDHSS a,b,c` |
| `uw2 __MQADDHUS (uw2, uw2)` | `c = __MQADDHUS (a, b)` | `MQADDHUS a,b,c` |
| `void __MQCPXIS (acc, sw2, sw2)` | `__MQCPXIS (c, a, b)` | `MQCPXIS a,b,c` |

<!-- Bloque 0291, extend.texi 19812–20045 -->

<a id="bloque-0291"></a>

| Prototipo de función | Ejemplo de uso | Salida en ensamblador |
| --- | --- | --- |
| `void __MQCPXIU (acc, uw2, uw2)` | `__MQCPXIU (c, a, b)` | `MQCPXIU a,b,c` |
| `void __MQCPXRS (acc, sw2, sw2)` | `__MQCPXRS (c, a, b)` | `MQCPXRS a,b,c` |
| `void __MQCPXRU (acc, uw2, uw2)` | `__MQCPXRU (c, a, b)` | `MQCPXRU a,b,c` |
| `sw2 __MQLCLRHS (sw2, sw2)` | `c = __MQLCLRHS (a, b)` | `MQLCLRHS a,b,c` |
| `sw2 __MQLMTHS (sw2, sw2)` | `c = __MQLMTHS (a, b)` | `MQLMTHS a,b,c` |
| `void __MQMACHS (acc, sw2, sw2)` | `__MQMACHS (c, a, b)` | `MQMACHS a,b,c` |
| `void __MQMACHU (acc, uw2, uw2)` | `__MQMACHU (c, a, b)` | `MQMACHU a,b,c` |
| `void __MQMACXHS (acc, sw2, sw2)` | `__MQMACXHS (c, a, b)` | `MQMACXHS a,b,c` |
| `void __MQMULHS (acc, sw2, sw2)` | `__MQMULHS (c, a, b)` | `MQMULHS a,b,c` |
| `void __MQMULHU (acc, uw2, uw2)` | `__MQMULHU (c, a, b)` | `MQMULHU a,b,c` |
| `void __MQMULXHS (acc, sw2, sw2)` | `__MQMULXHS (c, a, b)` | `MQMULXHS a,b,c` |
| `void __MQMULXHU (acc, uw2, uw2)` | `__MQMULXHU (c, a, b)` | `MQMULXHU a,b,c` |
| `sw2 __MQSATHS (sw2, sw2)` | `c = __MQSATHS (a, b)` | `MQSATHS a,b,c` |
| `uw2 __MQSLLHI (uw2, int)` | `c = __MQSLLHI (a, b)` | `MQSLLHI a,b,c` |
| `sw2 __MQSRAHI (sw2, int)` | `c = __MQSRAHI (a, b)` | `MQSRAHI a,b,c` |
| `sw2 __MQSUBHSS (sw2, sw2)` | `c = __MQSUBHSS (a, b)` | `MQSUBHSS a,b,c` |
| `uw2 __MQSUBHUS (uw2, uw2)` | `c = __MQSUBHUS (a, b)` | `MQSUBHUS a,b,c` |
| `void __MQXMACHS (acc, sw2, sw2)` | `__MQXMACHS (c, a, b)` | `MQXMACHS a,b,c` |
| `void __MQXMACXHS (acc, sw2, sw2)` | `__MQXMACXHS (c, a, b)` | `MQXMACXHS a,b,c` |
| `uw1 __MRDACC (acc)` | `b = __MRDACC (a)` | `MRDACC a,b` |
| `uw1 __MRDACCG (acc)` | `b = __MRDACCG (a)` | `MRDACCG a,b` |
| `uw1 __MROTLI (uw1, const)` | `c = __MROTLI (a, b)` | `MROTLI a,#b,c` |
| `uw1 __MROTRI (uw1, const)` | `c = __MROTRI (a, b)` | `MROTRI a,#b,c` |
| `sw1 __MSATHS (sw1, sw1)` | `c = __MSATHS (a, b)` | `MSATHS a,b,c` |
| `uw1 __MSATHU (uw1, uw1)` | `c = __MSATHU (a, b)` | `MSATHU a,b,c` |
| `uw1 __MSLLHI (uw1, const)` | `c = __MSLLHI (a, b)` | `MSLLHI a,#b,c` |
| `sw1 __MSRAHI (sw1, const)` | `c = __MSRAHI (a, b)` | `MSRAHI a,#b,c` |
| `uw1 __MSRLHI (uw1, const)` | `c = __MSRLHI (a, b)` | `MSRLHI a,#b,c` |
| `void __MSUBACCS (acc, acc)` | `__MSUBACCS (b, a)` | `MSUBACCS a,b` |
| `sw1 __MSUBHSS (sw1, sw1)` | `c = __MSUBHSS (a, b)` | `MSUBHSS a,b,c` |
| `uw1 __MSUBHUS (uw1, uw1)` | `c = __MSUBHUS (a, b)` | `MSUBHUS a,b,c` |
| `void __MTRAP (void)` | `__MTRAP ()` | `MTRAP` |
| `uw2 __MUNPACKH (uw1)` | `b = __MUNPACKH (a)` | `MUNPACKH a,b` |
| `uw1 __MWCUT (uw2, uw1)` | `c = __MWCUT (a, b)` | `MWCUT a,b,c` |
| `void __MWTACC (acc, uw1)` | `__MWTACC (b, a)` | `MWTACC a,b` |
| `void __MWTACCG (acc, uw1)` | `__MWTACCG (b, a)` | `MWTACCG a,b` |
| `uw1 __MXOR (uw1, uw1)` | `c = __MXOR (a, b)` | `MXOR a,b,c` |

<!-- @node Raw read/write Functions -->

<!-- @subsubsection Raw Read/Write Functions -->

#### Funciones de lectura y escritura directas

Este apartado describe funciones integradas de lectura y escritura para acceder a memoria. Generan instrucciones `membar` para completar las cargas y almacenamientos de E/S cuando corresponde, según el manual de Fujitsu citado anteriormente.

<!-- @table @code -->

<!-- @item unsigned char __builtin_read8 (void *@var{data}) -->

**`unsigned char __builtin_read8 (void *data)`**

<!-- @item unsigned short __builtin_read16 (void *@var{data}) -->

**`unsigned short __builtin_read16 (void *data)`**

<!-- @item unsigned long __builtin_read32 (void *@var{data}) -->

**`unsigned long __builtin_read32 (void *data)`**

<!-- @item unsigned long long __builtin_read64 (void *@var{data}) -->

**`unsigned long long __builtin_read64 (void *data)`**

<!-- @item void __builtin_write8 (void *@var{data}, unsigned char @var{datum}) -->

**`void __builtin_write8 (void *data, unsigned char datum)`**

<!-- @item void __builtin_write16 (void *@var{data}, unsigned short @var{datum}) -->

**`void __builtin_write16 (void *data, unsigned short datum)`**

<!-- @item void __builtin_write32 (void *@var{data}, unsigned long @var{datum}) -->

**`void __builtin_write32 (void *data, unsigned long datum)`**

<!-- @item void __builtin_write64 (void *@var{data}, unsigned long long @var{datum}) -->

**`void __builtin_write64 (void *data, unsigned long long datum)`**

<!-- @end table -->

<!-- @node Other Built-in Functions -->

<!-- @subsubsection Other Built-in Functions -->

#### Otras funciones integradas de FR-V

Este apartado describe funciones integradas que no toman su nombre de una instrucción concreta de FR-V.

<!-- @table @code -->

<!-- @item sw2 __IACCreadll (iacc @var{reg}) -->

**`sw2 __IACCreadll (iacc reg)`**

Devuelve el valor íntegro de 64 bits de IACC0. `reg` se reserva para futuras ampliaciones y debe valer 0.

<!-- @item sw1 __IACCreadl (iacc @var{reg}) -->

**`sw1 __IACCreadl (iacc reg)`**

Devuelve IACC0H si `reg` vale 0 e IACC0L si vale 1. Los demás valores de `reg` se rechazan.

<!-- @item void __IACCsetll (iacc @var{reg}, sw2 @var{x}) -->

**`void __IACCsetll (iacc reg, sw2 x)`**

Establece el valor íntegro de 64 bits de IACC0 en `x`. `reg` se reserva para futuras ampliaciones y debe valer 0.

<!-- @item void __IACCsetl (iacc @var{reg}, sw1 @var{x}) -->

**`void __IACCsetl (iacc reg, sw1 x)`**

Establece IACC0H en `x` si `reg` vale 0 e IACC0L si vale 1. Los demás valores de `reg` se rechazan.

<!-- @item void __data_prefetch0 (const void *@var{x}) -->

**`void __data_prefetch0 (const void *x)`**

Usa `dcpl` para cargar el contenido de la dirección `x` en la caché de datos.

<!-- @item void __data_prefetch (const void *@var{x}) -->

**`void __data_prefetch (const void *x)`**

Usa `nldub` para cargar el contenido de la dirección `x` en la caché de datos. La instrucción se emite en la ranura I1.

<!-- @end table -->

<!-- @node LoongArch Base Built-in Functions -->

<!-- @subsection LoongArch Base Built-in Functions -->

### 7.13.12. Funciones integradas básicas de LoongArch

Estas funciones integradas están disponibles para LoongArch.

<!--
@menu
* Data Types::
* Directly-mapped Builtin Functions::
* Directly-mapped Division Builtin Functions::
* Other Builtin Functions::
@end menu
-->

<!-- @node Data Types -->

<!-- @subsubsection Data Types -->

#### Tipos de datos de LoongArch

- `imm0_31`: constante en tiempo de compilación de 0 a 31.

- `imm0_16383`: constante en tiempo de compilación de 0 a 16383.

- `imm0_32767`: constante en tiempo de compilación de 0 a 32767.

- `imm_n2048_2047`: constante en tiempo de compilación de -2048 a 2047.

<!-- @node Directly-mapped Builtin Functions -->

<!-- @subsubsection Directly-mapped Builtin Functions -->

#### Funciones integradas de correspondencia directa de LoongArch

A continuación se enumeran las funciones intrínsecas disponibles:

```c
    unsigned int __builtin_loongarch_movfcsr2gr (imm0_31)
    void __builtin_loongarch_movgr2fcsr (imm0_31, unsigned int)
    void __builtin_loongarch_cacop_d (imm0_31, unsigned long int, imm_n2048_2047)
    unsigned int __builtin_loongarch_cpucfg (unsigned int)
    void __builtin_loongarch_asrtle_d (long int, long int)
    void __builtin_loongarch_asrtgt_d (long int, long int)
    long int __builtin_loongarch_lddir_d (long int, imm0_31)
    void __builtin_loongarch_ldpte_d (long int, imm0_31)

    int __builtin_loongarch_crc_w_b_w (char, int)
    int __builtin_loongarch_crc_w_h_w (short, int)
    int __builtin_loongarch_crc_w_w_w (int, int)
    int __builtin_loongarch_crc_w_d_w (long int, int)
    int __builtin_loongarch_crcc_w_b_w (char, int)
    int __builtin_loongarch_crcc_w_h_w (short, int)
    int __builtin_loongarch_crcc_w_w_w (int, int)
    int __builtin_loongarch_crcc_w_d_w (long int, int)

    unsigned int __builtin_loongarch_csrrd_w (imm0_16383)
    unsigned int __builtin_loongarch_csrwr_w (unsigned int, imm0_16383)
    unsigned int __builtin_loongarch_csrxchg_w (unsigned int, unsigned int, imm0_16383)
    unsigned long int __builtin_loongarch_csrrd_d (imm0_16383)
    unsigned long int __builtin_loongarch_csrwr_d (unsigned long int, imm0_16383)
    unsigned long int __builtin_loongarch_csrxchg_d (unsigned long int, unsigned long int, imm0_16383)

    unsigned char __builtin_loongarch_iocsrrd_b (unsigned int)
    unsigned short __builtin_loongarch_iocsrrd_h (unsigned int)
    unsigned int __builtin_loongarch_iocsrrd_w (unsigned int)
    unsigned long int __builtin_loongarch_iocsrrd_d (unsigned int)
    void __builtin_loongarch_iocsrwr_b (unsigned char, unsigned int)
    void __builtin_loongarch_iocsrwr_h (unsigned short, unsigned int)
    void __builtin_loongarch_iocsrwr_w (unsigned int, unsigned int)
    void __builtin_loongarch_iocsrwr_d (unsigned long int, unsigned int)

    void __builtin_loongarch_dbar (imm0_32767)
    void __builtin_loongarch_ibar (imm0_32767)

    void __builtin_loongarch_syscall (imm0_32767)
    void __builtin_loongarch_break (imm0_32767)
```

<!-- Bloque 0292, extend.texi 20046–20202 -->

<a id="bloque-0292"></a>

Estas funciones intrínsecas están disponibles con `-mfrecipe`.

```c
    float __builtin_loongarch_frecipe_s (float);
    double  __builtin_loongarch_frecipe_d (double);
    float __builtin_loongarch_frsqrte_s (float);
    double  __builtin_loongarch_frsqrte_d (double);
```

**Nota:** hay registros de control de 32 y de 64 bits, pero la instrucción de acceso no distingue entre ambos. Por eso GCC cambia el nombre de las instrucciones de control al implementar las intrínsecas.

Tomando `csrrd` como ejemplo, las funciones integradas se implementan así:

```c
  __builtin_loongarch_csrrd_w  // When reading the 32-bit control register use.
  __builtin_loongarch_csrrd_d  // When reading the 64-bit control register use.
```

Para facilitar su uso, la cabecera `larchintrin.h` declara funciones envolventes de las funciones integradas y define `__drdtime_t` y `__rdtime_t`. Debe incluirse para llamar a las funciones siguientes.

```c
     typedef struct drdtime{
            unsigned long dvalue;
            unsigned long dtimeid;
     } __drdtime_t;

     typedef struct rdtime{
            unsigned int value;
            unsigned int timeid;
     } __rdtime_t;
```

```c
    __drdtime_t __rdtime_d (void)
    __rdtime_t  __rdtimel_w (void)
    __rdtime_t  __rdtimeh_w (void)
    unsigned int  __movfcsr2gr (imm0_31)
    void __movgr2fcsr (imm0_31, unsigned int)
    void __cacop_d (imm0_31, unsigned long, imm_n2048_2047)
    unsigned int  __cpucfg (unsigned int)
    void __asrtle_d (long int, long int)
    void __asrtgt_d (long int, long int)
    long int  __lddir_d (long int, imm0_31)
    void __ldpte_d (long int, imm0_31)

    int  __crc_w_b_w (char, int)
    int  __crc_w_h_w (short, int)
    int  __crc_w_w_w (int, int)
    int  __crc_w_d_w (long int, int)
    int  __crcc_w_b_w (char, int)
    int  __crcc_w_h_w (short, int)
    int  __crcc_w_w_w (int, int)
    int  __crcc_w_d_w (long int, int)

    unsigned int  __csrrd_w (imm0_16383)
    unsigned int  __csrwr_w (unsigned int, imm0_16383)
    unsigned int  __csrxchg_w (unsigned int, unsigned int, imm0_16383)
    unsigned long  __csrrd_d (imm0_16383)
    unsigned long  __csrwr_d (unsigned long, imm0_16383)
    unsigned long  __csrxchg_d (unsigned long, unsigned long, imm0_16383)

    unsigned char   __iocsrrd_b (unsigned int)
    unsigned short  __iocsrrd_h (unsigned int)
    unsigned int  __iocsrrd_w (unsigned int)
    unsigned long  __iocsrrd_d (unsigned int)
    void __iocsrwr_b (unsigned char, unsigned int)
    void __iocsrwr_h (unsigned short, unsigned int)
    void __iocsrwr_w (unsigned int, unsigned int)
    void __iocsrwr_d (unsigned long, unsigned int)

    void __dbar (imm0_32767)
    void __ibar (imm0_32767)

    void __syscall (imm0_32767)
    void __break (imm0_32767)
```

<!-- @node Directly-mapped Division Builtin Functions -->

<!-- @subsubsection Directly-mapped Division Builtin Functions -->

#### Funciones integradas de división de correspondencia directa

Estas funciones intrínsecas están disponibles al incluir `larchintrin.h` y usar `-mfrecipe`.

```c
    float __frecipe_s (float);
    double __frecipe_d (double);
    float __frsqrte_s (float);
    double __frsqrte_d (double);
```

<!-- @node Other Builtin Functions -->

<!-- @subsubsection Other Builtin Functions -->

#### Otras funciones integradas de LoongArch

LoongArch dispone de funciones integradas adicionales para usar eficientemente valores de coma flotante de 128 bits (`__float128`).

Estas son las funciones integradas básicas admitidas:

```c
__float128 __builtin_fabsq (__float128);
__float128 __builtin_copysignq (__float128, __float128);
__float128 __builtin_infq (void);
__float128 __builtin_huge_valq (void);
__float128 __builtin_nanq (void);
__float128 __builtin_nansq (void);
```

Devuelve el valor actual del registro `tp`.

```c
    void * __builtin_thread_pointer (void)
```

<!-- @node LoongArch SX Vector Intrinsics -->

<!-- @subsection LoongArch SX Vector Intrinsics -->

### 7.13.13. Intrínsecas vectoriales SX de LoongArch

GCC proporciona funciones intrínsecas para acceder a las instrucciones LSX (extensión SIMD de Loongson). La interfaz está disponible al incluir `<lsxintrin.h>` y usar `-mlsx`.

<!--
@menu
* SX Data Types::
* Directly-mapped SX Builtin Functions::
* Directly-mapped SX Division Builtin Functions::
@end menu
-->

<!-- @node SX Data Types -->

<!-- @subsubsection SX Data Types -->

#### Tipos de datos SX

`lsxintrin.h` incluye las siguientes definiciones de tipos vectoriales:

- `__m128i`: vector de punto fijo de 128 bits.

- `__m128`: vector de coma flotante de precisión simple de 128 bits.

- `__m128d`: vector de coma flotante de precisión doble de 128 bits.

Las instrucciones y sus funciones integradas pueden imponer restricciones adicionales o modificar valores de entrada o salida:

- `imm0_1`: literal entero de 0 a 1.

- `imm0_3`: literal entero de 0 a 3.

- `imm0_7`: literal entero de 0 a 7.

- `imm0_15`: literal entero de 0 a 15.

- `imm0_31`: literal entero de 0 a 31.

- `imm0_63`: literal entero de 0 a 63.

- `imm0_127`: literal entero de 0 a 127.

- `imm0_255`: literal entero de 0 a 255.

- `imm_n16_15`: literal entero de -16 a 15.

- `imm_n128_127`: literal entero de -128 a 127.

- `imm_n256_255`: literal entero de -256 a 255.

- `imm_n512_511`: literal entero de -512 a 511.

- `imm_n1024_1023`: literal entero de -1024 a 1023.

- `imm_n2048_2047`: literal entero de -2048 a 2047.

<!-- Bloque 0293, extend.texi 20203–20464 -->

<a id="bloque-0293"></a>

<!-- @node Directly-mapped SX Builtin Functions -->

<!-- @subsubsection Directly-mapped SX Builtin Functions -->

#### Funciones integradas SX de correspondencia directa

Por comodidad, GCC define `__lsx_vrepli_{b/h/w/d}` y `__lsx_b[n]z_{v/b/w/d}`, que se implementan así:

```c
a. __lsx_vrepli_{b/h/w/d}: Implemented the case where the highest
   bit of vldi instruction i13 is 1.

   i13[12] == 1'b0
   case i13[11:10] of :
     2'b00: __lsx_vrepli_b (imm_n512_511)
     2'b01: __lsx_vrepli_h (imm_n512_511)
     2'b10: __lsx_vrepli_w (imm_n512_511)
     2'b11: __lsx_vrepli_d (imm_n512_511)

b. __lsx_b[n]z_{v/b/h/w/d}: Since the vseteqz class directive
   cannot be used on its own, this function is defined.

   _lsx_bz_v  => vseteqz.v + bcnez
   _lsx_bnz_v => vsetnez.v + bcnez
   _lsx_bz_b  => vsetanyeqz.b + bcnez
   _lsx_bz_h  => vsetanyeqz.h + bcnez
   _lsx_bz_w  => vsetanyeqz.w + bcnez
   _lsx_bz_d  => vsetanyeqz.d + bcnez
   _lsx_bnz_b => vsetallnez.b + bcnez
   _lsx_bnz_h => vsetallnez.h + bcnez
   _lsx_bnz_w => vsetallnez.w + bcnez
   _lsx_bnz_d => vsetallnez.d + bcnez
```

```c
eg:
  #include <lsxintrin.h>

  extern __m128i a;

  void
  test (void)
  {
    if (__lsx_bz_v (a))
      printf ("1\n");
    else
      printf ("2\n");
  }
```

**Nota:** en las instrucciones donde el operando de destino también es un operando de origen y solo se modifica parte del campo de bits del registro de destino, el primer parámetro de la intrínseca se utiliza como destino.

```c
eg:
  #include <lsxintrin.h>

  extern __m128i dst;
  extern int src;

  void
  test (void)
  {
    dst = __lsx_vinsgr2vr_b (dst, src, 3);
  }
```

A continuación se enumeran las funciones intrínsecas disponibles:

```c
int __lsx_bnz_b (__m128i);
int __lsx_bnz_d (__m128i);
int __lsx_bnz_h (__m128i);
int __lsx_bnz_v (__m128i);
int __lsx_bnz_w (__m128i);
int __lsx_bz_b (__m128i);
int __lsx_bz_d (__m128i);
int __lsx_bz_h (__m128i);
int __lsx_bz_v (__m128i);
int __lsx_bz_w (__m128i);
__m128i __lsx_vabsd_b (__m128i, __m128i);
__m128i __lsx_vabsd_bu (__m128i, __m128i);
__m128i __lsx_vabsd_d (__m128i, __m128i);
__m128i __lsx_vabsd_du (__m128i, __m128i);
__m128i __lsx_vabsd_h (__m128i, __m128i);
__m128i __lsx_vabsd_hu (__m128i, __m128i);
__m128i __lsx_vabsd_w (__m128i, __m128i);
__m128i __lsx_vabsd_wu (__m128i, __m128i);
__m128i __lsx_vadda_b (__m128i, __m128i);
__m128i __lsx_vadda_d (__m128i, __m128i);
__m128i __lsx_vadda_h (__m128i, __m128i);
__m128i __lsx_vadda_w (__m128i, __m128i);
__m128i __lsx_vadd_b (__m128i, __m128i);
__m128i __lsx_vadd_d (__m128i, __m128i);
__m128i __lsx_vadd_h (__m128i, __m128i);
__m128i __lsx_vaddi_bu (__m128i, imm0_31);
__m128i __lsx_vaddi_du (__m128i, imm0_31);
__m128i __lsx_vaddi_hu (__m128i, imm0_31);
__m128i __lsx_vaddi_wu (__m128i, imm0_31);
__m128i __lsx_vadd_q (__m128i, __m128i);
__m128i __lsx_vadd_w (__m128i, __m128i);
__m128i __lsx_vaddwev_d_w (__m128i, __m128i);
__m128i __lsx_vaddwev_d_wu (__m128i, __m128i);
__m128i __lsx_vaddwev_d_wu_w (__m128i, __m128i);
__m128i __lsx_vaddwev_h_b (__m128i, __m128i);
__m128i __lsx_vaddwev_h_bu (__m128i, __m128i);
__m128i __lsx_vaddwev_h_bu_b (__m128i, __m128i);
__m128i __lsx_vaddwev_q_d (__m128i, __m128i);
__m128i __lsx_vaddwev_q_du (__m128i, __m128i);
__m128i __lsx_vaddwev_q_du_d (__m128i, __m128i);
__m128i __lsx_vaddwev_w_h (__m128i, __m128i);
__m128i __lsx_vaddwev_w_hu (__m128i, __m128i);
__m128i __lsx_vaddwev_w_hu_h (__m128i, __m128i);
__m128i __lsx_vaddwod_d_w (__m128i, __m128i);
__m128i __lsx_vaddwod_d_wu (__m128i, __m128i);
__m128i __lsx_vaddwod_d_wu_w (__m128i, __m128i);
__m128i __lsx_vaddwod_h_b (__m128i, __m128i);
__m128i __lsx_vaddwod_h_bu (__m128i, __m128i);
__m128i __lsx_vaddwod_h_bu_b (__m128i, __m128i);
__m128i __lsx_vaddwod_q_d (__m128i, __m128i);
__m128i __lsx_vaddwod_q_du (__m128i, __m128i);
__m128i __lsx_vaddwod_q_du_d (__m128i, __m128i);
__m128i __lsx_vaddwod_w_h (__m128i, __m128i);
__m128i __lsx_vaddwod_w_hu (__m128i, __m128i);
__m128i __lsx_vaddwod_w_hu_h (__m128i, __m128i);
__m128i __lsx_vandi_b (__m128i, imm0_255);
__m128i __lsx_vandn_v (__m128i, __m128i);
__m128i __lsx_vand_v (__m128i, __m128i);
__m128i __lsx_vavg_b (__m128i, __m128i);
__m128i __lsx_vavg_bu (__m128i, __m128i);
__m128i __lsx_vavg_d (__m128i, __m128i);
__m128i __lsx_vavg_du (__m128i, __m128i);
__m128i __lsx_vavg_h (__m128i, __m128i);
__m128i __lsx_vavg_hu (__m128i, __m128i);
__m128i __lsx_vavgr_b (__m128i, __m128i);
__m128i __lsx_vavgr_bu (__m128i, __m128i);
__m128i __lsx_vavgr_d (__m128i, __m128i);
__m128i __lsx_vavgr_du (__m128i, __m128i);
__m128i __lsx_vavgr_h (__m128i, __m128i);
__m128i __lsx_vavgr_hu (__m128i, __m128i);
__m128i __lsx_vavgr_w (__m128i, __m128i);
__m128i __lsx_vavgr_wu (__m128i, __m128i);
__m128i __lsx_vavg_w (__m128i, __m128i);
__m128i __lsx_vavg_wu (__m128i, __m128i);
__m128i __lsx_vbitclr_b (__m128i, __m128i);
__m128i __lsx_vbitclr_d (__m128i, __m128i);
__m128i __lsx_vbitclr_h (__m128i, __m128i);
__m128i __lsx_vbitclri_b (__m128i, imm0_7);
__m128i __lsx_vbitclri_d (__m128i, imm0_63);
__m128i __lsx_vbitclri_h (__m128i, imm0_15);
__m128i __lsx_vbitclri_w (__m128i, imm0_31);
__m128i __lsx_vbitclr_w (__m128i, __m128i);
__m128i __lsx_vbitrev_b (__m128i, __m128i);
__m128i __lsx_vbitrev_d (__m128i, __m128i);
__m128i __lsx_vbitrev_h (__m128i, __m128i);
__m128i __lsx_vbitrevi_b (__m128i, imm0_7);
__m128i __lsx_vbitrevi_d (__m128i, imm0_63);
__m128i __lsx_vbitrevi_h (__m128i, imm0_15);
__m128i __lsx_vbitrevi_w (__m128i, imm0_31);
__m128i __lsx_vbitrev_w (__m128i, __m128i);
__m128i __lsx_vbitseli_b (__m128i, __m128i, imm0_255);
__m128i __lsx_vbitsel_v (__m128i, __m128i, __m128i);
__m128i __lsx_vbitset_b (__m128i, __m128i);
__m128i __lsx_vbitset_d (__m128i, __m128i);
__m128i __lsx_vbitset_h (__m128i, __m128i);
__m128i __lsx_vbitseti_b (__m128i, imm0_7);
__m128i __lsx_vbitseti_d (__m128i, imm0_63);
__m128i __lsx_vbitseti_h (__m128i, imm0_15);
__m128i __lsx_vbitseti_w (__m128i, imm0_31);
__m128i __lsx_vbitset_w (__m128i, __m128i);
__m128i __lsx_vbsll_v (__m128i, imm0_31);
__m128i __lsx_vbsrl_v (__m128i, imm0_31);
__m128i __lsx_vclo_b (__m128i);
__m128i __lsx_vclo_d (__m128i);
__m128i __lsx_vclo_h (__m128i);
__m128i __lsx_vclo_w (__m128i);
__m128i __lsx_vclz_b (__m128i);
__m128i __lsx_vclz_d (__m128i);
__m128i __lsx_vclz_h (__m128i);
__m128i __lsx_vclz_w (__m128i);
__m128i __lsx_vdiv_b (__m128i, __m128i);
__m128i __lsx_vdiv_bu (__m128i, __m128i);
__m128i __lsx_vdiv_d (__m128i, __m128i);
__m128i __lsx_vdiv_du (__m128i, __m128i);
__m128i __lsx_vdiv_h (__m128i, __m128i);
__m128i __lsx_vdiv_hu (__m128i, __m128i);
__m128i __lsx_vdiv_w (__m128i, __m128i);
__m128i __lsx_vdiv_wu (__m128i, __m128i);
__m128i __lsx_vexth_du_wu (__m128i);
__m128i __lsx_vexth_d_w (__m128i);
__m128i __lsx_vexth_h_b (__m128i);
__m128i __lsx_vexth_hu_bu (__m128i);
__m128i __lsx_vexth_q_d (__m128i);
__m128i __lsx_vexth_qu_du (__m128i);
__m128i __lsx_vexth_w_h (__m128i);
__m128i __lsx_vexth_wu_hu (__m128i);
__m128i __lsx_vextl_q_d (__m128i);
__m128i __lsx_vextl_qu_du (__m128i);
__m128i __lsx_vextrins_b (__m128i, __m128i, imm0_255);
__m128i __lsx_vextrins_d (__m128i, __m128i, imm0_255);
__m128i __lsx_vextrins_h (__m128i, __m128i, imm0_255);
__m128i __lsx_vextrins_w (__m128i, __m128i, imm0_255);
__m128d __lsx_vfadd_d (__m128d, __m128d);
__m128 __lsx_vfadd_s (__m128, __m128);
__m128i __lsx_vfclass_d (__m128d);
__m128i __lsx_vfclass_s (__m128);
__m128i __lsx_vfcmp_caf_d (__m128d, __m128d);
__m128i __lsx_vfcmp_caf_s (__m128, __m128);
__m128i __lsx_vfcmp_ceq_d (__m128d, __m128d);
__m128i __lsx_vfcmp_ceq_s (__m128, __m128);
__m128i __lsx_vfcmp_cle_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cle_s (__m128, __m128);
__m128i __lsx_vfcmp_clt_d (__m128d, __m128d);
__m128i __lsx_vfcmp_clt_s (__m128, __m128);
__m128i __lsx_vfcmp_cne_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cne_s (__m128, __m128);
__m128i __lsx_vfcmp_cor_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cor_s (__m128, __m128);
__m128i __lsx_vfcmp_cueq_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cueq_s (__m128, __m128);
__m128i __lsx_vfcmp_cule_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cule_s (__m128, __m128);
__m128i __lsx_vfcmp_cult_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cult_s (__m128, __m128);
__m128i __lsx_vfcmp_cun_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cune_d (__m128d, __m128d);
__m128i __lsx_vfcmp_cune_s (__m128, __m128);
__m128i __lsx_vfcmp_cun_s (__m128, __m128);
__m128i __lsx_vfcmp_saf_d (__m128d, __m128d);
__m128i __lsx_vfcmp_saf_s (__m128, __m128);
__m128i __lsx_vfcmp_seq_d (__m128d, __m128d);
__m128i __lsx_vfcmp_seq_s (__m128, __m128);
__m128i __lsx_vfcmp_sle_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sle_s (__m128, __m128);
__m128i __lsx_vfcmp_slt_d (__m128d, __m128d);
__m128i __lsx_vfcmp_slt_s (__m128, __m128);
__m128i __lsx_vfcmp_sne_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sne_s (__m128, __m128);
__m128i __lsx_vfcmp_sor_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sor_s (__m128, __m128);
__m128i __lsx_vfcmp_sueq_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sueq_s (__m128, __m128);
__m128i __lsx_vfcmp_sule_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sule_s (__m128, __m128);
__m128i __lsx_vfcmp_sult_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sult_s (__m128, __m128);
__m128i __lsx_vfcmp_sun_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sune_d (__m128d, __m128d);
__m128i __lsx_vfcmp_sune_s (__m128, __m128);
__m128i __lsx_vfcmp_sun_s (__m128, __m128);
__m128d __lsx_vfcvth_d_s (__m128);
__m128i __lsx_vfcvt_h_s (__m128, __m128);
__m128 __lsx_vfcvth_s_h (__m128i);
__m128d __lsx_vfcvtl_d_s (__m128);
__m128 __lsx_vfcvtl_s_h (__m128i);
__m128 __lsx_vfcvt_s_d (__m128d, __m128d);
__m128d __lsx_vfdiv_d (__m128d, __m128d);
__m128 __lsx_vfdiv_s (__m128, __m128);
__m128d __lsx_vffint_d_l (__m128i);
__m128d __lsx_vffint_d_lu (__m128i);
__m128d __lsx_vffinth_d_w (__m128i);
__m128d __lsx_vffintl_d_w (__m128i);
__m128 __lsx_vffint_s_l (__m128i, __m128i);
__m128 __lsx_vffint_s_w (__m128i);
```

<!-- Bloque 0294, extend.texi 20465–20690 -->

<a id="bloque-0294"></a>

```c
__m128 __lsx_vffint_s_wu (__m128i);
__m128d __lsx_vflogb_d (__m128d);
__m128 __lsx_vflogb_s (__m128);
__m128d __lsx_vfmadd_d (__m128d, __m128d, __m128d);
__m128 __lsx_vfmadd_s (__m128, __m128, __m128);
__m128d __lsx_vfmaxa_d (__m128d, __m128d);
__m128 __lsx_vfmaxa_s (__m128, __m128);
__m128d __lsx_vfmax_d (__m128d, __m128d);
__m128 __lsx_vfmax_s (__m128, __m128);
__m128d __lsx_vfmina_d (__m128d, __m128d);
__m128 __lsx_vfmina_s (__m128, __m128);
__m128d __lsx_vfmin_d (__m128d, __m128d);
__m128 __lsx_vfmin_s (__m128, __m128);
__m128d __lsx_vfmsub_d (__m128d, __m128d, __m128d);
__m128 __lsx_vfmsub_s (__m128, __m128, __m128);
__m128d __lsx_vfmul_d (__m128d, __m128d);
__m128 __lsx_vfmul_s (__m128, __m128);
__m128d __lsx_vfnmadd_d (__m128d, __m128d, __m128d);
__m128 __lsx_vfnmadd_s (__m128, __m128, __m128);
__m128d __lsx_vfnmsub_d (__m128d, __m128d, __m128d);
__m128 __lsx_vfnmsub_s (__m128, __m128, __m128);
__m128d __lsx_vfrecip_d (__m128d);
__m128 __lsx_vfrecip_s (__m128);
__m128d __lsx_vfrint_d (__m128d);
__m128d __lsx_vfrintrm_d (__m128d);
__m128 __lsx_vfrintrm_s (__m128);
__m128d __lsx_vfrintrne_d (__m128d);
__m128 __lsx_vfrintrne_s (__m128);
__m128d __lsx_vfrintrp_d (__m128d);
__m128 __lsx_vfrintrp_s (__m128);
__m128d __lsx_vfrintrz_d (__m128d);
__m128 __lsx_vfrintrz_s (__m128);
__m128 __lsx_vfrint_s (__m128);
__m128d __lsx_vfrsqrt_d (__m128d);
__m128 __lsx_vfrsqrt_s (__m128);
__m128i __lsx_vfrstp_b (__m128i, __m128i, __m128i);
__m128i __lsx_vfrstp_h (__m128i, __m128i, __m128i);
__m128i __lsx_vfrstpi_b (__m128i, __m128i, imm0_31);
__m128i __lsx_vfrstpi_h (__m128i, __m128i, imm0_31);
__m128d __lsx_vfsqrt_d (__m128d);
__m128 __lsx_vfsqrt_s (__m128);
__m128d __lsx_vfsub_d (__m128d, __m128d);
__m128 __lsx_vfsub_s (__m128, __m128);
__m128i __lsx_vftinth_l_s (__m128);
__m128i __lsx_vftint_l_d (__m128d);
__m128i __lsx_vftintl_l_s (__m128);
__m128i __lsx_vftint_lu_d (__m128d);
__m128i __lsx_vftintrmh_l_s (__m128);
__m128i __lsx_vftintrm_l_d (__m128d);
__m128i __lsx_vftintrml_l_s (__m128);
__m128i __lsx_vftintrm_w_d (__m128d, __m128d);
__m128i __lsx_vftintrm_w_s (__m128);
__m128i __lsx_vftintrneh_l_s (__m128);
__m128i __lsx_vftintrne_l_d (__m128d);
__m128i __lsx_vftintrnel_l_s (__m128);
__m128i __lsx_vftintrne_w_d (__m128d, __m128d);
__m128i __lsx_vftintrne_w_s (__m128);
__m128i __lsx_vftintrph_l_s (__m128);
__m128i __lsx_vftintrp_l_d (__m128d);
__m128i __lsx_vftintrpl_l_s (__m128);
__m128i __lsx_vftintrp_w_d (__m128d, __m128d);
__m128i __lsx_vftintrp_w_s (__m128);
__m128i __lsx_vftintrzh_l_s (__m128);
__m128i __lsx_vftintrz_l_d (__m128d);
__m128i __lsx_vftintrzl_l_s (__m128);
__m128i __lsx_vftintrz_lu_d (__m128d);
__m128i __lsx_vftintrz_w_d (__m128d, __m128d);
__m128i __lsx_vftintrz_w_s (__m128);
__m128i __lsx_vftintrz_wu_s (__m128);
__m128i __lsx_vftint_w_d (__m128d, __m128d);
__m128i __lsx_vftint_w_s (__m128);
__m128i __lsx_vftint_wu_s (__m128);
__m128i __lsx_vhaddw_du_wu (__m128i, __m128i);
__m128i __lsx_vhaddw_d_w (__m128i, __m128i);
__m128i __lsx_vhaddw_h_b (__m128i, __m128i);
__m128i __lsx_vhaddw_hu_bu (__m128i, __m128i);
__m128i __lsx_vhaddw_q_d (__m128i, __m128i);
__m128i __lsx_vhaddw_qu_du (__m128i, __m128i);
__m128i __lsx_vhaddw_w_h (__m128i, __m128i);
__m128i __lsx_vhaddw_wu_hu (__m128i, __m128i);
__m128i __lsx_vhsubw_du_wu (__m128i, __m128i);
__m128i __lsx_vhsubw_d_w (__m128i, __m128i);
__m128i __lsx_vhsubw_h_b (__m128i, __m128i);
__m128i __lsx_vhsubw_hu_bu (__m128i, __m128i);
__m128i __lsx_vhsubw_q_d (__m128i, __m128i);
__m128i __lsx_vhsubw_qu_du (__m128i, __m128i);
__m128i __lsx_vhsubw_w_h (__m128i, __m128i);
__m128i __lsx_vhsubw_wu_hu (__m128i, __m128i);
__m128i __lsx_vilvh_b (__m128i, __m128i);
__m128i __lsx_vilvh_d (__m128i, __m128i);
__m128i __lsx_vilvh_h (__m128i, __m128i);
__m128i __lsx_vilvh_w (__m128i, __m128i);
__m128i __lsx_vilvl_b (__m128i, __m128i);
__m128i __lsx_vilvl_d (__m128i, __m128i);
__m128i __lsx_vilvl_h (__m128i, __m128i);
__m128i __lsx_vilvl_w (__m128i, __m128i);
__m128i __lsx_vinsgr2vr_b (__m128i, int, imm0_15);
__m128i __lsx_vinsgr2vr_d (__m128i, long int, imm0_1);
__m128i __lsx_vinsgr2vr_h (__m128i, int, imm0_7);
__m128i __lsx_vinsgr2vr_w (__m128i, int, imm0_3);
__m128i __lsx_vld (void *, imm_n2048_2047);
__m128i __lsx_vldi (imm_n1024_1023);
__m128i __lsx_vldrepl_b (void *, imm_n2048_2047);
__m128i __lsx_vldrepl_d (void *, imm_n256_255);
__m128i __lsx_vldrepl_h (void *, imm_n1024_1023);
__m128i __lsx_vldrepl_w (void *, imm_n512_511);
__m128i __lsx_vldx (void *, long int);
__m128i __lsx_vmadd_b (__m128i, __m128i, __m128i);
__m128i __lsx_vmadd_d (__m128i, __m128i, __m128i);
__m128i __lsx_vmadd_h (__m128i, __m128i, __m128i);
__m128i __lsx_vmadd_w (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_d_w (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_d_wu (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_d_wu_w (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_h_b (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_h_bu (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_h_bu_b (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_q_d (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_q_du (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_q_du_d (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_w_h (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_w_hu (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwev_w_hu_h (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_d_w (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_d_wu (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_d_wu_w (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_h_b (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_h_bu (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_h_bu_b (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_q_d (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_q_du (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_q_du_d (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_w_h (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_w_hu (__m128i, __m128i, __m128i);
__m128i __lsx_vmaddwod_w_hu_h (__m128i, __m128i, __m128i);
__m128i __lsx_vmax_b (__m128i, __m128i);
__m128i __lsx_vmax_bu (__m128i, __m128i);
__m128i __lsx_vmax_d (__m128i, __m128i);
__m128i __lsx_vmax_du (__m128i, __m128i);
__m128i __lsx_vmax_h (__m128i, __m128i);
__m128i __lsx_vmax_hu (__m128i, __m128i);
__m128i __lsx_vmaxi_b (__m128i, imm_n16_15);
__m128i __lsx_vmaxi_bu (__m128i, imm0_31);
__m128i __lsx_vmaxi_d (__m128i, imm_n16_15);
__m128i __lsx_vmaxi_du (__m128i, imm0_31);
__m128i __lsx_vmaxi_h (__m128i, imm_n16_15);
__m128i __lsx_vmaxi_hu (__m128i, imm0_31);
__m128i __lsx_vmaxi_w (__m128i, imm_n16_15);
__m128i __lsx_vmaxi_wu (__m128i, imm0_31);
__m128i __lsx_vmax_w (__m128i, __m128i);
__m128i __lsx_vmax_wu (__m128i, __m128i);
__m128i __lsx_vmin_b (__m128i, __m128i);
__m128i __lsx_vmin_bu (__m128i, __m128i);
__m128i __lsx_vmin_d (__m128i, __m128i);
__m128i __lsx_vmin_du (__m128i, __m128i);
__m128i __lsx_vmin_h (__m128i, __m128i);
__m128i __lsx_vmin_hu (__m128i, __m128i);
__m128i __lsx_vmini_b (__m128i, imm_n16_15);
__m128i __lsx_vmini_bu (__m128i, imm0_31);
__m128i __lsx_vmini_d (__m128i, imm_n16_15);
__m128i __lsx_vmini_du (__m128i, imm0_31);
__m128i __lsx_vmini_h (__m128i, imm_n16_15);
__m128i __lsx_vmini_hu (__m128i, imm0_31);
__m128i __lsx_vmini_w (__m128i, imm_n16_15);
__m128i __lsx_vmini_wu (__m128i, imm0_31);
__m128i __lsx_vmin_w (__m128i, __m128i);
__m128i __lsx_vmin_wu (__m128i, __m128i);
__m128i __lsx_vmod_b (__m128i, __m128i);
__m128i __lsx_vmod_bu (__m128i, __m128i);
__m128i __lsx_vmod_d (__m128i, __m128i);
__m128i __lsx_vmod_du (__m128i, __m128i);
__m128i __lsx_vmod_h (__m128i, __m128i);
__m128i __lsx_vmod_hu (__m128i, __m128i);
__m128i __lsx_vmod_w (__m128i, __m128i);
__m128i __lsx_vmod_wu (__m128i, __m128i);
__m128i __lsx_vmskgez_b (__m128i);
__m128i __lsx_vmskltz_b (__m128i);
__m128i __lsx_vmskltz_d (__m128i);
__m128i __lsx_vmskltz_h (__m128i);
__m128i __lsx_vmskltz_w (__m128i);
__m128i __lsx_vmsknz_b (__m128i);
__m128i __lsx_vmsub_b (__m128i, __m128i, __m128i);
__m128i __lsx_vmsub_d (__m128i, __m128i, __m128i);
__m128i __lsx_vmsub_h (__m128i, __m128i, __m128i);
__m128i __lsx_vmsub_w (__m128i, __m128i, __m128i);
__m128i __lsx_vmuh_b (__m128i, __m128i);
__m128i __lsx_vmuh_bu (__m128i, __m128i);
__m128i __lsx_vmuh_d (__m128i, __m128i);
__m128i __lsx_vmuh_du (__m128i, __m128i);
__m128i __lsx_vmuh_h (__m128i, __m128i);
__m128i __lsx_vmuh_hu (__m128i, __m128i);
__m128i __lsx_vmuh_w (__m128i, __m128i);
__m128i __lsx_vmuh_wu (__m128i, __m128i);
__m128i __lsx_vmul_b (__m128i, __m128i);
__m128i __lsx_vmul_d (__m128i, __m128i);
__m128i __lsx_vmul_h (__m128i, __m128i);
__m128i __lsx_vmul_w (__m128i, __m128i);
__m128i __lsx_vmulwev_d_w (__m128i, __m128i);
__m128i __lsx_vmulwev_d_wu (__m128i, __m128i);
__m128i __lsx_vmulwev_d_wu_w (__m128i, __m128i);
__m128i __lsx_vmulwev_h_b (__m128i, __m128i);
__m128i __lsx_vmulwev_h_bu (__m128i, __m128i);
__m128i __lsx_vmulwev_h_bu_b (__m128i, __m128i);
__m128i __lsx_vmulwev_q_d (__m128i, __m128i);
__m128i __lsx_vmulwev_q_du (__m128i, __m128i);
__m128i __lsx_vmulwev_q_du_d (__m128i, __m128i);
__m128i __lsx_vmulwev_w_h (__m128i, __m128i);
__m128i __lsx_vmulwev_w_hu (__m128i, __m128i);
__m128i __lsx_vmulwev_w_hu_h (__m128i, __m128i);
__m128i __lsx_vmulwod_d_w (__m128i, __m128i);
__m128i __lsx_vmulwod_d_wu (__m128i, __m128i);
__m128i __lsx_vmulwod_d_wu_w (__m128i, __m128i);
__m128i __lsx_vmulwod_h_b (__m128i, __m128i);
__m128i __lsx_vmulwod_h_bu (__m128i, __m128i);
__m128i __lsx_vmulwod_h_bu_b (__m128i, __m128i);
__m128i __lsx_vmulwod_q_d (__m128i, __m128i);
__m128i __lsx_vmulwod_q_du (__m128i, __m128i);
__m128i __lsx_vmulwod_q_du_d (__m128i, __m128i);
__m128i __lsx_vmulwod_w_h (__m128i, __m128i);
__m128i __lsx_vmulwod_w_hu (__m128i, __m128i);
__m128i __lsx_vmulwod_w_hu_h (__m128i, __m128i);
__m128i __lsx_vneg_b (__m128i);
__m128i __lsx_vneg_d (__m128i);
__m128i __lsx_vneg_h (__m128i);
__m128i __lsx_vneg_w (__m128i);
__m128i __lsx_vnori_b (__m128i, imm0_255);
```

<!-- Bloque 0295, extend.texi 20691–20913 -->

<a id="bloque-0295"></a>

```c
__m128i __lsx_vnor_v (__m128i, __m128i);
__m128i __lsx_vori_b (__m128i, imm0_255);
__m128i __lsx_vorn_v (__m128i, __m128i);
__m128i __lsx_vor_v (__m128i, __m128i);
__m128i __lsx_vpackev_b (__m128i, __m128i);
__m128i __lsx_vpackev_d (__m128i, __m128i);
__m128i __lsx_vpackev_h (__m128i, __m128i);
__m128i __lsx_vpackev_w (__m128i, __m128i);
__m128i __lsx_vpackod_b (__m128i, __m128i);
__m128i __lsx_vpackod_d (__m128i, __m128i);
__m128i __lsx_vpackod_h (__m128i, __m128i);
__m128i __lsx_vpackod_w (__m128i, __m128i);
__m128i __lsx_vpcnt_b (__m128i);
__m128i __lsx_vpcnt_d (__m128i);
__m128i __lsx_vpcnt_h (__m128i);
__m128i __lsx_vpcnt_w (__m128i);
__m128i __lsx_vpermi_w (__m128i, __m128i, imm0_255);
__m128i __lsx_vpickev_b (__m128i, __m128i);
__m128i __lsx_vpickev_d (__m128i, __m128i);
__m128i __lsx_vpickev_h (__m128i, __m128i);
__m128i __lsx_vpickev_w (__m128i, __m128i);
__m128i __lsx_vpickod_b (__m128i, __m128i);
__m128i __lsx_vpickod_d (__m128i, __m128i);
__m128i __lsx_vpickod_h (__m128i, __m128i);
__m128i __lsx_vpickod_w (__m128i, __m128i);
int __lsx_vpickve2gr_b (__m128i, imm0_15);
unsigned int __lsx_vpickve2gr_bu (__m128i, imm0_15);
long int __lsx_vpickve2gr_d (__m128i, imm0_1);
unsigned long int __lsx_vpickve2gr_du (__m128i, imm0_1);
int __lsx_vpickve2gr_h (__m128i, imm0_7);
unsigned int __lsx_vpickve2gr_hu (__m128i, imm0_7);
int __lsx_vpickve2gr_w (__m128i, imm0_3);
unsigned int __lsx_vpickve2gr_wu (__m128i, imm0_3);
__m128i __lsx_vreplgr2vr_b (int);
__m128i __lsx_vreplgr2vr_d (long int);
__m128i __lsx_vreplgr2vr_h (int);
__m128i __lsx_vreplgr2vr_w (int);
__m128i __lsx_vrepli_b (imm_n512_511);
__m128i __lsx_vrepli_d (imm_n512_511);
__m128i __lsx_vrepli_h (imm_n512_511);
__m128i __lsx_vrepli_w (imm_n512_511);
__m128i __lsx_vreplve_b (__m128i, int);
__m128i __lsx_vreplve_d (__m128i, int);
__m128i __lsx_vreplve_h (__m128i, int);
__m128i __lsx_vreplvei_b (__m128i, imm0_15);
__m128i __lsx_vreplvei_d (__m128i, imm0_1);
__m128i __lsx_vreplvei_h (__m128i, imm0_7);
__m128i __lsx_vreplvei_w (__m128i, imm0_3);
__m128i __lsx_vreplve_w (__m128i, int);
__m128i __lsx_vrotr_b (__m128i, __m128i);
__m128i __lsx_vrotr_d (__m128i, __m128i);
__m128i __lsx_vrotr_h (__m128i, __m128i);
__m128i __lsx_vrotri_b (__m128i, imm0_7);
__m128i __lsx_vrotri_d (__m128i, imm0_63);
__m128i __lsx_vrotri_h (__m128i, imm0_15);
__m128i __lsx_vrotri_w (__m128i, imm0_31);
__m128i __lsx_vrotr_w (__m128i, __m128i);
__m128i __lsx_vsadd_b (__m128i, __m128i);
__m128i __lsx_vsadd_bu (__m128i, __m128i);
__m128i __lsx_vsadd_d (__m128i, __m128i);
__m128i __lsx_vsadd_du (__m128i, __m128i);
__m128i __lsx_vsadd_h (__m128i, __m128i);
__m128i __lsx_vsadd_hu (__m128i, __m128i);
__m128i __lsx_vsadd_w (__m128i, __m128i);
__m128i __lsx_vsadd_wu (__m128i, __m128i);
__m128i __lsx_vsat_b (__m128i, imm0_7);
__m128i __lsx_vsat_bu (__m128i, imm0_7);
__m128i __lsx_vsat_d (__m128i, imm0_63);
__m128i __lsx_vsat_du (__m128i, imm0_63);
__m128i __lsx_vsat_h (__m128i, imm0_15);
__m128i __lsx_vsat_hu (__m128i, imm0_15);
__m128i __lsx_vsat_w (__m128i, imm0_31);
__m128i __lsx_vsat_wu (__m128i, imm0_31);
__m128i __lsx_vseq_b (__m128i, __m128i);
__m128i __lsx_vseq_d (__m128i, __m128i);
__m128i __lsx_vseq_h (__m128i, __m128i);
__m128i __lsx_vseqi_b (__m128i, imm_n16_15);
__m128i __lsx_vseqi_d (__m128i, imm_n16_15);
__m128i __lsx_vseqi_h (__m128i, imm_n16_15);
__m128i __lsx_vseqi_w (__m128i, imm_n16_15);
__m128i __lsx_vseq_w (__m128i, __m128i);
__m128i __lsx_vshuf4i_b (__m128i, imm0_255);
__m128i __lsx_vshuf4i_d (__m128i, __m128i, imm0_255);
__m128i __lsx_vshuf4i_h (__m128i, imm0_255);
__m128i __lsx_vshuf4i_w (__m128i, imm0_255);
__m128i __lsx_vshuf_b (__m128i, __m128i, __m128i);
__m128i __lsx_vshuf_d (__m128i, __m128i, __m128i);
__m128i __lsx_vshuf_h (__m128i, __m128i, __m128i);
__m128i __lsx_vshuf_w (__m128i, __m128i, __m128i);
__m128i __lsx_vsigncov_b (__m128i, __m128i);
__m128i __lsx_vsigncov_d (__m128i, __m128i);
__m128i __lsx_vsigncov_h (__m128i, __m128i);
__m128i __lsx_vsigncov_w (__m128i, __m128i);
__m128i __lsx_vsle_b (__m128i, __m128i);
__m128i __lsx_vsle_bu (__m128i, __m128i);
__m128i __lsx_vsle_d (__m128i, __m128i);
__m128i __lsx_vsle_du (__m128i, __m128i);
__m128i __lsx_vsle_h (__m128i, __m128i);
__m128i __lsx_vsle_hu (__m128i, __m128i);
__m128i __lsx_vslei_b (__m128i, imm_n16_15);
__m128i __lsx_vslei_bu (__m128i, imm0_31);
__m128i __lsx_vslei_d (__m128i, imm_n16_15);
__m128i __lsx_vslei_du (__m128i, imm0_31);
__m128i __lsx_vslei_h (__m128i, imm_n16_15);
__m128i __lsx_vslei_hu (__m128i, imm0_31);
__m128i __lsx_vslei_w (__m128i, imm_n16_15);
__m128i __lsx_vslei_wu (__m128i, imm0_31);
__m128i __lsx_vsle_w (__m128i, __m128i);
__m128i __lsx_vsle_wu (__m128i, __m128i);
__m128i __lsx_vsll_b (__m128i, __m128i);
__m128i __lsx_vsll_d (__m128i, __m128i);
__m128i __lsx_vsll_h (__m128i, __m128i);
__m128i __lsx_vslli_b (__m128i, imm0_7);
__m128i __lsx_vslli_d (__m128i, imm0_63);
__m128i __lsx_vslli_h (__m128i, imm0_15);
__m128i __lsx_vslli_w (__m128i, imm0_31);
__m128i __lsx_vsll_w (__m128i, __m128i);
__m128i __lsx_vsllwil_du_wu (__m128i, imm0_31);
__m128i __lsx_vsllwil_d_w (__m128i, imm0_31);
__m128i __lsx_vsllwil_h_b (__m128i, imm0_7);
__m128i __lsx_vsllwil_hu_bu (__m128i, imm0_7);
__m128i __lsx_vsllwil_w_h (__m128i, imm0_15);
__m128i __lsx_vsllwil_wu_hu (__m128i, imm0_15);
__m128i __lsx_vslt_b (__m128i, __m128i);
__m128i __lsx_vslt_bu (__m128i, __m128i);
__m128i __lsx_vslt_d (__m128i, __m128i);
__m128i __lsx_vslt_du (__m128i, __m128i);
__m128i __lsx_vslt_h (__m128i, __m128i);
__m128i __lsx_vslt_hu (__m128i, __m128i);
__m128i __lsx_vslti_b (__m128i, imm_n16_15);
__m128i __lsx_vslti_bu (__m128i, imm0_31);
__m128i __lsx_vslti_d (__m128i, imm_n16_15);
__m128i __lsx_vslti_du (__m128i, imm0_31);
__m128i __lsx_vslti_h (__m128i, imm_n16_15);
__m128i __lsx_vslti_hu (__m128i, imm0_31);
__m128i __lsx_vslti_w (__m128i, imm_n16_15);
__m128i __lsx_vslti_wu (__m128i, imm0_31);
__m128i __lsx_vslt_w (__m128i, __m128i);
__m128i __lsx_vslt_wu (__m128i, __m128i);
__m128i __lsx_vsra_b (__m128i, __m128i);
__m128i __lsx_vsra_d (__m128i, __m128i);
__m128i __lsx_vsra_h (__m128i, __m128i);
__m128i __lsx_vsrai_b (__m128i, imm0_7);
__m128i __lsx_vsrai_d (__m128i, imm0_63);
__m128i __lsx_vsrai_h (__m128i, imm0_15);
__m128i __lsx_vsrai_w (__m128i, imm0_31);
__m128i __lsx_vsran_b_h (__m128i, __m128i);
__m128i __lsx_vsran_h_w (__m128i, __m128i);
__m128i __lsx_vsrani_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vsrani_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vsrani_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vsrani_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vsran_w_d (__m128i, __m128i);
__m128i __lsx_vsrar_b (__m128i, __m128i);
__m128i __lsx_vsrar_d (__m128i, __m128i);
__m128i __lsx_vsrar_h (__m128i, __m128i);
__m128i __lsx_vsrari_b (__m128i, imm0_7);
__m128i __lsx_vsrari_d (__m128i, imm0_63);
__m128i __lsx_vsrari_h (__m128i, imm0_15);
__m128i __lsx_vsrari_w (__m128i, imm0_31);
__m128i __lsx_vsrarn_b_h (__m128i, __m128i);
__m128i __lsx_vsrarn_h_w (__m128i, __m128i);
__m128i __lsx_vsrarni_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vsrarni_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vsrarni_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vsrarni_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vsrarn_w_d (__m128i, __m128i);
__m128i __lsx_vsrar_w (__m128i, __m128i);
__m128i __lsx_vsra_w (__m128i, __m128i);
__m128i __lsx_vsrl_b (__m128i, __m128i);
__m128i __lsx_vsrl_d (__m128i, __m128i);
__m128i __lsx_vsrl_h (__m128i, __m128i);
__m128i __lsx_vsrli_b (__m128i, imm0_7);
__m128i __lsx_vsrli_d (__m128i, imm0_63);
__m128i __lsx_vsrli_h (__m128i, imm0_15);
__m128i __lsx_vsrli_w (__m128i, imm0_31);
__m128i __lsx_vsrln_b_h (__m128i, __m128i);
__m128i __lsx_vsrln_h_w (__m128i, __m128i);
__m128i __lsx_vsrlni_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vsrlni_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vsrlni_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vsrlni_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vsrln_w_d (__m128i, __m128i);
__m128i __lsx_vsrlr_b (__m128i, __m128i);
__m128i __lsx_vsrlr_d (__m128i, __m128i);
__m128i __lsx_vsrlr_h (__m128i, __m128i);
__m128i __lsx_vsrlri_b (__m128i, imm0_7);
__m128i __lsx_vsrlri_d (__m128i, imm0_63);
__m128i __lsx_vsrlri_h (__m128i, imm0_15);
__m128i __lsx_vsrlri_w (__m128i, imm0_31);
__m128i __lsx_vsrlrn_b_h (__m128i, __m128i);
__m128i __lsx_vsrlrn_h_w (__m128i, __m128i);
__m128i __lsx_vsrlrni_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vsrlrni_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vsrlrni_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vsrlrni_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vsrlrn_w_d (__m128i, __m128i);
__m128i __lsx_vsrlr_w (__m128i, __m128i);
__m128i __lsx_vsrl_w (__m128i, __m128i);
__m128i __lsx_vssran_b_h (__m128i, __m128i);
__m128i __lsx_vssran_bu_h (__m128i, __m128i);
__m128i __lsx_vssran_hu_w (__m128i, __m128i);
__m128i __lsx_vssran_h_w (__m128i, __m128i);
__m128i __lsx_vssrani_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrani_bu_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrani_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrani_du_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrani_hu_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrani_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrani_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrani_wu_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssran_w_d (__m128i, __m128i);
__m128i __lsx_vssran_wu_d (__m128i, __m128i);
__m128i __lsx_vssrarn_b_h (__m128i, __m128i);
__m128i __lsx_vssrarn_bu_h (__m128i, __m128i);
__m128i __lsx_vssrarn_hu_w (__m128i, __m128i);
__m128i __lsx_vssrarn_h_w (__m128i, __m128i);
__m128i __lsx_vssrarni_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrarni_bu_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrarni_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrarni_du_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrarni_hu_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrarni_h_w (__m128i, __m128i, imm0_31);
```

<!-- Bloque 0296, extend.texi 20914–21045 -->

<a id="bloque-0296"></a>

```c
__m128i __lsx_vssrarni_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrarni_wu_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrarn_w_d (__m128i, __m128i);
__m128i __lsx_vssrarn_wu_d (__m128i, __m128i);
__m128i __lsx_vssrln_b_h (__m128i, __m128i);
__m128i __lsx_vssrln_bu_h (__m128i, __m128i);
__m128i __lsx_vssrln_hu_w (__m128i, __m128i);
__m128i __lsx_vssrln_h_w (__m128i, __m128i);
__m128i __lsx_vssrlni_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrlni_bu_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrlni_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrlni_du_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrlni_hu_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrlni_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrlni_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrlni_wu_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrln_w_d (__m128i, __m128i);
__m128i __lsx_vssrln_wu_d (__m128i, __m128i);
__m128i __lsx_vssrlrn_b_h (__m128i, __m128i);
__m128i __lsx_vssrlrn_bu_h (__m128i, __m128i);
__m128i __lsx_vssrlrn_hu_w (__m128i, __m128i);
__m128i __lsx_vssrlrn_h_w (__m128i, __m128i);
__m128i __lsx_vssrlrni_b_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrlrni_bu_h (__m128i, __m128i, imm0_15);
__m128i __lsx_vssrlrni_d_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrlrni_du_q (__m128i, __m128i, imm0_127);
__m128i __lsx_vssrlrni_hu_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrlrni_h_w (__m128i, __m128i, imm0_31);
__m128i __lsx_vssrlrni_w_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrlrni_wu_d (__m128i, __m128i, imm0_63);
__m128i __lsx_vssrlrn_w_d (__m128i, __m128i);
__m128i __lsx_vssrlrn_wu_d (__m128i, __m128i);
__m128i __lsx_vssub_b (__m128i, __m128i);
__m128i __lsx_vssub_bu (__m128i, __m128i);
__m128i __lsx_vssub_d (__m128i, __m128i);
__m128i __lsx_vssub_du (__m128i, __m128i);
__m128i __lsx_vssub_h (__m128i, __m128i);
__m128i __lsx_vssub_hu (__m128i, __m128i);
__m128i __lsx_vssub_w (__m128i, __m128i);
__m128i __lsx_vssub_wu (__m128i, __m128i);
void __lsx_vst (__m128i, void *, imm_n2048_2047);
void __lsx_vstelm_b (__m128i, void *, imm_n128_127, imm0_15);
void __lsx_vstelm_d (__m128i, void *, imm_n128_127, imm0_1);
void __lsx_vstelm_h (__m128i, void *, imm_n128_127, imm0_7);
void __lsx_vstelm_w (__m128i, void *, imm_n128_127, imm0_3);
void __lsx_vstx (__m128i, void *, long int);
__m128i __lsx_vsub_b (__m128i, __m128i);
__m128i __lsx_vsub_d (__m128i, __m128i);
__m128i __lsx_vsub_h (__m128i, __m128i);
__m128i __lsx_vsubi_bu (__m128i, imm0_31);
__m128i __lsx_vsubi_du (__m128i, imm0_31);
__m128i __lsx_vsubi_hu (__m128i, imm0_31);
__m128i __lsx_vsubi_wu (__m128i, imm0_31);
__m128i __lsx_vsub_q (__m128i, __m128i);
__m128i __lsx_vsub_w (__m128i, __m128i);
__m128i __lsx_vsubwev_d_w (__m128i, __m128i);
__m128i __lsx_vsubwev_d_wu (__m128i, __m128i);
__m128i __lsx_vsubwev_h_b (__m128i, __m128i);
__m128i __lsx_vsubwev_h_bu (__m128i, __m128i);
__m128i __lsx_vsubwev_q_d (__m128i, __m128i);
__m128i __lsx_vsubwev_q_du (__m128i, __m128i);
__m128i __lsx_vsubwev_w_h (__m128i, __m128i);
__m128i __lsx_vsubwev_w_hu (__m128i, __m128i);
__m128i __lsx_vsubwod_d_w (__m128i, __m128i);
__m128i __lsx_vsubwod_d_wu (__m128i, __m128i);
__m128i __lsx_vsubwod_h_b (__m128i, __m128i);
__m128i __lsx_vsubwod_h_bu (__m128i, __m128i);
__m128i __lsx_vsubwod_q_d (__m128i, __m128i);
__m128i __lsx_vsubwod_q_du (__m128i, __m128i);
__m128i __lsx_vsubwod_w_h (__m128i, __m128i);
__m128i __lsx_vsubwod_w_hu (__m128i, __m128i);
__m128i __lsx_vxori_b (__m128i, imm0_255);
__m128i __lsx_vxor_v (__m128i, __m128i);
```

<!-- @node Directly-mapped SX Division Builtin Functions -->

<!-- @subsubsection Directly-mapped SX Division Builtin Functions -->

#### Funciones integradas SX de correspondencia directa para división

Estas funciones intrínsecas están disponibles al incluir `lsxintrin.h` y usar `-mfrecipe` y `-mlsx`.

```c
__m128d __lsx_vfrecipe_d (__m128d);
__m128 __lsx_vfrecipe_s (__m128);
__m128d __lsx_vfrsqrte_d (__m128d);
__m128 __lsx_vfrsqrte_s (__m128);
```

<!-- @node LoongArch ASX Vector Intrinsics -->

<!-- @subsection LoongArch ASX Vector Intrinsics -->

### 7.13.14. Intrínsecas vectoriales ASX de LoongArch

GCC proporciona funciones intrínsecas para acceder a las instrucciones LASX (extensión SIMD avanzada de Loongson). La interfaz está disponible al incluir `<lasxintrin.h>` y usar `-mlasx`.

<!--
@menu
* ASX Data Types::
* Directly-mapped ASX Builtin Functions::
* Directly-mapped ASX Division Builtin Functions::
* Directly-mapped SX and ASX Conversion Builtin Functions::
@end menu
-->

<!-- @node ASX Data Types -->

<!-- @subsubsection ASX Data Types -->

#### Tipos de datos ASX

`lasxintrin.h` incluye las siguientes definiciones de tipos vectoriales:

- `__m256i`: vector de punto fijo de 256 bits.

- `__m256`: vector de coma flotante de precisión simple de 256 bits.

- `__m256d`: vector de coma flotante de precisión doble de 256 bits.

Las instrucciones y sus funciones integradas pueden imponer restricciones adicionales o modificar valores de entrada o salida:

- `imm0_1`: literal entero de 0 a 1.

- `imm0_3`: literal entero de 0 a 3.

- `imm0_7`: literal entero de 0 a 7.

- `imm0_15`: literal entero de 0 a 15.

- `imm0_31`: literal entero de 0 a 31.

- `imm0_63`: literal entero de 0 a 63.

- `imm0_127`: literal entero de 0 a 127.

- `imm0_255`: literal entero de 0 a 255.

- `imm_n16_15`: literal entero de -16 a 15.

- `imm_n128_127`: literal entero de -128 a 127.

- `imm_n256_255`: literal entero de -256 a 255.

- `imm_n512_511`: literal entero de -512 a 511.

- `imm_n1024_1023`: literal entero de -1024 a 1023.

- `imm_n2048_2047`: literal entero de -2048 a 2047.

<!-- Bloque 0297, extend.texi 21046–21298 -->

<a id="bloque-0297"></a>

<!-- @node Directly-mapped ASX Builtin Functions -->

<!-- @subsubsection Directly-mapped ASX Builtin Functions -->

#### Funciones integradas ASX de correspondencia directa

Por comodidad, GCC define `__lasx_xvrepli_{b/h/w/d}` y `__lasx_b[n]z_{v/b/h/w/d}`, que se implementan así:

```c
a. __lasx_xvrepli_{b/h/w/d}: Implemented the case where the highest
   bit of xvldi instruction i13 is 1.

   i13[12] == 1'b0
   case i13[11:10] of :
     2'b00: __lasx_xvrepli_b (imm_n512_511)
     2'b01: __lasx_xvrepli_h (imm_n512_511)
     2'b10: __lasx_xvrepli_w (imm_n512_511)
     2'b11: __lasx_xvrepli_d (imm_n512_511)

b. __lasx_b[n]z_{v/b/h/w/d}: Since the xvseteqz class directive
   cannot be used on its own, this function is defined.

   __lasx_xbz_v  => xvseteqz.v + bcnez
   __lasx_xbnz_v => xvsetnez.v + bcnez
   __lasx_xbz_b  => xvsetanyeqz.b + bcnez
   __lasx_xbz_h  => xvsetanyeqz.h + bcnez
   __lasx_xbz_w  => xvsetanyeqz.w + bcnez
   __lasx_xbz_d  => xvsetanyeqz.d + bcnez
   __lasx_xbnz_b => xvsetallnez.b + bcnez
   __lasx_xbnz_h => xvsetallnez.h + bcnez
   __lasx_xbnz_w => xvsetallnez.w + bcnez
   __lasx_xbnz_d => xvsetallnez.d + bcnez
```

**Nota editorial:** la explicación del original sobre `xvldi` indica que el bit más significativo de `i13` vale uno, pero el esquema prueba `i13[12] == 1'b0`. Se conserva la discrepancia para revisión.

```c
eg:
  #include <lasxintrin.h>

  extern __m256i a;

  void
  test (void)
  {
    if (__lasx_xbz_v (a))
      printf ("1\n");
    else
      printf ("2\n");
  }
```

**Nota:** en las instrucciones donde el operando de destino también es un operando de origen y solo se modifica parte del campo de bits del registro de destino, el primer parámetro de la intrínseca se utiliza como destino.

```c
eg:
  #include <lasxintrin.h>
  extern __m256i dst;
  int src;

  void
  test (void)
  {
    dst = __lasx_xvinsgr2vr_w (dst, src, 3);
  }
```

A continuación se enumeran las funciones intrínsecas disponibles:

```c
__m256i __lasx_vext2xv_d_b (__m256i);
__m256i __lasx_vext2xv_d_h (__m256i);
__m256i __lasx_vext2xv_du_bu (__m256i);
__m256i __lasx_vext2xv_du_hu (__m256i);
__m256i __lasx_vext2xv_du_wu (__m256i);
__m256i __lasx_vext2xv_d_w (__m256i);
__m256i __lasx_vext2xv_h_b (__m256i);
__m256i __lasx_vext2xv_hu_bu (__m256i);
__m256i __lasx_vext2xv_w_b (__m256i);
__m256i __lasx_vext2xv_w_h (__m256i);
__m256i __lasx_vext2xv_wu_bu (__m256i);
__m256i __lasx_vext2xv_wu_hu (__m256i);
int __lasx_xbnz_b (__m256i);
int __lasx_xbnz_d (__m256i);
int __lasx_xbnz_h (__m256i);
int __lasx_xbnz_v (__m256i);
int __lasx_xbnz_w (__m256i);
int __lasx_xbz_b (__m256i);
int __lasx_xbz_d (__m256i);
int __lasx_xbz_h (__m256i);
int __lasx_xbz_v (__m256i);
int __lasx_xbz_w (__m256i);
__m256i __lasx_xvabsd_b (__m256i, __m256i);
__m256i __lasx_xvabsd_bu (__m256i, __m256i);
__m256i __lasx_xvabsd_d (__m256i, __m256i);
__m256i __lasx_xvabsd_du (__m256i, __m256i);
__m256i __lasx_xvabsd_h (__m256i, __m256i);
__m256i __lasx_xvabsd_hu (__m256i, __m256i);
__m256i __lasx_xvabsd_w (__m256i, __m256i);
__m256i __lasx_xvabsd_wu (__m256i, __m256i);
__m256i __lasx_xvadda_b (__m256i, __m256i);
__m256i __lasx_xvadda_d (__m256i, __m256i);
__m256i __lasx_xvadda_h (__m256i, __m256i);
__m256i __lasx_xvadda_w (__m256i, __m256i);
__m256i __lasx_xvadd_b (__m256i, __m256i);
__m256i __lasx_xvadd_d (__m256i, __m256i);
__m256i __lasx_xvadd_h (__m256i, __m256i);
__m256i __lasx_xvaddi_bu (__m256i, imm0_31);
__m256i __lasx_xvaddi_du (__m256i, imm0_31);
__m256i __lasx_xvaddi_hu (__m256i, imm0_31);
__m256i __lasx_xvaddi_wu (__m256i, imm0_31);
__m256i __lasx_xvadd_q (__m256i, __m256i);
__m256i __lasx_xvadd_w (__m256i, __m256i);
__m256i __lasx_xvaddwev_d_w (__m256i, __m256i);
__m256i __lasx_xvaddwev_d_wu (__m256i, __m256i);
__m256i __lasx_xvaddwev_d_wu_w (__m256i, __m256i);
__m256i __lasx_xvaddwev_h_b (__m256i, __m256i);
__m256i __lasx_xvaddwev_h_bu (__m256i, __m256i);
__m256i __lasx_xvaddwev_h_bu_b (__m256i, __m256i);
__m256i __lasx_xvaddwev_q_d (__m256i, __m256i);
__m256i __lasx_xvaddwev_q_du (__m256i, __m256i);
__m256i __lasx_xvaddwev_q_du_d (__m256i, __m256i);
__m256i __lasx_xvaddwev_w_h (__m256i, __m256i);
__m256i __lasx_xvaddwev_w_hu (__m256i, __m256i);
__m256i __lasx_xvaddwev_w_hu_h (__m256i, __m256i);
__m256i __lasx_xvaddwod_d_w (__m256i, __m256i);
__m256i __lasx_xvaddwod_d_wu (__m256i, __m256i);
__m256i __lasx_xvaddwod_d_wu_w (__m256i, __m256i);
__m256i __lasx_xvaddwod_h_b (__m256i, __m256i);
__m256i __lasx_xvaddwod_h_bu (__m256i, __m256i);
__m256i __lasx_xvaddwod_h_bu_b (__m256i, __m256i);
__m256i __lasx_xvaddwod_q_d (__m256i, __m256i);
__m256i __lasx_xvaddwod_q_du (__m256i, __m256i);
__m256i __lasx_xvaddwod_q_du_d (__m256i, __m256i);
__m256i __lasx_xvaddwod_w_h (__m256i, __m256i);
__m256i __lasx_xvaddwod_w_hu (__m256i, __m256i);
__m256i __lasx_xvaddwod_w_hu_h (__m256i, __m256i);
__m256i __lasx_xvandi_b (__m256i, imm0_255);
__m256i __lasx_xvandn_v (__m256i, __m256i);
__m256i __lasx_xvand_v (__m256i, __m256i);
__m256i __lasx_xvavg_b (__m256i, __m256i);
__m256i __lasx_xvavg_bu (__m256i, __m256i);
__m256i __lasx_xvavg_d (__m256i, __m256i);
__m256i __lasx_xvavg_du (__m256i, __m256i);
__m256i __lasx_xvavg_h (__m256i, __m256i);
__m256i __lasx_xvavg_hu (__m256i, __m256i);
__m256i __lasx_xvavgr_b (__m256i, __m256i);
__m256i __lasx_xvavgr_bu (__m256i, __m256i);
__m256i __lasx_xvavgr_d (__m256i, __m256i);
__m256i __lasx_xvavgr_du (__m256i, __m256i);
__m256i __lasx_xvavgr_h (__m256i, __m256i);
__m256i __lasx_xvavgr_hu (__m256i, __m256i);
__m256i __lasx_xvavgr_w (__m256i, __m256i);
__m256i __lasx_xvavgr_wu (__m256i, __m256i);
__m256i __lasx_xvavg_w (__m256i, __m256i);
__m256i __lasx_xvavg_wu (__m256i, __m256i);
__m256i __lasx_xvbitclr_b (__m256i, __m256i);
__m256i __lasx_xvbitclr_d (__m256i, __m256i);
__m256i __lasx_xvbitclr_h (__m256i, __m256i);
__m256i __lasx_xvbitclri_b (__m256i, imm0_7);
__m256i __lasx_xvbitclri_d (__m256i, imm0_63);
__m256i __lasx_xvbitclri_h (__m256i, imm0_15);
__m256i __lasx_xvbitclri_w (__m256i, imm0_31);
__m256i __lasx_xvbitclr_w (__m256i, __m256i);
__m256i __lasx_xvbitrev_b (__m256i, __m256i);
__m256i __lasx_xvbitrev_d (__m256i, __m256i);
__m256i __lasx_xvbitrev_h (__m256i, __m256i);
__m256i __lasx_xvbitrevi_b (__m256i, imm0_7);
__m256i __lasx_xvbitrevi_d (__m256i, imm0_63);
__m256i __lasx_xvbitrevi_h (__m256i, imm0_15);
__m256i __lasx_xvbitrevi_w (__m256i, imm0_31);
__m256i __lasx_xvbitrev_w (__m256i, __m256i);
__m256i __lasx_xvbitseli_b (__m256i, __m256i, imm0_255);
__m256i __lasx_xvbitsel_v (__m256i, __m256i, __m256i);
__m256i __lasx_xvbitset_b (__m256i, __m256i);
__m256i __lasx_xvbitset_d (__m256i, __m256i);
__m256i __lasx_xvbitset_h (__m256i, __m256i);
__m256i __lasx_xvbitseti_b (__m256i, imm0_7);
__m256i __lasx_xvbitseti_d (__m256i, imm0_63);
__m256i __lasx_xvbitseti_h (__m256i, imm0_15);
__m256i __lasx_xvbitseti_w (__m256i, imm0_31);
__m256i __lasx_xvbitset_w (__m256i, __m256i);
__m256i __lasx_xvbsll_v (__m256i, imm0_31);
__m256i __lasx_xvbsrl_v (__m256i, imm0_31);
__m256i __lasx_xvclo_b (__m256i);
__m256i __lasx_xvclo_d (__m256i);
__m256i __lasx_xvclo_h (__m256i);
__m256i __lasx_xvclo_w (__m256i);
__m256i __lasx_xvclz_b (__m256i);
__m256i __lasx_xvclz_d (__m256i);
__m256i __lasx_xvclz_h (__m256i);
__m256i __lasx_xvclz_w (__m256i);
__m256i __lasx_xvdiv_b (__m256i, __m256i);
__m256i __lasx_xvdiv_bu (__m256i, __m256i);
__m256i __lasx_xvdiv_d (__m256i, __m256i);
__m256i __lasx_xvdiv_du (__m256i, __m256i);
__m256i __lasx_xvdiv_h (__m256i, __m256i);
__m256i __lasx_xvdiv_hu (__m256i, __m256i);
__m256i __lasx_xvdiv_w (__m256i, __m256i);
__m256i __lasx_xvdiv_wu (__m256i, __m256i);
__m256i __lasx_xvexth_du_wu (__m256i);
__m256i __lasx_xvexth_d_w (__m256i);
__m256i __lasx_xvexth_h_b (__m256i);
__m256i __lasx_xvexth_hu_bu (__m256i);
__m256i __lasx_xvexth_q_d (__m256i);
__m256i __lasx_xvexth_qu_du (__m256i);
__m256i __lasx_xvexth_w_h (__m256i);
__m256i __lasx_xvexth_wu_hu (__m256i);
__m256i __lasx_xvextl_q_d (__m256i);
__m256i __lasx_xvextl_qu_du (__m256i);
__m256i __lasx_xvextrins_b (__m256i, __m256i, imm0_255);
__m256i __lasx_xvextrins_d (__m256i, __m256i, imm0_255);
__m256i __lasx_xvextrins_h (__m256i, __m256i, imm0_255);
__m256i __lasx_xvextrins_w (__m256i, __m256i, imm0_255);
__m256d __lasx_xvfadd_d (__m256d, __m256d);
__m256 __lasx_xvfadd_s (__m256, __m256);
__m256i __lasx_xvfclass_d (__m256d);
__m256i __lasx_xvfclass_s (__m256);
__m256i __lasx_xvfcmp_caf_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_caf_s (__m256, __m256);
__m256i __lasx_xvfcmp_ceq_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_ceq_s (__m256, __m256);
__m256i __lasx_xvfcmp_cle_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cle_s (__m256, __m256);
__m256i __lasx_xvfcmp_clt_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_clt_s (__m256, __m256);
__m256i __lasx_xvfcmp_cne_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cne_s (__m256, __m256);
__m256i __lasx_xvfcmp_cor_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cor_s (__m256, __m256);
__m256i __lasx_xvfcmp_cueq_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cueq_s (__m256, __m256);
__m256i __lasx_xvfcmp_cule_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cule_s (__m256, __m256);
__m256i __lasx_xvfcmp_cult_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cult_s (__m256, __m256);
__m256i __lasx_xvfcmp_cun_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cune_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_cune_s (__m256, __m256);
__m256i __lasx_xvfcmp_cun_s (__m256, __m256);
__m256i __lasx_xvfcmp_saf_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_saf_s (__m256, __m256);
__m256i __lasx_xvfcmp_seq_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_seq_s (__m256, __m256);
__m256i __lasx_xvfcmp_sle_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sle_s (__m256, __m256);
__m256i __lasx_xvfcmp_slt_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_slt_s (__m256, __m256);
__m256i __lasx_xvfcmp_sne_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sne_s (__m256, __m256);
__m256i __lasx_xvfcmp_sor_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sor_s (__m256, __m256);
__m256i __lasx_xvfcmp_sueq_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sueq_s (__m256, __m256);
```

<!-- Bloque 0298, extend.texi 21299–21516 -->

<a id="bloque-0298"></a>

```c
__m256i __lasx_xvfcmp_sule_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sule_s (__m256, __m256);
__m256i __lasx_xvfcmp_sult_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sult_s (__m256, __m256);
__m256i __lasx_xvfcmp_sun_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sune_d (__m256d, __m256d);
__m256i __lasx_xvfcmp_sune_s (__m256, __m256);
__m256i __lasx_xvfcmp_sun_s (__m256, __m256);
__m256d __lasx_xvfcvth_d_s (__m256);
__m256i __lasx_xvfcvt_h_s (__m256, __m256);
__m256 __lasx_xvfcvth_s_h (__m256i);
__m256d __lasx_xvfcvtl_d_s (__m256);
__m256 __lasx_xvfcvtl_s_h (__m256i);
__m256 __lasx_xvfcvt_s_d (__m256d, __m256d);
__m256d __lasx_xvfdiv_d (__m256d, __m256d);
__m256 __lasx_xvfdiv_s (__m256, __m256);
__m256d __lasx_xvffint_d_l (__m256i);
__m256d __lasx_xvffint_d_lu (__m256i);
__m256d __lasx_xvffinth_d_w (__m256i);
__m256d __lasx_xvffintl_d_w (__m256i);
__m256 __lasx_xvffint_s_l (__m256i, __m256i);
__m256 __lasx_xvffint_s_w (__m256i);
__m256 __lasx_xvffint_s_wu (__m256i);
__m256d __lasx_xvflogb_d (__m256d);
__m256 __lasx_xvflogb_s (__m256);
__m256d __lasx_xvfmadd_d (__m256d, __m256d, __m256d);
__m256 __lasx_xvfmadd_s (__m256, __m256, __m256);
__m256d __lasx_xvfmaxa_d (__m256d, __m256d);
__m256 __lasx_xvfmaxa_s (__m256, __m256);
__m256d __lasx_xvfmax_d (__m256d, __m256d);
__m256 __lasx_xvfmax_s (__m256, __m256);
__m256d __lasx_xvfmina_d (__m256d, __m256d);
__m256 __lasx_xvfmina_s (__m256, __m256);
__m256d __lasx_xvfmin_d (__m256d, __m256d);
__m256 __lasx_xvfmin_s (__m256, __m256);
__m256d __lasx_xvfmsub_d (__m256d, __m256d, __m256d);
__m256 __lasx_xvfmsub_s (__m256, __m256, __m256);
__m256d __lasx_xvfmul_d (__m256d, __m256d);
__m256 __lasx_xvfmul_s (__m256, __m256);
__m256d __lasx_xvfnmadd_d (__m256d, __m256d, __m256d);
__m256 __lasx_xvfnmadd_s (__m256, __m256, __m256);
__m256d __lasx_xvfnmsub_d (__m256d, __m256d, __m256d);
__m256 __lasx_xvfnmsub_s (__m256, __m256, __m256);
__m256d __lasx_xvfrecip_d (__m256d);
__m256 __lasx_xvfrecip_s (__m256);
__m256d __lasx_xvfrint_d (__m256d);
__m256d __lasx_xvfrintrm_d (__m256d);
__m256 __lasx_xvfrintrm_s (__m256);
__m256d __lasx_xvfrintrne_d (__m256d);
__m256 __lasx_xvfrintrne_s (__m256);
__m256d __lasx_xvfrintrp_d (__m256d);
__m256 __lasx_xvfrintrp_s (__m256);
__m256d __lasx_xvfrintrz_d (__m256d);
__m256 __lasx_xvfrintrz_s (__m256);
__m256 __lasx_xvfrint_s (__m256);
__m256d __lasx_xvfrsqrt_d (__m256d);
__m256 __lasx_xvfrsqrt_s (__m256);
__m256i __lasx_xvfrstp_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvfrstp_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvfrstpi_b (__m256i, __m256i, imm0_31);
__m256i __lasx_xvfrstpi_h (__m256i, __m256i, imm0_31);
__m256d __lasx_xvfsqrt_d (__m256d);
__m256 __lasx_xvfsqrt_s (__m256);
__m256d __lasx_xvfsub_d (__m256d, __m256d);
__m256 __lasx_xvfsub_s (__m256, __m256);
__m256i __lasx_xvftinth_l_s (__m256);
__m256i __lasx_xvftint_l_d (__m256d);
__m256i __lasx_xvftintl_l_s (__m256);
__m256i __lasx_xvftint_lu_d (__m256d);
__m256i __lasx_xvftintrmh_l_s (__m256);
__m256i __lasx_xvftintrm_l_d (__m256d);
__m256i __lasx_xvftintrml_l_s (__m256);
__m256i __lasx_xvftintrm_w_d (__m256d, __m256d);
__m256i __lasx_xvftintrm_w_s (__m256);
__m256i __lasx_xvftintrneh_l_s (__m256);
__m256i __lasx_xvftintrne_l_d (__m256d);
__m256i __lasx_xvftintrnel_l_s (__m256);
__m256i __lasx_xvftintrne_w_d (__m256d, __m256d);
__m256i __lasx_xvftintrne_w_s (__m256);
__m256i __lasx_xvftintrph_l_s (__m256);
__m256i __lasx_xvftintrp_l_d (__m256d);
__m256i __lasx_xvftintrpl_l_s (__m256);
__m256i __lasx_xvftintrp_w_d (__m256d, __m256d);
__m256i __lasx_xvftintrp_w_s (__m256);
__m256i __lasx_xvftintrzh_l_s (__m256);
__m256i __lasx_xvftintrz_l_d (__m256d);
__m256i __lasx_xvftintrzl_l_s (__m256);
__m256i __lasx_xvftintrz_lu_d (__m256d);
__m256i __lasx_xvftintrz_w_d (__m256d, __m256d);
__m256i __lasx_xvftintrz_w_s (__m256);
__m256i __lasx_xvftintrz_wu_s (__m256);
__m256i __lasx_xvftint_w_d (__m256d, __m256d);
__m256i __lasx_xvftint_w_s (__m256);
__m256i __lasx_xvftint_wu_s (__m256);
__m256i __lasx_xvhaddw_du_wu (__m256i, __m256i);
__m256i __lasx_xvhaddw_d_w (__m256i, __m256i);
__m256i __lasx_xvhaddw_h_b (__m256i, __m256i);
__m256i __lasx_xvhaddw_hu_bu (__m256i, __m256i);
__m256i __lasx_xvhaddw_q_d (__m256i, __m256i);
__m256i __lasx_xvhaddw_qu_du (__m256i, __m256i);
__m256i __lasx_xvhaddw_w_h (__m256i, __m256i);
__m256i __lasx_xvhaddw_wu_hu (__m256i, __m256i);
__m256i __lasx_xvhsubw_du_wu (__m256i, __m256i);
__m256i __lasx_xvhsubw_d_w (__m256i, __m256i);
__m256i __lasx_xvhsubw_h_b (__m256i, __m256i);
__m256i __lasx_xvhsubw_hu_bu (__m256i, __m256i);
__m256i __lasx_xvhsubw_q_d (__m256i, __m256i);
__m256i __lasx_xvhsubw_qu_du (__m256i, __m256i);
__m256i __lasx_xvhsubw_w_h (__m256i, __m256i);
__m256i __lasx_xvhsubw_wu_hu (__m256i, __m256i);
__m256i __lasx_xvilvh_b (__m256i, __m256i);
__m256i __lasx_xvilvh_d (__m256i, __m256i);
__m256i __lasx_xvilvh_h (__m256i, __m256i);
__m256i __lasx_xvilvh_w (__m256i, __m256i);
__m256i __lasx_xvilvl_b (__m256i, __m256i);
__m256i __lasx_xvilvl_d (__m256i, __m256i);
__m256i __lasx_xvilvl_h (__m256i, __m256i);
__m256i __lasx_xvilvl_w (__m256i, __m256i);
__m256i __lasx_xvinsgr2vr_d (__m256i, long int, imm0_3);
__m256i __lasx_xvinsgr2vr_w (__m256i, int, imm0_7);
__m256i __lasx_xvinsve0_d (__m256i, __m256i, imm0_3);
__m256i __lasx_xvinsve0_w (__m256i, __m256i, imm0_7);
__m256i __lasx_xvld (void *, imm_n2048_2047);
__m256i __lasx_xvldi (imm_n1024_1023);
__m256i __lasx_xvldrepl_b (void *, imm_n2048_2047);
__m256i __lasx_xvldrepl_d (void *, imm_n256_255);
__m256i __lasx_xvldrepl_h (void *, imm_n1024_1023);
__m256i __lasx_xvldrepl_w (void *, imm_n512_511);
__m256i __lasx_xvldx (void *, long int);
__m256i __lasx_xvmadd_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvmadd_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvmadd_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvmadd_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_d_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_d_wu (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_d_wu_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_h_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_h_bu (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_h_bu_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_q_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_q_du (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_q_du_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_w_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_w_hu (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwev_w_hu_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_d_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_d_wu (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_d_wu_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_h_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_h_bu (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_h_bu_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_q_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_q_du (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_q_du_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_w_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_w_hu (__m256i, __m256i, __m256i);
__m256i __lasx_xvmaddwod_w_hu_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvmax_b (__m256i, __m256i);
__m256i __lasx_xvmax_bu (__m256i, __m256i);
__m256i __lasx_xvmax_d (__m256i, __m256i);
__m256i __lasx_xvmax_du (__m256i, __m256i);
__m256i __lasx_xvmax_h (__m256i, __m256i);
__m256i __lasx_xvmax_hu (__m256i, __m256i);
__m256i __lasx_xvmaxi_b (__m256i, imm_n16_15);
__m256i __lasx_xvmaxi_bu (__m256i, imm0_31);
__m256i __lasx_xvmaxi_d (__m256i, imm_n16_15);
__m256i __lasx_xvmaxi_du (__m256i, imm0_31);
__m256i __lasx_xvmaxi_h (__m256i, imm_n16_15);
__m256i __lasx_xvmaxi_hu (__m256i, imm0_31);
__m256i __lasx_xvmaxi_w (__m256i, imm_n16_15);
__m256i __lasx_xvmaxi_wu (__m256i, imm0_31);
__m256i __lasx_xvmax_w (__m256i, __m256i);
__m256i __lasx_xvmax_wu (__m256i, __m256i);
__m256i __lasx_xvmin_b (__m256i, __m256i);
__m256i __lasx_xvmin_bu (__m256i, __m256i);
__m256i __lasx_xvmin_d (__m256i, __m256i);
__m256i __lasx_xvmin_du (__m256i, __m256i);
__m256i __lasx_xvmin_h (__m256i, __m256i);
__m256i __lasx_xvmin_hu (__m256i, __m256i);
__m256i __lasx_xvmini_b (__m256i, imm_n16_15);
__m256i __lasx_xvmini_bu (__m256i, imm0_31);
__m256i __lasx_xvmini_d (__m256i, imm_n16_15);
__m256i __lasx_xvmini_du (__m256i, imm0_31);
__m256i __lasx_xvmini_h (__m256i, imm_n16_15);
__m256i __lasx_xvmini_hu (__m256i, imm0_31);
__m256i __lasx_xvmini_w (__m256i, imm_n16_15);
__m256i __lasx_xvmini_wu (__m256i, imm0_31);
__m256i __lasx_xvmin_w (__m256i, __m256i);
__m256i __lasx_xvmin_wu (__m256i, __m256i);
__m256i __lasx_xvmod_b (__m256i, __m256i);
__m256i __lasx_xvmod_bu (__m256i, __m256i);
__m256i __lasx_xvmod_d (__m256i, __m256i);
__m256i __lasx_xvmod_du (__m256i, __m256i);
__m256i __lasx_xvmod_h (__m256i, __m256i);
__m256i __lasx_xvmod_hu (__m256i, __m256i);
__m256i __lasx_xvmod_w (__m256i, __m256i);
__m256i __lasx_xvmod_wu (__m256i, __m256i);
__m256i __lasx_xvmskgez_b (__m256i);
__m256i __lasx_xvmskltz_b (__m256i);
__m256i __lasx_xvmskltz_d (__m256i);
__m256i __lasx_xvmskltz_h (__m256i);
__m256i __lasx_xvmskltz_w (__m256i);
__m256i __lasx_xvmsknz_b (__m256i);
__m256i __lasx_xvmsub_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvmsub_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvmsub_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvmsub_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvmuh_b (__m256i, __m256i);
__m256i __lasx_xvmuh_bu (__m256i, __m256i);
__m256i __lasx_xvmuh_d (__m256i, __m256i);
__m256i __lasx_xvmuh_du (__m256i, __m256i);
__m256i __lasx_xvmuh_h (__m256i, __m256i);
__m256i __lasx_xvmuh_hu (__m256i, __m256i);
__m256i __lasx_xvmuh_w (__m256i, __m256i);
__m256i __lasx_xvmuh_wu (__m256i, __m256i);
__m256i __lasx_xvmul_b (__m256i, __m256i);
__m256i __lasx_xvmul_d (__m256i, __m256i);
__m256i __lasx_xvmul_h (__m256i, __m256i);
```

<!-- Bloque 0299, extend.texi 21517–21735 -->

<a id="bloque-0299"></a>

```c
__m256i __lasx_xvmul_w (__m256i, __m256i);
__m256i __lasx_xvmulwev_d_w (__m256i, __m256i);
__m256i __lasx_xvmulwev_d_wu (__m256i, __m256i);
__m256i __lasx_xvmulwev_d_wu_w (__m256i, __m256i);
__m256i __lasx_xvmulwev_h_b (__m256i, __m256i);
__m256i __lasx_xvmulwev_h_bu (__m256i, __m256i);
__m256i __lasx_xvmulwev_h_bu_b (__m256i, __m256i);
__m256i __lasx_xvmulwev_q_d (__m256i, __m256i);
__m256i __lasx_xvmulwev_q_du (__m256i, __m256i);
__m256i __lasx_xvmulwev_q_du_d (__m256i, __m256i);
__m256i __lasx_xvmulwev_w_h (__m256i, __m256i);
__m256i __lasx_xvmulwev_w_hu (__m256i, __m256i);
__m256i __lasx_xvmulwev_w_hu_h (__m256i, __m256i);
__m256i __lasx_xvmulwod_d_w (__m256i, __m256i);
__m256i __lasx_xvmulwod_d_wu (__m256i, __m256i);
__m256i __lasx_xvmulwod_d_wu_w (__m256i, __m256i);
__m256i __lasx_xvmulwod_h_b (__m256i, __m256i);
__m256i __lasx_xvmulwod_h_bu (__m256i, __m256i);
__m256i __lasx_xvmulwod_h_bu_b (__m256i, __m256i);
__m256i __lasx_xvmulwod_q_d (__m256i, __m256i);
__m256i __lasx_xvmulwod_q_du (__m256i, __m256i);
__m256i __lasx_xvmulwod_q_du_d (__m256i, __m256i);
__m256i __lasx_xvmulwod_w_h (__m256i, __m256i);
__m256i __lasx_xvmulwod_w_hu (__m256i, __m256i);
__m256i __lasx_xvmulwod_w_hu_h (__m256i, __m256i);
__m256i __lasx_xvneg_b (__m256i);
__m256i __lasx_xvneg_d (__m256i);
__m256i __lasx_xvneg_h (__m256i);
__m256i __lasx_xvneg_w (__m256i);
__m256i __lasx_xvnori_b (__m256i, imm0_255);
__m256i __lasx_xvnor_v (__m256i, __m256i);
__m256i __lasx_xvori_b (__m256i, imm0_255);
__m256i __lasx_xvorn_v (__m256i, __m256i);
__m256i __lasx_xvor_v (__m256i, __m256i);
__m256i __lasx_xvpackev_b (__m256i, __m256i);
__m256i __lasx_xvpackev_d (__m256i, __m256i);
__m256i __lasx_xvpackev_h (__m256i, __m256i);
__m256i __lasx_xvpackev_w (__m256i, __m256i);
__m256i __lasx_xvpackod_b (__m256i, __m256i);
__m256i __lasx_xvpackod_d (__m256i, __m256i);
__m256i __lasx_xvpackod_h (__m256i, __m256i);
__m256i __lasx_xvpackod_w (__m256i, __m256i);
__m256i __lasx_xvpcnt_b (__m256i);
__m256i __lasx_xvpcnt_d (__m256i);
__m256i __lasx_xvpcnt_h (__m256i);
__m256i __lasx_xvpcnt_w (__m256i);
__m256i __lasx_xvpermi_d (__m256i, imm0_255);
__m256i __lasx_xvpermi_q (__m256i, __m256i, imm0_255);
__m256i __lasx_xvpermi_w (__m256i, __m256i, imm0_255);
__m256i __lasx_xvperm_w (__m256i, __m256i);
__m256i __lasx_xvpickev_b (__m256i, __m256i);
__m256i __lasx_xvpickev_d (__m256i, __m256i);
__m256i __lasx_xvpickev_h (__m256i, __m256i);
__m256i __lasx_xvpickev_w (__m256i, __m256i);
__m256i __lasx_xvpickod_b (__m256i, __m256i);
__m256i __lasx_xvpickod_d (__m256i, __m256i);
__m256i __lasx_xvpickod_h (__m256i, __m256i);
__m256i __lasx_xvpickod_w (__m256i, __m256i);
long int __lasx_xvpickve2gr_d (__m256i, imm0_3);
unsigned long int __lasx_xvpickve2gr_du (__m256i, imm0_3);
int __lasx_xvpickve2gr_w (__m256i, imm0_7);
unsigned int __lasx_xvpickve2gr_wu (__m256i, imm0_7);
__m256i __lasx_xvpickve_d (__m256i, imm0_3);
__m256d __lasx_xvpickve_d_f (__m256d, imm0_3);
__m256i __lasx_xvpickve_w (__m256i, imm0_7);
__m256 __lasx_xvpickve_w_f (__m256, imm0_7);
__m256i __lasx_xvrepl128vei_b (__m256i, imm0_15);
__m256i __lasx_xvrepl128vei_d (__m256i, imm0_1);
__m256i __lasx_xvrepl128vei_h (__m256i, imm0_7);
__m256i __lasx_xvrepl128vei_w (__m256i, imm0_3);
__m256i __lasx_xvreplgr2vr_b (int);
__m256i __lasx_xvreplgr2vr_d (long int);
__m256i __lasx_xvreplgr2vr_h (int);
__m256i __lasx_xvreplgr2vr_w (int);
__m256i __lasx_xvrepli_b (imm_n512_511);
__m256i __lasx_xvrepli_d (imm_n512_511);
__m256i __lasx_xvrepli_h (imm_n512_511);
__m256i __lasx_xvrepli_w (imm_n512_511);
__m256i __lasx_xvreplve0_b (__m256i);
__m256i __lasx_xvreplve0_d (__m256i);
__m256i __lasx_xvreplve0_h (__m256i);
__m256i __lasx_xvreplve0_q (__m256i);
__m256i __lasx_xvreplve0_w (__m256i);
__m256i __lasx_xvreplve_b (__m256i, int);
__m256i __lasx_xvreplve_d (__m256i, int);
__m256i __lasx_xvreplve_h (__m256i, int);
__m256i __lasx_xvreplve_w (__m256i, int);
__m256i __lasx_xvrotr_b (__m256i, __m256i);
__m256i __lasx_xvrotr_d (__m256i, __m256i);
__m256i __lasx_xvrotr_h (__m256i, __m256i);
__m256i __lasx_xvrotri_b (__m256i, imm0_7);
__m256i __lasx_xvrotri_d (__m256i, imm0_63);
__m256i __lasx_xvrotri_h (__m256i, imm0_15);
__m256i __lasx_xvrotri_w (__m256i, imm0_31);
__m256i __lasx_xvrotr_w (__m256i, __m256i);
__m256i __lasx_xvsadd_b (__m256i, __m256i);
__m256i __lasx_xvsadd_bu (__m256i, __m256i);
__m256i __lasx_xvsadd_d (__m256i, __m256i);
__m256i __lasx_xvsadd_du (__m256i, __m256i);
__m256i __lasx_xvsadd_h (__m256i, __m256i);
__m256i __lasx_xvsadd_hu (__m256i, __m256i);
__m256i __lasx_xvsadd_w (__m256i, __m256i);
__m256i __lasx_xvsadd_wu (__m256i, __m256i);
__m256i __lasx_xvsat_b (__m256i, imm0_7);
__m256i __lasx_xvsat_bu (__m256i, imm0_7);
__m256i __lasx_xvsat_d (__m256i, imm0_63);
__m256i __lasx_xvsat_du (__m256i, imm0_63);
__m256i __lasx_xvsat_h (__m256i, imm0_15);
__m256i __lasx_xvsat_hu (__m256i, imm0_15);
__m256i __lasx_xvsat_w (__m256i, imm0_31);
__m256i __lasx_xvsat_wu (__m256i, imm0_31);
__m256i __lasx_xvseq_b (__m256i, __m256i);
__m256i __lasx_xvseq_d (__m256i, __m256i);
__m256i __lasx_xvseq_h (__m256i, __m256i);
__m256i __lasx_xvseqi_b (__m256i, imm_n16_15);
__m256i __lasx_xvseqi_d (__m256i, imm_n16_15);
__m256i __lasx_xvseqi_h (__m256i, imm_n16_15);
__m256i __lasx_xvseqi_w (__m256i, imm_n16_15);
__m256i __lasx_xvseq_w (__m256i, __m256i);
__m256i __lasx_xvshuf4i_b (__m256i, imm0_255);
__m256i __lasx_xvshuf4i_d (__m256i, __m256i, imm0_255);
__m256i __lasx_xvshuf4i_h (__m256i, imm0_255);
__m256i __lasx_xvshuf4i_w (__m256i, imm0_255);
__m256i __lasx_xvshuf_b (__m256i, __m256i, __m256i);
__m256i __lasx_xvshuf_d (__m256i, __m256i, __m256i);
__m256i __lasx_xvshuf_h (__m256i, __m256i, __m256i);
__m256i __lasx_xvshuf_w (__m256i, __m256i, __m256i);
__m256i __lasx_xvsigncov_b (__m256i, __m256i);
__m256i __lasx_xvsigncov_d (__m256i, __m256i);
__m256i __lasx_xvsigncov_h (__m256i, __m256i);
__m256i __lasx_xvsigncov_w (__m256i, __m256i);
__m256i __lasx_xvsle_b (__m256i, __m256i);
__m256i __lasx_xvsle_bu (__m256i, __m256i);
__m256i __lasx_xvsle_d (__m256i, __m256i);
__m256i __lasx_xvsle_du (__m256i, __m256i);
__m256i __lasx_xvsle_h (__m256i, __m256i);
__m256i __lasx_xvsle_hu (__m256i, __m256i);
__m256i __lasx_xvslei_b (__m256i, imm_n16_15);
__m256i __lasx_xvslei_bu (__m256i, imm0_31);
__m256i __lasx_xvslei_d (__m256i, imm_n16_15);
__m256i __lasx_xvslei_du (__m256i, imm0_31);
__m256i __lasx_xvslei_h (__m256i, imm_n16_15);
__m256i __lasx_xvslei_hu (__m256i, imm0_31);
__m256i __lasx_xvslei_w (__m256i, imm_n16_15);
__m256i __lasx_xvslei_wu (__m256i, imm0_31);
__m256i __lasx_xvsle_w (__m256i, __m256i);
__m256i __lasx_xvsle_wu (__m256i, __m256i);
__m256i __lasx_xvsll_b (__m256i, __m256i);
__m256i __lasx_xvsll_d (__m256i, __m256i);
__m256i __lasx_xvsll_h (__m256i, __m256i);
__m256i __lasx_xvslli_b (__m256i, imm0_7);
__m256i __lasx_xvslli_d (__m256i, imm0_63);
__m256i __lasx_xvslli_h (__m256i, imm0_15);
__m256i __lasx_xvslli_w (__m256i, imm0_31);
__m256i __lasx_xvsll_w (__m256i, __m256i);
__m256i __lasx_xvsllwil_du_wu (__m256i, imm0_31);
__m256i __lasx_xvsllwil_d_w (__m256i, imm0_31);
__m256i __lasx_xvsllwil_h_b (__m256i, imm0_7);
__m256i __lasx_xvsllwil_hu_bu (__m256i, imm0_7);
__m256i __lasx_xvsllwil_w_h (__m256i, imm0_15);
__m256i __lasx_xvsllwil_wu_hu (__m256i, imm0_15);
__m256i __lasx_xvslt_b (__m256i, __m256i);
__m256i __lasx_xvslt_bu (__m256i, __m256i);
__m256i __lasx_xvslt_d (__m256i, __m256i);
__m256i __lasx_xvslt_du (__m256i, __m256i);
__m256i __lasx_xvslt_h (__m256i, __m256i);
__m256i __lasx_xvslt_hu (__m256i, __m256i);
__m256i __lasx_xvslti_b (__m256i, imm_n16_15);
__m256i __lasx_xvslti_bu (__m256i, imm0_31);
__m256i __lasx_xvslti_d (__m256i, imm_n16_15);
__m256i __lasx_xvslti_du (__m256i, imm0_31);
__m256i __lasx_xvslti_h (__m256i, imm_n16_15);
__m256i __lasx_xvslti_hu (__m256i, imm0_31);
__m256i __lasx_xvslti_w (__m256i, imm_n16_15);
__m256i __lasx_xvslti_wu (__m256i, imm0_31);
__m256i __lasx_xvslt_w (__m256i, __m256i);
__m256i __lasx_xvslt_wu (__m256i, __m256i);
__m256i __lasx_xvsra_b (__m256i, __m256i);
__m256i __lasx_xvsra_d (__m256i, __m256i);
__m256i __lasx_xvsra_h (__m256i, __m256i);
__m256i __lasx_xvsrai_b (__m256i, imm0_7);
__m256i __lasx_xvsrai_d (__m256i, imm0_63);
__m256i __lasx_xvsrai_h (__m256i, imm0_15);
__m256i __lasx_xvsrai_w (__m256i, imm0_31);
__m256i __lasx_xvsran_b_h (__m256i, __m256i);
__m256i __lasx_xvsran_h_w (__m256i, __m256i);
__m256i __lasx_xvsrani_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvsrani_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvsrani_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvsrani_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvsran_w_d (__m256i, __m256i);
__m256i __lasx_xvsrar_b (__m256i, __m256i);
__m256i __lasx_xvsrar_d (__m256i, __m256i);
__m256i __lasx_xvsrar_h (__m256i, __m256i);
__m256i __lasx_xvsrari_b (__m256i, imm0_7);
__m256i __lasx_xvsrari_d (__m256i, imm0_63);
__m256i __lasx_xvsrari_h (__m256i, imm0_15);
__m256i __lasx_xvsrari_w (__m256i, imm0_31);
__m256i __lasx_xvsrarn_b_h (__m256i, __m256i);
__m256i __lasx_xvsrarn_h_w (__m256i, __m256i);
__m256i __lasx_xvsrarni_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvsrarni_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvsrarni_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvsrarni_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvsrarn_w_d (__m256i, __m256i);
__m256i __lasx_xvsrar_w (__m256i, __m256i);
__m256i __lasx_xvsra_w (__m256i, __m256i);
__m256i __lasx_xvsrl_b (__m256i, __m256i);
__m256i __lasx_xvsrl_d (__m256i, __m256i);
__m256i __lasx_xvsrl_h (__m256i, __m256i);
__m256i __lasx_xvsrli_b (__m256i, imm0_7);
__m256i __lasx_xvsrli_d (__m256i, imm0_63);
__m256i __lasx_xvsrli_h (__m256i, imm0_15);
__m256i __lasx_xvsrli_w (__m256i, imm0_31);
__m256i __lasx_xvsrln_b_h (__m256i, __m256i);
__m256i __lasx_xvsrln_h_w (__m256i, __m256i);
__m256i __lasx_xvsrlni_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvsrlni_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvsrlni_h_w (__m256i, __m256i, imm0_31);
```

<!-- Bloque 0300, extend.texi 21736–21864 -->

<a id="bloque-0300"></a>

```c
__m256i __lasx_xvsrlni_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvsrln_w_d (__m256i, __m256i);
__m256i __lasx_xvsrlr_b (__m256i, __m256i);
__m256i __lasx_xvsrlr_d (__m256i, __m256i);
__m256i __lasx_xvsrlr_h (__m256i, __m256i);
__m256i __lasx_xvsrlri_b (__m256i, imm0_7);
__m256i __lasx_xvsrlri_d (__m256i, imm0_63);
__m256i __lasx_xvsrlri_h (__m256i, imm0_15);
__m256i __lasx_xvsrlri_w (__m256i, imm0_31);
__m256i __lasx_xvsrlrn_b_h (__m256i, __m256i);
__m256i __lasx_xvsrlrn_h_w (__m256i, __m256i);
__m256i __lasx_xvsrlrni_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvsrlrni_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvsrlrni_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvsrlrni_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvsrlrn_w_d (__m256i, __m256i);
__m256i __lasx_xvsrlr_w (__m256i, __m256i);
__m256i __lasx_xvsrl_w (__m256i, __m256i);
__m256i __lasx_xvssran_b_h (__m256i, __m256i);
__m256i __lasx_xvssran_bu_h (__m256i, __m256i);
__m256i __lasx_xvssran_hu_w (__m256i, __m256i);
__m256i __lasx_xvssran_h_w (__m256i, __m256i);
__m256i __lasx_xvssrani_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrani_bu_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrani_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrani_du_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrani_hu_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrani_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrani_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrani_wu_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssran_w_d (__m256i, __m256i);
__m256i __lasx_xvssran_wu_d (__m256i, __m256i);
__m256i __lasx_xvssrarn_b_h (__m256i, __m256i);
__m256i __lasx_xvssrarn_bu_h (__m256i, __m256i);
__m256i __lasx_xvssrarn_hu_w (__m256i, __m256i);
__m256i __lasx_xvssrarn_h_w (__m256i, __m256i);
__m256i __lasx_xvssrarni_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrarni_bu_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrarni_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrarni_du_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrarni_hu_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrarni_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrarni_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrarni_wu_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrarn_w_d (__m256i, __m256i);
__m256i __lasx_xvssrarn_wu_d (__m256i, __m256i);
__m256i __lasx_xvssrln_b_h (__m256i, __m256i);
__m256i __lasx_xvssrln_bu_h (__m256i, __m256i);
__m256i __lasx_xvssrln_hu_w (__m256i, __m256i);
__m256i __lasx_xvssrln_h_w (__m256i, __m256i);
__m256i __lasx_xvssrlni_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrlni_bu_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrlni_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrlni_du_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrlni_hu_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrlni_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrlni_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrlni_wu_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrln_w_d (__m256i, __m256i);
__m256i __lasx_xvssrln_wu_d (__m256i, __m256i);
__m256i __lasx_xvssrlrn_b_h (__m256i, __m256i);
__m256i __lasx_xvssrlrn_bu_h (__m256i, __m256i);
__m256i __lasx_xvssrlrn_hu_w (__m256i, __m256i);
__m256i __lasx_xvssrlrn_h_w (__m256i, __m256i);
__m256i __lasx_xvssrlrni_b_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrlrni_bu_h (__m256i, __m256i, imm0_15);
__m256i __lasx_xvssrlrni_d_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrlrni_du_q (__m256i, __m256i, imm0_127);
__m256i __lasx_xvssrlrni_hu_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrlrni_h_w (__m256i, __m256i, imm0_31);
__m256i __lasx_xvssrlrni_w_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrlrni_wu_d (__m256i, __m256i, imm0_63);
__m256i __lasx_xvssrlrn_w_d (__m256i, __m256i);
__m256i __lasx_xvssrlrn_wu_d (__m256i, __m256i);
__m256i __lasx_xvssub_b (__m256i, __m256i);
__m256i __lasx_xvssub_bu (__m256i, __m256i);
__m256i __lasx_xvssub_d (__m256i, __m256i);
__m256i __lasx_xvssub_du (__m256i, __m256i);
__m256i __lasx_xvssub_h (__m256i, __m256i);
__m256i __lasx_xvssub_hu (__m256i, __m256i);
__m256i __lasx_xvssub_w (__m256i, __m256i);
__m256i __lasx_xvssub_wu (__m256i, __m256i);
void __lasx_xvst (__m256i, void *, imm_n2048_2047);
void __lasx_xvstelm_b (__m256i, void *, imm_n128_127, imm0_31);
void __lasx_xvstelm_d (__m256i, void *, imm_n128_127, imm0_3);
void __lasx_xvstelm_h (__m256i, void *, imm_n128_127, imm0_15);
void __lasx_xvstelm_w (__m256i, void *, imm_n128_127, imm0_7);
void __lasx_xvstx (__m256i, void *, long int);
__m256i __lasx_xvsub_b (__m256i, __m256i);
__m256i __lasx_xvsub_d (__m256i, __m256i);
__m256i __lasx_xvsub_h (__m256i, __m256i);
__m256i __lasx_xvsubi_bu (__m256i, imm0_31);
__m256i __lasx_xvsubi_du (__m256i, imm0_31);
__m256i __lasx_xvsubi_hu (__m256i, imm0_31);
__m256i __lasx_xvsubi_wu (__m256i, imm0_31);
__m256i __lasx_xvsub_q (__m256i, __m256i);
__m256i __lasx_xvsub_w (__m256i, __m256i);
__m256i __lasx_xvsubwev_d_w (__m256i, __m256i);
__m256i __lasx_xvsubwev_d_wu (__m256i, __m256i);
__m256i __lasx_xvsubwev_h_b (__m256i, __m256i);
__m256i __lasx_xvsubwev_h_bu (__m256i, __m256i);
__m256i __lasx_xvsubwev_q_d (__m256i, __m256i);
__m256i __lasx_xvsubwev_q_du (__m256i, __m256i);
__m256i __lasx_xvsubwev_w_h (__m256i, __m256i);
__m256i __lasx_xvsubwev_w_hu (__m256i, __m256i);
__m256i __lasx_xvsubwod_d_w (__m256i, __m256i);
__m256i __lasx_xvsubwod_d_wu (__m256i, __m256i);
__m256i __lasx_xvsubwod_h_b (__m256i, __m256i);
__m256i __lasx_xvsubwod_h_bu (__m256i, __m256i);
__m256i __lasx_xvsubwod_q_d (__m256i, __m256i);
__m256i __lasx_xvsubwod_q_du (__m256i, __m256i);
__m256i __lasx_xvsubwod_w_h (__m256i, __m256i);
__m256i __lasx_xvsubwod_w_hu (__m256i, __m256i);
__m256i __lasx_xvxori_b (__m256i, imm0_255);
__m256i __lasx_xvxor_v (__m256i, __m256i);
```

<!-- @node Directly-mapped ASX Division Builtin Functions -->

<!-- @subsubsection Directly-mapped ASX Division Builtin Functions -->

#### Funciones integradas ASX de correspondencia directa para división

Estas funciones intrínsecas están disponibles al incluir `lasxintrin.h` y usar `-mfrecipe` y `-mlasx`.

```c
__m256d __lasx_xvfrecipe_d (__m256d);
__m256 __lasx_xvfrecipe_s (__m256);
__m256d __lasx_xvfrsqrte_d (__m256d);
__m256 __lasx_xvfrsqrte_s (__m256);
```

<!-- Bloque 0301, extend.texi 21865–22156 -->

<a id="bloque-0301"></a>

<!-- @node Directly-mapped SX and ASX Conversion Builtin Functions -->

<!-- @subsubsection Directly-mapped SX and ASX Conversion Builtin Functions -->

#### Funciones integradas de conversión de correspondencia directa entre SX y ASX

Por comodidad, se ha incorporado `lsxintrin.h` en `lasxintrin.h` y se han añadido 18 funciones de interfaz para convertir vectores de 128 y 256 bits. Se habilitan con la opción `-mlasx`.

```c
__m256 __lasx_cast_128_s (__m128);
__m256d __lasx_cast_128_d (__m128d);
__m256i __lasx_cast_128 (__m128i);
__m256 __lasx_concat_128_s (__m128, __m128);
__m256d __lasx_concat_128_d (__m128d, __m128d);
__m256i __lasx_concat_128 (__m128i, __m128i);
__m128 __lasx_extract_128_lo_s (__m256);
__m128 __lasx_extract_128_hi_s (__m256);
__m128d __lasx_extract_128_lo_d (__m256d);
__m128d __lasx_extract_128_hi_d (__m256d);
__m128i __lasx_extract_128_lo (__m256i);
__m128i __lasx_extract_128_hi (__m256i);
__m256 __lasx_insert_128_lo_s (__m256, __m128);
__m256 __lasx_insert_128_hi_s (__m256, __m128);
__m256d __lasx_insert_128_lo_d (__m256d, __m128d);
__m256d __lasx_insert_128_hi_d (__m256d, __m128d);
__m256i __lasx_insert_128_lo (__m256i, __m128i);
__m256i __lasx_insert_128_hi (__m256i, __m128i);
```

Si GCC no admite las interfaces de conversión entre 128 y 256 bits, utilícese el código siguiente como sustituto equivalente.

```c

  #ifndef __loongarch_asx_sx_conv

  #include <lasxintrin.h>
  #include <lsxintrin.h>
  __m256 inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_cast_128_s (__m128 src)
  {
    __m256 dest;
    asm ("" : "=f"(dest) : "0"(src));
    return dest;
  }

  __m256d inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_cast_128_d (__m128d src)
  {
    __m256d dest;
    asm	("" : "=f"(dest) : "0"(src));
    return dest;
  }

  __m256i inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_cast_128 (__m128i src)
  {
    __m256i dest;
    asm	("" : "=f"(dest) : "0"(src));
    return dest;
  }

  __m256 inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_concat_128_s (__m128 src1, __m128 src2)
  {
    __m256 dest;
    asm	("xvpermi.q %u0,%u2,0x02\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256d inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_concat_128_d (__m128d src1, __m128d src2)
  {
    __m256d dest;
    asm	("xvpermi.q %u0,%u2,0x02\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256i inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_concat_128 (__m128i src1, __m128i src2)
  {
    __m256i dest;
    asm	("xvpermi.q %u0,%u2,0x02\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m128 inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_extract_128_lo_s (__m256 src)
  {
    __m128 dest;
    asm	("" : "=f"(dest) : "0"(src));
    return dest;
  }

  __m128d inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_extract_128_lo_d (__m256d src)
  {
    __m128d dest;
    asm	("" : "=f"(dest) : "0"(src));
    return dest;
  }

  __m128i inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_extract_128_lo (__m256i src)
  {
    __m128i dest;
    asm	("" : "=f"(dest) : "0"(src));
    return dest;
  }

  __m128 inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_extract_128_hi_s (__m256 src)
  {
    __m128 dest;
    asm	("xvpermi.d %u0,%u1,0xe\n"
          : "=f"(dest)
          : "f"(src));
    return dest;
  }

  __m128d inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_extract_128_hi_d (__m256d src)
  {
    __m128d dest;
    asm	("xvpermi.d %u0,%u1,0xe\n"
          : "=f"(dest)
          : "f"(src));
    return dest;
  }

  __m128i inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_extract_128_hi (__m256i src)
  {
    __m128i dest;
    asm	("xvpermi.d %u0,%u1,0xe\n"
          : "=f"(dest)
          : "f"(src));
    return dest;
  }

  __m256 inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_insert_128_lo_s (__m256 src1, __m128 src2)
  {
    __m256 dest;
    asm	("xvpermi.q %u0,%u2,0x30\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256d inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_insert_128_lo_d (__m256d a, __m128d b)
  {
    __m256d dest;
    asm	("xvpermi.q %u0,%u2,0x30\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256i inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_insert_128_lo (__m256i src1, __m128i src2)
  {
    __m256i dest;
    asm	("xvpermi.q %u0,%u2,0x30\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256 inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_insert_128_hi_s (__m256 src1, __m128 src2)
  {
    __m256 dest;
    asm	("xvpermi.q %u0,%u2,0x02\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256d inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_insert_128_hi_d (__m256d src1, __m128d src2)
  {
    __m256d dest;
    asm	("xvpermi.q %u0,%u2,0x02\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }

  __m256i inline __attribute__((__gnu_inline__, __always_inline__, __artificial__))
  __lasx_insert_128_hi (__m256i src1, __m128i src2)
  {
    __m256i dest;
    asm	("xvpermi.q %u0,%u2,0x02\n"
          : "=f"(dest)
          : "0"(src1), "f"(src2));
    return dest;
  }
  #endif

```

**Nota editorial:** en el ejemplo original, `__lasx_insert_128_lo_d` declara los parámetros `a` y `b`, pero el cuerpo usa `src1` y `src2`. El ejemplo se conserva tal como figura en la fuente.

<!-- @node MIPS DSP Built-in Functions -->

<!-- @subsection MIPS DSP Built-in Functions -->

### 7.13.15. Funciones integradas DSP de MIPS

La extensión específica de aplicación DSP de MIPS (ASE) incluye instrucciones diseñadas para mejorar el rendimiento de las aplicaciones de procesamiento digital de señales y multimedia. Estas instrucciones operan con datos enteros empaquetados de 8 o 16 bits y con datos fraccionarios Q7, Q15 y Q31.

GCC admite las operaciones DSP de MIPS mediante las [extensiones vectoriales genéricas](#78-uso-de-instrucciones-vectoriales-mediante-funciones-integradas) y un conjunto de funciones integradas específicas de MIPS. La opción de línea de órdenes `-mdsp` habilita ambos mecanismos.

La revisión 2 de la ASE se introdujo en el segundo semestre de 2006. Añade instrucciones a la ASE original y, por lo demás, mantiene la compatibilidad con ella. Para seleccionar la revisión 2, úsese la opción de línea de órdenes `-mdspr2`, que implica `-mdsp`.

Los bits `SCOUNT` y `POS` del registro de control de DSP son globales. Las instrucciones `WRDSP`, `EXTPDP`, `EXTPDPV` y `MTHLIP` modifican esos bits. Durante la optimización, el compilador no elimina estas instrucciones ni las llamadas a funciones que las contienen.

Por ahora, GCC solo admite operaciones sobre vectores de 32 bits. El tipo vectorial para enteros de 8 bits suele denominarse `v4i8`; el de Q7, `v4q7`; el de enteros de 16 bits, `v2i16`; y el de Q15, `v2q15`. En C se pueden definir así:

```c
typedef signed char v4i8 __attribute__ ((vector_size(4)));
typedef signed char v4q7 __attribute__ ((vector_size(4)));
typedef short v2i16 __attribute__ ((vector_size(4)));
typedef short v2q15 __attribute__ ((vector_size(4)));
```

Los valores de los tipos `v4i8`, `v4q7`, `v2i16` y `v2q15` se inicializan del mismo modo que los agregados. Por ejemplo:

```c
v4i8 a = {1, 2, 3, 4};
v4i8 b;
b = (v4i8) {5, 6, 7, 8};

v2q15 c = {0x0fcb, 0x3a75};
v2q15 d;
d = (v2q15) {0.1234 * 0x1.0p15, 0.4567 * 0x1.0p15};
```

**Nota:** el orden de bytes de la CPU determina cómo se empaquetan los valores. En objetivos de orden ascendente de bytes (*little-endian*), el primer valor es el menos significativo y el último es el más significativo. En los objetivos de orden descendente (*big-endian*) se aplica el orden contrario. Por ejemplo, el código anterior asigna al byte menos significativo de `a` el valor `1` en los primeros y el valor `4` en los segundos.

**Nota:** los valores Q7, Q15 y Q31 deben inicializarse con su representación entera. Como se muestra en el ejemplo, la representación entera de un valor Q7 se obtiene multiplicando el valor fraccionario por `0x1.0p7`. Los factores correspondientes para Q15 y Q31 son `0x1.0p15` y `0x1.0p31`, respectivamente.

La tabla siguiente enumera las operaciones con `v4i8` y `v2q15` que admite el hardware. `a` y `b` son valores `v4i8`, y `c` y `d` son valores `v2q15`.

| Código C | Instrucción MIPS |
|---|---|
| `a + b` | `addu.qb` |
| `c + d` | `addq.ph` |
| `a - b` | `subu.qb` |
| `c - d` | `subq.ph` |

La tabla siguiente recoge la operación con `v2i16` que admite el hardware con la revisión 2 de la ASE DSP. `e` y `f` son valores `v2i16`.

<!-- Bloque 0302, extend.texi 22157–22401 -->

<a id="bloque-0302"></a>

| Código C | Instrucción MIPS |
|---|---|
| `e * f` | `mul.ph` |

Para describir las funciones integradas DSP, conviene definir primero los tipos siguientes:

```c
typedef int q31;
typedef int i32;
typedef unsigned int ui32;
typedef long long a64;
```

`q31` e `i32` equivalen a `int`, pero `q31` indica un valor fraccionario Q31 e `i32` indica un entero de 32 bits. Del mismo modo, `a64` equivale a `long long`, pero se usa para los valores que se depositan en uno de los cuatro acumuladores DSP (`$ac0`, `$ac1`, `$ac2` o `$ac3`).

Algunas funciones integradas prefieren o exigen valores inmediatos como parámetros, porque las instrucciones DSP correspondientes aceptan tanto inmediatos como operandos de registro, o bien solo inmediatos. A continuación se enumeran los parámetros inmediatos.

- `imm0_3`: de 0 a 3.
- `imm0_7`: de 0 a 7.
- `imm0_15`: de 0 a 15.
- `imm0_31`: de 0 a 31.
- `imm0_63`: de 0 a 63.
- `imm0_255`: de 0 a 255.
- `imm_n32_31`: de -32 a 31.
- `imm_n512_511`: de -512 a 511.

Las siguientes funciones integradas se corresponden directamente con instrucciones concretas de MIPS DSP. Para conocer el efecto de cada instrucción, consúltese la especificación de la arquitectura.

```c
v2q15 __builtin_mips_addq_ph (v2q15, v2q15);
v2q15 __builtin_mips_addq_s_ph (v2q15, v2q15);
q31 __builtin_mips_addq_s_w (q31, q31);
v4i8 __builtin_mips_addu_qb (v4i8, v4i8);
v4i8 __builtin_mips_addu_s_qb (v4i8, v4i8);
v2q15 __builtin_mips_subq_ph (v2q15, v2q15);
v2q15 __builtin_mips_subq_s_ph (v2q15, v2q15);
q31 __builtin_mips_subq_s_w (q31, q31);
v4i8 __builtin_mips_subu_qb (v4i8, v4i8);
v4i8 __builtin_mips_subu_s_qb (v4i8, v4i8);
i32 __builtin_mips_addsc (i32, i32);
i32 __builtin_mips_addwc (i32, i32);
i32 __builtin_mips_modsub (i32, i32);
i32 __builtin_mips_raddu_w_qb (v4i8);
v2q15 __builtin_mips_absq_s_ph (v2q15);
q31 __builtin_mips_absq_s_w (q31);
v4i8 __builtin_mips_precrq_qb_ph (v2q15, v2q15);
v2q15 __builtin_mips_precrq_ph_w (q31, q31);
v2q15 __builtin_mips_precrq_rs_ph_w (q31, q31);
v4i8 __builtin_mips_precrqu_s_qb_ph (v2q15, v2q15);
q31 __builtin_mips_preceq_w_phl (v2q15);
q31 __builtin_mips_preceq_w_phr (v2q15);
v2q15 __builtin_mips_precequ_ph_qbl (v4i8);
v2q15 __builtin_mips_precequ_ph_qbr (v4i8);
v2q15 __builtin_mips_precequ_ph_qbla (v4i8);
v2q15 __builtin_mips_precequ_ph_qbra (v4i8);
v2q15 __builtin_mips_preceu_ph_qbl (v4i8);
v2q15 __builtin_mips_preceu_ph_qbr (v4i8);
v2q15 __builtin_mips_preceu_ph_qbla (v4i8);
v2q15 __builtin_mips_preceu_ph_qbra (v4i8);
v4i8 __builtin_mips_shll_qb (v4i8, imm0_7);
v4i8 __builtin_mips_shll_qb (v4i8, i32);
v2q15 __builtin_mips_shll_ph (v2q15, imm0_15);
v2q15 __builtin_mips_shll_ph (v2q15, i32);
v2q15 __builtin_mips_shll_s_ph (v2q15, imm0_15);
v2q15 __builtin_mips_shll_s_ph (v2q15, i32);
q31 __builtin_mips_shll_s_w (q31, imm0_31);
q31 __builtin_mips_shll_s_w (q31, i32);
v4i8 __builtin_mips_shrl_qb (v4i8, imm0_7);
v4i8 __builtin_mips_shrl_qb (v4i8, i32);
v2q15 __builtin_mips_shra_ph (v2q15, imm0_15);
v2q15 __builtin_mips_shra_ph (v2q15, i32);
v2q15 __builtin_mips_shra_r_ph (v2q15, imm0_15);
v2q15 __builtin_mips_shra_r_ph (v2q15, i32);
q31 __builtin_mips_shra_r_w (q31, imm0_31);
q31 __builtin_mips_shra_r_w (q31, i32);
v2q15 __builtin_mips_muleu_s_ph_qbl (v4i8, v2q15);
v2q15 __builtin_mips_muleu_s_ph_qbr (v4i8, v2q15);
v2q15 __builtin_mips_mulq_rs_ph (v2q15, v2q15);
q31 __builtin_mips_muleq_s_w_phl (v2q15, v2q15);
q31 __builtin_mips_muleq_s_w_phr (v2q15, v2q15);
a64 __builtin_mips_dpau_h_qbl (a64, v4i8, v4i8);
a64 __builtin_mips_dpau_h_qbr (a64, v4i8, v4i8);
a64 __builtin_mips_dpsu_h_qbl (a64, v4i8, v4i8);
a64 __builtin_mips_dpsu_h_qbr (a64, v4i8, v4i8);
a64 __builtin_mips_dpaq_s_w_ph (a64, v2q15, v2q15);
a64 __builtin_mips_dpaq_sa_l_w (a64, q31, q31);
a64 __builtin_mips_dpsq_s_w_ph (a64, v2q15, v2q15);
a64 __builtin_mips_dpsq_sa_l_w (a64, q31, q31);
a64 __builtin_mips_mulsaq_s_w_ph (a64, v2q15, v2q15);
a64 __builtin_mips_maq_s_w_phl (a64, v2q15, v2q15);
a64 __builtin_mips_maq_s_w_phr (a64, v2q15, v2q15);
a64 __builtin_mips_maq_sa_w_phl (a64, v2q15, v2q15);
a64 __builtin_mips_maq_sa_w_phr (a64, v2q15, v2q15);
i32 __builtin_mips_bitrev (i32);
i32 __builtin_mips_insv (i32, i32);
v4i8 __builtin_mips_repl_qb (imm0_255);
v4i8 __builtin_mips_repl_qb (i32);
v2q15 __builtin_mips_repl_ph (imm_n512_511);
v2q15 __builtin_mips_repl_ph (i32);
void __builtin_mips_cmpu_eq_qb (v4i8, v4i8);
void __builtin_mips_cmpu_lt_qb (v4i8, v4i8);
void __builtin_mips_cmpu_le_qb (v4i8, v4i8);
i32 __builtin_mips_cmpgu_eq_qb (v4i8, v4i8);
i32 __builtin_mips_cmpgu_lt_qb (v4i8, v4i8);
i32 __builtin_mips_cmpgu_le_qb (v4i8, v4i8);
void __builtin_mips_cmp_eq_ph (v2q15, v2q15);
void __builtin_mips_cmp_lt_ph (v2q15, v2q15);
void __builtin_mips_cmp_le_ph (v2q15, v2q15);
v4i8 __builtin_mips_pick_qb (v4i8, v4i8);
v2q15 __builtin_mips_pick_ph (v2q15, v2q15);
v2q15 __builtin_mips_packrl_ph (v2q15, v2q15);
i32 __builtin_mips_extr_w (a64, imm0_31);
i32 __builtin_mips_extr_w (a64, i32);
i32 __builtin_mips_extr_r_w (a64, imm0_31);
i32 __builtin_mips_extr_s_h (a64, i32);
i32 __builtin_mips_extr_rs_w (a64, imm0_31);
i32 __builtin_mips_extr_rs_w (a64, i32);
i32 __builtin_mips_extr_s_h (a64, imm0_31);
i32 __builtin_mips_extr_r_w (a64, i32);
i32 __builtin_mips_extp (a64, imm0_31);
i32 __builtin_mips_extp (a64, i32);
i32 __builtin_mips_extpdp (a64, imm0_31);
i32 __builtin_mips_extpdp (a64, i32);
a64 __builtin_mips_shilo (a64, imm_n32_31);
a64 __builtin_mips_shilo (a64, i32);
a64 __builtin_mips_mthlip (a64, i32);
void __builtin_mips_wrdsp (i32, imm0_63);
i32 __builtin_mips_rddsp (imm0_63);
i32 __builtin_mips_lbux (void *, i32);
i32 __builtin_mips_lhx (void *, i32);
i32 __builtin_mips_lwx (void *, i32);
a64 __builtin_mips_ldx (void *, i32); /* MIPS64 only */
i32 __builtin_mips_bposge32 (void);
a64 __builtin_mips_madd (a64, i32, i32);
a64 __builtin_mips_maddu (a64, ui32, ui32);
a64 __builtin_mips_msub (a64, i32, i32);
a64 __builtin_mips_msubu (a64, ui32, ui32);
a64 __builtin_mips_mult (i32, i32);
a64 __builtin_mips_multu (ui32, ui32);
```

Las siguientes funciones integradas se corresponden directamente con instrucciones concretas de la revisión 2 de MIPS DSP. Para conocer el efecto de cada instrucción, consúltese la especificación de la arquitectura.

```c
v4q7 __builtin_mips_absq_s_qb (v4q7);
v2i16 __builtin_mips_addu_ph (v2i16, v2i16);
v2i16 __builtin_mips_addu_s_ph (v2i16, v2i16);
v4i8 __builtin_mips_adduh_qb (v4i8, v4i8);
v4i8 __builtin_mips_adduh_r_qb (v4i8, v4i8);
i32 __builtin_mips_append (i32, i32, imm0_31);
i32 __builtin_mips_balign (i32, i32, imm0_3);
i32 __builtin_mips_cmpgdu_eq_qb (v4i8, v4i8);
i32 __builtin_mips_cmpgdu_lt_qb (v4i8, v4i8);
i32 __builtin_mips_cmpgdu_le_qb (v4i8, v4i8);
a64 __builtin_mips_dpa_w_ph (a64, v2i16, v2i16);
a64 __builtin_mips_dps_w_ph (a64, v2i16, v2i16);
v2i16 __builtin_mips_mul_ph (v2i16, v2i16);
v2i16 __builtin_mips_mul_s_ph (v2i16, v2i16);
q31 __builtin_mips_mulq_rs_w (q31, q31);
v2q15 __builtin_mips_mulq_s_ph (v2q15, v2q15);
q31 __builtin_mips_mulq_s_w (q31, q31);
a64 __builtin_mips_mulsa_w_ph (a64, v2i16, v2i16);
v4i8 __builtin_mips_precr_qb_ph (v2i16, v2i16);
v2i16 __builtin_mips_precr_sra_ph_w (i32, i32, imm0_31);
v2i16 __builtin_mips_precr_sra_r_ph_w (i32, i32, imm0_31);
i32 __builtin_mips_prepend (i32, i32, imm0_31);
v4i8 __builtin_mips_shra_qb (v4i8, imm0_7);
v4i8 __builtin_mips_shra_r_qb (v4i8, imm0_7);
v4i8 __builtin_mips_shra_qb (v4i8, i32);
v4i8 __builtin_mips_shra_r_qb (v4i8, i32);
v2i16 __builtin_mips_shrl_ph (v2i16, imm0_15);
v2i16 __builtin_mips_shrl_ph (v2i16, i32);
v2i16 __builtin_mips_subu_ph (v2i16, v2i16);
v2i16 __builtin_mips_subu_s_ph (v2i16, v2i16);
v4i8 __builtin_mips_subuh_qb (v4i8, v4i8);
v4i8 __builtin_mips_subuh_r_qb (v4i8, v4i8);
v2q15 __builtin_mips_addqh_ph (v2q15, v2q15);
v2q15 __builtin_mips_addqh_r_ph (v2q15, v2q15);
q31 __builtin_mips_addqh_w (q31, q31);
q31 __builtin_mips_addqh_r_w (q31, q31);
v2q15 __builtin_mips_subqh_ph (v2q15, v2q15);
v2q15 __builtin_mips_subqh_r_ph (v2q15, v2q15);
q31 __builtin_mips_subqh_w (q31, q31);
q31 __builtin_mips_subqh_r_w (q31, q31);
a64 __builtin_mips_dpax_w_ph (a64, v2i16, v2i16);
a64 __builtin_mips_dpsx_w_ph (a64, v2i16, v2i16);
a64 __builtin_mips_dpaqx_s_w_ph (a64, v2q15, v2q15);
a64 __builtin_mips_dpaqx_sa_w_ph (a64, v2q15, v2q15);
a64 __builtin_mips_dpsqx_s_w_ph (a64, v2q15, v2q15);
a64 __builtin_mips_dpsqx_sa_w_ph (a64, v2q15, v2q15);
```

<!-- @node MIPS Paired-Single Support -->

<!-- @subsection MIPS Paired-Single Support -->

### 7.13.16. Compatibilidad con pares de precisión simple en MIPS

La arquitectura MIPS64 incluye instrucciones que operan sobre pares de valores de coma flotante de precisión simple. Cada par se empaqueta en un registro de coma flotante de 64 bits. Uno de sus elementos se denomina «mitad superior» y el otro, «mitad inferior».

GCC admite operaciones sobre estos pares mediante las [extensiones vectoriales genéricas](#78-uso-de-instrucciones-vectoriales-mediante-funciones-integradas) y un conjunto de funciones integradas específicas de MIPS. La opción de línea de órdenes `-mpaired-single` habilita ambos mecanismos.

El tipo vectorial asociado a estos pares suele denominarse `v2sf`. En C puede definirse así:

```c
typedef float v2sf __attribute__ ((vector_size (8)));
```

Los valores `v2sf` se inicializan del mismo modo que los agregados. Por ejemplo:

```c
v2sf a = {1.5, 9.1};
v2sf b;
float e, f;
b = (v2sf) {e, f};
```

**Nota:** el orden de bytes de la CPU determina qué valor se almacena en la mitad superior del registro y cuál en la inferior. En objetivos *little-endian*, el primer valor ocupa la mitad inferior y el segundo, la superior. En objetivos *big-endian*, el orden se invierte. Por ejemplo, el código anterior asigna a la mitad inferior de `a` el valor `1.5` en los primeros y el valor `9.1` en los segundos.

<!-- Bloque 0303, extend.texi 22402–22641 -->

<a id="bloque-0303"></a>

<!-- @node MIPS Loongson Built-in Functions -->

<!-- @subsection MIPS Loongson Built-in Functions -->

### 7.13.17. Funciones integradas de MIPS Loongson

GCC proporciona funciones intrínsecas para acceder a las instrucciones SIMD de los procesadores Loongson-2E y Loongson-2F de ST Microelectronics. Estas funciones, disponibles al incluir la cabecera `loongson.h`, operan sobre los siguientes tipos vectoriales de 64 bits:

- `uint8x8_t`: vector de ocho enteros sin signo de 8 bits.

- `uint16x4_t`: vector de cuatro enteros sin signo de 16 bits.

- `uint32x2_t`: vector de dos enteros sin signo de 32 bits.

- `int8x8_t`: vector de ocho enteros con signo de 8 bits.

- `int16x4_t`: vector de cuatro enteros con signo de 16 bits.

- `int32x2_t`: vector de dos enteros con signo de 32 bits.

A continuación se enumeran las funciones intrínsecas disponibles. Cada una recibe el nombre de la instrucción de máquina correspondiente, con sufijos cuando sea necesario para distinguir funciones que se expanden a la misma instrucción, pero cuyos argumentos tienen tipos distintos. Para conocer el efecto de cada instrucción, consúltese la documentación de la arquitectura.

```c
int16x4_t packsswh (int32x2_t s, int32x2_t t);
int8x8_t packsshb (int16x4_t s, int16x4_t t);
uint8x8_t packushb (uint16x4_t s, uint16x4_t t);
uint32x2_t paddw_u (uint32x2_t s, uint32x2_t t);
uint16x4_t paddh_u (uint16x4_t s, uint16x4_t t);
uint8x8_t paddb_u (uint8x8_t s, uint8x8_t t);
int32x2_t paddw_s (int32x2_t s, int32x2_t t);
int16x4_t paddh_s (int16x4_t s, int16x4_t t);
int8x8_t paddb_s (int8x8_t s, int8x8_t t);
uint64_t paddd_u (uint64_t s, uint64_t t);
int64_t paddd_s (int64_t s, int64_t t);
int16x4_t paddsh (int16x4_t s, int16x4_t t);
int8x8_t paddsb (int8x8_t s, int8x8_t t);
uint16x4_t paddush (uint16x4_t s, uint16x4_t t);
uint8x8_t paddusb (uint8x8_t s, uint8x8_t t);
uint64_t pandn_ud (uint64_t s, uint64_t t);
uint32x2_t pandn_uw (uint32x2_t s, uint32x2_t t);
uint16x4_t pandn_uh (uint16x4_t s, uint16x4_t t);
uint8x8_t pandn_ub (uint8x8_t s, uint8x8_t t);
int64_t pandn_sd (int64_t s, int64_t t);
int32x2_t pandn_sw (int32x2_t s, int32x2_t t);
int16x4_t pandn_sh (int16x4_t s, int16x4_t t);
int8x8_t pandn_sb (int8x8_t s, int8x8_t t);
uint16x4_t pavgh (uint16x4_t s, uint16x4_t t);
uint8x8_t pavgb (uint8x8_t s, uint8x8_t t);
uint32x2_t pcmpeqw_u (uint32x2_t s, uint32x2_t t);
uint16x4_t pcmpeqh_u (uint16x4_t s, uint16x4_t t);
uint8x8_t pcmpeqb_u (uint8x8_t s, uint8x8_t t);
int32x2_t pcmpeqw_s (int32x2_t s, int32x2_t t);
int16x4_t pcmpeqh_s (int16x4_t s, int16x4_t t);
int8x8_t pcmpeqb_s (int8x8_t s, int8x8_t t);
uint32x2_t pcmpgtw_u (uint32x2_t s, uint32x2_t t);
uint16x4_t pcmpgth_u (uint16x4_t s, uint16x4_t t);
uint8x8_t pcmpgtb_u (uint8x8_t s, uint8x8_t t);
int32x2_t pcmpgtw_s (int32x2_t s, int32x2_t t);
int16x4_t pcmpgth_s (int16x4_t s, int16x4_t t);
int8x8_t pcmpgtb_s (int8x8_t s, int8x8_t t);
uint16x4_t pextrh_u (uint16x4_t s, int field);
int16x4_t pextrh_s (int16x4_t s, int field);
uint16x4_t pinsrh_0_u (uint16x4_t s, uint16x4_t t);
uint16x4_t pinsrh_1_u (uint16x4_t s, uint16x4_t t);
uint16x4_t pinsrh_2_u (uint16x4_t s, uint16x4_t t);
uint16x4_t pinsrh_3_u (uint16x4_t s, uint16x4_t t);
int16x4_t pinsrh_0_s (int16x4_t s, int16x4_t t);
int16x4_t pinsrh_1_s (int16x4_t s, int16x4_t t);
int16x4_t pinsrh_2_s (int16x4_t s, int16x4_t t);
int16x4_t pinsrh_3_s (int16x4_t s, int16x4_t t);
int32x2_t pmaddhw (int16x4_t s, int16x4_t t);
int16x4_t pmaxsh (int16x4_t s, int16x4_t t);
uint8x8_t pmaxub (uint8x8_t s, uint8x8_t t);
int16x4_t pminsh (int16x4_t s, int16x4_t t);
uint8x8_t pminub (uint8x8_t s, uint8x8_t t);
uint8x8_t pmovmskb_u (uint8x8_t s);
int8x8_t pmovmskb_s (int8x8_t s);
uint16x4_t pmulhuh (uint16x4_t s, uint16x4_t t);
int16x4_t pmulhh (int16x4_t s, int16x4_t t);
int16x4_t pmullh (int16x4_t s, int16x4_t t);
int64_t pmuluw (uint32x2_t s, uint32x2_t t);
uint8x8_t pasubub (uint8x8_t s, uint8x8_t t);
uint16x4_t biadd (uint8x8_t s);
uint16x4_t psadbh (uint8x8_t s, uint8x8_t t);
uint16x4_t pshufh_u (uint16x4_t dest, uint16x4_t s, uint8_t order);
int16x4_t pshufh_s (int16x4_t dest, int16x4_t s, uint8_t order);
uint16x4_t psllh_u (uint16x4_t s, uint8_t amount);
int16x4_t psllh_s (int16x4_t s, uint8_t amount);
uint32x2_t psllw_u (uint32x2_t s, uint8_t amount);
int32x2_t psllw_s (int32x2_t s, uint8_t amount);
uint16x4_t psrlh_u (uint16x4_t s, uint8_t amount);
int16x4_t psrlh_s (int16x4_t s, uint8_t amount);
uint32x2_t psrlw_u (uint32x2_t s, uint8_t amount);
int32x2_t psrlw_s (int32x2_t s, uint8_t amount);
uint16x4_t psrah_u (uint16x4_t s, uint8_t amount);
int16x4_t psrah_s (int16x4_t s, uint8_t amount);
uint32x2_t psraw_u (uint32x2_t s, uint8_t amount);
int32x2_t psraw_s (int32x2_t s, uint8_t amount);
uint32x2_t psubw_u (uint32x2_t s, uint32x2_t t);
uint16x4_t psubh_u (uint16x4_t s, uint16x4_t t);
uint8x8_t psubb_u (uint8x8_t s, uint8x8_t t);
int32x2_t psubw_s (int32x2_t s, int32x2_t t);
int16x4_t psubh_s (int16x4_t s, int16x4_t t);
int8x8_t psubb_s (int8x8_t s, int8x8_t t);
uint64_t psubd_u (uint64_t s, uint64_t t);
int64_t psubd_s (int64_t s, int64_t t);
int16x4_t psubsh (int16x4_t s, int16x4_t t);
int8x8_t psubsb (int8x8_t s, int8x8_t t);
uint16x4_t psubush (uint16x4_t s, uint16x4_t t);
uint8x8_t psubusb (uint8x8_t s, uint8x8_t t);
uint32x2_t punpckhwd_u (uint32x2_t s, uint32x2_t t);
uint16x4_t punpckhhw_u (uint16x4_t s, uint16x4_t t);
uint8x8_t punpckhbh_u (uint8x8_t s, uint8x8_t t);
int32x2_t punpckhwd_s (int32x2_t s, int32x2_t t);
int16x4_t punpckhhw_s (int16x4_t s, int16x4_t t);
int8x8_t punpckhbh_s (int8x8_t s, int8x8_t t);
uint32x2_t punpcklwd_u (uint32x2_t s, uint32x2_t t);
uint16x4_t punpcklhw_u (uint16x4_t s, uint16x4_t t);
uint8x8_t punpcklbh_u (uint8x8_t s, uint8x8_t t);
int32x2_t punpcklwd_s (int32x2_t s, int32x2_t t);
int16x4_t punpcklhw_s (int16x4_t s, int16x4_t t);
int8x8_t punpcklbh_s (int8x8_t s, int8x8_t t);
```

<!--
@menu
* Paired-Single Arithmetic::
* Paired-Single Built-in Functions::
* MIPS-3D Built-in Functions::
@end menu
-->

<!-- @node Paired-Single Arithmetic -->

<!-- @subsubsection Paired-Single Arithmetic -->

#### Aritmética de pares de precisión simple

La tabla enumera las operaciones con `v2sf` que admite el hardware. `a`, `b` y `c` son valores `v2sf` y `x` es un valor entero.

| Código C | Instrucción MIPS |
|---|---|
| `a + b` | `add.ps` |
| `a - b` | `sub.ps` |
| `-a` | `neg.ps` |
| `a * b` | `mul.ps` |
| `a * b + c` | `madd.ps` |
| `a * b - c` | `msub.ps` |
| `-(a * b + c)` | `nmadd.ps` |
| `-(a * b - c)` | `nmsub.ps` |
| `x ? a : b` | `movn.ps`/`movz.ps` |

Las instrucciones de multiplicación y acumulación pueden deshabilitarse con la opción de línea de órdenes `-mno-fused-madd`.

<!-- @node Paired-Single Built-in Functions -->

<!-- @subsubsection Paired-Single Built-in Functions -->

#### Funciones integradas para pares de precisión simple

Las funciones siguientes, que operan sobre pares de precisión simple, se corresponden directamente con instrucciones concretas de MIPS. Para conocer el efecto de cada instrucción, consúltese la especificación de la arquitectura.

`v2sf __builtin_mips_pll_ps (v2sf, v2sf)`

Combina las mitades inferiores (`pll.ps`).

`v2sf __builtin_mips_pul_ps (v2sf, v2sf)`

Combina la mitad superior y la inferior (`pul.ps`).

`v2sf __builtin_mips_plu_ps (v2sf, v2sf)`

Combina la mitad inferior y la superior (`plu.ps`).

`v2sf __builtin_mips_puu_ps (v2sf, v2sf)`

Combina las mitades superiores (`puu.ps`).

`v2sf __builtin_mips_cvt_ps_s (float, float)`

Convierte dos valores de precisión simple en un par (`cvt.ps.s`).

`float __builtin_mips_cvt_s_pl (v2sf)`

Convierte la mitad inferior del par en un valor de precisión simple (`cvt.s.pl`).

`float __builtin_mips_cvt_s_pu (v2sf)`

Convierte la mitad superior del par en un valor de precisión simple (`cvt.s.pu`).

`v2sf __builtin_mips_abs_ps (v2sf)`

Valor absoluto (`abs.ps`).

`v2sf __builtin_mips_alnv_ps (v2sf, v2sf, int)`

Alineación variable (`alnv.ps`).

**Nota:** el tercer parámetro debe valer 0 o 4 módulo 8; de lo contrario, el resultado es impredecible. Consúltese la descripción de la instrucción.

También están disponibles las siguientes funciones que se expanden a varias instrucciones. En todos los casos, `cond` puede ser cualquiera de las 16 condiciones de coma flotante: `f`, `un`, `eq`, `ueq`, `olt`, `ult`, `ole`, `ule`, `sf`, `ngle`, `seq`, `ngl`, `lt`, `nge`, `le` o `ngt`.

`v2sf __builtin_mips_movt_c_cond_ps (v2sf a, v2sf b, v2sf c, v2sf d)`

`v2sf __builtin_mips_movf_c_cond_ps (v2sf a, v2sf b, v2sf c, v2sf d)`

Movimiento condicional según una comparación en coma flotante (`c.cond.ps`, `movt.ps`/`movf.ps`).

Las funciones `movt` devuelven el valor `x` calculado de esta forma:

```c
c.cond.ps cc,a,b
mov.ps x,c
movt.ps x,d,cc
```

Las funciones `movf` son análogas, pero usan `movf.ps` en lugar de `movt.ps`.

`int __builtin_mips_upper_c_cond_ps (v2sf a, v2sf b)`

`int __builtin_mips_lower_c_cond_ps (v2sf a, v2sf b)`

Comparación de dos pares de precisión simple (`c.cond.ps`, `bc1t`/`bc1f`).

Estas funciones comparan `a` y `b` mediante `c.cond.ps` y devuelven la mitad superior o la inferior del resultado. Por ejemplo:

```c
v2sf a, b;
if (__builtin_mips_upper_c_eq_ps (a, b))
  upper_halves_are_equal ();
else
  upper_halves_are_unequal ();

if (__builtin_mips_lower_c_eq_ps (a, b))
  lower_halves_are_equal ();
else
  lower_halves_are_unequal ();
```

<!-- Bloque 0304, extend.texi 22642–22876 -->

<a id="bloque-0304"></a>

<!-- @node MIPS-3D Built-in Functions -->

<!-- @subsubsection MIPS-3D Built-in Functions -->

#### Funciones integradas de MIPS-3D

La extensión específica de aplicación de MIPS-3D (ASE) incluye instrucciones adicionales sobre pares de precisión simple, diseñadas para mejorar el rendimiento de las operaciones gráficas 3D. Su disponibilidad se controla mediante la opción de línea de órdenes `-mips3d`.

Las funciones siguientes se corresponden directamente con instrucciones concretas de MIPS-3D. Para conocer el efecto de cada instrucción, consúltese la especificación de la arquitectura.

`v2sf __builtin_mips_addr_ps (v2sf, v2sf)`

Suma de reducción (`addr.ps`).

`v2sf __builtin_mips_mulr_ps (v2sf, v2sf)`

Multiplicación de reducción (`mulr.ps`).

`v2sf __builtin_mips_cvt_pw_ps (v2sf)`

Convierte un par de precisión simple en un par de palabras (`cvt.pw.ps`).

`v2sf __builtin_mips_cvt_ps_pw (v2sf)`

Convierte un par de palabras en un par de precisión simple (`cvt.ps.pw`).

`float __builtin_mips_recip1_s (float)`

`double __builtin_mips_recip1_d (double)`

`v2sf __builtin_mips_recip1_ps (v2sf)`

Recíproco de precisión reducida (paso 1 de la secuencia, `recip1.fmt`).

`float __builtin_mips_recip2_s (float, float)`

`double __builtin_mips_recip2_d (double, double)`

`v2sf __builtin_mips_recip2_ps (v2sf, v2sf)`

Recíproco de precisión reducida (paso 2 de la secuencia, `recip2.fmt`).

`float __builtin_mips_rsqrt1_s (float)`

`double __builtin_mips_rsqrt1_d (double)`

`v2sf __builtin_mips_rsqrt1_ps (v2sf)`

Recíproco de la raíz cuadrada de precisión reducida (paso 1 de la secuencia, `rsqrt1.fmt`).

`float __builtin_mips_rsqrt2_s (float, float)`

`double __builtin_mips_rsqrt2_d (double, double)`

`v2sf __builtin_mips_rsqrt2_ps (v2sf, v2sf)`

Recíproco de la raíz cuadrada de precisión reducida (paso 2 de la secuencia, `rsqrt2.fmt`).

También están disponibles las siguientes funciones que se expanden a varias instrucciones. En todos los casos, `cond` puede ser cualquiera de las 16 condiciones de coma flotante: `f`, `un`, `eq`, `ueq`, `olt`, `ult`, `ole`, `ule`, `sf`, `ngle`, `seq`, `ngl`, `lt`, `nge`, `le` o `ngt`.

`int __builtin_mips_cabs_cond_s (float a, float b)`

`int __builtin_mips_cabs_cond_d (double a, double b)`

Comparación absoluta de dos valores escalares (`cabs.cond.fmt`, `bc1t`/`bc1f`).

Estas funciones comparan `a` y `b` mediante `cabs.cond.s` o `cabs.cond.d` y devuelven el resultado como valor booleano. Por ejemplo:

```c
float a, b;
if (__builtin_mips_cabs_eq_s (a, b))
  true ();
else
  false ();
```

`int __builtin_mips_upper_cabs_cond_ps (v2sf a, v2sf b)`

`int __builtin_mips_lower_cabs_cond_ps (v2sf a, v2sf b)`

Comparación absoluta de dos pares de precisión simple (`cabs.cond.ps`, `bc1t`/`bc1f`).

Estas funciones comparan `a` y `b` mediante `cabs.cond.ps` y devuelven la mitad superior o la inferior del resultado. Por ejemplo:

```c
v2sf a, b;
if (__builtin_mips_upper_cabs_eq_ps (a, b))
  upper_halves_are_equal ();
else
  upper_halves_are_unequal ();

if (__builtin_mips_lower_cabs_eq_ps (a, b))
  lower_halves_are_equal ();
else
  lower_halves_are_unequal ();
```

`v2sf __builtin_mips_movt_cabs_cond_ps (v2sf a, v2sf b, v2sf c, v2sf d)`

`v2sf __builtin_mips_movf_cabs_cond_ps (v2sf a, v2sf b, v2sf c, v2sf d)`

Movimiento condicional según una comparación absoluta (`cabs.cond.ps`, `movt.ps`/`movf.ps`).

Las funciones `movt` devuelven el valor `x` calculado de esta forma:

```c
cabs.cond.ps cc,a,b
mov.ps x,c
movt.ps x,d,cc
```

Las funciones `movf` son análogas, pero usan `movf.ps` en lugar de `movt.ps`.

`int __builtin_mips_any_c_cond_ps (v2sf a, v2sf b)`

`int __builtin_mips_all_c_cond_ps (v2sf a, v2sf b)`

`int __builtin_mips_any_cabs_cond_ps (v2sf a, v2sf b)`

`int __builtin_mips_all_cabs_cond_ps (v2sf a, v2sf b)`

Comparación de dos pares de precisión simple (`c.cond.ps`/`cabs.cond.ps`, `bc1any2t`/`bc1any2f`).

Estas funciones comparan `a` y `b` mediante `c.cond.ps` o `cabs.cond.ps`. Las variantes `any` devuelven `true` si al menos uno de los resultados es `true`, y las variantes `all` devuelven `true` si ambos lo son. Por ejemplo:

```c
v2sf a, b;
if (__builtin_mips_any_c_eq_ps (a, b))
  one_is_true ();
else
  both_are_false ();

if (__builtin_mips_all_c_eq_ps (a, b))
  both_are_true ();
else
  one_is_false ();
```

`int __builtin_mips_any_c_cond_4s (v2sf a, v2sf b, v2sf c, v2sf d)`

`int __builtin_mips_all_c_cond_4s (v2sf a, v2sf b, v2sf c, v2sf d)`

`int __builtin_mips_any_cabs_cond_4s (v2sf a, v2sf b, v2sf c, v2sf d)`

`int __builtin_mips_all_cabs_cond_4s (v2sf a, v2sf b, v2sf c, v2sf d)`

Comparación de cuatro pares de precisión simple (`c.cond.ps`/`cabs.cond.ps`, `bc1any4t`/`bc1any4f`).

Estas funciones usan `c.cond.ps` o `cabs.cond.ps` para comparar `a` con `b` y `c` con `d`. Las variantes `any` devuelven `true` si al menos uno de los cuatro resultados es `true`, y las variantes `all` devuelven `true` si los cuatro lo son. Por ejemplo:

```c
v2sf a, b, c, d;
if (__builtin_mips_any_c_eq_4s (a, b, c, d))
  some_are_true ();
else
  all_are_false ();

if (__builtin_mips_all_c_eq_4s (a, b, c, d))
  all_are_true ();
else
  some_are_false ();
```

<!-- @node MIPS SIMD Architecture (MSA) Support -->

<!-- @subsection MIPS SIMD Architecture (MSA) Support -->

### 7.13.18. Compatibilidad con la arquitectura SIMD de MIPS (MSA)

<!--
@menu
* MIPS SIMD Architecture Built-in Functions::
@end menu
-->

GCC proporciona funciones intrínsecas para acceder a las instrucciones SIMD de la arquitectura MSA de MIPS. La interfaz está disponible al incluir `<msa.h>` y usar `-mmsa -mhard-float -mfp64 -mnan=2008`. Cada `__builtin_msa_*` tiene un nombre abreviado: `__msa_*`.

MSA implementa registros vectoriales de 128 bits que operan sobre elementos enteros de 8, 16, 32 y 64 bits, de punto fijo de 16 y 32 bits, o de coma flotante de 32 y 64 bits. `msa.h` incluye las siguientes definiciones de tipos vectoriales:

- `v16i8`: vector de dieciséis enteros con signo de 8 bits.

- `v16u8`: vector de dieciséis enteros sin signo de 8 bits.

- `v8i16`: vector de ocho enteros con signo de 16 bits.

- `v8u16`: vector de ocho enteros sin signo de 16 bits.

- `v4i32`: vector de cuatro enteros con signo de 32 bits.

- `v4u32`: vector de cuatro enteros sin signo de 32 bits.

- `v2i64`: vector de dos enteros con signo de 64 bits.

- `v2u64`: vector de dos enteros sin signo de 64 bits.

- `v4f32`: vector de cuatro valores de coma flotante de precisión simple (32 bits).

- `v2f64`: vector de dos valores de coma flotante de precisión doble (64 bits).

Las instrucciones y sus funciones integradas pueden imponer restricciones adicionales o modificar valores de entrada o salida:

- `imm0_1`: literal entero de 0 a 1.

- `imm0_3`: literal entero de 0 a 3.

- `imm0_7`: literal entero de 0 a 7.

- `imm0_15`: literal entero de 0 a 15.

- `imm0_31`: literal entero de 0 a 31.

- `imm0_63`: literal entero de 0 a 63.

- `imm0_255`: literal entero de 0 a 255.

- `imm_n16_15`: literal entero de -16 a 15.

- `imm_n512_511`: literal entero de -512 a 511.

- `imm_n1024_1022`: literal entero de -512 a 511, desplazado a la izquierda 1 bit: -1024, -1022, …, 1020, 1022.

- `imm_n2048_2044`: literal entero de -512 a 511, desplazado a la izquierda 2 bits: -2048, -2044, …, 2040, 2044.

- `imm_n4096_4088`: literal entero de -512 a 511, desplazado a la izquierda 3 bits: -4096, -4088, …, 4080, 4088.

- `imm1_4`: literal entero de 1 a 4.

- `i32`, `i64`, `u32`, `u64`, `f32` y `f64`, definidos a continuación:

```c
{
typedef int i32;
#if __LONG_MAX__ == __LONG_LONG_MAX__
typedef long i64;
#else
typedef long long i64;
#endif

typedef unsigned int u32;
#if __LONG_MAX__ == __LONG_LONG_MAX__
typedef unsigned long u64;
#else
typedef unsigned long long u64;
#endif

typedef double f64;
typedef float f32;
}
```

<!-- Bloque 0305, extend.texi 22877–23170 -->

<a id="bloque-0305"></a>

<!-- @node MIPS SIMD Architecture Built-in Functions -->

<!-- @subsubsection MIPS SIMD Architecture Built-in Functions -->

#### Funciones integradas de la arquitectura SIMD de MIPS

A continuación se enumeran las funciones intrínsecas disponibles, cada una con el nombre de la instrucción de máquina correspondiente.

```c
v16i8 __builtin_msa_add_a_b (v16i8, v16i8);
v8i16 __builtin_msa_add_a_h (v8i16, v8i16);
v4i32 __builtin_msa_add_a_w (v4i32, v4i32);
v2i64 __builtin_msa_add_a_d (v2i64, v2i64);

v16i8 __builtin_msa_adds_a_b (v16i8, v16i8);
v8i16 __builtin_msa_adds_a_h (v8i16, v8i16);
v4i32 __builtin_msa_adds_a_w (v4i32, v4i32);
v2i64 __builtin_msa_adds_a_d (v2i64, v2i64);

v16i8 __builtin_msa_adds_s_b (v16i8, v16i8);
v8i16 __builtin_msa_adds_s_h (v8i16, v8i16);
v4i32 __builtin_msa_adds_s_w (v4i32, v4i32);
v2i64 __builtin_msa_adds_s_d (v2i64, v2i64);

v16u8 __builtin_msa_adds_u_b (v16u8, v16u8);
v8u16 __builtin_msa_adds_u_h (v8u16, v8u16);
v4u32 __builtin_msa_adds_u_w (v4u32, v4u32);
v2u64 __builtin_msa_adds_u_d (v2u64, v2u64);

v16i8 __builtin_msa_addv_b (v16i8, v16i8);
v8i16 __builtin_msa_addv_h (v8i16, v8i16);
v4i32 __builtin_msa_addv_w (v4i32, v4i32);
v2i64 __builtin_msa_addv_d (v2i64, v2i64);

v16i8 __builtin_msa_addvi_b (v16i8, imm0_31);
v8i16 __builtin_msa_addvi_h (v8i16, imm0_31);
v4i32 __builtin_msa_addvi_w (v4i32, imm0_31);
v2i64 __builtin_msa_addvi_d (v2i64, imm0_31);

v16u8 __builtin_msa_and_v (v16u8, v16u8);

v16u8 __builtin_msa_andi_b (v16u8, imm0_255);

v16i8 __builtin_msa_asub_s_b (v16i8, v16i8);
v8i16 __builtin_msa_asub_s_h (v8i16, v8i16);
v4i32 __builtin_msa_asub_s_w (v4i32, v4i32);
v2i64 __builtin_msa_asub_s_d (v2i64, v2i64);

v16u8 __builtin_msa_asub_u_b (v16u8, v16u8);
v8u16 __builtin_msa_asub_u_h (v8u16, v8u16);
v4u32 __builtin_msa_asub_u_w (v4u32, v4u32);
v2u64 __builtin_msa_asub_u_d (v2u64, v2u64);

v16i8 __builtin_msa_ave_s_b (v16i8, v16i8);
v8i16 __builtin_msa_ave_s_h (v8i16, v8i16);
v4i32 __builtin_msa_ave_s_w (v4i32, v4i32);
v2i64 __builtin_msa_ave_s_d (v2i64, v2i64);

v16u8 __builtin_msa_ave_u_b (v16u8, v16u8);
v8u16 __builtin_msa_ave_u_h (v8u16, v8u16);
v4u32 __builtin_msa_ave_u_w (v4u32, v4u32);
v2u64 __builtin_msa_ave_u_d (v2u64, v2u64);

v16i8 __builtin_msa_aver_s_b (v16i8, v16i8);
v8i16 __builtin_msa_aver_s_h (v8i16, v8i16);
v4i32 __builtin_msa_aver_s_w (v4i32, v4i32);
v2i64 __builtin_msa_aver_s_d (v2i64, v2i64);

v16u8 __builtin_msa_aver_u_b (v16u8, v16u8);
v8u16 __builtin_msa_aver_u_h (v8u16, v8u16);
v4u32 __builtin_msa_aver_u_w (v4u32, v4u32);
v2u64 __builtin_msa_aver_u_d (v2u64, v2u64);

v16u8 __builtin_msa_bclr_b (v16u8, v16u8);
v8u16 __builtin_msa_bclr_h (v8u16, v8u16);
v4u32 __builtin_msa_bclr_w (v4u32, v4u32);
v2u64 __builtin_msa_bclr_d (v2u64, v2u64);

v16u8 __builtin_msa_bclri_b (v16u8, imm0_7);
v8u16 __builtin_msa_bclri_h (v8u16, imm0_15);
v4u32 __builtin_msa_bclri_w (v4u32, imm0_31);
v2u64 __builtin_msa_bclri_d (v2u64, imm0_63);

v16u8 __builtin_msa_binsl_b (v16u8, v16u8, v16u8);
v8u16 __builtin_msa_binsl_h (v8u16, v8u16, v8u16);
v4u32 __builtin_msa_binsl_w (v4u32, v4u32, v4u32);
v2u64 __builtin_msa_binsl_d (v2u64, v2u64, v2u64);

v16u8 __builtin_msa_binsli_b (v16u8, v16u8, imm0_7);
v8u16 __builtin_msa_binsli_h (v8u16, v8u16, imm0_15);
v4u32 __builtin_msa_binsli_w (v4u32, v4u32, imm0_31);
v2u64 __builtin_msa_binsli_d (v2u64, v2u64, imm0_63);

v16u8 __builtin_msa_binsr_b (v16u8, v16u8, v16u8);
v8u16 __builtin_msa_binsr_h (v8u16, v8u16, v8u16);
v4u32 __builtin_msa_binsr_w (v4u32, v4u32, v4u32);
v2u64 __builtin_msa_binsr_d (v2u64, v2u64, v2u64);

v16u8 __builtin_msa_binsri_b (v16u8, v16u8, imm0_7);
v8u16 __builtin_msa_binsri_h (v8u16, v8u16, imm0_15);
v4u32 __builtin_msa_binsri_w (v4u32, v4u32, imm0_31);
v2u64 __builtin_msa_binsri_d (v2u64, v2u64, imm0_63);

v16u8 __builtin_msa_bmnz_v (v16u8, v16u8, v16u8);

v16u8 __builtin_msa_bmnzi_b (v16u8, v16u8, imm0_255);

v16u8 __builtin_msa_bmz_v (v16u8, v16u8, v16u8);

v16u8 __builtin_msa_bmzi_b (v16u8, v16u8, imm0_255);

v16u8 __builtin_msa_bneg_b (v16u8, v16u8);
v8u16 __builtin_msa_bneg_h (v8u16, v8u16);
v4u32 __builtin_msa_bneg_w (v4u32, v4u32);
v2u64 __builtin_msa_bneg_d (v2u64, v2u64);

v16u8 __builtin_msa_bnegi_b (v16u8, imm0_7);
v8u16 __builtin_msa_bnegi_h (v8u16, imm0_15);
v4u32 __builtin_msa_bnegi_w (v4u32, imm0_31);
v2u64 __builtin_msa_bnegi_d (v2u64, imm0_63);

i32 __builtin_msa_bnz_b (v16u8);
i32 __builtin_msa_bnz_h (v8u16);
i32 __builtin_msa_bnz_w (v4u32);
i32 __builtin_msa_bnz_d (v2u64);

i32 __builtin_msa_bnz_v (v16u8);

v16u8 __builtin_msa_bsel_v (v16u8, v16u8, v16u8);

v16u8 __builtin_msa_bseli_b (v16u8, v16u8, imm0_255);

v16u8 __builtin_msa_bset_b (v16u8, v16u8);
v8u16 __builtin_msa_bset_h (v8u16, v8u16);
v4u32 __builtin_msa_bset_w (v4u32, v4u32);
v2u64 __builtin_msa_bset_d (v2u64, v2u64);

v16u8 __builtin_msa_bseti_b (v16u8, imm0_7);
v8u16 __builtin_msa_bseti_h (v8u16, imm0_15);
v4u32 __builtin_msa_bseti_w (v4u32, imm0_31);
v2u64 __builtin_msa_bseti_d (v2u64, imm0_63);

i32 __builtin_msa_bz_b (v16u8);
i32 __builtin_msa_bz_h (v8u16);
i32 __builtin_msa_bz_w (v4u32);
i32 __builtin_msa_bz_d (v2u64);

i32 __builtin_msa_bz_v (v16u8);

v16i8 __builtin_msa_ceq_b (v16i8, v16i8);
v8i16 __builtin_msa_ceq_h (v8i16, v8i16);
v4i32 __builtin_msa_ceq_w (v4i32, v4i32);
v2i64 __builtin_msa_ceq_d (v2i64, v2i64);

v16i8 __builtin_msa_ceqi_b (v16i8, imm_n16_15);
v8i16 __builtin_msa_ceqi_h (v8i16, imm_n16_15);
v4i32 __builtin_msa_ceqi_w (v4i32, imm_n16_15);
v2i64 __builtin_msa_ceqi_d (v2i64, imm_n16_15);

i32 __builtin_msa_cfcmsa (imm0_31);

v16i8 __builtin_msa_cle_s_b (v16i8, v16i8);
v8i16 __builtin_msa_cle_s_h (v8i16, v8i16);
v4i32 __builtin_msa_cle_s_w (v4i32, v4i32);
v2i64 __builtin_msa_cle_s_d (v2i64, v2i64);

v16i8 __builtin_msa_cle_u_b (v16u8, v16u8);
v8i16 __builtin_msa_cle_u_h (v8u16, v8u16);
v4i32 __builtin_msa_cle_u_w (v4u32, v4u32);
v2i64 __builtin_msa_cle_u_d (v2u64, v2u64);

v16i8 __builtin_msa_clei_s_b (v16i8, imm_n16_15);
v8i16 __builtin_msa_clei_s_h (v8i16, imm_n16_15);
v4i32 __builtin_msa_clei_s_w (v4i32, imm_n16_15);
v2i64 __builtin_msa_clei_s_d (v2i64, imm_n16_15);

v16i8 __builtin_msa_clei_u_b (v16u8, imm0_31);
v8i16 __builtin_msa_clei_u_h (v8u16, imm0_31);
v4i32 __builtin_msa_clei_u_w (v4u32, imm0_31);
v2i64 __builtin_msa_clei_u_d (v2u64, imm0_31);

v16i8 __builtin_msa_clt_s_b (v16i8, v16i8);
v8i16 __builtin_msa_clt_s_h (v8i16, v8i16);
v4i32 __builtin_msa_clt_s_w (v4i32, v4i32);
v2i64 __builtin_msa_clt_s_d (v2i64, v2i64);

v16i8 __builtin_msa_clt_u_b (v16u8, v16u8);
v8i16 __builtin_msa_clt_u_h (v8u16, v8u16);
v4i32 __builtin_msa_clt_u_w (v4u32, v4u32);
v2i64 __builtin_msa_clt_u_d (v2u64, v2u64);

v16i8 __builtin_msa_clti_s_b (v16i8, imm_n16_15);
v8i16 __builtin_msa_clti_s_h (v8i16, imm_n16_15);
v4i32 __builtin_msa_clti_s_w (v4i32, imm_n16_15);
v2i64 __builtin_msa_clti_s_d (v2i64, imm_n16_15);

v16i8 __builtin_msa_clti_u_b (v16u8, imm0_31);
v8i16 __builtin_msa_clti_u_h (v8u16, imm0_31);
v4i32 __builtin_msa_clti_u_w (v4u32, imm0_31);
v2i64 __builtin_msa_clti_u_d (v2u64, imm0_31);

i32 __builtin_msa_copy_s_b (v16i8, imm0_15);
i32 __builtin_msa_copy_s_h (v8i16, imm0_7);
i32 __builtin_msa_copy_s_w (v4i32, imm0_3);
i64 __builtin_msa_copy_s_d (v2i64, imm0_1);

u32 __builtin_msa_copy_u_b (v16i8, imm0_15);
u32 __builtin_msa_copy_u_h (v8i16, imm0_7);
u32 __builtin_msa_copy_u_w (v4i32, imm0_3);
u64 __builtin_msa_copy_u_d (v2i64, imm0_1);

void __builtin_msa_ctcmsa (imm0_31, i32);

v16i8 __builtin_msa_div_s_b (v16i8, v16i8);
v8i16 __builtin_msa_div_s_h (v8i16, v8i16);
v4i32 __builtin_msa_div_s_w (v4i32, v4i32);
v2i64 __builtin_msa_div_s_d (v2i64, v2i64);

v16u8 __builtin_msa_div_u_b (v16u8, v16u8);
v8u16 __builtin_msa_div_u_h (v8u16, v8u16);
v4u32 __builtin_msa_div_u_w (v4u32, v4u32);
v2u64 __builtin_msa_div_u_d (v2u64, v2u64);

v8i16 __builtin_msa_dotp_s_h (v16i8, v16i8);
v4i32 __builtin_msa_dotp_s_w (v8i16, v8i16);
v2i64 __builtin_msa_dotp_s_d (v4i32, v4i32);

v8u16 __builtin_msa_dotp_u_h (v16u8, v16u8);
v4u32 __builtin_msa_dotp_u_w (v8u16, v8u16);
v2u64 __builtin_msa_dotp_u_d (v4u32, v4u32);

v8i16 __builtin_msa_dpadd_s_h (v8i16, v16i8, v16i8);
v4i32 __builtin_msa_dpadd_s_w (v4i32, v8i16, v8i16);
v2i64 __builtin_msa_dpadd_s_d (v2i64, v4i32, v4i32);

v8u16 __builtin_msa_dpadd_u_h (v8u16, v16u8, v16u8);
v4u32 __builtin_msa_dpadd_u_w (v4u32, v8u16, v8u16);
v2u64 __builtin_msa_dpadd_u_d (v2u64, v4u32, v4u32);

v8i16 __builtin_msa_dpsub_s_h (v8i16, v16i8, v16i8);
v4i32 __builtin_msa_dpsub_s_w (v4i32, v8i16, v8i16);
v2i64 __builtin_msa_dpsub_s_d (v2i64, v4i32, v4i32);

v8i16 __builtin_msa_dpsub_u_h (v8i16, v16u8, v16u8);
v4i32 __builtin_msa_dpsub_u_w (v4i32, v8u16, v8u16);
v2i64 __builtin_msa_dpsub_u_d (v2i64, v4u32, v4u32);

v4f32 __builtin_msa_fadd_w (v4f32, v4f32);
v2f64 __builtin_msa_fadd_d (v2f64, v2f64);

v4i32 __builtin_msa_fcaf_w (v4f32, v4f32);
v2i64 __builtin_msa_fcaf_d (v2f64, v2f64);

v4i32 __builtin_msa_fceq_w (v4f32, v4f32);
v2i64 __builtin_msa_fceq_d (v2f64, v2f64);

v4i32 __builtin_msa_fclass_w (v4f32);
v2i64 __builtin_msa_fclass_d (v2f64);

v4i32 __builtin_msa_fcle_w (v4f32, v4f32);
v2i64 __builtin_msa_fcle_d (v2f64, v2f64);

v4i32 __builtin_msa_fclt_w (v4f32, v4f32);
v2i64 __builtin_msa_fclt_d (v2f64, v2f64);

v4i32 __builtin_msa_fcne_w (v4f32, v4f32);
v2i64 __builtin_msa_fcne_d (v2f64, v2f64);

v4i32 __builtin_msa_fcor_w (v4f32, v4f32);
v2i64 __builtin_msa_fcor_d (v2f64, v2f64);

v4i32 __builtin_msa_fcueq_w (v4f32, v4f32);
v2i64 __builtin_msa_fcueq_d (v2f64, v2f64);

v4i32 __builtin_msa_fcule_w (v4f32, v4f32);
v2i64 __builtin_msa_fcule_d (v2f64, v2f64);

v4i32 __builtin_msa_fcult_w (v4f32, v4f32);
v2i64 __builtin_msa_fcult_d (v2f64, v2f64);

v4i32 __builtin_msa_fcun_w (v4f32, v4f32);
v2i64 __builtin_msa_fcun_d (v2f64, v2f64);

v4i32 __builtin_msa_fcune_w (v4f32, v4f32);
v2i64 __builtin_msa_fcune_d (v2f64, v2f64);

v4f32 __builtin_msa_fdiv_w (v4f32, v4f32);
v2f64 __builtin_msa_fdiv_d (v2f64, v2f64);

v8i16 __builtin_msa_fexdo_h (v4f32, v4f32);
v4f32 __builtin_msa_fexdo_w (v2f64, v2f64);

v4f32 __builtin_msa_fexp2_w (v4f32, v4i32);
v2f64 __builtin_msa_fexp2_d (v2f64, v2i64);

v4f32 __builtin_msa_fexupl_w (v8i16);
```

<!-- Bloque 0306, extend.texi 23171–23477 -->

<a id="bloque-0306"></a>

```c
v2f64 __builtin_msa_fexupl_d (v4f32);

v4f32 __builtin_msa_fexupr_w (v8i16);
v2f64 __builtin_msa_fexupr_d (v4f32);

v4f32 __builtin_msa_ffint_s_w (v4i32);
v2f64 __builtin_msa_ffint_s_d (v2i64);

v4f32 __builtin_msa_ffint_u_w (v4u32);
v2f64 __builtin_msa_ffint_u_d (v2u64);

v4f32 __builtin_msa_ffql_w (v8i16);
v2f64 __builtin_msa_ffql_d (v4i32);

v4f32 __builtin_msa_ffqr_w (v8i16);
v2f64 __builtin_msa_ffqr_d (v4i32);

v16i8 __builtin_msa_fill_b (i32);
v8i16 __builtin_msa_fill_h (i32);
v4i32 __builtin_msa_fill_w (i32);
v2i64 __builtin_msa_fill_d (i64);

v4f32 __builtin_msa_flog2_w (v4f32);
v2f64 __builtin_msa_flog2_d (v2f64);

v4f32 __builtin_msa_fmadd_w (v4f32, v4f32, v4f32);
v2f64 __builtin_msa_fmadd_d (v2f64, v2f64, v2f64);

v4f32 __builtin_msa_fmax_w (v4f32, v4f32);
v2f64 __builtin_msa_fmax_d (v2f64, v2f64);

v4f32 __builtin_msa_fmax_a_w (v4f32, v4f32);
v2f64 __builtin_msa_fmax_a_d (v2f64, v2f64);

v4f32 __builtin_msa_fmin_w (v4f32, v4f32);
v2f64 __builtin_msa_fmin_d (v2f64, v2f64);

v4f32 __builtin_msa_fmin_a_w (v4f32, v4f32);
v2f64 __builtin_msa_fmin_a_d (v2f64, v2f64);

v4f32 __builtin_msa_fmsub_w (v4f32, v4f32, v4f32);
v2f64 __builtin_msa_fmsub_d (v2f64, v2f64, v2f64);

v4f32 __builtin_msa_fmul_w (v4f32, v4f32);
v2f64 __builtin_msa_fmul_d (v2f64, v2f64);

v4f32 __builtin_msa_frint_w (v4f32);
v2f64 __builtin_msa_frint_d (v2f64);

v4f32 __builtin_msa_frcp_w (v4f32);
v2f64 __builtin_msa_frcp_d (v2f64);

v4f32 __builtin_msa_frsqrt_w (v4f32);
v2f64 __builtin_msa_frsqrt_d (v2f64);

v4i32 __builtin_msa_fsaf_w (v4f32, v4f32);
v2i64 __builtin_msa_fsaf_d (v2f64, v2f64);

v4i32 __builtin_msa_fseq_w (v4f32, v4f32);
v2i64 __builtin_msa_fseq_d (v2f64, v2f64);

v4i32 __builtin_msa_fsle_w (v4f32, v4f32);
v2i64 __builtin_msa_fsle_d (v2f64, v2f64);

v4i32 __builtin_msa_fslt_w (v4f32, v4f32);
v2i64 __builtin_msa_fslt_d (v2f64, v2f64);

v4i32 __builtin_msa_fsne_w (v4f32, v4f32);
v2i64 __builtin_msa_fsne_d (v2f64, v2f64);

v4i32 __builtin_msa_fsor_w (v4f32, v4f32);
v2i64 __builtin_msa_fsor_d (v2f64, v2f64);

v4f32 __builtin_msa_fsqrt_w (v4f32);
v2f64 __builtin_msa_fsqrt_d (v2f64);

v4f32 __builtin_msa_fsub_w (v4f32, v4f32);
v2f64 __builtin_msa_fsub_d (v2f64, v2f64);

v4i32 __builtin_msa_fsueq_w (v4f32, v4f32);
v2i64 __builtin_msa_fsueq_d (v2f64, v2f64);

v4i32 __builtin_msa_fsule_w (v4f32, v4f32);
v2i64 __builtin_msa_fsule_d (v2f64, v2f64);

v4i32 __builtin_msa_fsult_w (v4f32, v4f32);
v2i64 __builtin_msa_fsult_d (v2f64, v2f64);

v4i32 __builtin_msa_fsun_w (v4f32, v4f32);
v2i64 __builtin_msa_fsun_d (v2f64, v2f64);

v4i32 __builtin_msa_fsune_w (v4f32, v4f32);
v2i64 __builtin_msa_fsune_d (v2f64, v2f64);

v4i32 __builtin_msa_ftint_s_w (v4f32);
v2i64 __builtin_msa_ftint_s_d (v2f64);

v4u32 __builtin_msa_ftint_u_w (v4f32);
v2u64 __builtin_msa_ftint_u_d (v2f64);

v8i16 __builtin_msa_ftq_h (v4f32, v4f32);
v4i32 __builtin_msa_ftq_w (v2f64, v2f64);

v4i32 __builtin_msa_ftrunc_s_w (v4f32);
v2i64 __builtin_msa_ftrunc_s_d (v2f64);

v4u32 __builtin_msa_ftrunc_u_w (v4f32);
v2u64 __builtin_msa_ftrunc_u_d (v2f64);

v8i16 __builtin_msa_hadd_s_h (v16i8, v16i8);
v4i32 __builtin_msa_hadd_s_w (v8i16, v8i16);
v2i64 __builtin_msa_hadd_s_d (v4i32, v4i32);

v8u16 __builtin_msa_hadd_u_h (v16u8, v16u8);
v4u32 __builtin_msa_hadd_u_w (v8u16, v8u16);
v2u64 __builtin_msa_hadd_u_d (v4u32, v4u32);

v8i16 __builtin_msa_hsub_s_h (v16i8, v16i8);
v4i32 __builtin_msa_hsub_s_w (v8i16, v8i16);
v2i64 __builtin_msa_hsub_s_d (v4i32, v4i32);

v8i16 __builtin_msa_hsub_u_h (v16u8, v16u8);
v4i32 __builtin_msa_hsub_u_w (v8u16, v8u16);
v2i64 __builtin_msa_hsub_u_d (v4u32, v4u32);

v16i8 __builtin_msa_ilvev_b (v16i8, v16i8);
v8i16 __builtin_msa_ilvev_h (v8i16, v8i16);
v4i32 __builtin_msa_ilvev_w (v4i32, v4i32);
v2i64 __builtin_msa_ilvev_d (v2i64, v2i64);

v16i8 __builtin_msa_ilvl_b (v16i8, v16i8);
v8i16 __builtin_msa_ilvl_h (v8i16, v8i16);
v4i32 __builtin_msa_ilvl_w (v4i32, v4i32);
v2i64 __builtin_msa_ilvl_d (v2i64, v2i64);

v16i8 __builtin_msa_ilvod_b (v16i8, v16i8);
v8i16 __builtin_msa_ilvod_h (v8i16, v8i16);
v4i32 __builtin_msa_ilvod_w (v4i32, v4i32);
v2i64 __builtin_msa_ilvod_d (v2i64, v2i64);

v16i8 __builtin_msa_ilvr_b (v16i8, v16i8);
v8i16 __builtin_msa_ilvr_h (v8i16, v8i16);
v4i32 __builtin_msa_ilvr_w (v4i32, v4i32);
v2i64 __builtin_msa_ilvr_d (v2i64, v2i64);

v16i8 __builtin_msa_insert_b (v16i8, imm0_15, i32);
v8i16 __builtin_msa_insert_h (v8i16, imm0_7, i32);
v4i32 __builtin_msa_insert_w (v4i32, imm0_3, i32);
v2i64 __builtin_msa_insert_d (v2i64, imm0_1, i64);

v16i8 __builtin_msa_insve_b (v16i8, imm0_15, v16i8);
v8i16 __builtin_msa_insve_h (v8i16, imm0_7, v8i16);
v4i32 __builtin_msa_insve_w (v4i32, imm0_3, v4i32);
v2i64 __builtin_msa_insve_d (v2i64, imm0_1, v2i64);

v16i8 __builtin_msa_ld_b (const void *, imm_n512_511);
v8i16 __builtin_msa_ld_h (const void *, imm_n1024_1022);
v4i32 __builtin_msa_ld_w (const void *, imm_n2048_2044);
v2i64 __builtin_msa_ld_d (const void *, imm_n4096_4088);

v16i8 __builtin_msa_ldi_b (imm_n512_511);
v8i16 __builtin_msa_ldi_h (imm_n512_511);
v4i32 __builtin_msa_ldi_w (imm_n512_511);
v2i64 __builtin_msa_ldi_d (imm_n512_511);

v8i16 __builtin_msa_madd_q_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_madd_q_w (v4i32, v4i32, v4i32);

v8i16 __builtin_msa_maddr_q_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_maddr_q_w (v4i32, v4i32, v4i32);

v16i8 __builtin_msa_maddv_b (v16i8, v16i8, v16i8);
v8i16 __builtin_msa_maddv_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_maddv_w (v4i32, v4i32, v4i32);
v2i64 __builtin_msa_maddv_d (v2i64, v2i64, v2i64);

v16i8 __builtin_msa_max_a_b (v16i8, v16i8);
v8i16 __builtin_msa_max_a_h (v8i16, v8i16);
v4i32 __builtin_msa_max_a_w (v4i32, v4i32);
v2i64 __builtin_msa_max_a_d (v2i64, v2i64);

v16i8 __builtin_msa_max_s_b (v16i8, v16i8);
v8i16 __builtin_msa_max_s_h (v8i16, v8i16);
v4i32 __builtin_msa_max_s_w (v4i32, v4i32);
v2i64 __builtin_msa_max_s_d (v2i64, v2i64);

v16u8 __builtin_msa_max_u_b (v16u8, v16u8);
v8u16 __builtin_msa_max_u_h (v8u16, v8u16);
v4u32 __builtin_msa_max_u_w (v4u32, v4u32);
v2u64 __builtin_msa_max_u_d (v2u64, v2u64);

v16i8 __builtin_msa_maxi_s_b (v16i8, imm_n16_15);
v8i16 __builtin_msa_maxi_s_h (v8i16, imm_n16_15);
v4i32 __builtin_msa_maxi_s_w (v4i32, imm_n16_15);
v2i64 __builtin_msa_maxi_s_d (v2i64, imm_n16_15);

v16u8 __builtin_msa_maxi_u_b (v16u8, imm0_31);
v8u16 __builtin_msa_maxi_u_h (v8u16, imm0_31);
v4u32 __builtin_msa_maxi_u_w (v4u32, imm0_31);
v2u64 __builtin_msa_maxi_u_d (v2u64, imm0_31);

v16i8 __builtin_msa_min_a_b (v16i8, v16i8);
v8i16 __builtin_msa_min_a_h (v8i16, v8i16);
v4i32 __builtin_msa_min_a_w (v4i32, v4i32);
v2i64 __builtin_msa_min_a_d (v2i64, v2i64);

v16i8 __builtin_msa_min_s_b (v16i8, v16i8);
v8i16 __builtin_msa_min_s_h (v8i16, v8i16);
v4i32 __builtin_msa_min_s_w (v4i32, v4i32);
v2i64 __builtin_msa_min_s_d (v2i64, v2i64);

v16u8 __builtin_msa_min_u_b (v16u8, v16u8);
v8u16 __builtin_msa_min_u_h (v8u16, v8u16);
v4u32 __builtin_msa_min_u_w (v4u32, v4u32);
v2u64 __builtin_msa_min_u_d (v2u64, v2u64);

v16i8 __builtin_msa_mini_s_b (v16i8, imm_n16_15);
v8i16 __builtin_msa_mini_s_h (v8i16, imm_n16_15);
v4i32 __builtin_msa_mini_s_w (v4i32, imm_n16_15);
v2i64 __builtin_msa_mini_s_d (v2i64, imm_n16_15);

v16u8 __builtin_msa_mini_u_b (v16u8, imm0_31);
v8u16 __builtin_msa_mini_u_h (v8u16, imm0_31);
v4u32 __builtin_msa_mini_u_w (v4u32, imm0_31);
v2u64 __builtin_msa_mini_u_d (v2u64, imm0_31);

v16i8 __builtin_msa_mod_s_b (v16i8, v16i8);
v8i16 __builtin_msa_mod_s_h (v8i16, v8i16);
v4i32 __builtin_msa_mod_s_w (v4i32, v4i32);
v2i64 __builtin_msa_mod_s_d (v2i64, v2i64);

v16u8 __builtin_msa_mod_u_b (v16u8, v16u8);
v8u16 __builtin_msa_mod_u_h (v8u16, v8u16);
v4u32 __builtin_msa_mod_u_w (v4u32, v4u32);
v2u64 __builtin_msa_mod_u_d (v2u64, v2u64);

v16i8 __builtin_msa_move_v (v16i8);

v8i16 __builtin_msa_msub_q_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_msub_q_w (v4i32, v4i32, v4i32);

v8i16 __builtin_msa_msubr_q_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_msubr_q_w (v4i32, v4i32, v4i32);

v16i8 __builtin_msa_msubv_b (v16i8, v16i8, v16i8);
v8i16 __builtin_msa_msubv_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_msubv_w (v4i32, v4i32, v4i32);
v2i64 __builtin_msa_msubv_d (v2i64, v2i64, v2i64);

v8i16 __builtin_msa_mul_q_h (v8i16, v8i16);
v4i32 __builtin_msa_mul_q_w (v4i32, v4i32);

v8i16 __builtin_msa_mulr_q_h (v8i16, v8i16);
v4i32 __builtin_msa_mulr_q_w (v4i32, v4i32);

v16i8 __builtin_msa_mulv_b (v16i8, v16i8);
v8i16 __builtin_msa_mulv_h (v8i16, v8i16);
v4i32 __builtin_msa_mulv_w (v4i32, v4i32);
v2i64 __builtin_msa_mulv_d (v2i64, v2i64);

v16i8 __builtin_msa_nloc_b (v16i8);
v8i16 __builtin_msa_nloc_h (v8i16);
v4i32 __builtin_msa_nloc_w (v4i32);
v2i64 __builtin_msa_nloc_d (v2i64);

v16i8 __builtin_msa_nlzc_b (v16i8);
v8i16 __builtin_msa_nlzc_h (v8i16);
v4i32 __builtin_msa_nlzc_w (v4i32);
v2i64 __builtin_msa_nlzc_d (v2i64);

v16u8 __builtin_msa_nor_v (v16u8, v16u8);

v16u8 __builtin_msa_nori_b (v16u8, imm0_255);

v16u8 __builtin_msa_or_v (v16u8, v16u8);

v16u8 __builtin_msa_ori_b (v16u8, imm0_255);

v16i8 __builtin_msa_pckev_b (v16i8, v16i8);
v8i16 __builtin_msa_pckev_h (v8i16, v8i16);
v4i32 __builtin_msa_pckev_w (v4i32, v4i32);
v2i64 __builtin_msa_pckev_d (v2i64, v2i64);

v16i8 __builtin_msa_pckod_b (v16i8, v16i8);
v8i16 __builtin_msa_pckod_h (v8i16, v8i16);
v4i32 __builtin_msa_pckod_w (v4i32, v4i32);
v2i64 __builtin_msa_pckod_d (v2i64, v2i64);

v16i8 __builtin_msa_pcnt_b (v16i8);
v8i16 __builtin_msa_pcnt_h (v8i16);
v4i32 __builtin_msa_pcnt_w (v4i32);
v2i64 __builtin_msa_pcnt_d (v2i64);

v16i8 __builtin_msa_sat_s_b (v16i8, imm0_7);
v8i16 __builtin_msa_sat_s_h (v8i16, imm0_15);
v4i32 __builtin_msa_sat_s_w (v4i32, imm0_31);
v2i64 __builtin_msa_sat_s_d (v2i64, imm0_63);

v16u8 __builtin_msa_sat_u_b (v16u8, imm0_7);
v8u16 __builtin_msa_sat_u_h (v8u16, imm0_15);
v4u32 __builtin_msa_sat_u_w (v4u32, imm0_31);
v2u64 __builtin_msa_sat_u_d (v2u64, imm0_63);

v16i8 __builtin_msa_shf_b (v16i8, imm0_255);
v8i16 __builtin_msa_shf_h (v8i16, imm0_255);
v4i32 __builtin_msa_shf_w (v4i32, imm0_255);

```

<!-- Bloque 0307, extend.texi 23478–23752 -->

<a id="bloque-0307"></a>

```c
v16i8 __builtin_msa_sld_b (v16i8, v16i8, i32);
v8i16 __builtin_msa_sld_h (v8i16, v8i16, i32);
v4i32 __builtin_msa_sld_w (v4i32, v4i32, i32);
v2i64 __builtin_msa_sld_d (v2i64, v2i64, i32);

v16i8 __builtin_msa_sldi_b (v16i8, v16i8, imm0_15);
v8i16 __builtin_msa_sldi_h (v8i16, v8i16, imm0_7);
v4i32 __builtin_msa_sldi_w (v4i32, v4i32, imm0_3);
v2i64 __builtin_msa_sldi_d (v2i64, v2i64, imm0_1);

v16i8 __builtin_msa_sll_b (v16i8, v16i8);
v8i16 __builtin_msa_sll_h (v8i16, v8i16);
v4i32 __builtin_msa_sll_w (v4i32, v4i32);
v2i64 __builtin_msa_sll_d (v2i64, v2i64);

v16i8 __builtin_msa_slli_b (v16i8, imm0_7);
v8i16 __builtin_msa_slli_h (v8i16, imm0_15);
v4i32 __builtin_msa_slli_w (v4i32, imm0_31);
v2i64 __builtin_msa_slli_d (v2i64, imm0_63);

v16i8 __builtin_msa_splat_b (v16i8, i32);
v8i16 __builtin_msa_splat_h (v8i16, i32);
v4i32 __builtin_msa_splat_w (v4i32, i32);
v2i64 __builtin_msa_splat_d (v2i64, i32);

v16i8 __builtin_msa_splati_b (v16i8, imm0_15);
v8i16 __builtin_msa_splati_h (v8i16, imm0_7);
v4i32 __builtin_msa_splati_w (v4i32, imm0_3);
v2i64 __builtin_msa_splati_d (v2i64, imm0_1);

v16i8 __builtin_msa_sra_b (v16i8, v16i8);
v8i16 __builtin_msa_sra_h (v8i16, v8i16);
v4i32 __builtin_msa_sra_w (v4i32, v4i32);
v2i64 __builtin_msa_sra_d (v2i64, v2i64);

v16i8 __builtin_msa_srai_b (v16i8, imm0_7);
v8i16 __builtin_msa_srai_h (v8i16, imm0_15);
v4i32 __builtin_msa_srai_w (v4i32, imm0_31);
v2i64 __builtin_msa_srai_d (v2i64, imm0_63);

v16i8 __builtin_msa_srar_b (v16i8, v16i8);
v8i16 __builtin_msa_srar_h (v8i16, v8i16);
v4i32 __builtin_msa_srar_w (v4i32, v4i32);
v2i64 __builtin_msa_srar_d (v2i64, v2i64);

v16i8 __builtin_msa_srari_b (v16i8, imm0_7);
v8i16 __builtin_msa_srari_h (v8i16, imm0_15);
v4i32 __builtin_msa_srari_w (v4i32, imm0_31);
v2i64 __builtin_msa_srari_d (v2i64, imm0_63);

v16i8 __builtin_msa_srl_b (v16i8, v16i8);
v8i16 __builtin_msa_srl_h (v8i16, v8i16);
v4i32 __builtin_msa_srl_w (v4i32, v4i32);
v2i64 __builtin_msa_srl_d (v2i64, v2i64);

v16i8 __builtin_msa_srli_b (v16i8, imm0_7);
v8i16 __builtin_msa_srli_h (v8i16, imm0_15);
v4i32 __builtin_msa_srli_w (v4i32, imm0_31);
v2i64 __builtin_msa_srli_d (v2i64, imm0_63);

v16i8 __builtin_msa_srlr_b (v16i8, v16i8);
v8i16 __builtin_msa_srlr_h (v8i16, v8i16);
v4i32 __builtin_msa_srlr_w (v4i32, v4i32);
v2i64 __builtin_msa_srlr_d (v2i64, v2i64);

v16i8 __builtin_msa_srlri_b (v16i8, imm0_7);
v8i16 __builtin_msa_srlri_h (v8i16, imm0_15);
v4i32 __builtin_msa_srlri_w (v4i32, imm0_31);
v2i64 __builtin_msa_srlri_d (v2i64, imm0_63);

void __builtin_msa_st_b (v16i8, void *, imm_n512_511);
void __builtin_msa_st_h (v8i16, void *, imm_n1024_1022);
void __builtin_msa_st_w (v4i32, void *, imm_n2048_2044);
void __builtin_msa_st_d (v2i64, void *, imm_n4096_4088);

v16i8 __builtin_msa_subs_s_b (v16i8, v16i8);
v8i16 __builtin_msa_subs_s_h (v8i16, v8i16);
v4i32 __builtin_msa_subs_s_w (v4i32, v4i32);
v2i64 __builtin_msa_subs_s_d (v2i64, v2i64);

v16u8 __builtin_msa_subs_u_b (v16u8, v16u8);
v8u16 __builtin_msa_subs_u_h (v8u16, v8u16);
v4u32 __builtin_msa_subs_u_w (v4u32, v4u32);
v2u64 __builtin_msa_subs_u_d (v2u64, v2u64);

v16u8 __builtin_msa_subsus_u_b (v16u8, v16i8);
v8u16 __builtin_msa_subsus_u_h (v8u16, v8i16);
v4u32 __builtin_msa_subsus_u_w (v4u32, v4i32);
v2u64 __builtin_msa_subsus_u_d (v2u64, v2i64);

v16i8 __builtin_msa_subsuu_s_b (v16u8, v16u8);
v8i16 __builtin_msa_subsuu_s_h (v8u16, v8u16);
v4i32 __builtin_msa_subsuu_s_w (v4u32, v4u32);
v2i64 __builtin_msa_subsuu_s_d (v2u64, v2u64);

v16i8 __builtin_msa_subv_b (v16i8, v16i8);
v8i16 __builtin_msa_subv_h (v8i16, v8i16);
v4i32 __builtin_msa_subv_w (v4i32, v4i32);
v2i64 __builtin_msa_subv_d (v2i64, v2i64);

v16i8 __builtin_msa_subvi_b (v16i8, imm0_31);
v8i16 __builtin_msa_subvi_h (v8i16, imm0_31);
v4i32 __builtin_msa_subvi_w (v4i32, imm0_31);
v2i64 __builtin_msa_subvi_d (v2i64, imm0_31);

v16i8 __builtin_msa_vshf_b (v16i8, v16i8, v16i8);
v8i16 __builtin_msa_vshf_h (v8i16, v8i16, v8i16);
v4i32 __builtin_msa_vshf_w (v4i32, v4i32, v4i32);
v2i64 __builtin_msa_vshf_d (v2i64, v2i64, v2i64);

v16u8 __builtin_msa_xor_v (v16u8, v16u8);

v16u8 __builtin_msa_xori_b (v16u8, imm0_255);
```

<!-- @node Other MIPS Built-in Functions -->

<!-- @subsection Other MIPS Built-in Functions -->

### 7.13.19. Otras funciones integradas de MIPS

GCC proporciona otras funciones integradas específicas de MIPS:

`void __builtin_mips_cache (int op, const volatile void *addr)`

Inserta una instrucción `cache` con los operandos `op` y `addr`. GCC define la macro del preprocesador `___GCC_HAVE_BUILTIN_MIPS_CACHE` cuando la función está disponible.

`unsigned int __builtin_mips_get_fcsr (void)`

`void __builtin_mips_set_fcsr (unsigned int value)`

Obtienen y establecen el contenido del registro de control y estado de coma flotante (registro de control 31 de la FPU). Solo están disponibles en código que usa coma flotante por hardware, pero se pueden llamar tanto desde contextos MIPS16 como desde otros contextos MIPS.

`__builtin_mips_set_fcsr` permite cambiar cualquier bit del registro salvo los códigos de condición, que GCC supone que se conservan.

<!-- @node MSP430 Built-in Functions -->

<!-- @subsection MSP430 Built-in Functions -->

### 7.13.20. Funciones integradas de MSP430

GCC facilita funciones integradas especiales para escribir manejadores de interrupción en C.

`__bic_SR_register_on_exit (int mask)`

Pone a cero los bits indicados en la copia del registro de estado guardada en la pila. Solo funciona dentro de un manejador de interrupción y los cambios en el registro surten efecto cuando este retorna.

`__bis_SR_register_on_exit (int mask)`

Pone a uno los bits indicados en la copia del registro de estado guardada en la pila. Solo funciona dentro de un manejador de interrupción y los cambios en el registro surten efecto cuando este retorna.

`__delay_cycles (long long cycles)`

Inserta una secuencia de instrucciones que tarda exactamente `cycles` ciclos en completarse (entre 0 y unos 17 000 millones). La secuencia puede emplear saltos, bucles o instrucciones sin efecto y no interfiere con ninguna otra instrucción. `cycles` debe ser una constante entera en tiempo de compilación: se debe pasar un número, no una variable que más adelante pueda optimizarse hasta quedar como constante. El retardo en ciclos es exacto.

<!-- @node NDS32 Built-in Functions -->

<!-- @subsection NDS32 Built-in Functions -->

### 7.13.21. Funciones integradas de NDS32

Las siguientes funciones integradas están disponibles para el objetivo NDS32:

`void __builtin_nds32_isync (int *addr)`

Inserta una instrucción ISYNC en el flujo de instrucciones, donde `addr` es una dirección de instrucción para la serialización.

`void __builtin_nds32_isb (void)`

Inserta una instrucción ISB en el flujo de instrucciones.

`int __builtin_nds32_mfsr (int sr)`

Devuelve el contenido del registro del sistema identificado por `sr`.

`int __builtin_nds32_mfusr (int usr)`

Devuelve el contenido del registro de espacio de usuario identificado por `usr`.

`void __builtin_nds32_mtsr (int value, int sr)`

Transfiere `value` al registro del sistema identificado por `sr`.

`void __builtin_nds32_mtusr (int value, int usr)`

Transfiere `value` al registro de espacio de usuario identificado por `usr`.

`void __builtin_nds32_setgie_en (void)`

Habilita las interrupciones globalmente.

`void __builtin_nds32_setgie_dis (void)`

Deshabilita las interrupciones globalmente.

<!-- @node Nvidia PTX Built-in Functions -->

<!-- @subsection Nvidia PTX Built-in Functions -->

### 7.13.22. Funciones integradas de Nvidia PTX

Las siguientes funciones integradas están disponibles para el objetivo Nvidia PTX:

`unsigned int __builtin_nvptx_brev (unsigned int x)`

Invierte el orden de los bits de un entero de 32 bits sin signo.

`unsigned long long __builtin_nvptx_brevll (unsigned long long x)`

Invierte el orden de los bits de un entero de 64 bits sin signo.

<!-- @node Basic PowerPC Built-in Functions -->

<!-- @subsection Basic PowerPC Built-in Functions -->

### 7.13.23. Funciones integradas básicas de PowerPC

<!--
@menu
* Basic PowerPC Built-in Functions Available on all Configurations::
* Basic PowerPC Built-in Functions Available on ISA 2.05::
* Basic PowerPC Built-in Functions Available on ISA 2.06::
* Basic PowerPC Built-in Functions Available on ISA 2.07::
* Basic PowerPC Built-in Functions Available on ISA 3.0::
* Basic PowerPC Built-in Functions Available on ISA 3.1::
@end menu
-->

Este apartado describe las funciones integradas de PowerPC que no necesitan cabeceras especiales para declarar prototipos o definir macros. En los apartados siguientes se describen funciones integradas adicionales de PowerPC.

<!-- @node Basic PowerPC Built-in Functions Available on all Configurations -->

<!-- @subsubsection Basic PowerPC Built-in Functions Available on all Configurations -->

#### Funciones integradas básicas de PowerPC disponibles en todas las configuraciones

`void __builtin_cpu_init (void)`

Esta función no realiza ninguna operación (`nop`) en PowerPC. Solo se incluye para mantener la compatibilidad de la API con las funciones integradas de x86.

`int __builtin_cpu_is (const char *cpuname)`

Devuelve `1` si la CPU en ejecución es del tipo `cpuname` y `0` en caso contrario.

`__builtin_cpu_is` requiere GLIBC 2.23 o posterior, que exporta los bits de capacidades del hardware. GCC define la macro `__BUILTIN_CPU_SUPPORTS__` si admite plenamente la función integrada `__builtin_cpu_supports`.

Si GCC se configuró para usar una GLIBC anterior a 2.23, `__builtin_cpu_is` devuelve siempre `0` y el compilador emite una advertencia.

Se pueden detectar los siguientes nombres de CPU:

- `power10`: CPU de servidor IBM POWER10.

- `power9`: CPU de servidor IBM POWER9.

- `power8`: CPU de servidor IBM POWER8.

- `power7`: CPU de servidor IBM POWER7.

- `power6x`: CPU de servidor IBM POWER6 (modo RAW).

- `power6`: CPU de servidor IBM POWER6 (modo conforme a la arquitectura).

- `power5+`: CPU de servidor IBM POWER5+.

- `power5`: CPU de servidor IBM POWER5.

- `ppc970`: CPU de servidor IBM 970 (es decir, Apple G5).

<!-- Bloque 0308, extend.texi 23753–23951 -->

<a id="bloque-0308"></a>

- `power4`: CPU de servidor IBM POWER4.

- `ppca2`: CPU integrada IBM A2 de 64 bits.

- `ppc476`: CPU integrada IBM PowerPC 476FP de 32 bits.

- `ppc464`: CPU integrada IBM PowerPC 464 de 32 bits.

- `ppc440`: CPU integrada PowerPC 440 de 32 bits.

- `ppc405`: CPU integrada PowerPC 405 de 32 bits.

- `ppc-cell-be`: CPU IBM PowerPC de arquitectura Cell Broadband Engine.

Por ejemplo:

```c
#ifdef __BUILTIN_CPU_SUPPORTS__
  if (__builtin_cpu_is ("power8"))
    {
       do_power8 (); // POWER8 specific implementation.
    }
  else
#endif
    {
       do_generic (); // Generic implementation.
    }
```

`int __builtin_cpu_supports (const char *feature)`

Devuelve `1` si la CPU en ejecución admite la capacidad HWCAP `feature` y `0` en caso contrario.

`__builtin_cpu_supports` requiere GLIBC 2.23 o posterior, que exporta los bits de capacidades del hardware. GCC define la macro `__BUILTIN_CPU_SUPPORTS__` si admite plenamente esta función integrada.

Si GCC se configuró para usar una GLIBC anterior a 2.23, `__builtin_cpu_supports` devuelve siempre `0` y el compilador emite una advertencia.

Se pueden detectar las siguientes capacidades:

- `4xxmac`: La CPU 4xx dispone de un acumulador de multiplicación.

- `altivec`: La CPU dispone de una unidad SIMD/vectorial.

- `arch_2_05`: La CPU admite ISA 2.05 (por ejemplo, POWER6).

- `arch_2_06`: La CPU admite ISA 2.06 (por ejemplo, POWER7).

- `arch_2_07`: La CPU admite ISA 2.07 (por ejemplo, POWER8).

- `arch_3_00`: La CPU admite ISA 3.0 (por ejemplo, POWER9).

- `arch_3_1`: La CPU admite ISA 3.1 (por ejemplo, POWER10).

- `archpmu`: La CPU admite el conjunto de eventos compatibles de monitorización del rendimiento.

- `booke`: La CPU admite la categoría de ISA para sistemas integrados.

- `cellbe`: La CPU dispone de un motor de banda ancha CELL.

- `darn`: La CPU admite la instrucción `darn`, que entrega un número aleatorio.

- `dfp`: La CPU dispone de una unidad de coma flotante decimal.

- `dscr`: La CPU admite el registro de control del flujo de datos.

- `ebb`: La CPU admite saltos basados en eventos.

- `efpdouble`: La CPU dispone de una unidad SPE de coma flotante de precisión doble.

- `efpsingle`: La CPU dispone de una unidad SPE de coma flotante de precisión simple.

- `fpu`: La CPU dispone de una unidad de coma flotante.

- `htm`: La CPU dispone de instrucciones de memoria transaccional por hardware.

- `htm-nosc`: El núcleo aborta las transacciones por hardware al realizarse una llamada al sistema.

- `htm-no-suspend`: La CPU admite memoria transaccional por hardware, pero no la instrucción `tsuspend.`.

- `ic_snoop`: La CPU admite la supervisión de coherencia de la caché de instrucciones (*snooping*).

- `ieee128`: La CPU admite instrucciones de coma flotante binaria IEEE de 128 bits.

- `isel`: La CPU admite la instrucción de selección de enteros.

- `mma`: La CPU admite instrucciones de asistencia a la multiplicación de matrices.

- `mmu`: La CPU dispone de una unidad de gestión de memoria.

- `notb`: La CPU no dispone de base de tiempo (por ejemplo, 601 y 403gx).

- `pa6t`: La CPU admite la ISA PA Semi 6T CORE.

- `power4`: La CPU admite ISA 2.00 (por ejemplo, POWER4).

- `power5`: La CPU admite ISA 2.02 (por ejemplo, POWER5).

- `power5+`: La CPU admite ISA 2.03 (por ejemplo, POWER5+).

- `power6x`: La CPU admite los códigos de operación extendidos `mffgpr` y `mftgpr` de ISA 2.05 (por ejemplo, POWER6).

- `ppc32`: La CPU admite la ejecución en modo de 32 bits.

- `ppc601`: La CPU admite la ISA POWER antigua (por ejemplo, 601).

- `ppc64`: La CPU admite la ejecución en modo de 64 bits.

- `ppcle`: La CPU admite un modo *little-endian* con reordenación de direcciones.

- `scv`: El núcleo admite llamadas al sistema mediante vector.

- `smt`: La CPU admite multihilo simultáneo.

- `spe`: La CPU dispone de una unidad de extensión de procesamiento de señales.

- `tar`: La CPU admite el registro de dirección de destino.

- `true_le`: La CPU admite el modo *little-endian* nativo.

- `ucache`: La CPU dispone de una caché unificada de instrucciones y datos.

- `vcrypto`: La CPU admite las instrucciones vectoriales de criptografía.

- `vsx`: La CPU admite la extensión vectorial-escalar.

Por ejemplo:

```c
#ifdef __BUILTIN_CPU_SUPPORTS__
  if (__builtin_cpu_supports ("fpu"))
    {
       asm("fadd %0,%1,%2" : "=d"(dst) : "d"(src1), "d"(src2));
    }
  else
#endif
    {
       dst = __fadd (src1, src2); // Software FP addition function.
    }
```

En todos los procesadores PowerPC también están disponibles las siguientes funciones integradas:

```c
uint64_t __builtin_ppc_get_timebase ();
unsigned long __builtin_ppc_mftb ();
double __builtin_unpack_ibm128 (__ibm128, int);
__ibm128 __builtin_pack_ibm128 (double, double);
double __builtin_mffs (void);
void __builtin_mtfsf (const int, double);
void __builtin_mtfsb0 (const int);
void __builtin_mtfsb1 (const int);
double __builtin_set_fpscr_rn (int);
```

`__builtin_ppc_get_timebase` y `__builtin_ppc_mftb` generan instrucciones para leer el registro de base de tiempo. `__builtin_ppc_get_timebase` puede generar varias instrucciones y siempre devuelve los 64 bits del registro. `__builtin_ppc_mftb` genera siempre una sola instrucción y devuelve el valor como `unsigned long`, descartando la palabra más significativa en entornos de 32 bits. `__builtin_mffs` devuelve el valor del registro FPSCR. ISA 3.0 admite `__builtin_mffsl()`, que permite leer los bits de control y los bits de estado no persistentes del FPSCR sin la mayor latencia de acceder a los bits de estado persistentes. `__builtin_mtfsf` toma una máscara de campos entera constante de 8 bits y un argumento de coma flotante de precisión doble, y genera la instrucción `mtfsf` (mnemónico extendido) para escribir nuevos valores en los campos seleccionados del FPSCR. `__builtin_mtfsb0` y `__builtin_mtfsb1` reciben el bit que se debe cambiar. El intervalo válido va de 0 a 31. Estas funciones se corresponden con las instrucciones `mtfsb0` y `mtfsb1`, que suman 32 al argumento. Por tanto, solo modifican los bits `FPSCR[32:63]`, poniendo el bit indicado a cero o a uno, respectivamente.

`__builtin_set_fpscr_rn` permite cambiar los dos bits del modo de redondeo en coma flotante y devolver varios campos del FPSCR antes de actualizar RN. Devuelve un `double` cuyos bits en las posiciones de los campos DRN, VE, OE, UE, ZE, XE, NI y RN contienen sus valores iniciales y cuyos demás bits están a cero. El argumento es un valor de dos bits para el nuevo campo RN. Puede ser un `const int` o estar almacenado en una variable. En versiones anteriores, la función devolvía `void`. Si está definida la macro `__SET_FPSCR_RN_RETURNS_FPSCR__`, la función devuelve los campos del FPSCR; de lo contrario, no devuelve ningún valor. Tampoco devuelve un valor si se usa `-msoft-float`.

<!-- Bloque 0309, extend.texi 23952–24164 -->

<a id="bloque-0309"></a>

<!-- @node Basic PowerPC Built-in Functions Available on ISA 2.05 -->

<!-- @subsubsection Basic PowerPC Built-in Functions Available on ISA 2.05 -->

#### Funciones integradas básicas de PowerPC disponibles con ISA 2.05

Estas funciones básicas están disponibles en los procesadores PowerPC a partir de ISA 2.05. Salvo que se deshabiliten expresamente opciones en la línea de órdenes, `-mcpu=power6` habilita `-mpowerpc64`, `-mpowerpc-gpopt`, `-mpowerpc-gfxopt`, `-mmfcrf`, `-mpopcntb`, `-mfprnd`, `-mcmpb`, `-mhard-dfp` y `-mrecip-precision`. Si se desea, puede añadirse explícitamente `-maltivec`.

Las funciones siguientes requieren la opción `-mcmpb`.

```c
unsigned long long __builtin_cmpb (unsigned long long int, unsigned long long int);
unsigned int __builtin_cmpb (unsigned int, unsigned int);
```

`__builtin_cmpb` compara byte a byte el contenido de sus dos argumentos y devuelve el resultado. Para cada comparación, el byte correspondiente del resultado vale `0xff` si ambos bytes de entrada coinciden y `0` si son distintos. Si alguno de los argumentos tiene más de 32 bits, la llamada se expande a la variante con argumentos `unsigned long long int`, disponible solo en objetivos de 64 bits.

Las siguientes funciones integradas están disponibles cuando se dispone de coma flotante decimal por hardware (`-mhard-dfp`):

```c
void __builtin_set_fpscr_drn(int);
_Decimal64 __builtin_ddedpd (int, _Decimal64);
_Decimal128 __builtin_ddedpdq (int, _Decimal128);
_Decimal64 __builtin_denbcd (int, _Decimal64);
_Decimal128 __builtin_denbcdq (int, _Decimal128);
_Decimal64 __builtin_diex (long long, _Decimal64);
_Decimal128 _builtin_diexq (long long, _Decimal128);
_Decimal64 __builtin_dscli (_Decimal64, int);
_Decimal128 __builtin_dscliq (_Decimal128, int);
_Decimal64 __builtin_dscri (_Decimal64, int);
_Decimal128 __builtin_dscriq (_Decimal128, int);
long long __builtin_dxex (_Decimal64);
long long __builtin_dxexq (_Decimal128);
_Decimal128 __builtin_pack_dec128 (unsigned long long, unsigned long long);
unsigned long long __builtin_unpack_dec128 (_Decimal128, int);
```

`__builtin_set_fpscr_drn` permite cambiar los tres bits del modo de redondeo de coma flotante decimal. Recibe un valor de tres bits, que puede ser un `const int` o estar almacenado en una variable. La función usa la instrucción `mffscdrn` de ISA 3.0 si está disponible. Si no lo está, lee el FPSCR, pone a cero los bits del modo de redondeo decimal actual e incorpora el nuevo valor mediante una operación OR.

```c
_Decimal64 __builtin_dfp_quantize (_Decimal64, _Decimal64, const int);
_Decimal64 __builtin_dfp_quantize (const int, _Decimal64, const int);
_Decimal128 __builtin_dfp_quantize (_Decimal128, _Decimal128, const int);
_Decimal128 __builtin_dfp_quantize (const int, _Decimal128, const int);
```

`__builtin_dfp_quantize` convierte y redondea el segundo argumento al exponente especificado por el primero, de acuerdo con el modo de redondeo especificado por el tercero. Si el primer argumento es un valor de coma flotante decimal, se utiliza su exponente. Si es un entero constante de cinco bits, su valor indica el exponente que se debe usar. El tercer argumento es un entero constante de dos bits que selecciona el modo: `00`, al más próximo, con los empates hacia el par; `01`, hacia cero; `10`, al más próximo, con los empates alejándose de cero; `11`, según DRN, el campo de coma flotante decimal del FPSCR.

**Nota editorial:** se conserva `_builtin_diexq` con el único guion bajo inicial que trae el original.

Las funciones siguientes requieren las opciones `-mhard-float`, `-mpowerpc-gfxopt` y `-mpopcntb`.

```c
double __builtin_recipdiv (double, double);
float __builtin_recipdivf (float, float);
double __builtin_rsqrt (double);
float __builtin_rsqrtf (float);
```

`vec_rsqrt`, `__builtin_rsqrt` y `__builtin_rsqrtf` generan varias instrucciones para calcular el recíproco de la raíz cuadrada a partir de instrucciones que lo estiman.

`__builtin_recipdiv` y `__builtin_recipdivf` generan varias instrucciones para efectuar una división a partir de instrucciones que estiman el recíproco.

Las funciones siguientes requieren las opciones `-mhard-float` y `-mmultiple`.

`__builtin_unpack_longdouble` recibe un `long double` y una constante en tiempo de compilación de valor 0 o 1. Si vale 0, se devuelve el primer `double` del `long double`; si vale 1, se devuelve el segundo. La función solo está disponible cuando `long double` usa la representación de doble precisión extendida de IBM.

`__builtin_pack_longdouble` toma dos argumentos `double` y devuelve un `long double` que los combina. Solo está disponible cuando `long double` usa la representación de doble precisión extendida de IBM.

`__builtin_unpack_ibm128` recibe un `__ibm128` y una constante en tiempo de compilación de valor 0 o 1. Si vale 0, se devuelve el primer `double` del `__ibm128`; si vale 1, se devuelve el segundo.

`__builtin_pack_ibm128` toma dos argumentos `double` y devuelve un `__ibm128` que los combina.

En los procesadores PowerPC de 64 bits se proporcionan funciones integradas adicionales para usar eficientemente valores de coma flotante de 128 bits (`__float128`).

Selección vectorial.

```c
vector signed __int128 vec_sel (vector signed __int128,
               vector signed __int128, vector bool __int128);
vector signed __int128 vec_sel (vector signed __int128,
               vector signed __int128, vector unsigned __int128);
vector unsigned __int128 vec_sel (vector unsigned __int128,
               vector unsigned __int128, vector bool __int128);
vector unsigned __int128 vec_sel (vector unsigned __int128,
               vector unsigned __int128, vector unsigned __int128);
vector bool __int128 vec_sel (vector bool __int128,
               vector bool __int128, vector bool __int128);
vector bool __int128 vec_sel (vector bool __int128,
               vector bool __int128, vector unsigned __int128);
```

Esta variante amplía la función integrada sobrecargada `vec_sel`, documentada en la PVIPR.

```c
vector signed __int128 vec_perm (vector signed __int128,
               vector signed __int128);
vector unsigned __int128 vec_perm (vector unsigned __int128,
               vector unsigned __int128);
```

Esta variante amplía la función integrada sobrecargada `vec_perm`, documentada en la PVIPR.

<!-- @node Basic PowerPC Built-in Functions Available on ISA 2.06 -->

<!-- @subsubsection Basic PowerPC Built-in Functions Available on ISA 2.06 -->

#### Funciones integradas básicas de PowerPC disponibles con ISA 2.06

Estas funciones básicas están disponibles en los procesadores PowerPC a partir de ISA 2.05. Salvo que se deshabiliten expresamente opciones en la línea de órdenes, `-mcpu=power7` habilita las mismas opciones que `-mcpu=power6`, además de `-maltivec`, `-mpopcntd` y `-mvsx`.

**Nota editorial:** el encabezado del original dice ISA 2.06, pero el primer enunciado dice ISA 2.05. Se conserva esa diferencia para revisión.

Las siguientes funciones integradas básicas requieren `-mpopcntd`:

```c
unsigned int __builtin_addg6s (unsigned int, unsigned int);
long long __builtin_bpermd (long long, long long);
unsigned int __builtin_cbcdtd (unsigned int);
unsigned int __builtin_cdtbcd (unsigned int);
long long __builtin_divde (long long, long long);
unsigned long long __builtin_divdeu (unsigned long long, unsigned long long);
int __builtin_divwe (int, int);
unsigned int __builtin_divweu (unsigned int, unsigned int);
vector __int128 __builtin_pack_vector_int128 (long long, long long);
void __builtin_rs6000_speculation_barrier (void);
long long __builtin_unpack_vector_int128 (vector __int128, signed char);
```

De ellas, `__builtin_divde` y `__builtin_divdeu` requieren un entorno de 64 bits.

Las siguientes funciones integradas básicas, admitidas también en objetivos x86, requieren `-mfloat128`.

```c
__float128 __builtin_fabsq (__float128);
__float128 __builtin_copysignq (__float128, __float128);
__float128 __builtin_infq (void);
__float128 __builtin_huge_valq (void);
__float128 __builtin_nanq (void);
__float128 __builtin_nansq (void);

__float128 __builtin_sqrtf128 (__float128);
__float128 __builtin_fmaf128 (__float128, __float128, __float128);
```

<!-- @node Basic PowerPC Built-in Functions Available on ISA 2.07 -->

<!-- @subsubsection Basic PowerPC Built-in Functions Available on ISA 2.07 -->

#### Funciones integradas básicas de PowerPC disponibles con ISA 2.07

Estas funciones básicas están disponibles en los procesadores PowerPC a partir de ISA 2.07. Salvo que se deshabiliten expresamente opciones en la línea de órdenes, `-mcpu=power8` habilita las mismas opciones que `-mcpu=power7`, además de `-mpower8-fusion`, `-mcrypto`, `-mhtm`, `-mquad-memory` y `-mquad-memory-atomic`.

Este apartado se deja vacío intencionadamente.

<!-- Bloque 0310, extend.texi 24165–24370 -->

<a id="bloque-0310"></a>

<!-- @node Basic PowerPC Built-in Functions Available on ISA 3.0 -->

<!-- @subsubsection Basic PowerPC Built-in Functions Available on ISA 3.0 -->

#### Funciones integradas básicas de PowerPC disponibles con ISA 3.0

Estas funciones básicas están disponibles en los procesadores PowerPC a partir de ISA 3.0. Salvo que se deshabiliten expresamente opciones en la línea de órdenes, `-mcpu=power9` habilita las mismas opciones que `-mcpu=power8`, además de `-misel`.

Las siguientes funciones integradas están disponibles en sistemas Linux de 64 bits que usan el conjunto de instrucciones ISA 3.0 (`-mcpu=power9`):

`__float128 __builtin_addf128_round_to_odd (__float128, __float128)`

Efectúa una suma en coma flotante IEEE de 128 bits con redondeo a impar.

`__float128 __builtin_subf128_round_to_odd (__float128, __float128)`

Efectúa una resta en coma flotante IEEE de 128 bits con redondeo a impar.

`__float128 __builtin_mulf128_round_to_odd (__float128, __float128)`

Efectúa una multiplicación en coma flotante IEEE de 128 bits con redondeo a impar.

`__float128 __builtin_divf128_round_to_odd (__float128, __float128)`

Efectúa una división en coma flotante IEEE de 128 bits con redondeo a impar.

`__float128 __builtin_sqrtf128_round_to_odd (__float128)`

Calcula la raíz cuadrada en coma flotante IEEE de 128 bits con redondeo a impar.

`__float128 __builtin_fmaf128_round_to_odd (__float128, __float128, __float128)`

Efectúa una multiplicación y suma fusionadas en coma flotante IEEE de 128 bits con redondeo a impar.

`double __builtin_truncf128_round_to_odd (__float128)`

Convierte un valor de coma flotante IEEE de 128 bits a `double` con redondeo a impar.

En los procesadores PowerPC también están disponibles las siguientes funciones integradas adicionales a partir de ISA 3.0:

`long long __builtin_darn (void)`

`long long __builtin_darn_raw (void)`

`int __builtin_darn_32 (void)`

`__builtin_darn` y `__builtin_darn_raw` requieren un entorno de 64 bits compatible con ISA 3.0 o posterior. `__builtin_darn` proporciona un número aleatorio acondicionado de 64 bits. `__builtin_darn_raw` proporciona un número aleatorio sin acondicionar de 64 bits. `__builtin_darn_32` proporciona un número aleatorio acondicionado de 32 bits.

En los procesadores PowerPC también están disponibles las siguientes funciones integradas adicionales a partir de ISA 3.0:

```c
int __builtin_byte_in_set (unsigned char u, unsigned long long set);
int __builtin_byte_in_range (unsigned char u, unsigned int range);
int __builtin_byte_in_either_range (unsigned char u, unsigned int ranges);

int __builtin_dfp_dtstsfi_lt (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_lt (unsigned int comparison, _Decimal128 value);
int __builtin_dfp_dtstsfi_lt_dd (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_lt_td (unsigned int comparison, _Decimal128 value);

int __builtin_dfp_dtstsfi_gt (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_gt (unsigned int comparison, _Decimal128 value);
int __builtin_dfp_dtstsfi_gt_dd (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_gt_td (unsigned int comparison, _Decimal128 value);

int __builtin_dfp_dtstsfi_eq (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_eq (unsigned int comparison, _Decimal128 value);
int __builtin_dfp_dtstsfi_eq_dd (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_eq_td (unsigned int comparison, _Decimal128 value);

int __builtin_dfp_dtstsfi_ov (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_ov (unsigned int comparison, _Decimal128 value);
int __builtin_dfp_dtstsfi_ov_dd (unsigned int comparison, _Decimal64 value);
int __builtin_dfp_dtstsfi_ov_td (unsigned int comparison, _Decimal128 value);

double __builtin_mffsl(void);

```

`__builtin_byte_in_set` requiere un entorno de 64 bits compatible con ISA 3.0 o posterior. Devuelve un valor distinto de cero si y solo si el argumento `u` coincide exactamente con uno de los ocho bytes que contiene el argumento `set` de 64 bits.

`__builtin_byte_in_range` y `__builtin_byte_in_either_range` requieren un entorno compatible con ISA 3.0 o posterior. Para ambas funciones, el argumento `range` se codifica en cuatro bytes, en el orden `hi_1:lo_1:hi_2:lo_2`. La primera devuelve un valor distinto de cero si y solo si `u` está entre `lo_2` y `hi_2`, ambos inclusive. La segunda devuelve un valor distinto de cero si y solo si `u` está en el intervalo de `lo_1` a `hi_1` o en el de `lo_2` a `hi_2`, con todos los límites incluidos.

`__builtin_dfp_dtstsfi_lt` devuelve un valor distinto de cero si y solo si el número de dígitos significativos de `value` es inferior a `comparison`. Las variantes `__builtin_dfp_dtstsfi_lt_dd` y `__builtin_dfp_dtstsfi_lt_td` se comportan del mismo modo, pero exigen que `value` sea de tipo `__Decimal64` y `__Decimal128`, respectivamente.

`__builtin_dfp_dtstsfi_gt` devuelve un valor distinto de cero si y solo si el número de dígitos significativos de `value` supera `comparison`. Las variantes `__builtin_dfp_dtstsfi_gt_dd` y `__builtin_dfp_dtstsfi_gt_td` se comportan del mismo modo, pero exigen que `value` sea de tipo `__Decimal64` y `__Decimal128`, respectivamente.

`__builtin_dfp_dtstsfi_eq` devuelve un valor distinto de cero si y solo si el número de dígitos significativos de `value` coincide con `comparison`. Las variantes `__builtin_dfp_dtstsfi_eq_dd` y `__builtin_dfp_dtstsfi_eq_td` se comportan del mismo modo, pero exigen que `value` sea de tipo `__Decimal64` y `__Decimal128`, respectivamente.

`__builtin_dfp_dtstsfi_ov` devuelve un valor distinto de cero si y solo si el número de dígitos significativos de `value` no está definido, por ejemplo, cuando `value` codifica `NaN`. Las variantes `__builtin_dfp_dtstsfi_ov_dd` y `__builtin_dfp_dtstsfi_ov_td` se comportan del mismo modo, pero exigen que `value` sea de tipo `__Decimal64` y `__Decimal128`, respectivamente.

`__builtin_mffsl` usa la instrucción `mffsl` de ISA 3.0 para leer el FPSCR. Es una versión de menor latencia que `mffs`. Si `mffsl` no está disponible, se usa la instrucción anterior, `mffs`, para leer el FPSCR.

<!-- @node Basic PowerPC Built-in Functions Available on ISA 3.1 -->

<!-- @subsubsection Basic PowerPC Built-in Functions Available on ISA 3.1 -->

#### Funciones integradas básicas de PowerPC disponibles con ISA 3.1

Estas funciones básicas están disponibles en los procesadores PowerPC a partir de ISA 3.1. Salvo que se deshabiliten expresamente opciones en la línea de órdenes, `-mcpu=power10` habilita las mismas opciones que `-mcpu=power9`.

Las siguientes funciones integradas están disponibles en sistemas Linux de 64 bits que usan el conjunto de instrucciones de una arquitectura futura (`-mcpu=power10`).

**Nota editorial:** se conserva la referencia del original a una arquitectura «futura», aunque el encabezado identifica ISA 3.1 y la opción indica POWER10.

`unsigned long long __builtin_cfuged (unsigned long long, unsigned long long)`

Efectúa una operación de centrifugado de bits de 64 bits, como la instrucción `cfuged`.

`unsigned long long __builtin_cntlzdm (unsigned long long, unsigned long long)`

Cuenta los ceros iniciales de un valor de 64 bits bajo una máscara, como la instrucción `cntlzdm`.

`unsigned long long __builtin_cnttzdm (unsigned long long, unsigned long long)`

Cuenta los ceros finales de un valor de 64 bits bajo una máscara, como la instrucción `cnttzdm`.

`unsigned long long __builtin_pdepd (unsigned long long, unsigned long long)`

Efectúa un depósito paralelo de bits de 64 bits, como la instrucción `pdepd`.

`unsigned long long __builtin_pextd (unsigned long long, unsigned long long)`

Efectúa una extracción paralela de bits de 64 bits, como la instrucción `pextd`.

`vector signed __int128 vsx_xl_sext (signed long long, signed char *)`

`vector signed __int128 vsx_xl_sext (signed long long, signed short *)`

`vector signed __int128 vsx_xl_sext (signed long long, signed int *)`

`vector signed __int128 vsx_xl_sext (signed long long, signed long long *)`

`vector unsigned __int128 vsx_xl_zext (signed long long, unsigned char *)`

`vector unsigned __int128 vsx_xl_zext (signed long long, unsigned short *)`

`vector unsigned __int128 vsx_xl_zext (signed long long, unsigned int *)`

`vector unsigned __int128 vsx_xl_zext (signed long long, unsigned long long *)`

Carga en un vector `__int128` con extensión de signo, como las instrucciones `lxvrbx`, `lxvrhx`, `lxvrwx` y `lxvrdx` de ISA 3.1.

<!-- Bloque 0311, extend.texi 24371–24700 -->

<a id="bloque-0311"></a>

`void vec_xst_trunc (vector signed __int128, signed long long, signed char *)`

`void vec_xst_trunc (vector signed __int128, signed long long, signed short *)`

`void vec_xst_trunc (vector signed __int128, signed long long, signed int *)`

`void vec_xst_trunc (vector signed __int128, signed long long, signed long long *)`

`void vec_xst_trunc (vector unsigned __int128, signed long long, unsigned char *)`

`void vec_xst_trunc (vector unsigned __int128, signed long long, unsigned short *)`

`void vec_xst_trunc (vector unsigned __int128, signed long long, unsigned int *)`

`void vec_xst_trunc (vector unsigned __int128, signed long long, unsigned long long *)`

Trunca y almacena el elemento situado más a la derecha del vector, como las instrucciones `stxvrbx`, `stxvrhx`, `stxvrwx` y `stxvrdx` de ISA 3.1.

<!-- @node PowerPC AltiVec/VSX Built-in Functions -->

<!-- @subsection PowerPC AltiVec/VSX Built-in Functions -->

### 7.13.24. Funciones integradas AltiVec/VSX de PowerPC

GCC proporciona una interfaz para acceder desde los procesadores PowerPC a las operaciones AltiVec descritas en el manual de la interfaz de programación AltiVec de Motorola. La interfaz está disponible al incluir `<altivec.h>` y usar `-maltivec` y `-mabi=altivec`. Admite los siguientes tipos vectoriales:

```c
vector unsigned char
vector signed char
vector bool char

vector unsigned short
vector signed short
vector bool short
vector pixel

vector unsigned int
vector signed int
vector bool int
vector float
```

La implementación de GCC de la interfaz de alto nivel disponible desde C y C++ difiere en varios aspectos de la documentación de Motorola.

- Una constante vectorial es una lista de expresiones constantes entre llaves.

- Un inicializador vectorial no requiere una conversión explícita si la constante vectorial tiene el mismo tipo que la variable que se inicializa.

- Si se omite `signed` o `unsigned`, el tipo vectorial hereda el signo predeterminado del tipo base. Como ese valor depende del sistema operativo, un programa portable siempre debe indicar si el tipo tiene signo.

- Al compilar con `-maltivec` se añaden las palabras clave `__vector`, `vector`, `__pixel`, `pixel`, `__bool` y `bool`. Al compilar en modo ISO C se desactiva la sustitución dependiente del contexto de `vector`, `pixel` y `bool`. Para usarlas en ese modo, es necesario incluir `<altivec.h>`.

- GCC permite usar un nombre `typedef` como especificador del tipo vectorial, pero solo en los casos siguientes:

  - Al usar `__vector` en lugar de `vector`, por ejemplo:

    ```c
    typedef signed short int16;
    __vector int16 data;
    ```

  - Al usar `vector` en el modo de palabras clave y definiciones preestablecidas, por ejemplo:

    ```c
    typedef signed short int16;
    vector int16 data;
    ```

  Ese modo se habilita desactivando las extensiones GNU (por ejemplo, con `-std=c11`) e incluyendo `<altivec.h>`.

- En C, las funciones sobrecargadas se implementan como macros, por lo que lo siguiente no funciona:

  ```c
    vec_add ((vector signed int){1, 2, 3, 4}, foo);
  ```

  Como `vec_add` es una macro, la constante vectorial del ejemplo se interpreta como cuatro argumentos separados. Para que funcione, debe encerrarse el argumento completo entre paréntesis.

**Nota:** solo se admite la interfaz `<altivec.h>`. GCC usa internamente funciones integradas para implementar lo que ofrece esa cabecera, pero esas funciones internas no forman parte de la interfaz soportada y pueden cambiar sin previo aviso.

GCC cumple la [referencia de programación de funciones intrínsecas de vectores Power (PVIPR)](https://openpowerfoundation.org/specifications/vectorintrinsicprogrammingreference/). Su capítulo 4 documenta por completo las interfaces de la API vectorial que deben ofrecer los compiladores conformes. Se recomienda usar preferentemente esas interfaces. Sin embargo, GCC ha ofrecido históricamente otras interfaces para acceder a las instrucciones vectoriales; a continuación se describen brevemente. Cuando la PVIPR ofrece una interfaz portable, las otras funciones de GCC con las mismas capacidades deben considerarse obsoletas.

<!-- El enlace del Texinfo (https://openpowerfoundation.org/?resource_lib=power-vector-intrinsic-programming-reference) abre la portada. Se enlaza la página vigente de la misma especificación publicada por la OpenPOWER Foundation. -->

La PVIPR documenta las siguientes funciones sobrecargadas:

| Función | Función | Función |
|---|---|---|
| `vec_abs` | `vec_absd` | `vec_abss` |
| `vec_add` | `vec_addc` | `vec_adde` |
| `vec_addec` | `vec_adds` | `vec_all_eq` |
| `vec_all_ge` | `vec_all_gt` | `vec_all_in` |
| `vec_all_le` | `vec_all_lt` | `vec_all_nan` |
| `vec_all_ne` | `vec_all_nge` | `vec_all_ngt` |
| `vec_all_nle` | `vec_all_nlt` | `vec_all_numeric` |
| `vec_and` | `vec_andc` | `vec_any_eq` |
| `vec_any_ge` | `vec_any_gt` | `vec_any_le` |
| `vec_any_lt` | `vec_any_nan` | `vec_any_ne` |
| `vec_any_nge` | `vec_any_ngt` | `vec_any_nle` |
| `vec_any_nlt` | `vec_any_numeric` | `vec_any_out` |
| `vec_avg` | `vec_bperm` | `vec_ceil` |
| `vec_cipher_be` | `vec_cipherlast_be` | `vec_cmpb` |
| `vec_cmpeq` | `vec_cmpge` | `vec_cmpgt` |
| `vec_cmple` | `vec_cmplt` | `vec_cmpne` |
| `vec_cmpnez` | `vec_cntlz` | `vec_cntlz_lsbb` |
| `vec_cnttz` | `vec_cnttz_lsbb` | `vec_cpsgn` |
| `vec_ctf` | `vec_cts` | `vec_ctu` |
| `vec_div` | `vec_double` | `vec_doublee` |
| `vec_doubleh` | `vec_doublel` | `vec_doubleo` |
| `vec_eqv` | `vec_expte` | `vec_extract` |
| `vec_extract_exp` | `vec_extract_fp32_from_shorth` | `vec_extract_fp32_from_shortl` |
| `vec_extract_sig` | `vec_extract_4b` | `vec_first_match_index` |
| `vec_first_match_or_eos_index` | `vec_first_mismatch_index` | `vec_first_mismatch_or_eos_index` |
| `vec_float` | `vec_float2` | `vec_floate` |
| `vec_floato` | `vec_floor` | `vec_gb` |
| `vec_insert` | `vec_insert_exp` | `vec_insert4b` |
| `vec_ld` | `vec_lde` | `vec_ldl` |
| `vec_loge` | `vec_madd` | `vec_madds` |
| `vec_max` | `vec_mergee` | `vec_mergeh` |
| `vec_mergel` | `vec_mergeo` | `vec_mfvscr` |
| `vec_min` | `vec_mradds` | `vec_msub` |
| `vec_msum` | `vec_msums` | `vec_mtvscr` |
| `vec_mul` | `vec_mule` | `vec_mulo` |
| `vec_nabs` | `vec_nand` | `vec_ncipher_be` |
| `vec_ncipherlast_be` | `vec_nearbyint` | `vec_neg` |
| `vec_nmadd` | `vec_nmsub` | `vec_nor` |
| `vec_or` | `vec_orc` | `vec_pack` |
| `vec_pack_to_short_fp32` | `vec_packpx` | `vec_packs` |
| `vec_packsu` | `vec_parity_lsbb` | `vec_perm` |
| `vec_permxor` | `vec_pmsum_be` | `vec_popcnt` |
| `vec_re` | `vec_recipdiv` | `vec_revb` |
| `vec_reve` | `vec_rint` | `vec_rl` |
| `vec_rlmi` | `vec_rlnm` | `vec_round` |
| `vec_rsqrt` | `vec_rsqrte` | `vec_sbox_be` |
| `vec_sel` | `vec_shasigma_be` | `vec_signed` |
| `vec_signed2` | `vec_signede` | `vec_signedo` |
| `vec_sl` | `vec_sld` | `vec_sldw` |
| `vec_sll` | `vec_slo` | `vec_slv` |
| `vec_splat` | `vec_splat_s8` | `vec_splat_s16` |
| `vec_splat_s32` | `vec_splat_u8` | `vec_splat_u16` |
| `vec_splat_u32` | `vec_splats` | `vec_sqrt` |
| `vec_sr` | `vec_sra` | `vec_srl` |
| `vec_sro` | `vec_srv` | `vec_st` |
| `vec_ste` | `vec_stl` | `vec_sub` |
| `vec_subc` | `vec_sube` | `vec_subec` |
| `vec_subs` | `vec_sum2s` | `vec_sum4s` |
| `vec_sums` | `vec_test_data_class` | `vec_trunc` |
| `vec_unpackh` | `vec_unpackl` | `vec_unsigned` |
| `vec_unsigned2` | `vec_unsignede` | `vec_unsignedo` |
| `vec_xl` | `vec_xl_be` | `vec_xl_len` |
| `vec_xl_len_r` | `vec_xor` | `vec_xst` |
| `vec_xst_be` | `vec_xst_len` | `vec_xst_len_r` |

<!--
@menu
* PowerPC AltiVec Built-in Functions on ISA 2.05::
* PowerPC AltiVec Built-in Functions Available on ISA 2.06::
* PowerPC AltiVec Built-in Functions Available on ISA 2.07::
* PowerPC AltiVec Built-in Functions Available on ISA 3.0::
* PowerPC AltiVec Built-in Functions Available on ISA 3.1::
@end menu
-->

<!-- Bloque 0312, extend.texi 24701–24902 -->

<a id="bloque-0312"></a>

<!-- @node PowerPC AltiVec Built-in Functions on ISA 2.05 -->

<!-- @subsubsection PowerPC AltiVec Built-in Functions on ISA 2.05 -->

#### Funciones integradas AltiVec de PowerPC con ISA 2.05

Se admiten las siguientes interfaces para las operaciones genéricas y específicas de AltiVec y para sus predicados. Cuando hay una correspondencia directa entre las operaciones genéricas y las específicas, solo se muestran los nombres genéricos, aunque también pueden usarse las operaciones específicas.

Los argumentos documentados como `const int` requieren valores enteros literales dentro del intervalo exigido por cada operación.

Aquí solo se enumeran las funciones que no recoge la PVIPR.

```c
void vec_dss (const int);

void vec_dssall (void);

void vec_dst (const vector unsigned char *, int, const int);
void vec_dst (const vector signed char *, int, const int);
void vec_dst (const vector bool char *, int, const int);
void vec_dst (const vector unsigned short *, int, const int);
void vec_dst (const vector signed short *, int, const int);
void vec_dst (const vector bool short *, int, const int);
void vec_dst (const vector pixel *, int, const int);
void vec_dst (const vector unsigned int *, int, const int);
void vec_dst (const vector signed int *, int, const int);
void vec_dst (const vector bool int *, int, const int);
void vec_dst (const vector float *, int, const int);
void vec_dst (const unsigned char *, int, const int);
void vec_dst (const signed char *, int, const int);
void vec_dst (const unsigned short *, int, const int);
void vec_dst (const short *, int, const int);
void vec_dst (const unsigned int *, int, const int);
void vec_dst (const int *, int, const int);
void vec_dst (const float *, int, const int);

void vec_dstst (const vector unsigned char *, int, const int);
void vec_dstst (const vector signed char *, int, const int);
void vec_dstst (const vector bool char *, int, const int);
void vec_dstst (const vector unsigned short *, int, const int);
void vec_dstst (const vector signed short *, int, const int);
void vec_dstst (const vector bool short *, int, const int);
void vec_dstst (const vector pixel *, int, const int);
void vec_dstst (const vector unsigned int *, int, const int);
void vec_dstst (const vector signed int *, int, const int);
void vec_dstst (const vector bool int *, int, const int);
void vec_dstst (const vector float *, int, const int);
void vec_dstst (const unsigned char *, int, const int);
void vec_dstst (const signed char *, int, const int);
void vec_dstst (const unsigned short *, int, const int);
void vec_dstst (const short *, int, const int);
void vec_dstst (const unsigned int *, int, const int);
void vec_dstst (const int *, int, const int);
void vec_dstst (const unsigned long *, int, const int);
void vec_dstst (const long *, int, const int);
void vec_dstst (const float *, int, const int);

void vec_dststt (const vector unsigned char *, int, const int);
void vec_dststt (const vector signed char *, int, const int);
void vec_dststt (const vector bool char *, int, const int);
void vec_dststt (const vector unsigned short *, int, const int);
void vec_dststt (const vector signed short *, int, const int);
void vec_dststt (const vector bool short *, int, const int);
void vec_dststt (const vector pixel *, int, const int);
void vec_dststt (const vector unsigned int *, int, const int);
void vec_dststt (const vector signed int *, int, const int);
void vec_dststt (const vector bool int *, int, const int);
void vec_dststt (const vector float *, int, const int);
void vec_dststt (const unsigned char *, int, const int);
void vec_dststt (const signed char *, int, const int);
void vec_dststt (const unsigned short *, int, const int);
void vec_dststt (const short *, int, const int);
void vec_dststt (const unsigned int *, int, const int);
void vec_dststt (const int *, int, const int);
void vec_dststt (const float *, int, const int);

void vec_dstt (const vector unsigned char *, int, const int);
void vec_dstt (const vector signed char *, int, const int);
void vec_dstt (const vector bool char *, int, const int);
void vec_dstt (const vector unsigned short *, int, const int);
void vec_dstt (const vector signed short *, int, const int);
void vec_dstt (const vector bool short *, int, const int);
void vec_dstt (const vector pixel *, int, const int);
void vec_dstt (const vector unsigned int *, int, const int);
void vec_dstt (const vector signed int *, int, const int);
void vec_dstt (const vector bool int *, int, const int);
void vec_dstt (const vector float *, int, const int);
void vec_dstt (const unsigned char *, int, const int);
void vec_dstt (const signed char *, int, const int);
void vec_dstt (const unsigned short *, int, const int);
void vec_dstt (const short *, int, const int);
void vec_dstt (const unsigned int *, int, const int);
void vec_dstt (const int *, int, const int);
void vec_dstt (const float *, int, const int);

vector signed char vec_lvebx (int, char *);
vector unsigned char vec_lvebx (int, unsigned char *);

vector signed short vec_lvehx (int, short *);
vector unsigned short vec_lvehx (int, unsigned short *);

vector float vec_lvewx (int, float *);
vector signed int vec_lvewx (int, int *);
vector unsigned int vec_lvewx (int, unsigned int *);

vector unsigned char vec_lvsl (int, const unsigned char *);
vector unsigned char vec_lvsl (int, const signed char *);
vector unsigned char vec_lvsl (int, const unsigned short *);
vector unsigned char vec_lvsl (int, const short *);
vector unsigned char vec_lvsl (int, const unsigned int *);
vector unsigned char vec_lvsl (int, const int *);
vector unsigned char vec_lvsl (int, const float *);

vector unsigned char vec_lvsr (int, const unsigned char *);
vector unsigned char vec_lvsr (int, const signed char *);
vector unsigned char vec_lvsr (int, const unsigned short *);
vector unsigned char vec_lvsr (int, const short *);
vector unsigned char vec_lvsr (int, const unsigned int *);
vector unsigned char vec_lvsr (int, const int *);
vector unsigned char vec_lvsr (int, const float *);

void vec_stvebx (vector signed char, int, signed char *);
void vec_stvebx (vector unsigned char, int, unsigned char *);
void vec_stvebx (vector bool char, int, signed char *);
void vec_stvebx (vector bool char, int, unsigned char *);

void vec_stvehx (vector signed short, int, short *);
void vec_stvehx (vector unsigned short, int, unsigned short *);
void vec_stvehx (vector bool short, int, short *);
void vec_stvehx (vector bool short, int, unsigned short *);

void vec_stvewx (vector float, int, float *);
void vec_stvewx (vector signed int, int, int *);
void vec_stvewx (vector unsigned int, int, unsigned int *);
void vec_stvewx (vector bool int, int, int *);
void vec_stvewx (vector bool int, int, unsigned int *);

vector float vec_vaddfp (vector float, vector float);

vector signed char vec_vaddsbs (vector bool char, vector signed char);
vector signed char vec_vaddsbs (vector signed char, vector bool char);
vector signed char vec_vaddsbs (vector signed char, vector signed char);

vector signed short vec_vaddshs (vector bool short, vector signed short);
vector signed short vec_vaddshs (vector signed short, vector bool short);
vector signed short vec_vaddshs (vector signed short, vector signed short);

vector signed int vec_vaddsws (vector bool int, vector signed int);
vector signed int vec_vaddsws (vector signed int, vector bool int);
vector signed int vec_vaddsws (vector signed int, vector signed int);

vector signed char vec_vaddubm (vector bool char, vector signed char);
vector signed char vec_vaddubm (vector signed char, vector bool char);
vector signed char vec_vaddubm (vector signed char, vector signed char);
vector unsigned char vec_vaddubm (vector bool char, vector unsigned char);
vector unsigned char vec_vaddubm (vector unsigned char, vector bool char);
vector unsigned char vec_vaddubm (vector unsigned char, vector unsigned char);

vector unsigned char vec_vaddubs (vector bool char, vector unsigned char);
vector unsigned char vec_vaddubs (vector unsigned char, vector bool char);
vector unsigned char vec_vaddubs (vector unsigned char, vector unsigned char);

vector signed short vec_vadduhm (vector bool short, vector signed short);
vector signed short vec_vadduhm (vector signed short, vector bool short);
vector signed short vec_vadduhm (vector signed short, vector signed short);
vector unsigned short vec_vadduhm (vector bool short, vector unsigned short);
vector unsigned short vec_vadduhm (vector unsigned short, vector bool short);
vector unsigned short vec_vadduhm (vector unsigned short, vector unsigned short);

vector unsigned short vec_vadduhs (vector bool short, vector unsigned short);
vector unsigned short vec_vadduhs (vector unsigned short, vector bool short);
vector unsigned short vec_vadduhs (vector unsigned short, vector unsigned short);

vector signed int vec_vadduwm (vector bool int, vector signed int);
vector signed int vec_vadduwm (vector signed int, vector bool int);
vector signed int vec_vadduwm (vector signed int, vector signed int);
vector unsigned int vec_vadduwm (vector bool int, vector unsigned int);
vector unsigned int vec_vadduwm (vector unsigned int, vector bool int);
vector unsigned int vec_vadduwm (vector unsigned int, vector unsigned int);

vector unsigned int vec_vadduws (vector bool int, vector unsigned int);
vector unsigned int vec_vadduws (vector unsigned int, vector bool int);
vector unsigned int vec_vadduws (vector unsigned int, vector unsigned int);

vector signed char vec_vavgsb (vector signed char, vector signed char);

vector signed short vec_vavgsh (vector signed short, vector signed short);

vector signed int vec_vavgsw (vector signed int, vector signed int);

vector unsigned char vec_vavgub (vector unsigned char, vector unsigned char);

vector unsigned short vec_vavguh (vector unsigned short, vector unsigned short);

vector unsigned int vec_vavguw (vector unsigned int, vector unsigned int);

vector float vec_vcfsx (vector signed int, const int);

vector float vec_vcfux (vector unsigned int, const int);

```

<!-- Bloque 0313, extend.texi 24903–25108 -->

<a id="bloque-0313"></a>

```c
vector bool int vec_vcmpeqfp (vector float, vector float);

vector bool char vec_vcmpequb (vector signed char, vector signed char);
vector bool char vec_vcmpequb (vector unsigned char, vector unsigned char);

vector bool short vec_vcmpequh (vector signed short, vector signed short);
vector bool short vec_vcmpequh (vector unsigned short, vector unsigned short);

vector bool int vec_vcmpequw (vector signed int, vector signed int);
vector bool int vec_vcmpequw (vector unsigned int, vector unsigned int);

vector bool int vec_vcmpgtfp (vector float, vector float);

vector bool char vec_vcmpgtsb (vector signed char, vector signed char);

vector bool short vec_vcmpgtsh (vector signed short, vector signed short);

vector bool int vec_vcmpgtsw (vector signed int, vector signed int);

vector bool char vec_vcmpgtub (vector unsigned char, vector unsigned char);

vector bool short vec_vcmpgtuh (vector unsigned short, vector unsigned short);

vector bool int vec_vcmpgtuw (vector unsigned int, vector unsigned int);

vector float vec_vmaxfp (vector float, vector float);

vector signed char vec_vmaxsb (vector bool char, vector signed char);
vector signed char vec_vmaxsb (vector signed char, vector bool char);
vector signed char vec_vmaxsb (vector signed char, vector signed char);

vector signed short vec_vmaxsh (vector bool short, vector signed short);
vector signed short vec_vmaxsh (vector signed short, vector bool short);
vector signed short vec_vmaxsh (vector signed short, vector signed short);

vector signed int vec_vmaxsw (vector bool int, vector signed int);
vector signed int vec_vmaxsw (vector signed int, vector bool int);
vector signed int vec_vmaxsw (vector signed int, vector signed int);

vector unsigned char vec_vmaxub (vector bool char, vector unsigned char);
vector unsigned char vec_vmaxub (vector unsigned char, vector bool char);
vector unsigned char vec_vmaxub (vector unsigned char, vector unsigned char);

vector unsigned short vec_vmaxuh (vector bool short, vector unsigned short);
vector unsigned short vec_vmaxuh (vector unsigned short, vector bool short);
vector unsigned short vec_vmaxuh (vector unsigned short, vector unsigned short);

vector unsigned int vec_vmaxuw (vector bool int, vector unsigned int);
vector unsigned int vec_vmaxuw (vector unsigned int, vector bool int);
vector unsigned int vec_vmaxuw (vector unsigned int, vector unsigned int);

vector float vec_vminfp (vector float, vector float);

vector signed char vec_vminsb (vector bool char, vector signed char);
vector signed char vec_vminsb (vector signed char, vector bool char);
vector signed char vec_vminsb (vector signed char, vector signed char);

vector signed short vec_vminsh (vector bool short, vector signed short);
vector signed short vec_vminsh (vector signed short, vector bool short);
vector signed short vec_vminsh (vector signed short, vector signed short);

vector signed int vec_vminsw (vector bool int, vector signed int);
vector signed int vec_vminsw (vector signed int, vector bool int);
vector signed int vec_vminsw (vector signed int, vector signed int);

vector unsigned char vec_vminub (vector bool char, vector unsigned char);
vector unsigned char vec_vminub (vector unsigned char, vector bool char);
vector unsigned char vec_vminub (vector unsigned char, vector unsigned char);

vector unsigned short vec_vminuh (vector bool short, vector unsigned short);
vector unsigned short vec_vminuh (vector unsigned short, vector bool short);
vector unsigned short vec_vminuh (vector unsigned short, vector unsigned short);

vector unsigned int vec_vminuw (vector bool int, vector unsigned int);
vector unsigned int vec_vminuw (vector unsigned int, vector bool int);
vector unsigned int vec_vminuw (vector unsigned int, vector unsigned int);

vector bool char vec_vmrghb (vector bool char, vector bool char);
vector signed char vec_vmrghb (vector signed char, vector signed char);
vector unsigned char vec_vmrghb (vector unsigned char, vector unsigned char);

vector bool short vec_vmrghh (vector bool short, vector bool short);
vector signed short vec_vmrghh (vector signed short, vector signed short);
vector unsigned short vec_vmrghh (vector unsigned short, vector unsigned short);
vector pixel vec_vmrghh (vector pixel, vector pixel);

vector float vec_vmrghw (vector float, vector float);
vector bool int vec_vmrghw (vector bool int, vector bool int);
vector signed int vec_vmrghw (vector signed int, vector signed int);
vector unsigned int vec_vmrghw (vector unsigned int, vector unsigned int);

vector bool char vec_vmrglb (vector bool char, vector bool char);
vector signed char vec_vmrglb (vector signed char, vector signed char);
vector unsigned char vec_vmrglb (vector unsigned char, vector unsigned char);

vector bool short vec_vmrglh (vector bool short, vector bool short);
vector signed short vec_vmrglh (vector signed short, vector signed short);
vector unsigned short vec_vmrglh (vector unsigned short, vector unsigned short);
vector pixel vec_vmrglh (vector pixel, vector pixel);

vector float vec_vmrglw (vector float, vector float);
vector signed int vec_vmrglw (vector signed int, vector signed int);
vector unsigned int vec_vmrglw (vector unsigned int, vector unsigned int);
vector bool int vec_vmrglw (vector bool int, vector bool int);

vector signed int vec_vmsummbm (vector signed char, vector unsigned char,
                                vector signed int);

vector signed int vec_vmsumshm (vector signed short, vector signed short,
                                vector signed int);

vector signed int vec_vmsumshs (vector signed short, vector signed short,
                                vector signed int);

vector unsigned int vec_vmsumubm (vector unsigned char, vector unsigned char,
                                  vector unsigned int);

vector unsigned int vec_vmsumuhm (vector unsigned short, vector unsigned short,
                                  vector unsigned int);

vector unsigned int vec_vmsumuhs (vector unsigned short, vector unsigned short,
                                  vector unsigned int);

vector signed short vec_vmulesb (vector signed char, vector signed char);

vector signed int vec_vmulesh (vector signed short, vector signed short);

vector unsigned short vec_vmuleub (vector unsigned char, vector unsigned char);

vector unsigned int vec_vmuleuh (vector unsigned short, vector unsigned short);

vector signed short vec_vmulosb (vector signed char, vector signed char);

vector signed int vec_vmulosh (vector signed short, vector signed short);

vector unsigned short vec_vmuloub (vector unsigned char, vector unsigned char);

vector unsigned int vec_vmulouh (vector unsigned short, vector unsigned short);

vector signed char vec_vpkshss (vector signed short, vector signed short);

vector unsigned char vec_vpkshus (vector signed short, vector signed short);

vector signed short vec_vpkswss (vector signed int, vector signed int);

vector unsigned short vec_vpkswus (vector signed int, vector signed int);

vector bool char vec_vpkuhum (vector bool short, vector bool short);
vector signed char vec_vpkuhum (vector signed short, vector signed short);
vector unsigned char vec_vpkuhum (vector unsigned short, vector unsigned short);

vector unsigned char vec_vpkuhus (vector unsigned short, vector unsigned short);

vector bool short vec_vpkuwum (vector bool int, vector bool int);
vector signed short vec_vpkuwum (vector signed int, vector signed int);
vector unsigned short vec_vpkuwum (vector unsigned int, vector unsigned int);

vector unsigned short vec_vpkuwus (vector unsigned int, vector unsigned int);

vector signed char vec_vrlb (vector signed char, vector unsigned char);
vector unsigned char vec_vrlb (vector unsigned char, vector unsigned char);

vector signed short vec_vrlh (vector signed short, vector unsigned short);
vector unsigned short vec_vrlh (vector unsigned short, vector unsigned short);

vector signed int vec_vrlw (vector signed int, vector unsigned int);
vector unsigned int vec_vrlw (vector unsigned int, vector unsigned int);

vector signed char vec_vslb (vector signed char, vector unsigned char);
vector unsigned char vec_vslb (vector unsigned char, vector unsigned char);

vector signed short vec_vslh (vector signed short, vector unsigned short);
vector unsigned short vec_vslh (vector unsigned short, vector unsigned short);

vector signed int vec_vslw (vector signed int, vector unsigned int);
vector unsigned int vec_vslw (vector unsigned int, vector unsigned int);

vector signed char vec_vspltb (vector signed char, const int);
vector unsigned char vec_vspltb (vector unsigned char, const int);
vector bool char vec_vspltb (vector bool char, const int);

vector bool short vec_vsplth (vector bool short, const int);
vector signed short vec_vsplth (vector signed short, const int);
vector unsigned short vec_vsplth (vector unsigned short, const int);
vector pixel vec_vsplth (vector pixel, const int);

vector float vec_vspltw (vector float, const int);
vector signed int vec_vspltw (vector signed int, const int);
vector unsigned int vec_vspltw (vector unsigned int, const int);
vector bool int vec_vspltw (vector bool int, const int);

vector signed char vec_vsrab (vector signed char, vector unsigned char);
vector unsigned char vec_vsrab (vector unsigned char, vector unsigned char);

vector signed short vec_vsrah (vector signed short, vector unsigned short);
vector unsigned short vec_vsrah (vector unsigned short, vector unsigned short);

vector signed int vec_vsraw (vector signed int, vector unsigned int);
vector unsigned int vec_vsraw (vector unsigned int, vector unsigned int);

vector signed char vec_vsrb (vector signed char, vector unsigned char);
vector unsigned char vec_vsrb (vector unsigned char, vector unsigned char);

vector signed short vec_vsrh (vector signed short, vector unsigned short);
vector unsigned short vec_vsrh (vector unsigned short, vector unsigned short);

```

<!-- Bloque 0314, extend.texi 25109–25310 -->

<a id="bloque-0314"></a>

```c
vector signed int vec_vsrw (vector signed int, vector unsigned int);
vector unsigned int vec_vsrw (vector unsigned int, vector unsigned int);

vector float vec_vsubfp (vector float, vector float);

vector signed char vec_vsubsbs (vector bool char, vector signed char);
vector signed char vec_vsubsbs (vector signed char, vector bool char);
vector signed char vec_vsubsbs (vector signed char, vector signed char);

vector signed short vec_vsubshs (vector bool short, vector signed short);
vector signed short vec_vsubshs (vector signed short, vector bool short);
vector signed short vec_vsubshs (vector signed short, vector signed short);

vector signed int vec_vsubsws (vector bool int, vector signed int);
vector signed int vec_vsubsws (vector signed int, vector bool int);
vector signed int vec_vsubsws (vector signed int, vector signed int);

vector signed char vec_vsububm (vector bool char, vector signed char);
vector signed char vec_vsububm (vector signed char, vector bool char);
vector signed char vec_vsububm (vector signed char, vector signed char);
vector unsigned char vec_vsububm (vector bool char, vector unsigned char);
vector unsigned char vec_vsububm (vector unsigned char, vector bool char);
vector unsigned char vec_vsububm (vector unsigned char, vector unsigned char);

vector unsigned char vec_vsububs (vector bool char, vector unsigned char);
vector unsigned char vec_vsububs (vector unsigned char, vector bool char);
vector unsigned char vec_vsububs (vector unsigned char, vector unsigned char);

vector signed short vec_vsubuhm (vector bool short, vector signed short);
vector signed short vec_vsubuhm (vector signed short, vector bool short);
vector signed short vec_vsubuhm (vector signed short, vector signed short);
vector unsigned short vec_vsubuhm (vector bool short, vector unsigned short);
vector unsigned short vec_vsubuhm (vector unsigned short, vector bool short);
vector unsigned short vec_vsubuhm (vector unsigned short, vector unsigned short);

vector unsigned short vec_vsubuhs (vector bool short, vector unsigned short);
vector unsigned short vec_vsubuhs (vector unsigned short, vector bool short);
vector unsigned short vec_vsubuhs (vector unsigned short, vector unsigned short);

vector signed int vec_vsubuwm (vector bool int, vector signed int);
vector signed int vec_vsubuwm (vector signed int, vector bool int);
vector signed int vec_vsubuwm (vector signed int, vector signed int);
vector unsigned int vec_vsubuwm (vector bool int, vector unsigned int);
vector unsigned int vec_vsubuwm (vector unsigned int, vector bool int);
vector unsigned int vec_vsubuwm (vector unsigned int, vector unsigned int);

vector unsigned int vec_vsubuws (vector bool int, vector unsigned int);
vector unsigned int vec_vsubuws (vector unsigned int, vector bool int);
vector unsigned int vec_vsubuws (vector unsigned int, vector unsigned int);

vector signed int vec_vsum4sbs (vector signed char, vector signed int);

vector signed int vec_vsum4shs (vector signed short, vector signed int);

vector unsigned int vec_vsum4ubs (vector unsigned char, vector unsigned int);

vector unsigned int vec_vupkhpx (vector pixel);

vector bool short vec_vupkhsb (vector bool char);
vector signed short vec_vupkhsb (vector signed char);

vector bool int vec_vupkhsh (vector bool short);
vector signed int vec_vupkhsh (vector signed short);

vector unsigned int vec_vupklpx (vector pixel);

vector bool short vec_vupklsb (vector bool char);
vector signed short vec_vupklsb (vector signed char);

vector bool int vec_vupklsh (vector bool short);
vector signed int vec_vupklsh (vector signed short);
```

<!-- @node PowerPC AltiVec Built-in Functions Available on ISA 2.06 -->

<!-- @subsubsection PowerPC AltiVec Built-in Functions Available on ISA 2.06 -->

#### Funciones integradas AltiVec de PowerPC disponibles con ISA 2.06

Estas funciones integradas AltiVec están disponibles en los procesadores PowerPC a partir de ISA 2.06. Normalmente se habilitan añadiendo `-mvsx` a la línea de órdenes.

Con `-mvsx` se implementan los siguientes tipos vectoriales adicionales:

```c
vector unsigned __int128
vector signed __int128
vector unsigned long long int
vector signed long long int
vector double
```

Los tipos `long long` solo se implementan para la generación de código de 64 bits.

Aquí solo se enumeran las funciones que no recoge la PVIPR.

```c
void vec_dst (const unsigned long *, int, const int);
void vec_dst (const long *, int, const int);

void vec_dststt (const unsigned long *, int, const int);
void vec_dststt (const long *, int, const int);

void vec_dstt (const unsigned long *, int, const int);
void vec_dstt (const long *, int, const int);

vector unsigned char vec_lvsl (int, const unsigned long *);
vector unsigned char vec_lvsl (int, const long *);

vector unsigned char vec_lvsr (int, const unsigned long *);
vector unsigned char vec_lvsr (int, const long *);

vector unsigned char vec_lvsl (int, const double *);
vector unsigned char vec_lvsr (int, const double *);

vector double vec_vsx_ld (int, const vector double *);
vector double vec_vsx_ld (int, const double *);
vector float vec_vsx_ld (int, const vector float *);
vector float vec_vsx_ld (int, const float *);
vector bool int vec_vsx_ld (int, const vector bool int *);
vector signed int vec_vsx_ld (int, const vector signed int *);
vector signed int vec_vsx_ld (int, const int *);
vector signed int vec_vsx_ld (int, const long *);
vector unsigned int vec_vsx_ld (int, const vector unsigned int *);
vector unsigned int vec_vsx_ld (int, const unsigned int *);
vector unsigned int vec_vsx_ld (int, const unsigned long *);
vector bool short vec_vsx_ld (int, const vector bool short *);
vector pixel vec_vsx_ld (int, const vector pixel *);
vector signed short vec_vsx_ld (int, const vector signed short *);
vector signed short vec_vsx_ld (int, const short *);
vector unsigned short vec_vsx_ld (int, const vector unsigned short *);
vector unsigned short vec_vsx_ld (int, const unsigned short *);
vector bool char vec_vsx_ld (int, const vector bool char *);
vector signed char vec_vsx_ld (int, const vector signed char *);
vector signed char vec_vsx_ld (int, const signed char *);
vector unsigned char vec_vsx_ld (int, const vector unsigned char *);
vector unsigned char vec_vsx_ld (int, const unsigned char *);

void vec_vsx_st (vector double, int, vector double *);
void vec_vsx_st (vector double, int, double *);
void vec_vsx_st (vector float, int, vector float *);
void vec_vsx_st (vector float, int, float *);
void vec_vsx_st (vector signed int, int, vector signed int *);
void vec_vsx_st (vector signed int, int, int *);
void vec_vsx_st (vector unsigned int, int, vector unsigned int *);
void vec_vsx_st (vector unsigned int, int, unsigned int *);
void vec_vsx_st (vector bool int, int, vector bool int *);
void vec_vsx_st (vector bool int, int, unsigned int *);
void vec_vsx_st (vector bool int, int, int *);
void vec_vsx_st (vector signed short, int, vector signed short *);
void vec_vsx_st (vector signed short, int, short *);
void vec_vsx_st (vector unsigned short, int, vector unsigned short *);
void vec_vsx_st (vector unsigned short, int, unsigned short *);
void vec_vsx_st (vector bool short, int, vector bool short *);
void vec_vsx_st (vector bool short, int, unsigned short *);
void vec_vsx_st (vector pixel, int, vector pixel *);
void vec_vsx_st (vector pixel, int, unsigned short *);
void vec_vsx_st (vector pixel, int, short *);
void vec_vsx_st (vector bool short, int, short *);
void vec_vsx_st (vector signed char, int, vector signed char *);
void vec_vsx_st (vector signed char, int, signed char *);
void vec_vsx_st (vector unsigned char, int, vector unsigned char *);
void vec_vsx_st (vector unsigned char, int, unsigned char *);
void vec_vsx_st (vector bool char, int, vector bool char *);
void vec_vsx_st (vector bool char, int, unsigned char *);
void vec_vsx_st (vector bool char, int, signed char *);

vector double vec_xxpermdi (vector double, vector double, const int);
vector float vec_xxpermdi (vector float, vector float, const int);
vector __int128 vec_xxpermdi (vector __int128,
                              vector __int128, const int);
vector __uint128 vec_xxpermdi (vector __uint128,
                               vector __uint128, const int);
vector long long vec_xxpermdi (vector long long, vector long long, const int);
vector unsigned long long vec_xxpermdi (vector unsigned long long,
                                        vector unsigned long long, const int);
vector int vec_xxpermdi (vector int, vector int, const int);
vector unsigned int vec_xxpermdi (vector unsigned int,
                                  vector unsigned int, const int);
vector short vec_xxpermdi (vector short, vector short, const int);
vector unsigned short vec_xxpermdi (vector unsigned short,
                                    vector unsigned short, const int);
vector signed char vec_xxpermdi (vector signed char, vector signed char,
                                 const int);
vector unsigned char vec_xxpermdi (vector unsigned char,
                                   vector unsigned char, const int);

vector double vec_xxsldi (vector double, vector double, int);
vector float vec_xxsldi (vector float, vector float, int);
vector long long vec_xxsldi (vector long long, vector long long, int);
vector unsigned long long vec_xxsldi (vector unsigned long long,
                                      vector unsigned long long, int);
vector int vec_xxsldi (vector int, vector int, int);
vector unsigned int vec_xxsldi (vector unsigned int, vector unsigned int, int);
vector short vec_xxsldi (vector short, vector short, int);
vector unsigned short vec_xxsldi (vector unsigned short,
                                  vector unsigned short, int);
vector signed char vec_xxsldi (vector signed char, vector signed char, int);
vector unsigned char vec_xxsldi (vector unsigned char,
                                 vector unsigned char, int);
```

<!-- Bloque 0315, extend.texi 25311–25460 -->

<a id="bloque-0315"></a>

Las funciones integradas `vec_ld` y `vec_st` siempre generan las instrucciones AltiVec `LVX` y `STVX`, incluso si está disponible el conjunto de instrucciones VSX. Las funciones integradas `vec_vsx_ld` y `vec_vsx_st` siempre generan las instrucciones VSX `LXVD2X`, `LXVW4X`, `STXVD2X` y `STXVW4X`.

```c
vector signed long long vec_signedo (vector float);
vector signed long long vec_signede (vector float);
vector unsigned long long vec_unsignedo (vector float);
vector unsigned long long vec_unsignede (vector float);
```

Las funciones integradas sobrecargadas `vec_signedo` y `vec_signede` amplían las que documenta la PVIPR.

<!-- @node PowerPC AltiVec Built-in Functions Available on ISA 2.07 -->

<!-- @subsubsection PowerPC AltiVec Built-in Functions Available on ISA 2.07 -->

#### Funciones integradas AltiVec de PowerPC disponibles con ISA 2.07

Si están disponibles las extensiones ISA 2.07 al conjunto de instrucciones vectoriales y escalares (`power8-vector`), se ofrecen las siguientes funciones adicionales tanto en objetivos de 32 bits como de 64 bits. En los de 64 bits se puede usar `vector long` en lugar de `vector long long`, `vector bool long` en lugar de `vector bool long long` y `vector unsigned long` en lugar de `vector unsigned long long`.

Aquí solo se enumeran las funciones que no recoge la PVIPR.

```c
vector long long vec_vaddudm (vector long long, vector long long);
vector long long vec_vaddudm (vector bool long long, vector long long);
vector long long vec_vaddudm (vector long long, vector bool long long);
vector unsigned long long vec_vaddudm (vector unsigned long long,
                                       vector unsigned long long);
vector unsigned long long vec_vaddudm (vector bool unsigned long long,
                                       vector unsigned long long);
vector unsigned long long vec_vaddudm (vector unsigned long long,
                                       vector bool unsigned long long);

vector long long vec_vclz (vector long long);
vector unsigned long long vec_vclz (vector unsigned long long);
vector int vec_vclz (vector int);
vector unsigned int vec_vclz (vector int);
vector short vec_vclz (vector short);
vector unsigned short vec_vclz (vector unsigned short);
vector signed char vec_vclz (vector signed char);
vector unsigned char vec_vclz (vector unsigned char);

vector signed char vec_vclzb (vector signed char);
vector unsigned char vec_vclzb (vector unsigned char);

vector long long vec_vclzd (vector long long);
vector unsigned long long vec_vclzd (vector unsigned long long);

vector short vec_vclzh (vector short);
vector unsigned short vec_vclzh (vector unsigned short);

vector int vec_vclzw (vector int);
vector unsigned int vec_vclzw (vector int);

vector signed char vec_vgbbd (vector signed char);
vector unsigned char vec_vgbbd (vector unsigned char);

vector long long vec_vmaxsd (vector long long, vector long long);

vector unsigned long long vec_vmaxud (vector unsigned long long,
                                      unsigned vector long long);

vector long long vec_vminsd (vector long long, vector long long);

vector unsigned long long vec_vminud (vector long long, vector long long);

vector int vec_vpksdss (vector long long, vector long long);
vector unsigned int vec_vpksdss (vector long long, vector long long);

vector unsigned int vec_vpkudus (vector unsigned long long,
                                 vector unsigned long long);

vector int vec_vpkudum (vector long long, vector long long);
vector unsigned int vec_vpkudum (vector unsigned long long,
                                 vector unsigned long long);
vector bool int vec_vpkudum (vector bool long long, vector bool long long);

vector long long vec_vpopcnt (vector long long);
vector unsigned long long vec_vpopcnt (vector unsigned long long);
vector int vec_vpopcnt (vector int);
vector unsigned int vec_vpopcnt (vector int);
vector short vec_vpopcnt (vector short);
vector unsigned short vec_vpopcnt (vector unsigned short);
vector signed char vec_vpopcnt (vector signed char);
vector unsigned char vec_vpopcnt (vector unsigned char);

vector signed char vec_vpopcntb (vector signed char);
vector unsigned char vec_vpopcntb (vector unsigned char);

vector long long vec_vpopcntd (vector long long);
vector unsigned long long vec_vpopcntd (vector unsigned long long);

vector short vec_vpopcnth (vector short);
vector unsigned short vec_vpopcnth (vector unsigned short);

vector int vec_vpopcntw (vector int);
vector unsigned int vec_vpopcntw (vector int);

vector long long vec_vrld (vector long long, vector unsigned long long);
vector unsigned long long vec_vrld (vector unsigned long long,
                                    vector unsigned long long);

vector long long vec_vsld (vector long long, vector unsigned long long);
vector long long vec_vsld (vector unsigned long long,
                           vector unsigned long long);

vector long long vec_vsrad (vector long long, vector unsigned long long);
vector unsigned long long vec_vsrad (vector unsigned long long,
                                     vector unsigned long long);

vector long long vec_vsrd (vector long long, vector unsigned long long);
vector unsigned long long char vec_vsrd (vector unsigned long long,
                                         vector unsigned long long);

vector long long vec_vsubudm (vector long long, vector long long);
vector long long vec_vsubudm (vector bool long long, vector long long);
vector long long vec_vsubudm (vector long long, vector bool long long);
vector unsigned long long vec_vsubudm (vector unsigned long long,
                                       vector unsigned long long);
vector unsigned long long vec_vsubudm (vector bool long long,
                                       vector unsigned long long);
vector unsigned long long vec_vsubudm (vector unsigned long long,
                                       vector bool long long);

vector long long vec_vupkhsw (vector int);
vector unsigned long long vec_vupkhsw (vector unsigned int);

vector long long vec_vupklsw (vector int);
vector unsigned long long vec_vupklsw (vector int);
```

Si están disponibles las extensiones ISA 2.07 al conjunto de instrucciones vectoriales y escalares (`power8-vector`), se ofrecen las siguientes funciones adicionales para objetivos de 64 bits. Los nuevos tipos vectoriales `vector __int128` y `vector __uint128` permiten almacenar valores `__int128` y `__uint128` para usar estas funciones integradas.

Las operaciones vectoriales habituales de extracción y asignación funcionan con `vector __int128` y `vector __uint128`, pero el índice debe valer 0.

Aquí solo se enumeran las funciones que no recoge la PVIPR.

<!-- Bloque 0316, extend.texi 25461–25651 -->

<a id="bloque-0316"></a>

```c
vector __int128 vec_vaddcuq (vector __int128, vector __int128);
vector __uint128 vec_vaddcuq (vector __uint128, vector __uint128);

vector __int128 vec_vadduqm (vector __int128, vector __int128);
vector __uint128 vec_vadduqm (vector __uint128, vector __uint128);

vector __int128 vec_vaddecuq (vector __int128, vector __int128,
                                vector __int128);
vector __uint128 vec_vaddecuq (vector __uint128, vector __uint128,
                                 vector __uint128);

vector __int128 vec_vaddeuqm (vector __int128, vector __int128,
                                vector __int128);
vector __uint128 vec_vaddeuqm (vector __uint128, vector __uint128,
                                 vector __uint128);

vector __int128 vec_vsubecuq (vector __int128, vector __int128,
                                vector __int128);
vector __uint128 vec_vsubecuq (vector __uint128, vector __uint128,
                                 vector __uint128);

vector __int128 vec_vsubeuqm (vector __int128, vector __int128,
                                vector __int128);
vector __uint128 vec_vsubeuqm (vector __uint128, vector __uint128,
                                 vector __uint128);

vector __int128 vec_vsubcuq (vector __int128, vector __int128);
vector __uint128 vec_vsubcuq (vector __uint128, vector __uint128);

__int128 vec_vsubuqm (__int128, __int128);
__uint128 vec_vsubuqm (__uint128, __uint128);

vector __int128 __builtin_bcdadd (vector __int128, vector __int128, const int);
vector unsigned char __builtin_bcdadd (vector unsigned char, vector unsigned char,
                                       const int);
int __builtin_bcdadd_lt (vector __int128, vector __int128, const int);
int __builtin_bcdadd_lt (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdadd_eq (vector __int128, vector __int128, const int);
int __builtin_bcdadd_eq (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdadd_gt (vector __int128, vector __int128, const int);
int __builtin_bcdadd_gt (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdadd_ov (vector __int128, vector __int128, const int);
int __builtin_bcdadd_ov (vector unsigned char, vector unsigned char, const int);

vector __int128 __builtin_bcdsub (vector __int128, vector __int128, const int);
vector unsigned char __builtin_bcdsub (vector unsigned char, vector unsigned char,
                                       const int);
int __builtin_bcdsub_le (vector __int128, vector __int128, const int);
int __builtin_bcdsub_le (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdsub_lt (vector __int128, vector __int128, const int);
int __builtin_bcdsub_lt (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdsub_eq (vector __int128, vector __int128, const int);
int __builtin_bcdsub_eq (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdsub_gt (vector __int128, vector __int128, const int);
int __builtin_bcdsub_gt (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdsub_ge (vector __int128, vector __int128, const int);
int __builtin_bcdsub_ge (vector unsigned char, vector unsigned char, const int);
int __builtin_bcdsub_ov (vector __int128, vector __int128, const int);
int __builtin_bcdsub_ov (vector unsigned char, vector unsigned char, const int);
```

<!-- @node PowerPC AltiVec Built-in Functions Available on ISA 3.0 -->

<!-- @subsubsection PowerPC AltiVec Built-in Functions Available on ISA 3.0 -->

#### Funciones integradas AltiVec de PowerPC disponibles con ISA 3.0

En los procesadores PowerPC también se ofrecen las siguientes funciones integradas a partir de ISA 3.0 (`-mcpu=power9`).

Aquí solo se enumeran las instrucciones que no recoge la PVIPR.

```c
unsigned int scalar_extract_exp (double source);
unsigned long long int scalar_extract_exp (__ieee128 source);

unsigned long long int scalar_extract_sig (double source);
unsigned __int128 scalar_extract_sig (__ieee128 source);

double scalar_insert_exp (unsigned long long int significand,
                          unsigned long long int exponent);
double scalar_insert_exp (double significand, unsigned long long int exponent);

ieee_128 scalar_insert_exp (unsigned __int128 significand,
                            unsigned long long int exponent);
ieee_128 scalar_insert_exp (ieee_128 significand, unsigned long long int exponent);
vector ieee_128 scalar_insert_exp (vector unsigned __int128 significand,
                                   vector unsigned long long exponent);
vector unsigned long long scalar_extract_exp_to_vec (ieee_128);
vector unsigned __int128  scalar_extract_sig_to_vec (ieee_128);

int scalar_cmp_exp_gt (double arg1, double arg2);
int scalar_cmp_exp_lt (double arg1, double arg2);
int scalar_cmp_exp_eq (double arg1, double arg2);
int scalar_cmp_exp_unordered (double arg1, double arg2);

bool scalar_test_data_class (float source, const int condition);
bool scalar_test_data_class (double source, const int condition);
bool scalar_test_data_class (__ieee128 source, const int condition);

bool scalar_test_neg (float source);
bool scalar_test_neg (double source);
bool scalar_test_neg (__ieee128 source);
```

La variante de `scalar_extract_exp` con un argumento de origen de 64 bits requiere un entorno compatible con ISA 3.0 o posterior. La variante con un origen de 128 bits y las funciones `scalar_extract_sig` requieren, además, un entorno de 64 bits. `scalar_extract_exp` y `scalar_extract_sig` devuelven el significando y el exponente con sesgo, respectivamente, de sus argumentos `source`, según el texto original. Con un argumento `source` de 64 bits, el resultado de `scalar_extract_sig` tiene a uno el bit `0x0010000000000000` si el argumento está en forma normalizada; de lo contrario, ese bit está a cero. Si el argumento es de 128 bits, se aplica la misma regla al bit `0x00010000000000000000000000000000`. El resultado de `scalar_extract_sig` no representa el signo del significando. Para comprobar el signo de un argumento `double`, úsese `scalar_test_neg`.

Las funciones `scalar_insert_exp` requieren un entorno de 64 bits compatible con ISA 3.0 o posterior. Si el primer argumento es de 64 bits, `scalar_insert_exp` construye y devuelve un valor de coma flotante de precisión doble a partir de los argumentos `significand` y `exponent`. El signo del resultado se copia del bit más significativo de `significand`. Según el texto original, los componentes de significando y exponente del resultado se componen de los 11 bits menos significativos de `exponent` y los 52 bits menos significativos de `significand`, respectivamente.

Si el primer argumento es de 128 bits y ambos argumentos son escalares, `scalar_insert_exp` devuelve un valor IEEE de coma flotante de precisión cuádruple. Si los dos argumentos son vectores, devuelve un vector de coma flotante IEEE. El bit de signo del resultado se copia del bit más significativo de `significand`. Según el original, los componentes de significando y exponente se componen de los 15 bits menos significativos de `exponent` (elemento 0 en *big-endian*, elemento 1 en *little-endian*) y los 112 bits menos significativos de `significand`, respectivamente. `significand` es el argumento escalar o, para argumentos vectoriales, el elemento 0 en *big-endian* y el elemento 1 en *little-endian*.

**Nota editorial:** se conserva el orden que da el original a los resultados de `scalar_extract_exp` y `scalar_extract_sig`, aunque parece invertido respecto de los nombres y de la explicación posterior de `scalar_extract_sig`. En `scalar_insert_exp` también parece invertida la correspondencia que indica el original entre los componentes del resultado y los argumentos `exponent` y `significand`. Ambos puntos quedan para revisión.

`scalar_extract_exp_to_vec` y `scalar_extract_sig_to_vec` son similares a `scalar_extract_exp` y `scalar_extract_sig`, pero devuelven resultados vectoriales de tipo `unsigned long long` y `unsigned __int128`, respectivamente.

`scalar_cmp_exp_gt`, `scalar_cmp_exp_lt`, `scalar_cmp_exp_eq` y `scalar_cmp_exp_unordered` devuelven un valor distinto de cero si `arg1` es mayor que, menor que, igual a o no comparable con `arg2`, respectivamente. Los argumentos no son comparables si alguno de ellos es NaN (no es un número).

`scalar_test_data_class` devuelve 1 si se cumple alguna de las condiciones habilitadas por el valor de `condition`, y 0 en caso contrario. Este argumento debe ser un entero constante en tiempo de compilación que no supere 127. Se codifica como una máscara de bits; cada bit activa una prueba distinta:

- `0x40`: prueba de NaN.
- `0x20`: prueba de infinito positivo.
- `0x10`: prueba de infinito negativo.
- `0x08`: prueba de cero positivo.
- `0x04`: prueba de cero negativo.
- `0x02`: prueba de subnormal positivo.
- `0x01`: prueba de subnormal negativo.

`scalar_test_neg` devuelve 1 si `source` contiene un valor negativo y 0 en caso contrario.

Los procesadores PowerPC ofrecen además las siguientes funciones integradas a partir de ISA 3.0 (`-mcpu=power9`). Estas funciones de cadenas se describen por separado para acercar las descripciones a sus prototipos.

Aquí solo se enumeran las funciones que no recoge la PVIPR.

<!-- Bloque 0317, extend.texi 25652–25863 -->

<a id="bloque-0317"></a>

```c
int vec_all_nez (vector signed char, vector signed char);
int vec_all_nez (vector unsigned char, vector unsigned char);
int vec_all_nez (vector signed short, vector signed short);
int vec_all_nez (vector unsigned short, vector unsigned short);
int vec_all_nez (vector signed int, vector signed int);
int vec_all_nez (vector unsigned int, vector unsigned int);

int vec_any_eqz (vector signed char, vector signed char);
int vec_any_eqz (vector unsigned char, vector unsigned char);
int vec_any_eqz (vector signed short, vector signed short);
int vec_any_eqz (vector unsigned short, vector unsigned short);
int vec_any_eqz (vector signed int, vector signed int);
int vec_any_eqz (vector unsigned int, vector unsigned int);

signed char vec_xlx (unsigned int index, vector signed char data);
unsigned char vec_xlx (unsigned int index, vector unsigned char data);
signed short vec_xlx (unsigned int index, vector signed short data);
unsigned short vec_xlx (unsigned int index, vector unsigned short data);
signed int vec_xlx (unsigned int index, vector signed int data);
unsigned int vec_xlx (unsigned int index, vector unsigned int data);
float vec_xlx (unsigned int index, vector float data);

signed char vec_xrx (unsigned int index, vector signed char data);
unsigned char vec_xrx (unsigned int index, vector unsigned char data);
signed short vec_xrx (unsigned int index, vector signed short data);
unsigned short vec_xrx (unsigned int index, vector unsigned short data);
signed int vec_xrx (unsigned int index, vector signed int data);
unsigned int vec_xrx (unsigned int index, vector unsigned int data);
float vec_xrx (unsigned int index, vector float data);
```

`vec_all_nez`, `vec_any_eqz` y `vec_cmpnez` comparan por pares los elementos que ocupan la misma posición en sus dos argumentos vectoriales. `vec_all_nez` devuelve un valor distinto de cero si y solo si todos los pares son distintos y ninguno de los elementos de ambos vectores es cero. `vec_any_eqz` devuelve un valor distinto de cero si y solo si al menos un par es igual o algún elemento de cualquiera de los vectores es cero. `vec_cmpnez` devuelve un vector del mismo tipo que los dos argumentos. Todos los bits de un elemento del resultado son uno si los elementos correspondientes de entrada son distintos o al menos uno es cero; en caso contrario, todos los bits son cero.

`vec_xlx` y `vec_xrx` extraen del vector `data` el elemento seleccionado por `index`. `index` siempre indica un desplazamiento en bytes, independientemente del tamaño del elemento. En `vec_xlx` indica el desplazamiento del primer byte del elemento que se va a extraer. En `vec_xrx` indica el desplazamiento del último byte del elemento, medido desde el extremo derecho del vector: dicho byte está en la posición `(15 - index)`. No se exige que `index` sea múltiplo del tamaño del elemento. Si el tamaño del elemento más `index` supera 15, el valor devuelto queda indefinido.

También se ofrecen las siguientes funciones si están disponibles las extensiones del conjunto de instrucciones ISA 3.0 (`-mcpu=power9`).

Aquí solo se enumeran las funciones que no recoge la PVIPR.

```c
vector long long vec_vctz (vector long long);
vector unsigned long long vec_vctz (vector unsigned long long);
vector int vec_vctz (vector int);
vector unsigned int vec_vctz (vector int);
vector short vec_vctz (vector short);
vector unsigned short vec_vctz (vector unsigned short);
vector signed char vec_vctz (vector signed char);
vector unsigned char vec_vctz (vector unsigned char);

vector signed char vec_vctzb (vector signed char);
vector unsigned char vec_vctzb (vector unsigned char);

vector long long vec_vctzd (vector long long);
vector unsigned long long vec_vctzd (vector unsigned long long);

vector short vec_vctzh (vector short);
vector unsigned short vec_vctzh (vector unsigned short);

vector int vec_vctzw (vector int);
vector unsigned int vec_vctzw (vector int);

vector int vec_vprtyb (vector int);
vector unsigned int vec_vprtyb (vector unsigned int);
vector long long vec_vprtyb (vector long long);
vector unsigned long long vec_vprtyb (vector unsigned long long);

vector int vec_vprtybw (vector int);
vector unsigned int vec_vprtybw (vector unsigned int);

vector long long vec_vprtybd (vector long long);
vector unsigned long long vec_vprtybd (vector unsigned long long);
```

En objetivos de 64 bits, si están disponibles las extensiones ISA 3.0 (`-mcpu=power9`):

```c
vector long vec_vprtyb (vector long);
vector unsigned long vec_vprtyb (vector unsigned long);
vector __int128 vec_vprtyb (vector __int128);
vector __uint128 vec_vprtyb (vector __uint128);

vector long vec_vprtybd (vector long);
vector unsigned long vec_vprtybd (vector unsigned long);

vector __int128 vec_vprtybq (vector __int128);
vector __uint128 vec_vprtybd (vector __uint128);
```

Están disponibles las siguientes funciones integradas en los procesadores PowerPC a partir de ISA 3.0 (`-mcpu=power9`).

Aquí solo se enumeran las funciones que no recoge la PVIPR.

```c
__vector unsigned char
vec_absdb (__vector unsigned char arg1, __vector unsigned char arg2);
__vector unsigned short
vec_absdh (__vector unsigned short arg1, __vector unsigned short arg2);
__vector unsigned int
vec_absdw (__vector unsigned int arg1, __vector unsigned int arg2);
```

`vec_absd`, `vec_absdb`, `vec_absdh` y `vec_absdw` calculan las diferencias absolutas entre pares de elementos de sus dos argumentos vectoriales y las depositan en las posiciones correspondientes del vector resultante.

Están disponibles las siguientes funciones integradas en los procesadores PowerPC a partir de ISA 3.0 (`-mcpu=power9`):

```c
vector unsigned int vec_vrlnm (vector unsigned int, vector unsigned int);
vector unsigned long long vec_vrlnm (vector unsigned long long,
                                     vector unsigned long long);
```

`vec_vrlnm` rota a la izquierda cada elemento del primer vector y le aplica una operación AND con una máscara. En cada elemento del segundo vector, los bits 11:15 indican el inicio de la máscara; los bits 19:23, su fin, y los bits 27:31, la cantidad de posiciones de la rotación.

Si se habilitan las instrucciones criptográficas (`-mcrypto` o `-mcpu=power8`), quedan habilitadas las siguientes funciones integradas.

Aquí solo se enumeran las funciones que no recoge la PVIPR.

```c
vector unsigned long long __builtin_crypto_vsbox (vector unsigned long long);

vector unsigned long long __builtin_crypto_vcipher (vector unsigned long long,
                                                    vector unsigned long long);

vector unsigned long long __builtin_crypto_vcipherlast
                                     (vector unsigned long long,
                                      vector unsigned long long);

vector unsigned long long __builtin_crypto_vncipher (vector unsigned long long,
                                                     vector unsigned long long);

vector unsigned long long __builtin_crypto_vncipherlast (vector unsigned long long,
                                                         vector unsigned long long);

vector unsigned char __builtin_crypto_vpermxor (vector unsigned char,
                                                vector unsigned char,
                                                vector unsigned char);

vector unsigned short __builtin_crypto_vpermxor (vector unsigned short,
                                                 vector unsigned short,
                                                 vector unsigned short);

vector unsigned int __builtin_crypto_vpermxor (vector unsigned int,
                                               vector unsigned int,
                                               vector unsigned int);

vector unsigned long long __builtin_crypto_vpermxor (vector unsigned long long,
                                                     vector unsigned long long,
                                                     vector unsigned long long);

vector unsigned char __builtin_crypto_vpmsumb (vector unsigned char,
                                               vector unsigned char);

vector unsigned short __builtin_crypto_vpmsumh (vector unsigned short,
                                                vector unsigned short);

vector unsigned int __builtin_crypto_vpmsumw (vector unsigned int,
                                              vector unsigned int);

vector unsigned long long __builtin_crypto_vpmsumd (vector unsigned long long,
                                                    vector unsigned long long);

vector unsigned long long __builtin_crypto_vshasigmad (vector unsigned long long,
                                                       int, int);

vector unsigned int __builtin_crypto_vshasigmaw (vector unsigned int, int, int);
```

El segundo argumento de `__builtin_crypto_vshasigmad` y `__builtin_crypto_vshasigmaw` debe ser una constante entera de valor 0 o 1. El tercer argumento de estas funciones debe ser una constante entera entre 0 y 15.

Se ofrecen las siguientes funciones integradas de extensión de signo:

<!-- Bloque 0318, extend.texi 25864–26064 -->

<a id="bloque-0318"></a>

```c
vector signed int vec_signexti (vector signed char a);
vector signed long long vec_signextll (vector signed char a);
vector signed int vec_signexti (vector signed short a);
vector signed long long vec_signextll (vector signed short a);
vector signed long long vec_signextll (vector signed int a);
vector signed long long vec_signextq (vector signed long long a);
```

Cada elemento del resultado se obtiene extendiendo el signo del elemento del vector de entrada que ocuparía la parte menos significativa del elemento de salida. Por ejemplo, al extender de `vector signed char` a `vector signed long long` se extiende el signo del byte situado más a la derecha de cada palabra doble.

<!-- @node PowerPC AltiVec Built-in Functions Available on ISA 3.1 -->

<!-- @subsubsection PowerPC AltiVec Built-in Functions Available on ISA 3.1 -->

#### Funciones integradas AltiVec de PowerPC disponibles con ISA 3.1

En los procesadores PowerPC también están disponibles las siguientes funciones integradas a partir de ISA 3.1 (`-mcpu=power10`):

```c
int vec_test_lsbb_all_ones (vector signed char);
int vec_test_lsbb_all_ones (vector unsigned char);
int vec_test_lsbb_all_ones (vector bool char);
```

<!-- @findex vec_test_lsbb_all_ones -->

`vec_test_lsbb_all_ones` devuelve 1 si el bit menos significativo de cada byte vale 1; en caso contrario, devuelve 0.

```c
int vec_test_lsbb_all_zeros (vector signed char);
int vec_test_lsbb_all_zeros (vector unsigned char);
int vec_test_lsbb_all_zeros (vector bool char);
```

<!-- @findex vec_test_lsbb_all_zeros -->

`vec_test_lsbb_all_zeros` devuelve 1 si el bit menos significativo de cada byte vale 0; en caso contrario, devuelve 0.

```c
vector unsigned long long int
vec_cfuge (vector unsigned long long int, vector unsigned long long int);
```

Efectúa un centrifugado de bits vectorial, como la instrucción `vcfuged`.

<!-- @findex vec_cfuge -->

```c
vector unsigned long long int
vec_cntlzm (vector unsigned long long int, vector unsigned long long int);
```

Cuenta vectorialmente los ceros iniciales bajo una máscara de bits, como la instrucción `vclzdm`.

<!-- @findex vec_cntlzm -->

```c
vector unsigned long long int
vec_cnttzm (vector unsigned long long int, vector unsigned long long int);
```

Cuenta vectorialmente los ceros finales bajo una máscara de bits, como la instrucción `vctzdm`.

<!-- @findex vec_cnttzm -->

```c
vector signed char
vec_clrl (vector signed char a, unsigned int n);
vector unsigned char
vec_clrl (vector unsigned char a, unsigned int n);
```

Pone a cero los `(16 - n)` bytes del extremo izquierdo del vector `a`, como `vclrlb` en un objetivo *big-endian* y `vclrrb` en uno *little-endian*. Si `n` es mayor que 16, se trata como si valiera 16.

<!-- @findex vec_clrl -->

```c
vector signed char
vec_clrr (vector signed char a, unsigned int n);
vector unsigned char
vec_clrr (vector unsigned char a, unsigned int n);
```

Pone a cero los `(16 - n)` bytes del extremo derecho del vector `a`, como `vclrrb` en un objetivo *big-endian* y `vclrlb` en uno *little-endian*. Si `n` es mayor que 16, se trata como si valiera 16.

<!-- @findex vec_clrr -->

```c
vector unsigned long long int
vec_gnb (vector unsigned __int128, const unsigned char);
```

Efectúa una recolección vectorial de 128 bits, como la instrucción `vgnb`. El segundo argumento debe ser un entero literal entre 2 y 7, ambos inclusive.

<!-- @findex vec_gnb -->

**Extracción vectorial**

```c
vector unsigned long long int
vec_extractl (vector unsigned char, vector unsigned char, unsigned int);
vector unsigned long long int
vec_extractl (vector unsigned short, vector unsigned short, unsigned int);
vector unsigned long long int
vec_extractl (vector unsigned int, vector unsigned int, unsigned int);
vector unsigned long long int
vec_extractl (vector unsigned long long, vector unsigned long long, unsigned int);
```

Extrae un elemento de dos vectores concatenados a partir del índice de byte, según el orden de bytes nativo. Lo extiende con ceros y lo coloca en la palabra doble 1 del resultado, según el orden natural de los elementos. Si el índice queda fuera del intervalo del tipo de datos, se rechaza la intrínseca. En *little-endian*, la posición coincide con la de la instrucción de hardware: `dword[0]` en notación RTL. En *big-endian* se necesita una instrucción adicional para moverlo de la palabra doble izquierda a la derecha. Se genera código con la semántica de `vextdubvrx`, `vextduhvrx` y `vextduwvrx` en *little-endian*, y de `vextdubvlx`, `vextduhvlx` y `vextduwvlx` en *big-endian*. Si el índice no está alineado con un límite del elemento que se extrae, pueden obtenerse resultados anómalos. Esta limitación del modelo vectorial que admite ambos órdenes de bytes coincide con la de `vec_perm`.

<!-- @findex vec_extractl -->

```c
vector unsigned long long int
vec_extracth (vector unsigned char, vector unsigned char, unsigned int);
vector unsigned long long int
vec_extracth (vector unsigned short, vector unsigned short,
unsigned int);
vector unsigned long long int
vec_extracth (vector unsigned int, vector unsigned int, unsigned int);
vector unsigned long long int
vec_extracth (vector unsigned long long, vector unsigned long long,
unsigned int);
```

Extrae un elemento de dos vectores concatenados a partir del índice de byte. En un sistema *little-endian* se interpreta el índice en orden *big-endian*, y viceversa. El elemento extraído se extiende con ceros y se coloca en la palabra doble 1 según el orden natural de los elementos. Si el índice queda fuera del intervalo del tipo de datos, se rechaza la intrínseca. En *little-endian*, la posición coincide con la indicada para las instrucciones de hardware `vextdubvrx`, `vextduhvrx`, `vextduwvrx` y `vextddvrx`: `dword[0]` en notación RTL. En *big-endian* se necesita una instrucción adicional para moverlo de la palabra doble izquierda a la derecha. Se genera código con la semántica de `vextdubvlx`, `vextduhvlx` y `vextduwvlx` en *little-endian*, y de `vextdubvrx`, `vextduhvrx` y `vextduwvrx` en *big-endian*. Si el índice no está alineado con el límite del elemento que se extrae, pueden obtenerse resultados anómalos. Esta limitación del modelo vectorial que admite ambos órdenes de bytes coincide con la de `vec_perm`.

<!-- @findex vec_extracth -->

```c
vector unsigned long long int
vec_pdep (vector unsigned long long int, vector unsigned long long int);
```

Efectúa un depósito paralelo vectorial de bits, como la instrucción `vpdepd`.

<!-- @findex vec_pdep -->

**Inserción vectorial**

```c
vector unsigned char
vec_insertl (unsigned char, vector unsigned char, unsigned int);
vector unsigned short
vec_insertl (unsigned short, vector unsigned short, unsigned int);
vector unsigned int
vec_insertl (unsigned int, vector unsigned int, unsigned int);
vector unsigned long long
vec_insertl (unsigned long long, vector unsigned long long,
unsigned int);
vector unsigned char
vec_insertl (vector unsigned char, vector unsigned char, unsigned int;
vector unsigned short
vec_insertl (vector unsigned short, vector unsigned short,
unsigned int);
vector unsigned int
vec_insertl (vector unsigned int, vector unsigned int, unsigned int);
```

Sea `src` el primer argumento si este es escalar, o el elemento situado más a la derecha de su palabra doble izquierda si es vectorial. Se inserta `src` en la posición del destino indicada por el tercer argumento, usando el orden natural de los elementos del segundo argumento. El resto del segundo argumento no cambia. Si el índice de byte supera 14 para medias palabras, 12 para palabras u 8 para palabras dobles, el resultado queda indefinido. En *little-endian*, el código generado equivale a `vins[bhwd]rx`; en *big-endian*, a `vins[bhwd]lx`. Si el índice no está alineado con un límite del tipo de elemento que se inserta, pueden obtenerse resultados anómalos.

<!-- @findex vec_insertl -->

<!-- Bloque 0319, extend.texi 26065–26277 -->

<a id="bloque-0319"></a>

```c
vector unsigned char
vec_inserth (unsigned char, vector unsigned char, unsigned int);
vector unsigned short
vec_inserth (unsigned short, vector unsigned short, unsigned int);
vector unsigned int
vec_inserth (unsigned int, vector unsigned int, unsigned int);
vector unsigned long long
vec_inserth (unsigned long long, vector unsigned long long,
unsigned int);
vector unsigned char
vec_inserth (vector unsigned char, vector unsigned char, unsigned int);
vector unsigned short
vec_inserth (vector unsigned short, vector unsigned short,
unsigned int);
vector unsigned int
vec_inserth (vector unsigned int, vector unsigned int, unsigned int);
```

Sea `src` el primer argumento si este es escalar, o su elemento situado más a la derecha si es vectorial. Se inserta `src` en el segundo argumento, en la posición indicada por el tercero, usando el orden inverso de los elementos y dejando intacto el resto. Si el índice de byte supera 14 para medias palabras, 12 para palabras u 8 para palabras dobles, se rechaza la intrínseca. La instrucción de hardware subyacente usa el mismo registro para el segundo argumento y el resultado. En *little-endian*, el código generado equivale a `vins[bhwd]lx`; en *big-endian*, a `vins[bhwd]rx`. Si el índice no está alineado con un límite del tipo de elemento que se inserta, pueden obtenerse resultados anómalos.

<!-- @findex vec_inserth -->

**Sustitución de un elemento vectorial**

```c
vector signed int vec_replace_elt (vector signed int, signed int,
const int);
vector unsigned int vec_replace_elt (vector unsigned int,
unsigned int, const int);
vector float vec_replace_elt (vector float, float, const int);
vector signed long long vec_replace_elt (vector signed long long,
signed long long, const int);
vector unsigned long long vec_replace_elt (vector unsigned long long,
unsigned long long, const int);
vector double rec_replace_elt (vector double, double, const int);
```

El tercer argumento, limitado a `[0,3]`, identifica en el orden de bytes nativo el elemento del primer argumento que se sustituye por el segundo para obtener el resultado. Los demás elementos del primero no cambian.

Para insertar una palabra en una posición no alineada, úsese `vec_replace_unaligned`.

<!-- @findex vec_replace_element -->

**Sustitución vectorial sin alineación**

```c
vector unsigned char vec_replace_unaligned (vector unsigned char,
signed int, const int);
vector unsigned char vec_replace_unaligned (vector unsigned char,
unsigned int, const int);
vector unsigned char vec_replace_unaligned (vector unsigned char,
float, const int);
vector unsigned char vec_replace_unaligned (vector unsigned char,
signed long long, const int);
vector unsigned char vec_replace_unaligned (vector unsigned char,
unsigned long long, const int);
vector unsigned char vec_replace_unaligned (vector unsigned char,
double, const int);
```

El segundo argumento sustituye una parte del primero para producir el resultado. El resto del primer argumento no cambia. El tercero indica el índice de byte, contado de izquierda a derecha (orden *big-endian*), donde se coloca el byte más significativo del segundo; sus restantes bytes se colocan a la derecha de este.

Debe tenerse en cuenta el orden de bytes del primer argumento y del resultado.

<!-- @findex vec_replace_unaligned -->

**Desplazamiento vectorial doble a la izquierda con inmediato**

```c
vector signed char vec_sldb (vector signed char, vector signed char,
const unsigned int);
vector unsigned char vec_sldb (vector unsigned char,
vector unsigned char, const unsigned int);
vector signed short vec_sldb (vector signed short, vector signed short,
const unsigned int);
vector unsigned short vec_sldb (vector unsigned short,
vector unsigned short, const unsigned int);
vector signed int vec_sldb (vector signed int, vector signed int,
const unsigned int);
vector unsigned int vec_sldb (vector unsigned int, vector unsigned int,
const unsigned int);
vector signed long long vec_sldb (vector signed long long,
vector signed long long, const unsigned int);
vector unsigned long long vec_sldb (vector unsigned long long,
vector unsigned long long, const unsigned int);
vector signed __int128 vec_sldb (vector signed __int128,
vector signed __int128, const unsigned int);
vector unsigned __int128 vec_sldb (vector unsigned __int128,
vector unsigned __int128, const unsigned int);
```

Desplaza los vectores de entrada combinados hacia la izquierda tantas posiciones como indican los tres bits menos significativos del tercer argumento y devuelve los 128 bits restantes del extremo izquierdo. El código que use esta instrucción debe tener en cuenta el orden de bytes.

<!-- @findex vec_sldb -->

**Desplazamiento vectorial doble a la derecha con inmediato**

```c
vector signed char vec_srdb (vector signed char, vector signed char,
const unsigned int);
vector unsigned char vec_srdb (vector unsigned char, vector unsigned char,
const unsigned int);
vector signed short vec_srdb (vector signed short, vector signed short,
const unsigned int);
vector unsigned short vec_srdb (vector unsigned short, vector unsigned short,
const unsigned int);
vector signed int vec_srdb (vector signed int, vector signed int,
const unsigned int);
vector unsigned int vec_srdb (vector unsigned int, vector unsigned int,
const unsigned int);
vector signed long long vec_srdb (vector signed long long,
vector signed long long, const unsigned int);
vector unsigned long long vec_srdb (vector unsigned long long,
vector unsigned long long, const unsigned int);
vector signed __int128 vec_srdb (vector signed __int128,
vector signed __int128, const unsigned int);
vector unsigned __int128 vec_srdb (vector unsigned __int128,
vector unsigned __int128, const unsigned int);
```

Desplaza los vectores de entrada combinados hacia la derecha tantas posiciones como indican los tres bits menos significativos del tercer argumento y devuelve los 128 bits restantes. El código que use esta función debe tener en cuenta el orden de bytes.

<!-- @findex vec_srdb -->

**Difusión vectorial**

```c
vector signed int vec_splati (const signed int);
vector float vec_splati (const float);
```

Replica un inmediato de 32 bits en un vector de palabras.

<!-- @findex vec_splati -->

```c
vector double vec_splatid (const float);
```

Convierte un valor de coma flotante de precisión simple a precisión doble y replica el resultado en un vector de valores de precisión doble.

<!-- @findex vec_splatid -->

```c
vector signed int vec_splati_ins (vector signed int,
const unsigned int, const signed int);
vector unsigned int vec_splati_ins (vector unsigned int,
const unsigned int, const unsigned int);
vector float vec_splati_ins (vector float, const unsigned int,
const float);
```

El segundo argumento debe ser 0 o 1. Replica el valor del tercero en la palabra que designa el segundo dentro de cada palabra doble del primero y devuelve el resultado. Las demás palabras del primer argumento no cambian.

<!-- @findex vec_splati_ins -->

**Mezcla vectorial variable**

```c
vector signed char vec_blendv (vector signed char, vector signed char,
vector unsigned char);
vector unsigned char vec_blendv (vector unsigned char,
vector unsigned char, vector unsigned char);
vector signed short vec_blendv (vector signed short,
vector signed short, vector unsigned short);
vector unsigned short vec_blendv (vector unsigned short,
vector unsigned short, vector unsigned short);
vector signed int vec_blendv (vector signed int, vector signed int,
vector unsigned int);
vector unsigned int vec_blendv (vector unsigned int,
vector unsigned int, vector unsigned int);
vector signed long long vec_blendv (vector signed long long,
vector signed long long, vector unsigned long long);
vector unsigned long long vec_blendv (vector unsigned long long,
vector unsigned long long, vector unsigned long long);
vector float vec_blendv (vector float, vector float,
vector unsigned int);
vector double vec_blendv (vector double, vector double,
vector unsigned long long);
```

Mezcla los dos primeros vectores según los bits de signo de los elementos correspondientes del tercero. Es similar a `vsel` y `xxsel`, pero opera sobre elementos de mayor tamaño.

<!-- @findex vec_blendv -->

**Permutación vectorial extendida**

<!-- Bloque 0320, extend.texi 26278–26487 -->

<a id="bloque-0320"></a>

```c
vector signed char vec_permx (vector signed char, vector signed char,
vector unsigned char, const int);
vector unsigned char vec_permx (vector unsigned char,
vector unsigned char, vector unsigned char, const int);
vector signed short vec_permx (vector signed short,
vector signed short, vector unsigned char, const int);
vector unsigned short vec_permx (vector unsigned short,
vector unsigned short, vector unsigned char, const int);
vector signed int vec_permx (vector signed int, vector signed int,
vector unsigned char, const int);
vector unsigned int vec_permx (vector unsigned int,
vector unsigned int, vector unsigned char, const int);
vector signed long long vec_permx (vector signed long long,
vector signed long long, vector unsigned char, const int);
vector unsigned long long vec_permx (vector unsigned long long,
vector unsigned long long, vector unsigned char, const int);
vector float (vector float, vector float, vector unsigned char,
const int);
vector double (vector double, vector double, vector unsigned char,
const int);
```

Permuta parcialmente los dos primeros argumentos, que forman un tramo de 32 bytes de un vector emulado de hasta 256 bytes. Usa como control de la permutación parcial el vector del tercer argumento. El cuarto, limitado a valores de 0 a 7, identifica el tramo de 32 bytes que contienen los dos primeros.

<!-- @findex vec_permx -->

```c
vector unsigned long long int
vec_pext (vector unsigned long long int, vector unsigned long long int);
```

Efectúa una extracción paralela vectorial de bits, como la instrucción `vpextd`.

<!-- @findex vec_pext -->

```c
vector unsigned char vec_stril (vector unsigned char);
vector signed char vec_stril (vector signed char);
vector unsigned short vec_stril (vector unsigned short);
vector signed short vec_stril (vector signed short);
```

Aísla los elementos no nulos situados a la izquierda del primer elemento nulo del vector y pone a cero los elementos a su derecha. En *big-endian* normalmente se usa `vstribl` o `vstrihl`; en *little-endian*, `vstribr` o `vstrihr`.

<!-- @findex vec_stril -->

```c
int vec_stril_p (vector unsigned char);
int vec_stril_p (vector signed char);
int short vec_stril_p (vector unsigned short);
int vec_stril_p (vector signed short);
```

Devuelve un valor distinto de cero si y solo si el argumento contiene un elemento nulo. En *big-endian* normalmente se usa `vstribl.` o `vstrihl.`; en *little-endian*, `vstribr.` o `vstrihr.`. Úsese esta función para detectar un elemento nulo si también se pasa el mismo argumento a `vec_stril`.

<!-- @findex vec_stril_p -->

```c
vector unsigned char vec_strir (vector unsigned char);
vector signed char vec_strir (vector signed char);
vector unsigned short vec_strir (vector unsigned short);
vector signed short vec_strir (vector signed short);
```

Aísla los elementos no nulos situados a la derecha del último elemento nulo del vector y pone a cero los elementos a su izquierda. En *big-endian* normalmente se usa `vstribr` o `vstrihr`; en *little-endian*, `vstribl` o `vstrihl`.

<!-- @findex vec_strir -->

```c
int vec_strir_p (vector unsigned char);
int vec_strir_p (vector signed char);
int short vec_strir_p (vector unsigned short);
int vec_strir_p (vector signed short);
```

Devuelve un valor distinto de cero si y solo si el argumento contiene un elemento nulo. En *big-endian* normalmente se usa `vstribr.` o `vstrihr.`; en *little-endian*, `vstribl.` o `vstrihl.`. Úsese esta función para detectar un elemento nulo si también se pasa el mismo argumento a `vec_strir`.

<!-- @findex vec_strir_p -->

```c
vector unsigned char
vec_ternarylogic (vector unsigned char, vector unsigned char,
            vector unsigned char, const unsigned int);
vector unsigned short
vec_ternarylogic (vector unsigned short, vector unsigned short,
            vector unsigned short, const unsigned int);
vector unsigned int
vec_ternarylogic (vector unsigned int, vector unsigned int,
            vector unsigned int, const unsigned int);
vector unsigned long long int
vec_ternarylogic (vector unsigned long long int, vector unsigned long long int,
            vector unsigned long long int, const unsigned int);
vector unsigned __int128
vec_ternarylogic (vector unsigned __int128, vector unsigned __int128,
            vector unsigned __int128, const unsigned int);
```

Efectúa una evaluación vectorial de 128 bits, como `xxeval`. El cuarto argumento debe ser un entero literal entre 0 y 255, ambos inclusive.

<!-- @findex vec_ternarylogic -->

```c
vector unsigned char vec_genpcvm (vector unsigned char, const int);
vector unsigned short vec_genpcvm (vector unsigned short, const int);
vector unsigned int vec_genpcvm (vector unsigned int, const int);
vector unsigned int vec_genpcvm (vector unsigned long long int,
                                         const int);
```

**Multiplicación, división y módulo de enteros vectoriales**

```c
vector signed int
vec_mulh (vector signed int a, vector signed int b);
vector unsigned int
vec_mulh (vector unsigned int a, vector unsigned int b);
```

Para cada `i` de 0 a 3, multiplica los enteros de la palabra `i` de `a` y de la palabra `i` de `b`. Los 32 bits más significativos del producto de 64 bits se colocan en la palabra `i` del resultado.

```c
vector signed long long
vec_mulh (vector signed long long a, vector signed long long b);
vector unsigned long long
vec_mulh (vector unsigned long long a, vector unsigned long long b);
```

Para cada `i` de 0 a 1, multiplica los enteros de la palabra doble `i` de `a` y de la palabra doble `i` de `b`. Los 64 bits más significativos del producto de 128 bits se colocan en la palabra doble `i` del resultado.

```c
vector unsigned long long
vec_mul (vector unsigned long long a, vector unsigned long long b);
vector signed long long
vec_mul (vector signed long long a, vector signed long long b);
```

Para cada `i` de 0 a 1, multiplica los enteros de la palabra doble `i` de `a` y de la palabra doble `i` de `b`. Los 64 bits menos significativos del producto de 128 bits se colocan en la palabra doble `i` del resultado.

```c
vector signed int
vec_div (vector signed int a, vector signed int b);
vector unsigned int
vec_div (vector unsigned int a, vector unsigned int b);
```

Para cada `i` de 0 a 3, divide el entero de la palabra `i` de `a` por el de la palabra `i` de `b`. El cociente entero se coloca en la palabra `i` del resultado. Si se divide por cero, el cociente queda indefinido.

```c
vector signed long long
vec_div (vector signed long long a, vector signed long long b);
vector unsigned long long
vec_div (vector unsigned long long a, vector unsigned long long b);
```

Para cada `i` de 0 a 1, divide el entero de la palabra doble `i` de `a` por el de la palabra doble `i` de `b`. El cociente entero se coloca en la palabra doble `i` del resultado. Si se intenta dividir `0x8000_0000_0000_0000` por −1 o se divide por cero, el cociente queda indefinido.

```c
vector signed int
vec_dive (vector signed int a, vector signed int b);
vector unsigned int
vec_dive (vector unsigned int a, vector unsigned int b);
```

Para cada `i` de 0 a 3, desplaza 32 bits a la izquierda el entero de la palabra `i` de `a` y lo divide por el de la palabra `i` de `b`. El cociente entero se coloca en la palabra `i` del resultado. Si el cociente no se puede representar en 32 bits o se divide por cero, queda indefinido.

```c
vector signed long long
vec_dive (vector signed long long a, vector signed long long b);
vector unsigned long long
vec_dive (vector unsigned long long a, vector unsigned long long b);
```

<!-- Bloque 0321, extend.texi 26488–26654 -->

<a id="bloque-0321"></a>

Para cada `i` de 0 a 1, desplaza 64 bits a la izquierda el entero de la palabra doble `i` de `a` y lo divide por el de la palabra doble `i` de `b`. El cociente entero se coloca en la palabra doble `i` del resultado. Si el cociente no se puede representar en 64 bits o se divide por cero, queda indefinido.

```c
vector signed int
vec_mod (vector signed int a, vector signed int b);
vector unsigned int
vec_mod (vector unsigned int a, vector unsigned int b);
```

Para cada `i` de 0 a 3, divide el entero de la palabra `i` de `a` por el de la palabra `i` de `b`. El resto entero se coloca en la palabra `i` del resultado. Si se intenta dividir `0x8000_0000` por −1 o se divide por cero, el resto queda indefinido.

```c
vector signed long long
vec_mod (vector signed long long a, vector signed long long b);
vector unsigned long long
vec_mod (vector unsigned long long a, vector unsigned long long b);
```

Para cada `i` de 0 a 1, divide el entero de la palabra doble `i` de `a` por el de la palabra doble `i` de `b`. El resto entero se coloca en la palabra doble `i` del resultado. Si se divide por cero, el resto queda indefinido.

Genera un vector de control de permutación (PCV) a partir del tamaño de máscara indicado, como las instrucciones `xxgenpcvbm`, `xxgenpcvhm` y `xxgenpcvwm`. El inmediato es 0, 1, 2 o 3.

<!-- @findex vec_genpcvm -->

```c
vector unsigned __int128 vec_rl (vector unsigned __int128 A,
                                         vector unsigned __int128 B);
vector signed __int128 vec_rl (vector signed __int128 A,
                                       vector unsigned __int128 B);
```

Cada elemento de `R` se obtiene rotando a la izquierda el elemento correspondiente de `A` tantas posiciones como indica el elemento correspondiente de `B`.

```c
vector unsigned __int128 vec_rlmi (vector unsigned __int128,
                                           vector unsigned __int128,
                                           vector unsigned __int128);
vector signed __int128 vec_rlmi (vector signed __int128,
                                         vector signed __int128,
                                         vector unsigned __int128);
```

Devuelve el resultado de rotar la primera entrada e insertarla bajo máscara en la segunda. Según el original, el primer y el último bit de la máscara se obtienen respectivamente de los campos de siete bits `[108:115]` y `[117:123]` de la segunda entrada. La rotación se obtiene del campo de siete bits `[125:131]` de la tercera entrada. Los bits se cuentan desde cero por la izquierda.

```c
vector unsigned __int128 vec_rlnm (vector unsigned __int128,
                                           vector unsigned __int128,
                                           vector unsigned __int128);
vector signed __int128 vec_rlnm (vector signed __int128,
                                         vector unsigned __int128,
                                         vector unsigned __int128);
```

Devuelve el resultado de rotar la primera entrada y aplicarle una máscara mediante AND. Según el original, el primer y el último bit de la máscara se obtienen respectivamente de los campos de siete bits `[117:123]` y `[125:131]` de la segunda entrada. La rotación se obtiene del campo de siete bits `[125:131]` de la tercera entrada. Los bits se cuentan desde cero por la izquierda.

**Nota editorial:** se conservan los intervalos de bits tal como aparecen en el original. En la descripción de `vec_rlmi`, `[108:115]` abarca ocho posiciones si se cuentan ambos extremos, y `[125:131]` excede el último índice de un vector de 128 bits. Este último intervalo también aparece en `vec_rlnm`.

```c
vector unsigned __int128 vec_sl(vector unsigned __int128 A, vector unsigned __int128 B);
vector signed __int128 vec_sl(vector signed __int128 A, vector unsigned __int128 B);
```

Cada elemento de `R` se obtiene desplazando a la izquierda el elemento correspondiente de `A` tantos bits como indica el elemento correspondiente de `B`.

```c
vector unsigned __int128 vec_sr(vector unsigned __int128 A, vector unsigned __int128 B);
vector signed __int128 vec_sr(vector signed __int128 A, vector unsigned __int128 B);
```

Cada elemento de `R` se obtiene desplazando a la derecha el elemento correspondiente de `A` tantos bits como indica el elemento correspondiente de `B`.

```c
vector unsigned __int128 vec_sra(vector unsigned __int128 A, vector unsigned __int128 B);
vector signed __int128 vec_sra(vector signed __int128 A, vector unsigned __int128 B);
```

Cada elemento de `R` se obtiene desplazando aritméticamente a la derecha el elemento correspondiente de `A` tantos bits como indica el elemento correspondiente de `B`.

```c
vector unsigned __int128 vec_mule (vector unsigned long long,
                                           vector unsigned long long);
vector signed __int128 vec_mule (vector signed long long,
                                         vector signed long long);
```

Devuelve un vector que contiene el resultado entero de 128 bits de multiplicar las palabras dobles de índice par de ambas entradas.

```c
vector unsigned __int128 vec_mulo (vector unsigned long long,
                                           vector unsigned long long);
vector signed __int128 vec_mulo (vector signed long long,
                                         vector signed long long);
```

Devuelve un vector que contiene el resultado entero de 128 bits de multiplicar las palabras dobles de índice impar de ambas entradas.

```c
vector unsigned __int128 vec_div (vector unsigned __int128,
                                          vector unsigned __int128);
vector signed __int128 vec_div (vector signed __int128,
                                        vector signed __int128);
```

Devuelve el resultado de dividir el primer operando por el segundo. Dividir por cero o dividir el menor entero con signo de 128 bits por −1 produce un resultado indefinido.

```c
vector unsigned __int128 vec_dive (vector unsigned __int128,
                                           vector unsigned __int128);
vector signed __int128 vec_dive (vector signed __int128,
                                         vector signed __int128);
```

Desplaza la primera entrada 128 bits a la izquierda y la divide por la segunda. Si se divide por cero o el resultado no cabe en 128 bits, este queda indefinido.

```c
vector unsigned __int128 vec_mod (vector unsigned __int128,
                                          vector unsigned __int128);
vector signed __int128 vec_mod (vector signed __int128,
                                        vector signed __int128);
```

Devuelve el módulo de dividir la primera entrada por la segunda.

Las funciones `vec_all_xx`, `vec_any_xx` y `vec_cmpxx` realizan comparaciones vectoriales de 128 bits. `xx` puede ser `eq`, `ne`, `gt`, `lt`, `ge` o `le`. En todos los casos se comparan los elementos que ocupan la misma posición en ambos vectores. `vec_all_xx` devuelve un valor distinto de cero si y solo si todas las comparaciones son verdaderas; `vec_any_xx`, si y solo si al menos una lo es. `vec_cmpxx` devuelve un vector del mismo tipo que los argumentos, con todos los bits de un elemento a uno si la comparación correspondiente es verdadera, o a cero si es falsa.

<!-- Bloque 0322, extend.texi 26655–26863 -->

<a id="bloque-0322"></a>

```c
vector bool __int128 vec_cmpeq (vector signed __int128, vector signed __int128);
vector bool __int128 vec_cmpeq (vector unsigned __int128, vector unsigned __int128);
vector bool __int128 vec_cmpne (vector signed __int128, vector signed __int128);
vector bool __int128 vec_cmpne (vector unsigned __int128, vector unsigned __int128);
vector bool __int128 vec_cmpgt (vector signed __int128, vector signed __int128);
vector bool __int128 vec_cmpgt (vector unsigned __int128, vector unsigned __int128);
vector bool __int128 vec_cmplt (vector signed __int128, vector signed __int128);
vector bool __int128 vec_cmplt (vector unsigned __int128, vector unsigned __int128);
vector bool __int128 vec_cmpge (vector signed __int128, vector signed __int128);
vector bool __int128 vec_cmpge (vector unsigned __int128, vector unsigned __int128);
vector bool __int128 vec_cmple (vector signed __int128, vector signed __int128);
vector bool __int128 vec_cmple (vector unsigned __int128, vector unsigned __int128);

int vec_all_eq (vector signed __int128, vector signed __int128);
int vec_all_eq (vector unsigned __int128, vector unsigned __int128);
int vec_all_ne (vector signed __int128, vector signed __int128);
int vec_all_ne (vector unsigned __int128, vector unsigned __int128);
int vec_all_gt (vector signed __int128, vector signed __int128);
int vec_all_gt (vector unsigned __int128, vector unsigned __int128);
int vec_all_lt (vector signed __int128, vector signed __int128);
int vec_all_lt (vector unsigned __int128, vector unsigned __int128);
int vec_all_ge (vector signed __int128, vector signed __int128);
int vec_all_ge (vector unsigned __int128, vector unsigned __int128);
int vec_all_le (vector signed __int128, vector signed __int128);
int vec_all_le (vector unsigned __int128, vector unsigned __int128);

int vec_any_eq (vector signed __int128, vector signed __int128);
int vec_any_eq (vector unsigned __int128, vector unsigned __int128);
int vec_any_ne (vector signed __int128, vector signed __int128);
int vec_any_ne (vector unsigned __int128, vector unsigned __int128);
int vec_any_gt (vector signed __int128, vector signed __int128);
int vec_any_gt (vector unsigned __int128, vector unsigned __int128);
int vec_any_lt (vector signed __int128, vector signed __int128);
int vec_any_lt (vector unsigned __int128, vector unsigned __int128);
int vec_any_ge (vector signed __int128, vector signed __int128);
int vec_any_ge (vector unsigned __int128, vector unsigned __int128);
int vec_any_le (vector signed __int128, vector signed __int128);
int vec_any_le (vector unsigned __int128, vector unsigned __int128);
```

Estas variantes amplían las funciones integradas sobrecargadas `vec_sld`, `vec_sldw`, `vec_slo`, `vec_sro` y `vec_srl` documentadas en la PVIPR.

```c
vector signed __int128 vec_sld (vector signed __int128,
vector signed __int128, const unsigned int);
vector unsigned __int128 vec_sld (vector unsigned __int128,
vector unsigned __int128, const unsigned int);
vector signed __int128 vec_sldw (vector signed __int128,
vector signed __int128, const unsigned int);
vector unsigned __int128 vec_sldw (vector unsigned __int,
vector unsigned __int128, const unsigned int);
vector signed __int128 vec_slo (vector signed __int128,
vector signed char);
vector signed __int128 vec_slo (vector signed __int128,
vector unsigned char);
vector unsigned __int128 vec_slo (vector unsigned __int128,
vector signed char);
vector unsigned __int128 vec_slo (vector unsigned __int128,
vector unsigned char);
vector signed __int128 vec_sro (vector signed __int128,
vector signed char);
vector signed __int128 vec_sro (vector signed __int128,
vector unsigned char);
vector unsigned __int128 vec_sro (vector unsigned __int128,
vector signed char);
vector unsigned __int128 vec_sro (vector unsigned __int128,
vector unsigned char);
vector signed __int128 vec_srl (vector signed __int128,
vector unsigned char);
vector unsigned __int128 vec_srl (vector unsigned __int128,
vector unsigned char);
```

<!-- @node PowerPC Hardware Transactional Memory Built-in Functions -->

<!-- @subsection PowerPC Hardware Transactional Memory Built-in Functions -->

### 7.13.25. Funciones integradas de memoria transaccional por hardware de PowerPC

GCC ofrece dos interfaces para acceder a las instrucciones de memoria transaccional por hardware (HTM) disponibles en algunos procesadores PowerPC, como POWER8. La interfaz de bajo nivel consta de funciones integradas específicas de PowerPC; la de alto nivel consta de funciones en línea comunes a PowerPC y S/390.

<!-- @subsubsection PowerPC HTM Low Level Built-in Functions -->

#### Funciones integradas HTM de bajo nivel de PowerPC

Las siguientes funciones integradas de bajo nivel están disponibles con `-mhtm` o `-mcpu=CPU`, donde `CPU` es `power8` o posterior. Todas generan la instrucción de máquina que figura en su nombre.

Las funciones integradas HTM, salvo `__builtin_tbegin`, devuelven el valor completo de cuatro bits del registro de condiciones que establece la instrucción de hardware correspondiente. La cabecera `htmintrin.h` define macros para interpretar el valor devuelto. `__builtin_tbegin` devuelve `true` o `false` según se haya podido iniciar la transacción o no. Los argumentos coinciden exactamente, en tipo y orden, con los operandos de la instrucción de hardware correspondiente. La excepción es `__builtin_tcheck`, que no recibe argumentos. Para conocer los operandos de cada instrucción, consúltese el manual de la ISA.

```c
unsigned int __builtin_tbegin (unsigned int);
unsigned int __builtin_tend (unsigned int);

unsigned int __builtin_tabort (unsigned int);
unsigned int __builtin_tabortdc (unsigned int, unsigned int, unsigned int);
unsigned int __builtin_tabortdci (unsigned int, unsigned int, int);
unsigned int __builtin_tabortwc (unsigned int, unsigned int, unsigned int);
unsigned int __builtin_tabortwci (unsigned int, unsigned int, int);

unsigned int __builtin_tcheck (void);
unsigned int __builtin_treclaim (unsigned int);
unsigned int __builtin_trechkpt (void);
unsigned int __builtin_tsr (unsigned int);
```

Además de las anteriores, se proporcionan funciones integradas para algunos mnemónicos extendidos habituales de las instrucciones HTM:

```c
unsigned int __builtin_tendall (void);
unsigned int __builtin_tresume (void);
unsigned int __builtin_tsuspend (void);
```

Las funciones integradas HTM anteriores deben reproducir la semántica de los bloqueos en secciones críticas. Las que crean una transacción o reanudan una transacción suspendida actúan como una adquisición de bloqueo; las que terminan o suspenden una transacción, como una liberación. En concreto, deben reproducir la semántica de C++11. Por ejemplo, la adquisición se comporta como la ejecución de `__atomic_exchange_n(&globallock,1,__ATOMIC_ACQUIRE)` que devuelve 0; la liberación, como la ejecución de `__atomic_store(&globallock,0,__ATOMIC_RELEASE)`. `globallock` representa un bloqueo implícito, definido por la implementación, que se usa en todas las transacciones. Las instrucciones HTM asociadas ya proporcionan las barreras de hardware necesarias para adquirir y liberar. Pero el compilador tampoco debe mover cargas o escrituras a través de estas funciones si ello vulnera la semántica. Para evitarlo, se añadieron barreras de memoria a las instrucciones HTM correspondientes, una forma conservadora de garantizar dicha semántica. Las primeras versiones del compilador no trataban las instrucciones HTM como barreras de memoria. Para distinguir ambos casos se añadió la macro `__TM_FENCE__`, que permite añadir explícitamente las barreras al usar un compilador anterior.

Las siguientes funciones integradas permiten acceder a los registros de propósito especial de HTM:

```c
unsigned long __builtin_get_texasr (void);
unsigned long __builtin_get_texasru (void);
unsigned long __builtin_get_tfhar (void);
unsigned long __builtin_get_tfiar (void);

void __builtin_set_texasr (unsigned long);
void __builtin_set_texasru (unsigned long);
void __builtin_set_tfhar (unsigned long);
void __builtin_set_tfiar (unsigned long);
```

Este ejemplo muestra cómo pueden usarse las funciones integradas de bajo nivel:

```c
#include <htmintrin.h>

int num_retries = 10;

while (1)
  {
    if (__builtin_tbegin (0))
      {
        /* Transaction State Initiated.  */
        if (is_locked (lock))
          __builtin_tabort (0);
        ... transaction code...
        __builtin_tend (0);
        break;
      }
    else
      {
        /* Transaction State Failed.  Use locks if the transaction
           failure is "persistent" or we've tried too many times.  */
        if (num_retries-- <= 0
            || _TEXASRU_FAILURE_PERSISTENT (__builtin_get_texasru ()))
          {
            acquire_lock (lock);
            ... non transactional fallback path...
            release_lock (lock);
            break;
          }
      }
  }
```

Una última función integrada devuelve el valor de dos bits del campo de estado de transacción del registro de estado de máquina (MSR), tal como se almacena en `CR0`.

```c
unsigned long __builtin_ttest (void)
```

El ejemplo siguiente muestra cómo usar esta función para consultar el estado actual de la transacción:

<!-- Bloque 0323, extend.texi 26864–27096 -->

<a id="bloque-0323"></a>

```c
#include <htmintrin.h>

unsigned char tx_state = _HTM_STATE (__builtin_ttest ());

if (tx_state == _HTM_TRANSACTIONAL)
  {
    /* Code to use in transactional state.  */
  }
else if (tx_state == _HTM_NONTRANSACTIONAL)
  {
    /* Code to use in non-transactional state.  */
  }
else if (tx_state == _HTM_SUSPENDED)
  {
    /* Code to use in transaction suspended state.  */
  }
```

<!-- @subsubsection PowerPC HTM High Level Inline Functions -->

#### Funciones HTM en línea de alto nivel de PowerPC

La interfaz HTM de alto nivel se ofrece al incluir `<htmxlintrin.h>` y usar `-mhtm` o `-mcpu=CPU`, donde `CPU` es `power8` o posterior. Es común a PowerPC y S/390, de modo que un mismo código fuente HTM puede compilarse y ejecutarse en cualquiera de los dos sistemas.

```c
long __TM_simple_begin (void);
long __TM_begin (void* const TM_buff);
long __TM_end (void);
void __TM_abort (void);
void __TM_named_abort (unsigned char const code);
void __TM_resume (void);
void __TM_suspend (void);

long __TM_is_user_abort (void* const TM_buff);
long __TM_is_named_user_abort (void* const TM_buff, unsigned char *code);
long __TM_is_illegal (void* const TM_buff);
long __TM_is_footprint_exceeded (void* const TM_buff);
long __TM_nesting_depth (void* const TM_buff);
long __TM_is_nested_too_deep(void* const TM_buff);
long __TM_is_conflict(void* const TM_buff);
long __TM_is_failure_persistent(void* const TM_buff);
long __TM_failure_address(void* const TM_buff);
long long __TM_failure_code(void* const TM_buff);
```

Estas funciones HTM en línea comunes permiten construir una versión más portable del ejemplo anterior, que funciona tanto en PowerPC como en S/390:

```c
#include <htmxlintrin.h>

int num_retries = 10;
TM_buff_type TM_buff;

while (1)
  {
    if (__TM_begin (TM_buff) == _HTM_TBEGIN_STARTED)
      {
        /* Transaction State Initiated.  */
        if (is_locked (lock))
          __TM_abort ();
        ... transaction code...
        __TM_end ();
        break;
      }
    else
      {
        /* Transaction State Failed.  Use locks if the transaction
           failure is "persistent" or we've tried too many times.  */
        if (num_retries-- <= 0
            || __TM_is_failure_persistent (TM_buff))
          {
            acquire_lock (lock);
            ... non transactional fallback path...
            release_lock (lock);
            break;
          }
      }
  }
```

<!-- @node PowerPC Atomic Memory Operation Functions -->

<!-- @subsection PowerPC Atomic Memory Operation Functions -->

### 7.13.26. Funciones de operaciones atómicas sobre memoria de PowerPC

ISA 3.0 de PowerPC añadió instrucciones de operaciones atómicas sobre memoria (AMO). GCC las admite en entornos de 64 bits. Todas las funciones se declaran en la cabecera `amo.h`.

Se admiten las funciones siguientes:

```c
#include <amo.h>

uint32_t amo_lwat_add (uint32_t *, uint32_t);
uint32_t amo_lwat_xor (uint32_t *, uint32_t);
uint32_t amo_lwat_ior (uint32_t *, uint32_t);
uint32_t amo_lwat_and (uint32_t *, uint32_t);
uint32_t amo_lwat_umax (uint32_t *, uint32_t);
uint32_t amo_lwat_umin (uint32_t *, uint32_t);
uint32_t amo_lwat_swap (uint32_t *, uint32_t);

int32_t amo_lwat_sadd (int32_t *, int32_t);
int32_t amo_lwat_smax (int32_t *, int32_t);
int32_t amo_lwat_smin (int32_t *, int32_t);
int32_t amo_lwat_sswap (int32_t *, int32_t);

uint64_t amo_ldat_add (uint64_t *, uint64_t);
uint64_t amo_ldat_xor (uint64_t *, uint64_t);
uint64_t amo_ldat_ior (uint64_t *, uint64_t);
uint64_t amo_ldat_and (uint64_t *, uint64_t);
uint64_t amo_ldat_umax (uint64_t *, uint64_t);
uint64_t amo_ldat_umin (uint64_t *, uint64_t);
uint64_t amo_ldat_swap (uint64_t *, uint64_t);

int64_t amo_ldat_sadd (int64_t *, int64_t);
int64_t amo_ldat_smax (int64_t *, int64_t);
int64_t amo_ldat_smin (int64_t *, int64_t);
int64_t amo_ldat_sswap (int64_t *, int64_t);

void amo_stwat_add (uint32_t *, uint32_t);
void amo_stwat_xor (uint32_t *, uint32_t);
void amo_stwat_ior (uint32_t *, uint32_t);
void amo_stwat_and (uint32_t *, uint32_t);
void amo_stwat_umax (uint32_t *, uint32_t);
void amo_stwat_umin (uint32_t *, uint32_t);

void amo_stwat_sadd (int32_t *, int32_t);
void amo_stwat_smax (int32_t *, int32_t);
void amo_stwat_smin (int32_t *, int32_t);

void amo_stdat_add (uint64_t *, uint64_t);
void amo_stdat_xor (uint64_t *, uint64_t);
void amo_stdat_ior (uint64_t *, uint64_t);
void amo_stdat_and (uint64_t *, uint64_t);
void amo_stdat_umax (uint64_t *, uint64_t);
void amo_stdat_umin (uint64_t *, uint64_t);

void amo_stdat_sadd (int64_t *, int64_t);
void amo_stdat_smax (int64_t *, int64_t);
void amo_stdat_smin (int64_t *, int64_t);
```

<!-- @node PowerPC Matrix-Multiply Assist Built-in Functions -->

<!-- @subsection PowerPC Matrix-Multiply Assist Built-in Functions -->

### 7.13.27. Funciones integradas de asistencia a la multiplicación de matrices de PowerPC

ISA 3.1 de PowerPC añadió instrucciones de asistencia a la multiplicación de matrices (MMA). GCC las admite mediante las siguientes funciones integradas, habilitadas con `-mmma`. `vec_t` representa un tipo `vector unsigned char` ordinario. Los parámetros `uint2`, `uint4` y `uint8` son constantes enteras sin signo de dos, cuatro y ocho bits, respectivamente. El compilador comprueba que sean constantes y que sus valores estén dentro del intervalo.

Se admiten las siguientes funciones integradas:

```c
void __builtin_mma_xvi4ger8 (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi8ger4 (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi16ger2 (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi16ger2s (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf16ger2 (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvbf16ger2 (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf32ger (__vector_quad *, vec_t, vec_t);

void __builtin_mma_xvi4ger8pp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi8ger4pp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi8ger4spp(__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi16ger2pp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvi16ger2spp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf16ger2pp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf16ger2pn (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf16ger2np (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf16ger2nn (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvbf16ger2pp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvbf16ger2pn (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvbf16ger2np (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvbf16ger2nn (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf32gerpp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf32gerpn (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf32gernp (__vector_quad *, vec_t, vec_t);
void __builtin_mma_xvf32gernn (__vector_quad *, vec_t, vec_t);

void __builtin_mma_pmxvi4ger8 (__vector_quad *, vec_t, vec_t, uint4, uint4, uint8);
void __builtin_mma_pmxvi4ger8pp (__vector_quad *, vec_t, vec_t, uint4, uint4, uint8);

void __builtin_mma_pmxvi8ger4 (__vector_quad *, vec_t, vec_t, uint4, uint4, uint4);
void __builtin_mma_pmxvi8ger4pp (__vector_quad *, vec_t, vec_t, uint4, uint4, uint4);
void __builtin_mma_pmxvi8ger4spp(__vector_quad *, vec_t, vec_t, uint4, uint4, uint4);

void __builtin_mma_pmxvi16ger2 (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvi16ger2s (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvf16ger2 (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvbf16ger2 (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);

void __builtin_mma_pmxvi16ger2pp (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvi16ger2spp (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvf16ger2pp (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvf16ger2pn (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvf16ger2np (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvf16ger2nn (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvbf16ger2pp (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvbf16ger2pn (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvbf16ger2np (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);
void __builtin_mma_pmxvbf16ger2nn (__vector_quad *, vec_t, vec_t, uint4, uint4, uint2);

void __builtin_mma_pmxvf32ger (__vector_quad *, vec_t, vec_t, uint4, uint4);
void __builtin_mma_pmxvf32gerpp (__vector_quad *, vec_t, vec_t, uint4, uint4);
void __builtin_mma_pmxvf32gerpn (__vector_quad *, vec_t, vec_t, uint4, uint4);
void __builtin_mma_pmxvf32gernp (__vector_quad *, vec_t, vec_t, uint4, uint4);
void __builtin_mma_pmxvf32gernn (__vector_quad *, vec_t, vec_t, uint4, uint4);

void __builtin_mma_xvf64ger (__vector_quad *, __vector_pair, vec_t);
void __builtin_mma_xvf64gerpp (__vector_quad *, __vector_pair, vec_t);
void __builtin_mma_xvf64gerpn (__vector_quad *, __vector_pair, vec_t);
void __builtin_mma_xvf64gernp (__vector_quad *, __vector_pair, vec_t);
void __builtin_mma_xvf64gernn (__vector_quad *, __vector_pair, vec_t);

void __builtin_mma_pmxvf64ger (__vector_quad *, __vector_pair, vec_t, uint4, uint2);
void __builtin_mma_pmxvf64gerpp (__vector_quad *, __vector_pair, vec_t, uint4, uint2);
void __builtin_mma_pmxvf64gerpn (__vector_quad *, __vector_pair, vec_t, uint4, uint2);
void __builtin_mma_pmxvf64gernp (__vector_quad *, __vector_pair, vec_t, uint4, uint2);
void __builtin_mma_pmxvf64gernn (__vector_quad *, __vector_pair, vec_t, uint4, uint2);

void __builtin_mma_xxmtacc (__vector_quad *);
void __builtin_mma_xxmfacc (__vector_quad *);
void __builtin_mma_xxsetaccz (__vector_quad *);

void __builtin_mma_build_acc (__vector_quad *, vec_t, vec_t, vec_t, vec_t);
void __builtin_mma_disassemble_acc (void *, __vector_quad *);

```

<!-- Bloque 0324, extend.texi 27097–27326 -->

<a id="bloque-0324"></a>

```c
void __builtin_vsx_build_pair (__vector_pair *, vec_t, vec_t);
void __builtin_vsx_disassemble_pair (void *, __vector_pair *);

vec_t __builtin_vsx_xvcvspbf16 (vec_t);
vec_t __builtin_vsx_xvcvbf16spn (vec_t);

__vector_pair __builtin_vsx_lxvp (size_t, __vector_pair *);
void __builtin_vsx_stxvp (__vector_pair, size_t, __vector_pair *);
```

<!-- @node PRU Built-in Functions -->

<!-- @subsection PRU Built-in Functions -->

### 7.13.28. Funciones integradas de PRU

GCC proporciona funciones integradas especiales para facilitar el uso de instrucciones específicas de PRU.

Se admiten las siguientes funciones integradas:

`void __delay_cycles (constant long long cycles)`

Inserta una secuencia de instrucciones que tarda exactamente `cycles` ciclos en completarse (entre 0 y `0xffffffff`). La secuencia puede emplear saltos, bucles o instrucciones sin efecto y no interfiere con ninguna otra instrucción. `cycles` debe ser una constante entera en tiempo de compilación: se debe pasar un número, no una variable que más adelante pueda optimizarse hasta quedar como constante. El retardo en ciclos es exacto.

`void __halt (void)`

Inserta una instrucción HALT para detener la ejecución del procesador.

`unsigned int __lmbd (unsigned int wordval, unsigned int bitval)`

Inserta la instrucción LMBD para localizar el bit situado más a la izquierda de `wordval` que tenga el valor `bitval`. Solo se toma en cuenta el bit menos significativo de `bitval`.

<!-- @node RISC-V Built-in Functions -->

<!-- @subsection RISC-V Built-in Functions -->

### 7.13.29. Funciones integradas de RISC-V

Estas funciones integradas están disponibles para la familia de procesadores RISC-V.

`void * __builtin_thread_pointer (void)`

Devuelve el valor actual del registro `tp`.

`void __builtin_riscv_pause (void)`

Genera la instrucción de máquina `pause` (una indicación). Si el objetivo implementa la extensión Zihintpause, indica que el hilo de ejecución de hardware (*hart*) actual debe ponerse en pausa o ralentizarse temporalmente.

<!-- @node RISC-V Vector Intrinsics -->

<!-- @subsection RISC-V Vector Intrinsics -->

### 7.13.30. Intrínsecas vectoriales de RISC-V

GCC admite las intrínsecas vectoriales definidas en la [versión 1.0 ratificada de la especificación de intrínsecas vectoriales RISC-V](https://github.com/riscv-non-isa/riscv-rvv-intrinsic-doc/releases/tag/v1.0-ratified). Todas estas funciones se declaran en la cabecera `riscv_vector.h`.

<!-- @node CORE-V Built-in Functions -->

<!-- @subsection CORE-V Built-in Functions -->

### 7.13.31. Funciones integradas de CORE-V

Para más información sobre todas las funciones integradas de CORE-V, consúltese su [especificación](https://github.com/openhwfoundation/core-v-sw/blob/master/specifications/corev-builtin-spec.md).

Estas funciones integradas están disponibles para la extensión MAC de CORE-V. Consúltese el [listado de funciones de multiplicación y acumulación (Xcvmac)](https://github.com/openhwfoundation/core-v-sw/blob/master/specifications/corev-builtin-spec.md#listing-of-multiply-accumulate-builtins-xcvmac).

`int32_t __builtin_riscv_cv_mac_mac (int32_t, int32_t, int32_t)`

Genera la instrucción `cv.mac`.

`int32_t __builtin_riscv_cv_mac_msu (int32_t, int32_t, int32_t)`

Genera la instrucción `cv.msu`.

`uint32_t __builtin_riscv_cv_mac_muluN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.muluN`.

`uint32_t __builtin_riscv_cv_mac_mulhhuN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.mulhhuN`.

`int32_t __builtin_riscv_cv_mac_mulsN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.mulsN`.

`int32_t __builtin_riscv_cv_mac_mulhhsN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.mulhhsN`.

`uint32_t __builtin_riscv_cv_mac_muluRN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.muluRN`.

`uint32_t __builtin_riscv_cv_mac_mulhhuRN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.mulhhuRN`.

`int32_t __builtin_riscv_cv_mac_mulsRN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.mulsRN`.

`int32_t __builtin_riscv_cv_mac_mulhhsRN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.mulhhsRN`.

`uint32_t __builtin_riscv_cv_mac_macuN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.macuN`.

`uint32_t __builtin_riscv_cv_mac_machhuN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.machhuN`.

`int32_t __builtin_riscv_cv_mac_macsN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.macsN`.

`int32_t __builtin_riscv_cv_mac_machhsN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.machhsN`.

`uint32_t __builtin_riscv_cv_mac_macuRN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.macuRN`.

`uint32_t __builtin_riscv_cv_mac_machhuRN (uint32_t, uint32_t, uint8_t)`

Genera la instrucción `cv.machhuRN`.

`int32_t __builtin_riscv_cv_mac_macsRN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.macsRN`.

`int32_t __builtin_riscv_cv_mac_machhsRN (int32_t, int32_t, uint8_t)`

Genera la instrucción `cv.machhsRN`.

Estas funciones integradas están disponibles para la extensión ALU de CORE-V. Consúltese el [listado de funciones de ALU (Xcvalu)](https://github.com/openhwfoundation/core-v-sw/blob/master/specifications/corev-builtin-spec.md#listing-of-miscellaneous-alu-builtins-xcvalu).

`int __builtin_riscv_cv_alu_slet (int32_t, int32_t)`

Genera la instrucción `cv.slet`.

`int __builtin_riscv_cv_alu_sletu (uint32_t, uint32_t)`

Genera la instrucción `cv.sletu`.

`int32_t __builtin_riscv_cv_alu_min (int32_t, int32_t)`

Genera la instrucción `cv.min`.

`uint32_t __builtin_riscv_cv_alu_minu (uint32_t, uint32_t)`

Genera la instrucción `cv.minu`.

`int32_t __builtin_riscv_cv_alu_max (int32_t, int32_t)`

Genera la instrucción `cv.max`.

`uint32_tnt __builtin_riscv_cv_alu_maxu (uint32_t, uint32_t)`

Genera la instrucción `cv.maxu`.

`int32_t __builtin_riscv_cv_alu_exths (int16_t)`

Genera la instrucción `cv.exths`.

`uint32_t __builtin_riscv_cv_alu_exthz (uint16_t)`

Genera la instrucción `cv.exthz`.

`int32_t __builtin_riscv_cv_alu_extbs (int8_t)`

Genera la instrucción `cv.extbs`.

`uint32_t __builtin_riscv_cv_alu_extbz (uint8_t)`

Genera la instrucción `cv.extbz`.

`int32_t __builtin_riscv_cv_alu_clip (int32_t, uint32_t)`

Genera `cv.clip` si el operando `uint32_t` es una constante que es una potencia exacta de 2. Si el operando es un registro, genera `cv.clipr`.

`uint32_t __builtin_riscv_cv_alu_clipu (uint32_t, uint32_t)`

Genera `cv.clipu` si el operando `uint32_t` es una constante que es una potencia exacta de 2. Si el operando es un registro, genera `cv.clipur`.

`int32_t __builtin_riscv_cv_alu_addN (int32_t, int32_t, uint8_t)`

Genera `cv.addN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.addNr`.

`uint32_t __builtin_riscv_cv_alu_adduN (uint32_t, uint32_t, uint8_t)`

Genera `cv.adduN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.adduNr`.

`int32_t __builtin_riscv_cv_alu_addRN (int32_t, int32_t, uint8_t)`

Genera `cv.addRN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.addRNr`.

`uint32_t __builtin_riscv_cv_alu_adduRN (uint32_t, uint32_t, uint8_t)`

Genera `cv.adduRN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.adduRNr`.

`int32_t __builtin_riscv_cv_alu_subN (int32_t, int32_t, uint8_t)`

Genera `cv.subN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.subNr`.

`uint32_t __builtin_riscv_cv_alu_subuN (uint32_t, uint32_t, uint8_t)`

Genera `cv.subuN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.subuNr`.

<!-- Bloque 0325, extend.texi 27327–27580 -->

<a id="bloque-0325"></a>

`int32_t __builtin_riscv_cv_alu_subRN (int32_t, int32_t, uint8_t)`

Genera `cv.subRN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.subRNr`.

`uint32_t __builtin_riscv_cv_alu_subuRN (uint32_t, uint32_t, uint8_t)`

Genera `cv.subuRN` si el operando `uint8_t` es una constante en el intervalo `0 <= shft <= 31`. Si el operando es un registro, genera `cv.subuRNr`.

Estas funciones integradas están disponibles para la extensión Event Load de CORE-V. Consúltese el [listado de funciones de carga de palabra con evento (Xcvelw)](https://github.com/openhwfoundation/core-v-sw/blob/master/specifications/corev-builtin-spec.md#listing-of-event-load-word-builtins-xcvelw).

`uint32_t __builtin_riscv_cv_elw_elw (uint32_t *)`

Genera la instrucción `cv.elw`.

Estas funciones integradas están disponibles para la extensión SIMD de CORE-V. Consúltese el [listado de funciones SIMD de 8 y 16 bits de PULP (Xcvsimd)](https://github.com/openhwfoundation/core-v-sw/blob/master/specifications/corev-builtin-spec.md#listing-of-pulp-816-bit-simd-builtins-xcvsimd).

`uint32_t __builtin_riscv_cv_simd_add_h (uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.add.h`.

`uint32_t __builtin_riscv_cv_simd_add_b (uint32_t, uint32_t)`

Genera la instrucción `cv.add.b`.

`uint32_t __builtin_riscv_cv_simd_add_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.add.sc.h`.

`uint32_t __builtin_riscv_cv_simd_add_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.add.sci.h`.

`uint32_t __builtin_riscv_cv_simd_add_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.add.sc.b`.

`uint32_t __builtin_riscv_cv_simd_add_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.add.sci.b`.

`uint32_t __builtin_riscv_cv_simd_sub_h (uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.sub.h`.

`uint32_t __builtin_riscv_cv_simd_sub_b (uint32_t, uint32_t)`

Genera la instrucción `cv.sub.b`.

`uint32_t __builtin_riscv_cv_simd_sub_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.sub.sc.h`.

`uint32_t __builtin_riscv_cv_simd_sub_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.sub.sci.h`.

`uint32_t __builtin_riscv_cv_simd_sub_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.sub.sc.b`.

`uint32_t __builtin_riscv_cv_simd_sub_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.sub.sci.b`.

`uint32_t __builtin_riscv_cv_simd_avg_h (uint32_t, uint32_t)`

Genera la instrucción `cv.avg.h`.

`uint32_t __builtin_riscv_cv_simd_avg_b (uint32_t, uint32_t)`

Genera la instrucción `cv.avg.b`.

`uint32_t __builtin_riscv_cv_simd_avg_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.avg.sc.h`.

`uint32_t __builtin_riscv_cv_simd_avg_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.avg.sci.h`.

`uint32_t __builtin_riscv_cv_simd_avg_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.avg.sc.b`.

`uint32_t __builtin_riscv_cv_simd_avg_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.avg.sci.b`.

`uint32_t __builtin_riscv_cv_simd_avgu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.avgu.h`.

`uint32_t __builtin_riscv_cv_simd_avgu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.avgu.b`.

`uint32_t __builtin_riscv_cv_simd_avgu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.avgu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_avgu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.avgu.sci.h`.

`uint32_t __builtin_riscv_cv_simd_avgu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.avgu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_avgu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.avgu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_min_h (uint32_t, uint32_t)`

Genera la instrucción `cv.min.h`.

`uint32_t __builtin_riscv_cv_simd_min_b (uint32_t, uint32_t)`

Genera la instrucción `cv.min.b`.

`uint32_t __builtin_riscv_cv_simd_min_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.min.sc.h`.

`uint32_t __builtin_riscv_cv_simd_min_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.min.sci.h`.

`uint32_t __builtin_riscv_cv_simd_min_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.min.sc.b`.

`uint32_t __builtin_riscv_cv_simd_min_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.min.sci.b`.

`uint32_t __builtin_riscv_cv_simd_minu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.minu.h`.

`uint32_t __builtin_riscv_cv_simd_minu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.minu.b`.

`uint32_t __builtin_riscv_cv_simd_minu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.minu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_minu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.minu.sci.h`.

`uint32_t __builtin_riscv_cv_simd_minu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.minu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_minu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.minu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_max_h (uint32_t, uint32_t)`

Genera la instrucción `cv.max.h`.

`uint32_t __builtin_riscv_cv_simd_max_b (uint32_t, uint32_t)`

Genera la instrucción `cv.max.b`.

`uint32_t __builtin_riscv_cv_simd_max_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.max.sc.h`.

`uint32_t __builtin_riscv_cv_simd_max_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.max.sci.h`.

`uint32_t __builtin_riscv_cv_simd_max_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.max.sc.b`.

`uint32_t __builtin_riscv_cv_simd_max_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.max.sci.b`.

`uint32_t __builtin_riscv_cv_simd_maxu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.maxu.h`.

`uint32_t __builtin_riscv_cv_simd_maxu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.maxu.b`.

`uint32_t __builtin_riscv_cv_simd_maxu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.maxu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_maxu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.maxu.sci.h`.

`uint32_t __builtin_riscv_cv_simd_maxu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.maxu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_maxu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.maxu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_srl_h (uint32_t, uint32_t)`

Genera la instrucción `cv.srl.h`.

`uint32_t __builtin_riscv_cv_simd_srl_b (uint32_t, uint32_t)`

Genera la instrucción `cv.srl.b`.

`uint32_t __builtin_riscv_cv_simd_srl_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.srl.sc.h`.

`uint32_t __builtin_riscv_cv_simd_srl_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.srl.sci.h`.

`uint32_t __builtin_riscv_cv_simd_srl_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.srl.sc.b`.

`uint32_t __builtin_riscv_cv_simd_srl_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.srl.sci.b`.

`uint32_t __builtin_riscv_cv_simd_sra_h (uint32_t, uint32_t)`

Genera la instrucción `cv.sra.h`.

`uint32_t __builtin_riscv_cv_simd_sra_b (uint32_t, uint32_t)`

Genera la instrucción `cv.sra.b`.

`uint32_t __builtin_riscv_cv_simd_sra_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.sra.sc.h`.

`uint32_t __builtin_riscv_cv_simd_sra_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.sra.sci.h`.

<!-- Bloque 0326, extend.texi 27581–27840 -->

<a id="bloque-0326"></a>

`uint32_t __builtin_riscv_cv_simd_sra_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.sra.sc.b`.

`uint32_t __builtin_riscv_cv_simd_sra_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.sra.sci.b`.

`uint32_t __builtin_riscv_cv_simd_sll_h (uint32_t, uint32_t)`

Genera la instrucción `cv.sll.h`.

`uint32_t __builtin_riscv_cv_simd_sll_b (uint32_t, uint32_t)`

Genera la instrucción `cv.sll.b`.

`uint32_t __builtin_riscv_cv_simd_sll_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.sll.sc.h`.

`uint32_t __builtin_riscv_cv_simd_sll_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.sll.sci.h`.

`uint32_t __builtin_riscv_cv_simd_sll_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.sll.sc.b`.

`uint32_t __builtin_riscv_cv_simd_sll_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.sll.sci.b`.

`uint32_t __builtin_riscv_cv_simd_or_h (uint32_t, uint32_t)`

Genera la instrucción `cv.or.h`.

`uint32_t __builtin_riscv_cv_simd_or_b (uint32_t, uint32_t)`

Genera la instrucción `cv.or.b`.

`uint32_t __builtin_riscv_cv_simd_or_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.or.sc.h`.

`uint32_t __builtin_riscv_cv_simd_or_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.or.sci.h`.

`uint32_t __builtin_riscv_cv_simd_or_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.or.sc.b`.

`uint32_t __builtin_riscv_cv_simd_or_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.or.sci.b`.

`uint32_t __builtin_riscv_cv_simd_xor_h (uint32_t, uint32_t)`

Genera la instrucción `cv.xor.h`.

`uint32_t __builtin_riscv_cv_simd_xor_b (uint32_t, uint32_t)`

Genera la instrucción `cv.xor.b`.

`uint32_t __builtin_riscv_cv_simd_xor_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.xor.sc.h`.

`uint32_t __builtin_riscv_cv_simd_xor_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.xor.sci.h`.

`uint32_t __builtin_riscv_cv_simd_xor_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.xor.sc.b`.

`uint32_t __builtin_riscv_cv_simd_xor_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.xor.sci.b`.

`uint32_t __builtin_riscv_cv_simd_and_h (uint32_t, uint32_t)`

Genera la instrucción `cv.and.h`.

`uint32_t __builtin_riscv_cv_simd_and_b (uint32_t, uint32_t)`

Genera la instrucción `cv.and.b`.

`uint32_t __builtin_riscv_cv_simd_and_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.and.sc.h`.

`uint32_t __builtin_riscv_cv_simd_and_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.and.sci.h`.

`uint32_t __builtin_riscv_cv_simd_and_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.and.sc.b`.

`uint32_t __builtin_riscv_cv_simd_and_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.and.sci.b`.

`uint32_t __builtin_riscv_cv_simd_abs_h (uint32_t)`

Genera la instrucción `cv.abs.h`.

`uint32_t __builtin_riscv_cv_simd_abs_b (uint32_t)`

Genera la instrucción `cv.abs.b`.

`uint32_t __builtin_riscv_cv_simd_dotup_h (uint32_t, uint32_t)`

Genera la instrucción `cv.dotup.h`.

`uint32_t __builtin_riscv_cv_simd_dotup_b (uint32_t, uint32_t)`

Genera la instrucción `cv.dotup.b`.

`uint32_t __builtin_riscv_cv_simd_dotup_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.dotup.sc.h`.

`uint32_t __builtin_riscv_cv_simd_dotup_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.dotup.sci.h`.

`uint32_t __builtin_riscv_cv_simd_dotup_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.dotup.sc.b`.

`uint32_t __builtin_riscv_cv_simd_dotup_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.dotup.sci.b`.

`uint32_t __builtin_riscv_cv_simd_dotusp_h (uint32_t, uint32_t)`

Genera la instrucción `cv.dotusp.h`.

`uint32_t __builtin_riscv_cv_simd_dotusp_b (uint32_t, uint32_t)`

Genera la instrucción `cv.dotusp.b`.

`uint32_t __builtin_riscv_cv_simd_dotusp_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.dotusp.sc.h`.

`uint32_t __builtin_riscv_cv_simd_dotusp_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.dotusp.sci.h`.

`uint32_t __builtin_riscv_cv_simd_dotusp_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.dotusp.sc.b`.

`uint32_t __builtin_riscv_cv_simd_dotusp_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.dotusp.sci.b`.

`uint32_t __builtin_riscv_cv_simd_dotsp_h (uint32_t, uint32_t)`

Genera la instrucción `cv.dotsp.h`.

`uint32_t __builtin_riscv_cv_simd_dotsp_b (uint32_t, uint32_t)`

Genera la instrucción `cv.dotsp.b`.

`uint32_t __builtin_riscv_cv_simd_dotsp_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.dotsp.sc.h`.

`uint32_t __builtin_riscv_cv_simd_dotsp_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.dotsp.sci.h`.

`uint32_t __builtin_riscv_cv_simd_dotsp_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.dotsp.sc.b`.

`uint32_t __builtin_riscv_cv_simd_dotsp_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.dotsp.sci.b`.

`uint32_t __builtin_riscv_cv_simd_sdotup_h (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.sdotup.h`.

`uint32_t __builtin_riscv_cv_simd_sdotup_b (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.sdotup.b`.

`uint32_t __builtin_riscv_cv_simd_sdotup_sc_h (uint32_t, uint16_t, uint32_t)`

Genera la instrucción `cv.sdotup.sc.h`.

`uint32_t __builtin_riscv_cv_simd_sdotup_sc_h (uint32_t, uint6_t, uint32_t)`

Genera la instrucción `cv.sdotup.sci.h`.

`uint32_t __builtin_riscv_cv_simd_sdotup_sc_b (uint32_t, uint8_t, uint32_t)`

Genera la instrucción `cv.sdotup.sc.b`.

`uint32_t __builtin_riscv_cv_simd_sdotup_sc_b (uint32_t, uint6_t, uint32_t)`

Genera la instrucción `cv.sdotup.sci.b`.

`uint32_t __builtin_riscv_cv_simd_sdotusp_h (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.sdotusp.h`.

`uint32_t __builtin_riscv_cv_simd_sdotusp_b (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.sdotusp.b`.

`uint32_t __builtin_riscv_cv_simd_sdotusp_sc_h (uint32_t, int16_t, uint32_t)`

Genera la instrucción `cv.sdotusp.sc.h`.

`uint32_t __builtin_riscv_cv_simd_sdotusp_sc_h (uint32_t, int6_t, uint32_t)`

Genera la instrucción `cv.sdotusp.sci.h`.

`uint32_t __builtin_riscv_cv_simd_sdotusp_sc_b (uint32_t, int8_t, uint32_t)`

Genera la instrucción `cv.sdotusp.sc.b`.

`uint32_t __builtin_riscv_cv_simd_sdotusp_sc_b (uint32_t, int6_t, uint32_t)`

Genera la instrucción `cv.sdotusp.sci.b`.

`uint32_t __builtin_riscv_cv_simd_sdotsp_h (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.sdotsp.h`.

`uint32_t __builtin_riscv_cv_simd_sdotsp_b (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.sdotsp.b`.

`uint32_t __builtin_riscv_cv_simd_sdotsp_sc_h (uint32_t, int16_t, uint32_t)`

Genera la instrucción `cv.sdotsp.sc.h`.

`uint32_t __builtin_riscv_cv_simd_sdotsp_sc_h (uint32_t, int6_t, uint32_t)`

Genera la instrucción `cv.sdotsp.sci.h`.

`uint32_t __builtin_riscv_cv_simd_sdotsp_sc_b (uint32_t, int8_t, uint32_t)`

Genera la instrucción `cv.sdotsp.sc.b`.

`uint32_t __builtin_riscv_cv_simd_sdotsp_sc_b (uint32_t, int6_t, uint32_t)`

Genera la instrucción `cv.sdotsp.sci.b`.

`uint32_t __builtin_riscv_cv_simd_extract_h (uint32_t, uint6_t)`

Genera la instrucción `cv.extract.h`.

<!-- Bloque 0327, extend.texi 27841–28096 -->

<a id="bloque-0327"></a>

`uint32_t __builtin_riscv_cv_simd_extract_b (uint32_t, uint6_t)`

Genera la instrucción `cv.extract.b`.

`uint32_t __builtin_riscv_cv_simd_extractu_h (uint32_t, uint6_t)`

Genera la instrucción `cv.extractu.h`.

`uint32_t __builtin_riscv_cv_simd_extractu_b (uint32_t, uint6_t)`

Genera la instrucción `cv.extractu.b`.

`uint32_t __builtin_riscv_cv_simd_insert_h (uint32_t, uint32_t)`

Genera la instrucción `cv.insert.h`.

`uint32_t __builtin_riscv_cv_simd_insert_b (uint32_t, uint32_t)`

Genera la instrucción `cv.insert.b`.

`uint32_t __builtin_riscv_cv_simd_shuffle_h (uint32_t, uint32_t)`

Genera la instrucción `cv.shuffle.h`.

`uint32_t __builtin_riscv_cv_simd_shuffle_b (uint32_t, uint32_t)`

Genera la instrucción `cv.shuffle.b`.

`uint32_t __builtin_riscv_cv_simd_shuffle_sci_h (uint32_t, uint4_t)`

Genera la instrucción `cv.shuffle.sci.h`.

`uint32_t __builtin_riscv_cv_simd_shufflei0_sci_b (uint32_t, uint4_t)`

Genera la instrucción `cv.shufflei0.sci.b`.

`uint32_t __builtin_riscv_cv_simd_shufflei1_sci_b (uint32_t, uint4_t)`

Genera la instrucción `cv.shufflei1.sci.b`.

`uint32_t __builtin_riscv_cv_simd_shufflei2_sci_b (uint32_t, uint4_t)`

Genera la instrucción `cv.shufflei2.sci.b`.

`uint32_t __builtin_riscv_cv_simd_shufflei3_sci_b (uint32_t, uint4_t)`

Genera la instrucción `cv.shufflei3.sci.b`.

`uint32_t __builtin_riscv_cv_simd_shuffle2_h (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.shuffle2.h`.

`uint32_t __builtin_riscv_cv_simd_shuffle2_b (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.shuffle2.b`.

`uint32_t __builtin_riscv_cv_simd_packlo_h (uint32_t, uint32_t)`

Genera la instrucción `cv.pack`.

`uint32_t __builtin_riscv_cv_simd_packhi_h (uint32_t, uint32_t)`

Genera la instrucción `cv.pack.h`.

`uint32_t __builtin_riscv_cv_simd_packhi_b (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.packhi.b`.

`uint32_t __builtin_riscv_cv_simd_packlo_b (uint32_t, uint32_t, uint32_t)`

Genera la instrucción `cv.packlo.b`.

`uint32_t __builtin_riscv_cv_simd_cmpeq_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpeq.h`.

`uint32_t __builtin_riscv_cv_simd_cmpeq_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpeq.b`.

`uint32_t __builtin_riscv_cv_simd_cmpeq_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.cmpeq.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpeq_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.cmpeq.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpeq_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.cmpeq.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpeq_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.cmpeq.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpne_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpne.h`.

`uint32_t __builtin_riscv_cv_simd_cmpne_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpne.b`.

`uint32_t __builtin_riscv_cv_simd_cmpne_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.cmpne.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpne_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.cmpne.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpne_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.cmpne.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpne_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.cmpne.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgt_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpgt.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgt_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpgt.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgt_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.cmpgt.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgt_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.cmpgt.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgt_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.cmpgt.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgt_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.cmpgt.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpge_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpge.h`.

`uint32_t __builtin_riscv_cv_simd_cmpge_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpge.b`.

`uint32_t __builtin_riscv_cv_simd_cmpge_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.cmpge.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpge_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.cmpge.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpge_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.cmpge.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpge_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.cmpge.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmplt_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmplt.h`.

`uint32_t __builtin_riscv_cv_simd_cmplt_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmplt.b`.

`uint32_t __builtin_riscv_cv_simd_cmplt_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.cmplt.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmplt_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.cmplt.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmplt_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.cmplt.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmplt_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.cmplt.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmple_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmple.h`.

`uint32_t __builtin_riscv_cv_simd_cmple_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmple.b`.

`uint32_t __builtin_riscv_cv_simd_cmple_sc_h (uint32_t, int16_t)`

Genera la instrucción `cv.cmple.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmple_sc_h (uint32_t, int6_t)`

Genera la instrucción `cv.cmple.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmple_sc_b (uint32_t, int8_t)`

Genera la instrucción `cv.cmple.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmple_sc_b (uint32_t, int6_t)`

Genera la instrucción `cv.cmple.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgtu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpgtu.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgtu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpgtu.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgtu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.cmpgtu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgtu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpgtu.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgtu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.cmpgtu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgtu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpgtu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgeu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpgeu.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgeu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpgeu.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgeu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.cmpgeu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpgeu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpgeu.sci.h`.

<!-- Bloque 0328, extend.texi 28097–28343 -->

<a id="bloque-0328"></a>

`uint32_t __builtin_riscv_cv_simd_cmpgeu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.cmpgeu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpgeu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpgeu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpltu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpltu.h`.

`uint32_t __builtin_riscv_cv_simd_cmpltu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpltu.b`.

`uint32_t __builtin_riscv_cv_simd_cmpltu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.cmpltu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpltu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpltu.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpltu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.cmpltu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpltu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpltu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cmpleu_h (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpleu.h`.

`uint32_t __builtin_riscv_cv_simd_cmpleu_b (uint32_t, uint32_t)`

Genera la instrucción `cv.cmpleu.b`.

`uint32_t __builtin_riscv_cv_simd_cmpleu_sc_h (uint32_t, uint16_t)`

Genera la instrucción `cv.cmpleu.sc.h`.

`uint32_t __builtin_riscv_cv_simd_cmpleu_sc_h (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpleu.sci.h`.

`uint32_t __builtin_riscv_cv_simd_cmpleu_sc_b (uint32_t, uint8_t)`

Genera la instrucción `cv.cmpleu.sc.b`.

`uint32_t __builtin_riscv_cv_simd_cmpleu_sc_b (uint32_t, uint6_t)`

Genera la instrucción `cv.cmpleu.sci.b`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_r (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.r`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_i (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.i`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_r (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.r.div2`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_i (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.i.div2`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_r (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.r.div4`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_i (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.i.div4`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_r (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.r.div8`.

`uint32_t __builtin_riscv_cv_simd_cplxmul_i (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.cplxmul.i.div8`.

`uint32_t __builtin_riscv_cv_simd_cplxconj (uint32_t)`

Genera la instrucción `cv.cplxconj`.

`uint32_t __builtin_riscv_cv_simd_subrotmj (uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.subrotmj`.

`uint32_t __builtin_riscv_cv_simd_subrotmj (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.subrotmj.div2`.

`uint32_t __builtin_riscv_cv_simd_subrotmj (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.subrotmj.div4`.

`uint32_t __builtin_riscv_cv_simd_subrotmj (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.subrotmj.div8`.

`uint32_t __builtin_riscv_cv_simd_add_h (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.add.div2`.

`uint32_t __builtin_riscv_cv_simd_add_h (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.add.div4`.

`uint32_t __builtin_riscv_cv_simd_add_h (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.add.div8`.

`uint32_t __builtin_riscv_cv_simd_sub_h (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.sub.div2`.

`uint32_t __builtin_riscv_cv_simd_sub_h (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.sub.div4`.

`uint32_t __builtin_riscv_cv_simd_sub_h (uint32_t, uint32_t, uint32_t, uint4_t)`

Genera la instrucción `cv.sub.div8`.

<!-- @node RX Built-in Functions -->

### 7.13.32. Funciones integradas de RX

GCC admite, mediante funciones integradas, algunas instrucciones de RX que no pueden expresarse en el lenguaje de programación C. Se admiten las funciones siguientes:

`void __builtin_rx_brk (void)`

Genera la instrucción de máquina `brk`.

`void __builtin_rx_clrpsw (int)`

Genera la instrucción de máquina `clrpsw` para borrar el bit especificado de la palabra de estado del procesador.

`void __builtin_rx_int (int)`

Genera la instrucción de máquina `int` para generar una interrupción con el valor especificado.

`void __builtin_rx_machi (int, int)`

Genera la instrucción de máquina `machi` para sumar al acumulador el resultado de multiplicar los 16 bits superiores de los dos argumentos.

`void __builtin_rx_maclo (int, int)`

Genera la instrucción de máquina `maclo` para sumar al acumulador el resultado de multiplicar los 16 bits inferiores de los dos argumentos.

`void __builtin_rx_mulhi (int, int)`

Genera la instrucción de máquina `mulhi` para colocar en el acumulador el resultado de multiplicar los 16 bits superiores de los dos argumentos.

`void __builtin_rx_mullo (int, int)`

Genera la instrucción de máquina `mullo` para colocar en el acumulador el resultado de multiplicar los 16 bits inferiores de los dos argumentos.

`int __builtin_rx_mvfachi (void)`

Genera la instrucción de máquina `mvfachi` para leer los 32 bits superiores del acumulador.

`int __builtin_rx_mvfacmi (void)`

Genera la instrucción de máquina `mvfacmi` para leer los 32 bits intermedios del acumulador.

`int __builtin_rx_mvfc (int)`

Genera la instrucción de máquina `mvfc`, que lee el registro de control especificado en su argumento y devuelve su valor.

`void __builtin_rx_mvtachi (int)`

Genera la instrucción de máquina `mvtachi` para establecer los 32 bits superiores del acumulador.

`void __builtin_rx_mvtaclo (int)`

Genera la instrucción de máquina `mvtaclo` para establecer los 32 bits inferiores del acumulador.

`void __builtin_rx_mvtc (int reg, int val)`

Genera la instrucción de máquina `mvtc`, que establece el registro de control número `reg` en `val`.

`void __builtin_rx_mvtipl (int)`

Genera la instrucción de máquina `mvtipl` para establecer el nivel de prioridad de interrupción.

`void __builtin_rx_racw (int)`

Genera la instrucción de máquina `racw` para redondear el acumulador de acuerdo con el modo especificado.

`int __builtin_rx_revw (int)`

Genera la instrucción de máquina `revw`, que intercambia los bytes del argumento de modo que los bits 0–7 pasan a ocupar los bits 8–15 y viceversa, y los bits 16–23 pasan a ocupar los bits 24–31 y viceversa.

`void __builtin_rx_rmpa (void)`

Genera la instrucción de máquina `rmpa`, que inicia una secuencia repetida de multiplicación y acumulación.

`void __builtin_rx_round (float)`

Genera la instrucción de máquina `round`, que devuelve el argumento de coma flotante redondeado según el modo de redondeo actual establecido en el registro de palabra de estado de coma flotante.

`int __builtin_rx_sat (int)`

Genera la instrucción de máquina `sat`, que devuelve el valor saturado del argumento.

`void __builtin_rx_setpsw (int)`

Genera la instrucción de máquina `setpsw` para establecer el bit especificado de la palabra de estado del procesador.

`void __builtin_rx_wait (void)`

Genera la instrucción de máquina `wait`.

<!-- Bloque 0329, extend.texi 28344–28597 -->

<a id="bloque-0329"></a>

<!-- @node S/390 System z Built-in Functions -->

<!-- @subsection S/390 System z Built-in Functions -->

### 7.13.33. Funciones integradas de S/390 System z

`int __builtin_tbegin (void*)`

Genera la instrucción de máquina `tbegin`, que inicia una transacción de hardware no restringida. Si el parámetro no es NULL, el área de memoria se usa para guardar el bloque de diagnóstico de la transacción y se pasa como primer operando de `tbegin`. Este bloque puede definirse con la estructura C `struct __htm_tdb` de `htmintrin.h` y debe estar alineado a una palabra doble. El segundo operando de `tbegin` se fija en `0xff0c`. Esto habilita el guardado y la restauración de todos los registros de propósito general (GPR) e impide que la manipulación de registros de coma flotante (FPR) o de acceso (AR) aborte la transacción dentro de su cuerpo. El código de condición que establece `tbegin` se devuelve como entero. Por definición, `tbegin` sobrescribe todos los FPR; el compilador genera código para guardarlos y restaurarlos. En código con coma flotante por software se recomienda usar la variante `*_nofloat`. Para impedir que se escriba el bloque de diagnóstico, debe pasarse un cero constante; no basta con pasar una variable cuyo valor sea cero. Aunque modificar los registros de acceso dentro de la transacción no provoca un aborto, no se admite hacerlo. Estos registros no se guardan al entrar en la transacción y su estado es indefinido al llegar al código de aborto.

En la cabecera `htmintrin.h` se definen macros para los posibles códigos de retorno de `tbegin`:

`_HTM_TBEGIN_STARTED`: `tbegin` se ha ejecutado como parte del procesamiento normal. Corresponde ejecutar el cuerpo de la transacción.

`_HTM_TBEGIN_INDETERMINATE`: la transacción se ha abortado por una condición indeterminada que podría ser persistente.

`_HTM_TBEGIN_TRANSIENT`: la transacción se ha abortado por un fallo transitorio. En ese caso debe volver a ejecutarse.

`_HTM_TBEGIN_PERSISTENT`: la transacción se ha abortado por un fallo persistente. No servirá repetirla en las mismas circunstancias.

`_HTM_FIRST_USER_ABORT_CODE`: esta macro de `htmintrin.h` indica el primer código de aborto que se puede usar con `__builtin_tabort`. Los valores inferiores están reservados para la máquina.

**Tipo de datos `struct __htm_tdb`.** Se define en `htmintrin.h` y describe la estructura del bloque de diagnóstico de la transacción especificada en la sección 5-91 del manual *Principles of Operation*.

`int __builtin_tbegin_nofloat (void*)`

Equivale a `__builtin_tbegin`, pero no guarda ni restaura los FPR. Si el código usa estos registros, su estado será indefinido al entrar en el manejador de aborto de la transacción.

`int __builtin_tbegin_retry (void*, int)`

Además de `__builtin_tbegin`, se genera un bucle para los fallos transitorios. Si `tbegin` devuelve el código de condición 2, se reintenta la transacción tantas veces como indica el segundo argumento. Se usa la instrucción de asistencia del procesador para comunicar a la CPU el número de fallos acumulados.

`int __builtin_tbegin_retry_nofloat (void*, int)`

Equivale a `__builtin_tbegin_retry`, pero no guarda ni restaura los FPR. Si el código usa estos registros, su estado será indefinido al entrar en el manejador de aborto de la transacción.

`void __builtin_tbeginc (void)`

Genera la instrucción `tbeginc`, que inicia una transacción de hardware restringida. El segundo operando se fija en `0xff08`.

`int __builtin_tend (void)`

Genera la instrucción `tend`, que termina la transacción y hace visibles los cambios a los demás hilos. El código de condición de `tend` se devuelve como entero.

`void __builtin_tabort (int)`

Genera la instrucción `tabort` con el código de aborto indicado. Los códigos de 0 a 255 están reservados y provocan un mensaje de error.

`void __builtin_tx_assist (int)`

Genera la instrucción `ppa rX,rY,1`. Se carga el parámetro entero en `rX` y cero en `rY`. El parámetro indica cuántas veces se ha abortado la transacción.

`int __builtin_tx_nesting_depth (void)`

Genera la instrucción `etnd`. Devuelve como entero la profundidad actual de anidamiento. Una profundidad de 0 indica que el código no se ejecuta dentro de una transacción.

`void __builtin_non_tx_store (uint64_t *, uint64_t)`

Genera la instrucción `ntstg`. Escribe el segundo argumento en la ubicación que indica el primero. La escritura no se revierte si se aborta la transacción.

<!-- @node SH Built-in Functions -->

<!-- @subsection SH Built-in Functions -->

### 7.13.34. Funciones integradas de SH

Se admiten las siguientes funciones integradas en las familias de procesadores SH1, SH2, SH3 y SH4:

`void __builtin_set_thread_pointer (void *ptr)`

Establece el registro `GBR` al valor `ptr`. Suele usarse en código de sistema que gestiona hilos y contextos de ejecución. Normalmente el compilador no genera código que modifique `GBR`, por lo que su valor se conserva entre llamadas a funciones. Debe actuarse con cautela al cambiar `GBR` desde código de usuario, pues el compilador puede usarlo para acceder a variables locales al hilo.

`void * __builtin_thread_pointer (void)`

Devuelve el valor actual del registro `GBR`. Siempre que sea posible, las cargas y escrituras de memoria que usan el puntero al hilo como dirección base se convierten en accesos con desplazamiento respecto de `GBR`. Por ejemplo:

```c
struct my_tcb
{
   int a, b, c, d, e;
};

int get_tcb_value (void)
{
  // Generate mov.l @(8,gbr),r0 instruction
  return ((my_tcb*)__builtin_thread_pointer ())->c;
}

```

`unsigned int __builtin_sh_get_fpscr (void)`

Devuelve el valor actual del registro `FPSCR`.

`void __builtin_sh_set_fpscr (unsigned int val)`

Establece `FPSCR` al valor `val` y conserva los valores de los bits FR, SZ y PR.

<!-- @node SPARC VIS Built-in Functions -->

<!-- @subsection SPARC VIS Built-in Functions -->

### 7.13.35. Funciones integradas SPARC VIS

GCC admite operaciones SIMD en SPARC tanto mediante las [extensiones vectoriales genéricas](#78-uso-de-instrucciones-vectoriales-mediante-funciones-integradas) como mediante las funciones integradas del conjunto VIS (*Visual Instruction Set*). Con la opción `-mvis`, se puede acceder a la extensión VIS mediante las siguientes funciones:

```c
typedef int v1si __attribute__ ((vector_size (4)));
typedef int v2si __attribute__ ((vector_size (8)));
typedef short v4hi __attribute__ ((vector_size (8)));
typedef short v2hi __attribute__ ((vector_size (4)));
typedef unsigned char v8qi __attribute__ ((vector_size (8)));
typedef unsigned char v4qi __attribute__ ((vector_size (4)));

void __builtin_vis_write_gsr (int64_t);
int64_t __builtin_vis_read_gsr (void);

void * __builtin_vis_alignaddr (void *, long);
void * __builtin_vis_alignaddrl (void *, long);
int64_t __builtin_vis_faligndatadi (int64_t, int64_t);
v2si __builtin_vis_faligndatav2si (v2si, v2si);
v4hi __builtin_vis_faligndatav4hi (v4si, v4si);
v8qi __builtin_vis_faligndatav8qi (v8qi, v8qi);

v4hi __builtin_vis_fexpand (v4qi);

v4hi __builtin_vis_fmul8x16 (v4qi, v4hi);
v4hi __builtin_vis_fmul8x16au (v4qi, v2hi);
v4hi __builtin_vis_fmul8x16al (v4qi, v2hi);
v4hi __builtin_vis_fmul8sux16 (v8qi, v4hi);
v4hi __builtin_vis_fmul8ulx16 (v8qi, v4hi);
v2si __builtin_vis_fmuld8sux16 (v4qi, v2hi);
v2si __builtin_vis_fmuld8ulx16 (v4qi, v2hi);

v4qi __builtin_vis_fpack16 (v4hi);
v8qi __builtin_vis_fpack32 (v2si, v8qi);
v2hi __builtin_vis_fpackfix (v2si);
v8qi __builtin_vis_fpmerge (v4qi, v4qi);

int64_t __builtin_vis_pdist (v8qi, v8qi, int64_t);

long __builtin_vis_edge8 (void *, void *);
long __builtin_vis_edge8l (void *, void *);
long __builtin_vis_edge16 (void *, void *);
long __builtin_vis_edge16l (void *, void *);
long __builtin_vis_edge32 (void *, void *);
long __builtin_vis_edge32l (void *, void *);

long __builtin_vis_fcmple16 (v4hi, v4hi);
long __builtin_vis_fcmple32 (v2si, v2si);
long __builtin_vis_fcmpne16 (v4hi, v4hi);
long __builtin_vis_fcmpne32 (v2si, v2si);
long __builtin_vis_fcmpgt16 (v4hi, v4hi);
long __builtin_vis_fcmpgt32 (v2si, v2si);
long __builtin_vis_fcmpeq16 (v4hi, v4hi);
long __builtin_vis_fcmpeq32 (v2si, v2si);

v4hi __builtin_vis_fpadd16 (v4hi, v4hi);
v2hi __builtin_vis_fpadd16s (v2hi, v2hi);
v2si __builtin_vis_fpadd32 (v2si, v2si);
v1si __builtin_vis_fpadd32s (v1si, v1si);
v4hi __builtin_vis_fpsub16 (v4hi, v4hi);
v2hi __builtin_vis_fpsub16s (v2hi, v2hi);
v2si __builtin_vis_fpsub32 (v2si, v2si);
v1si __builtin_vis_fpsub32s (v1si, v1si);

long __builtin_vis_array8 (long, long);
long __builtin_vis_array16 (long, long);
long __builtin_vis_array32 (long, long);
```

Con la opción `-mvis2` también están disponibles las funciones integradas de VIS 2.0:

```c
long __builtin_vis_bmask (long, long);
int64_t __builtin_vis_bshuffledi (int64_t, int64_t);
v2si __builtin_vis_bshufflev2si (v2si, v2si);
v4hi __builtin_vis_bshufflev2si (v4hi, v4hi);
v8qi __builtin_vis_bshufflev2si (v8qi, v8qi);

long __builtin_vis_edge8n (void *, void *);
long __builtin_vis_edge8ln (void *, void *);
long __builtin_vis_edge16n (void *, void *);
long __builtin_vis_edge16ln (void *, void *);
long __builtin_vis_edge32n (void *, void *);
long __builtin_vis_edge32ln (void *, void *);
```

<!-- Bloque 0330, extend.texi 28598–28901 -->

<a id="bloque-0330"></a>

Con la opción `-mvis3` también están disponibles las funciones integradas de VIS 3.0:

```c
void __builtin_vis_cmask8 (long);
void __builtin_vis_cmask16 (long);
void __builtin_vis_cmask32 (long);

v4hi __builtin_vis_fchksm16 (v4hi, v4hi);

v4hi __builtin_vis_fsll16 (v4hi, v4hi);
v4hi __builtin_vis_fslas16 (v4hi, v4hi);
v4hi __builtin_vis_fsrl16 (v4hi, v4hi);
v4hi __builtin_vis_fsra16 (v4hi, v4hi);
v2si __builtin_vis_fsll16 (v2si, v2si);
v2si __builtin_vis_fslas16 (v2si, v2si);
v2si __builtin_vis_fsrl16 (v2si, v2si);
v2si __builtin_vis_fsra16 (v2si, v2si);

long __builtin_vis_pdistn (v8qi, v8qi);

v4hi __builtin_vis_fmean16 (v4hi, v4hi);

int64_t __builtin_vis_fpadd64 (int64_t, int64_t);
int64_t __builtin_vis_fpsub64 (int64_t, int64_t);

v4hi __builtin_vis_fpadds16 (v4hi, v4hi);
v2hi __builtin_vis_fpadds16s (v2hi, v2hi);
v4hi __builtin_vis_fpsubs16 (v4hi, v4hi);
v2hi __builtin_vis_fpsubs16s (v2hi, v2hi);
v2si __builtin_vis_fpadds32 (v2si, v2si);
v1si __builtin_vis_fpadds32s (v1si, v1si);
v2si __builtin_vis_fpsubs32 (v2si, v2si);
v1si __builtin_vis_fpsubs32s (v1si, v1si);

long __builtin_vis_fucmple8 (v8qi, v8qi);
long __builtin_vis_fucmpne8 (v8qi, v8qi);
long __builtin_vis_fucmpgt8 (v8qi, v8qi);
long __builtin_vis_fucmpeq8 (v8qi, v8qi);

float __builtin_vis_fhadds (float, float);
double __builtin_vis_fhaddd (double, double);
float __builtin_vis_fhsubs (float, float);
double __builtin_vis_fhsubd (double, double);
float __builtin_vis_fnhadds (float, float);
double __builtin_vis_fnhaddd (double, double);

int64_t __builtin_vis_umulxhi (int64_t, int64_t);
int64_t __builtin_vis_xmulx (int64_t, int64_t);
int64_t __builtin_vis_xmulxhi (int64_t, int64_t);
```

Con la opción `-mvis4` también están disponibles las funciones integradas de VIS 4.0:

```c
v8qi __builtin_vis_fpadd8 (v8qi, v8qi);
v8qi __builtin_vis_fpadds8 (v8qi, v8qi);
v8qi __builtin_vis_fpaddus8 (v8qi, v8qi);
v4hi __builtin_vis_fpaddus16 (v4hi, v4hi);

v8qi __builtin_vis_fpsub8 (v8qi, v8qi);
v8qi __builtin_vis_fpsubs8 (v8qi, v8qi);
v8qi __builtin_vis_fpsubus8 (v8qi, v8qi);
v4hi __builtin_vis_fpsubus16 (v4hi, v4hi);

long __builtin_vis_fpcmple8 (v8qi, v8qi);
long __builtin_vis_fpcmpgt8 (v8qi, v8qi);
long __builtin_vis_fpcmpule16 (v4hi, v4hi);
long __builtin_vis_fpcmpugt16 (v4hi, v4hi);
long __builtin_vis_fpcmpule32 (v2si, v2si);
long __builtin_vis_fpcmpugt32 (v2si, v2si);

v8qi __builtin_vis_fpmax8 (v8qi, v8qi);
v4hi __builtin_vis_fpmax16 (v4hi, v4hi);
v2si __builtin_vis_fpmax32 (v2si, v2si);

v8qi __builtin_vis_fpmaxu8 (v8qi, v8qi);
v4hi __builtin_vis_fpmaxu16 (v4hi, v4hi);
v2si __builtin_vis_fpmaxu32 (v2si, v2si);

v8qi __builtin_vis_fpmin8 (v8qi, v8qi);
v4hi __builtin_vis_fpmin16 (v4hi, v4hi);
v2si __builtin_vis_fpmin32 (v2si, v2si);

v8qi __builtin_vis_fpminu8 (v8qi, v8qi);
v4hi __builtin_vis_fpminu16 (v4hi, v4hi);
v2si __builtin_vis_fpminu32 (v2si, v2si);
```

Con la opción `-mvis4b` también están disponibles las funciones integradas de VIS 4.0B:

```c
v8qi __builtin_vis_dictunpack8 (double, int);
v4hi __builtin_vis_dictunpack16 (double, int);
v2si __builtin_vis_dictunpack32 (double, int);

long __builtin_vis_fpcmple8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpgt8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpeq8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpne8shl (v8qi, v8qi, int);

long __builtin_vis_fpcmple16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpgt16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpeq16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpne16shl (v4hi, v4hi, int);

long __builtin_vis_fpcmple32shl (v2si, v2si, int);
long __builtin_vis_fpcmpgt32shl (v2si, v2si, int);
long __builtin_vis_fpcmpeq32shl (v2si, v2si, int);
long __builtin_vis_fpcmpne32shl (v2si, v2si, int);

long __builtin_vis_fpcmpule8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpugt8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpule16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpugt16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpule32shl (v2si, v2si, int);
long __builtin_vis_fpcmpugt32shl (v2si, v2si, int);

long __builtin_vis_fpcmpde8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpde16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpde32shl (v2si, v2si, int);

long __builtin_vis_fpcmpur8shl (v8qi, v8qi, int);
long __builtin_vis_fpcmpur16shl (v4hi, v4hi, int);
long __builtin_vis_fpcmpur32shl (v2si, v2si, int);
```

<!-- @node TI C6X Built-in Functions -->

<!-- @subsection TI C6X Built-in Functions -->

### 7.13.36. Funciones integradas de TI C6X

GCC proporciona funciones intrínsecas para acceder a determinadas instrucciones de los procesadores TI C6X. Están disponibles al incluir la cabecera `c6x_intrinsics.h` y se corresponden directamente con instrucciones C6X.

```c
int _sadd (int, int);
int _ssub (int, int);
int _sadd2 (int, int);
int _ssub2 (int, int);
long long _mpy2 (int, int);
long long _smpy2 (int, int);
int _add4 (int, int);
int _sub4 (int, int);
int _saddu4 (int, int);

int _smpy (int, int);
int _smpyh (int, int);
int _smpyhl (int, int);
int _smpylh (int, int);

int _sshl (int, int);
int _subc (int, int);

int _avg2 (int, int);
int _avgu4 (int, int);

int _clrr (int, int);
int _extr (int, int);
int _extru (int, int);
int _abs (int);
int _abs2 (int);
```

<!-- @node x86 Built-in Functions -->

<!-- @subsection x86 Built-in Functions -->

### 7.13.37. Funciones integradas de x86

Estas funciones integradas están disponibles para las familias x86-32 y x86-64, según las opciones de la línea de órdenes.

Si se especifican opciones como `-msse`, el compilador puede usar conjuntos de instrucciones ampliados aunque el programa no invoque explícitamente las funciones integradas. Por eso, las aplicaciones que detecten la CPU en tiempo de ejecución deben compilar archivos separados para cada arquitectura admitida, con las opciones correspondientes. En particular, el archivo que contiene el código de detección de CPU debe compilarse sin esas opciones.

Para las funciones integradas MMX se dispone de los siguientes modos de máquina (véanse las [extensiones vectoriales](#78-uso-de-instrucciones-vectoriales-mediante-funciones-integradas)): `V2SI` para un vector de dos enteros de 32 bits; `V4HI` para cuatro enteros de 16 bits, y `V8QI` para ocho enteros de 8 bits. Algunas funciones operan sobre un registro MMX como una unidad de 64 bits; usan el modo `V1DI`.

Si se habilitan las extensiones 3DNow!, `V2SF` representa un vector de dos valores de coma flotante de 32 bits.

Si se habilitan las extensiones SSE, `V4SF` representa un vector de cuatro valores de coma flotante de 32 bits. Algunas instrucciones usan un vector de cuatro enteros de 32 bits y, para ello, el modo `V4SI`. Otras operan sobre todo el registro vectorial como un entero de 128 bits y usan el modo `TI`.

Las familias x86-32 y x86-64 disponen de funciones integradas adicionales para trabajar de manera eficiente con valores de coma flotante de 128 bits en modo `TF` (`__float128`) y valores complejos de coma flotante de 128 bits en modo `TC`.

Las siguientes funciones integradas de coma flotante siempre están disponibles:

`__float128 __builtin_fabsq (__float128 x))`

Calcula el valor absoluto de `x`.

**Nota editorial:** se conserva el paréntesis final adicional de la firma tal como aparece en el original.

`__float128 __builtin_copysignq (__float128 x, __float128 y)`

Copia el signo de `y` en `x` y devuelve el nuevo valor de `x`.

`__float128 __builtin_infq (void)`

Equivale a `__builtin_inf`, salvo que devuelve un valor de tipo `__float128`.

`__float128 __builtin_huge_valq (void)`

Equivale a `__builtin_huge_val`, salvo que devuelve un valor de tipo `__float128`.

`__float128 __builtin_nanq (void)`

Equivale a `__builtin_nan`, salvo que devuelve un valor de tipo `__float128`.

`__float128 __builtin_nansq (void)`

Equivale a `__builtin_nans`, salvo que devuelve un valor de tipo `__float128`.

La siguiente función integrada siempre está disponible:

`void __builtin_ia32_pause (void)`

Genera la instrucción `pause` con una barrera de memoria para el compilador.

Las siguientes funciones integradas siempre están disponibles y permiten comprobar el tipo de plataforma objetivo:

`void __builtin_cpu_init (void)`

Ejecuta el código que detecta el tipo de CPU y las capacidades admitidas. Solo es necesario invocarla junto con `__builtin_cpu_is` y `__builtin_cpu_supports` si se usan desde una función que se ejecuta antes de que se invoque ningún constructor. El código de detección se ejecuta automáticamente en un constructor de prioridad muy alta.

Por ejemplo, debe usarse en los resolutores `ifunc` que comprueban el tipo de CPU mediante `__builtin_cpu_is` y `__builtin_cpu_supports`, o en los constructores de objetivos que no admitan prioridades de constructor.

```c

static void (*resolve_memcpy (void)) (void)
{
  // ifunc resolvers fire before constructors, explicitly call the init
  // function.
  __builtin_cpu_init ();
  if (__builtin_cpu_supports ("ssse3"))
    return ssse3_memcpy; // super fast memcpy with ssse3 instructions.
  else
    return default_memcpy;
}

void *memcpy (void *, const void *, size_t)
     __attribute__ ((ifunc ("resolve_memcpy")));
```

`int __builtin_cpu_is (const char *cpuname)`

Devuelve un entero positivo si la CPU en tiempo de ejecución es de tipo `cpuname` y `0` si no lo es. Se pueden detectar los siguientes nombres de CPU:

- `amd`: CPU AMD.

- `intel`: CPU Intel.

- `atom`: CPU Intel Atom.

- `slm`: CPU Intel Silvermont.

- `core2`: CPU Intel Core 2.

- `corei7`: CPU Intel Core i7.

- `nehalem`: CPU Intel Core i7 Nehalem.

- `westmere`: CPU Intel Core i7 Westmere.

- `sandybridge`: CPU Intel Core i7 Sandy Bridge.

- `ivybridge`: CPU Intel Core i7 Ivy Bridge.

<!-- Bloque 0331, extend.texi 28902–29243 -->

<a id="bloque-0331"></a>

- `haswell`: CPU Intel Core i7 Haswell.

- `broadwell`: CPU Intel Core i7 Broadwell.

- `skylake`: CPU Intel Core i7 Skylake.

- `skylake-avx512`: CPU Intel Core i7 Skylake AVX512.

- `cannonlake`: CPU Intel Core i7 Cannon Lake.

- `icelake-client`: CPU Intel Core i7 Ice Lake Client.

- `icelake-server`: CPU Intel Core i7 Ice Lake Server.

- `cascadelake`: CPU Intel Core i7 Cascadelake.

- `tigerlake`: CPU Intel Core i7 Tigerlake.

- `cooperlake`: CPU Intel Core i7 Cooperlake.

- `sapphirerapids`: CPU Intel Core i7 sapphirerapids.

- `alderlake`: CPU Intel Core i7 Alderlake.

- `rocketlake`: CPU Intel Core i7 Rocketlake.

- `graniterapids`: CPU Intel Core i7 graniterapids.

- `graniterapids-d`: CPU Intel Core i7 graniterapids D.

- `arrowlake`: CPU Intel Core i7 Arrow Lake.

- `arrowlake-s`: CPU Intel Core i7 Arrow Lake S.

- `pantherlake`: CPU Intel Core i7 Panther Lake.

- `diamondrapids`: CPU Intel Core i7 Diamond Rapids.

- `novalake`: CPU Intel Core i7 Nova Lake.

- `bonnell`: CPU Intel Atom Bonnell.

- `silvermont`: CPU Intel Atom Silvermont.

- `goldmont`: CPU Intel Atom Goldmont.

- `goldmont-plus`: CPU Intel Atom Goldmont Plus.

- `tremont`: CPU Intel Atom Tremont.

- `sierraforest`: CPU Intel Atom Sierra Forest.

- `grandridge`: CPU Intel Atom Grand Ridge.

- `clearwaterforest`: CPU Intel Atom Clearwater Forest.

- `lujiazui`: CPU ZHAOXIN lujiazui.

- `yongfeng`: CPU ZHAOXIN yongfeng.

- `shijidadao`: CPU ZHAOXIN shijidadao.

- `amdfam10h`: CPU AMD Family 10h.

- `barcelona`: CPU AMD Family 10h Barcelona.

- `shanghai`: CPU AMD Family 10h Shanghai.

- `istanbul`: CPU AMD Family 10h Istanbul.

- `btver1`: CPU AMD Family 14h.

- `amdfam15h`: CPU AMD Family 15h.

- `bdver1`: CPU AMD Family 15h Bulldozer, versión 1.

- `bdver2`: CPU AMD Family 15h Bulldozer, versión 2.

- `bdver3`: CPU AMD Family 15h Bulldozer, versión 3.

- `bdver4`: CPU AMD Family 15h Bulldozer, versión 4.

- `btver2`: CPU AMD Family 16h.

- `amdfam17h`: CPU AMD Family 17h.

- `znver1`: CPU AMD Family 17h Zen, versión 1.

- `znver2`: CPU AMD Family 17h Zen, versión 2.

- `amdfam19h`: CPU AMD Family 19h.

- `znver3`: CPU AMD Family 19h Zen, versión 3.

- `znver4`: CPU AMD Family 19h Zen, versión 4.

- `amdfam1ah`: CPU AMD Family 1ah.

- `znver5`: CPU AMD Family 1ah Zen, versión 5.

- `znver6`: CPU AMD Family 1ah Zen, versión 6.

Por ejemplo:

```c
if (__builtin_cpu_is ("corei7"))
  {
     do_corei7 (); // Core i7 specific implementation.
  }
else
  {
     do_generic (); // Generic implementation.
  }
```

`int __builtin_cpu_supports (const char *feature)`

Devuelve un entero positivo si la CPU en tiempo de ejecución admite `feature` y `0` si no la admite. Se pueden detectar las siguientes capacidades:

- `cmov`: Instrucción `CMOV`.

- `mmx`: Instrucciones `MMX`.

- `popcnt`: Instrucción `POPCNT`.

- `sse`: Instrucciones `SSE`.

- `sse2`: Instrucciones `SSE2`.

- `sse3`: Instrucciones `SSE3`.

- `ssse3`: Instrucciones `SSSE3`.

- `sse4.1`: Instrucciones `SSE4.1`.

- `sse4.2`: Instrucciones `SSE4.2`.

- `avx`: Instrucciones `AVX`.

- `avx2`: Instrucciones `AVX2`.

- `sse4a`: Instrucciones `SSE4A`.

- `fma4`: Instrucciones `FMA4`.

- `xop`: Instrucciones `XOP`.

- `fma`: Instrucciones `FMA`.

- `avx512f`: Instrucciones `AVX512F`.

- `bmi`: Instrucciones `BMI`.

- `bmi2`: Instrucciones `BMI2`.

- `aes`: Instrucciones `AES`.

- `pclmul`: Instrucciones `PCLMUL`.

- `avx512vl`: Instrucciones `AVX512VL`.

- `avx512bw`: Instrucciones `AVX512BW`.

- `avx512dq`: Instrucciones `AVX512DQ`.

- `avx512cd`: Instrucciones `AVX512CD`.

- `avx512vbmi`: Instrucciones `AVX512VBMI`.

- `avx512ifma`: Instrucciones `AVX512IFMA`.

- `avx512vpopcntdq`: Instrucciones `AVX512VPOPCNTDQ`.

- `avx512vbmi2`: Instrucciones `AVX512VBMI2`.

- `gfni`: Instrucciones `GFNI`.

- `vpclmulqdq`: Instrucciones `VPCLMULQDQ`.

- `avx512vnni`: Instrucciones `AVX512VNNI`.

- `avx512bitalg`: Instrucciones `AVX512BITALG`.

- `x86-64`: Nivel base de la microarquitectura x86-64, según la psABI de x86-64.

- `x86-64-v2`: Nivel de microarquitectura x86-64-v2.

- `x86-64-v3`: Nivel de microarquitectura x86-64-v3.

- `x86-64-v4`: Nivel de microarquitectura x86-64-v4.

Por ejemplo:

```c
if (__builtin_cpu_supports ("popcnt"))
  {
     asm("popcnt %1,%0" : "=r"(count) : "rm"(n) : "cc");
  }
else
  {
     count = generic_countbits (n); //generic implementation.
  }
```

Las siguientes funciones integradas están disponibles con `-mmmx`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v8qi __builtin_ia32_paddb (v8qi, v8qi);
v4hi __builtin_ia32_paddw (v4hi, v4hi);
v2si __builtin_ia32_paddd (v2si, v2si);
v8qi __builtin_ia32_psubb (v8qi, v8qi);
v4hi __builtin_ia32_psubw (v4hi, v4hi);
v2si __builtin_ia32_psubd (v2si, v2si);
v8qi __builtin_ia32_paddsb (v8qi, v8qi);
v4hi __builtin_ia32_paddsw (v4hi, v4hi);
v8qi __builtin_ia32_psubsb (v8qi, v8qi);
v4hi __builtin_ia32_psubsw (v4hi, v4hi);
v8qi __builtin_ia32_paddusb (v8qi, v8qi);
v4hi __builtin_ia32_paddusw (v4hi, v4hi);
v8qi __builtin_ia32_psubusb (v8qi, v8qi);
v4hi __builtin_ia32_psubusw (v4hi, v4hi);
v4hi __builtin_ia32_pmullw (v4hi, v4hi);
v4hi __builtin_ia32_pmulhw (v4hi, v4hi);
di __builtin_ia32_pand (di, di);
di __builtin_ia32_pandn (di,di);
di __builtin_ia32_por (di, di);
di __builtin_ia32_pxor (di, di);
v8qi __builtin_ia32_pcmpeqb (v8qi, v8qi);
v4hi __builtin_ia32_pcmpeqw (v4hi, v4hi);
v2si __builtin_ia32_pcmpeqd (v2si, v2si);
v8qi __builtin_ia32_pcmpgtb (v8qi, v8qi);
v4hi __builtin_ia32_pcmpgtw (v4hi, v4hi);
v2si __builtin_ia32_pcmpgtd (v2si, v2si);
v8qi __builtin_ia32_punpckhbw (v8qi, v8qi);
v4hi __builtin_ia32_punpckhwd (v4hi, v4hi);
v2si __builtin_ia32_punpckhdq (v2si, v2si);
v8qi __builtin_ia32_punpcklbw (v8qi, v8qi);
v4hi __builtin_ia32_punpcklwd (v4hi, v4hi);
v2si __builtin_ia32_punpckldq (v2si, v2si);
v8qi __builtin_ia32_packsswb (v4hi, v4hi);
v4hi __builtin_ia32_packssdw (v2si, v2si);
v8qi __builtin_ia32_packuswb (v4hi, v4hi);

v4hi __builtin_ia32_psllw (v4hi, v4hi);
v2si __builtin_ia32_pslld (v2si, v2si);
v1di __builtin_ia32_psllq (v1di, v1di);
v4hi __builtin_ia32_psrlw (v4hi, v4hi);
v2si __builtin_ia32_psrld (v2si, v2si);
v1di __builtin_ia32_psrlq (v1di, v1di);
v4hi __builtin_ia32_psraw (v4hi, v4hi);
v2si __builtin_ia32_psrad (v2si, v2si);
v4hi __builtin_ia32_psllwi (v4hi, int);
v2si __builtin_ia32_pslldi (v2si, int);
v1di __builtin_ia32_psllqi (v1di, int);
v4hi __builtin_ia32_psrlwi (v4hi, int);
v2si __builtin_ia32_psrldi (v2si, int);
v1di __builtin_ia32_psrlqi (v1di, int);
v4hi __builtin_ia32_psrawi (v4hi, int);
v2si __builtin_ia32_psradi (v2si, int);
```

Las siguientes funciones integradas están disponibles con `-msse` o `-m3dnowa`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v4hi __builtin_ia32_pmulhuw (v4hi, v4hi);
v8qi __builtin_ia32_pavgb (v8qi, v8qi);
v4hi __builtin_ia32_pavgw (v4hi, v4hi);
v1di __builtin_ia32_psadbw (v8qi, v8qi);
v8qi __builtin_ia32_pmaxub (v8qi, v8qi);
v4hi __builtin_ia32_pmaxsw (v4hi, v4hi);
v8qi __builtin_ia32_pminub (v8qi, v8qi);
v4hi __builtin_ia32_pminsw (v4hi, v4hi);
int __builtin_ia32_pmovmskb (v8qi);
void __builtin_ia32_maskmovq (v8qi, v8qi, char *);
void __builtin_ia32_movntq (di *, di);
void __builtin_ia32_sfence (void);
```

Las siguientes funciones integradas están disponibles con `-msse`. Todas generan la instrucción de máquina que figura en su nombre.

<!-- Bloque 0332, extend.texi 29244–29487 -->

<a id="bloque-0332"></a>

```c
int __builtin_ia32_comieq (v4sf, v4sf);
int __builtin_ia32_comineq (v4sf, v4sf);
int __builtin_ia32_comilt (v4sf, v4sf);
int __builtin_ia32_comile (v4sf, v4sf);
int __builtin_ia32_comigt (v4sf, v4sf);
int __builtin_ia32_comige (v4sf, v4sf);
int __builtin_ia32_ucomieq (v4sf, v4sf);
int __builtin_ia32_ucomineq (v4sf, v4sf);
int __builtin_ia32_ucomilt (v4sf, v4sf);
int __builtin_ia32_ucomile (v4sf, v4sf);
int __builtin_ia32_ucomigt (v4sf, v4sf);
int __builtin_ia32_ucomige (v4sf, v4sf);
v4sf __builtin_ia32_addps (v4sf, v4sf);
v4sf __builtin_ia32_subps (v4sf, v4sf);
v4sf __builtin_ia32_mulps (v4sf, v4sf);
v4sf __builtin_ia32_divps (v4sf, v4sf);
v4sf __builtin_ia32_addss (v4sf, v4sf);
v4sf __builtin_ia32_subss (v4sf, v4sf);
v4sf __builtin_ia32_mulss (v4sf, v4sf);
v4sf __builtin_ia32_divss (v4sf, v4sf);
v4sf __builtin_ia32_cmpeqps (v4sf, v4sf);
v4sf __builtin_ia32_cmpltps (v4sf, v4sf);
v4sf __builtin_ia32_cmpleps (v4sf, v4sf);
v4sf __builtin_ia32_cmpgtps (v4sf, v4sf);
v4sf __builtin_ia32_cmpgeps (v4sf, v4sf);
v4sf __builtin_ia32_cmpunordps (v4sf, v4sf);
v4sf __builtin_ia32_cmpneqps (v4sf, v4sf);
v4sf __builtin_ia32_cmpnltps (v4sf, v4sf);
v4sf __builtin_ia32_cmpnleps (v4sf, v4sf);
v4sf __builtin_ia32_cmpngtps (v4sf, v4sf);
v4sf __builtin_ia32_cmpngeps (v4sf, v4sf);
v4sf __builtin_ia32_cmpordps (v4sf, v4sf);
v4sf __builtin_ia32_cmpeqss (v4sf, v4sf);
v4sf __builtin_ia32_cmpltss (v4sf, v4sf);
v4sf __builtin_ia32_cmpless (v4sf, v4sf);
v4sf __builtin_ia32_cmpunordss (v4sf, v4sf);
v4sf __builtin_ia32_cmpneqss (v4sf, v4sf);
v4sf __builtin_ia32_cmpnltss (v4sf, v4sf);
v4sf __builtin_ia32_cmpnless (v4sf, v4sf);
v4sf __builtin_ia32_cmpordss (v4sf, v4sf);
v4sf __builtin_ia32_maxps (v4sf, v4sf);
v4sf __builtin_ia32_maxss (v4sf, v4sf);
v4sf __builtin_ia32_minps (v4sf, v4sf);
v4sf __builtin_ia32_minss (v4sf, v4sf);
v4sf __builtin_ia32_andps (v4sf, v4sf);
v4sf __builtin_ia32_andnps (v4sf, v4sf);
v4sf __builtin_ia32_orps (v4sf, v4sf);
v4sf __builtin_ia32_xorps (v4sf, v4sf);
v4sf __builtin_ia32_movss (v4sf, v4sf);
v4sf __builtin_ia32_movhlps (v4sf, v4sf);
v4sf __builtin_ia32_movlhps (v4sf, v4sf);
v4sf __builtin_ia32_unpckhps (v4sf, v4sf);
v4sf __builtin_ia32_unpcklps (v4sf, v4sf);
v4sf __builtin_ia32_cvtpi2ps (v4sf, v2si);
v4sf __builtin_ia32_cvtsi2ss (v4sf, int);
v2si __builtin_ia32_cvtps2pi (v4sf);
int __builtin_ia32_cvtss2si (v4sf);
v2si __builtin_ia32_cvttps2pi (v4sf);
int __builtin_ia32_cvttss2si (v4sf);
v4sf __builtin_ia32_rcpps (v4sf);
v4sf __builtin_ia32_rsqrtps (v4sf);
v4sf __builtin_ia32_sqrtps (v4sf);
v4sf __builtin_ia32_rcpss (v4sf);
v4sf __builtin_ia32_rsqrtss (v4sf);
v4sf __builtin_ia32_sqrtss (v4sf);
v4sf __builtin_ia32_shufps (v4sf, v4sf, int);
void __builtin_ia32_movntps (float *, v4sf);
int __builtin_ia32_movmskps (v4sf);
```

Las siguientes funciones integradas están disponibles con `-msse`.

`v4sf __builtin_ia32_loadups (float *)`

Genera la instrucción `movups` para cargar desde memoria.

`void __builtin_ia32_storeups (float *, v4sf)`

Genera la instrucción `movups` para escribir en memoria.

`v4sf __builtin_ia32_loadss (float *)`

Genera la instrucción `movss` para cargar desde memoria.

`v4sf __builtin_ia32_loadhps (v4sf, const v2sf *)`

Genera la instrucción `movhps` para cargar desde memoria.

`v4sf __builtin_ia32_loadlps (v4sf, const v2sf *)`

Genera la instrucción `movlps` para cargar desde memoria.

`void __builtin_ia32_storehps (v2sf *, v4sf)`

Genera la instrucción `movhps` para escribir en memoria.

`void __builtin_ia32_storelps (v2sf *, v4sf)`

Genera la instrucción `movlps` para escribir en memoria.

Las siguientes funciones integradas están disponibles con `-msse2`. Todas generan la instrucción de máquina que figura en su nombre.

```c
int __builtin_ia32_comisdeq (v2df, v2df);
int __builtin_ia32_comisdlt (v2df, v2df);
int __builtin_ia32_comisdle (v2df, v2df);
int __builtin_ia32_comisdgt (v2df, v2df);
int __builtin_ia32_comisdge (v2df, v2df);
int __builtin_ia32_comisdneq (v2df, v2df);
int __builtin_ia32_ucomisdeq (v2df, v2df);
int __builtin_ia32_ucomisdlt (v2df, v2df);
int __builtin_ia32_ucomisdle (v2df, v2df);
int __builtin_ia32_ucomisdgt (v2df, v2df);
int __builtin_ia32_ucomisdge (v2df, v2df);
int __builtin_ia32_ucomisdneq (v2df, v2df);
v2df __builtin_ia32_cmpeqpd (v2df, v2df);
v2df __builtin_ia32_cmpltpd (v2df, v2df);
v2df __builtin_ia32_cmplepd (v2df, v2df);
v2df __builtin_ia32_cmpgtpd (v2df, v2df);
v2df __builtin_ia32_cmpgepd (v2df, v2df);
v2df __builtin_ia32_cmpunordpd (v2df, v2df);
v2df __builtin_ia32_cmpneqpd (v2df, v2df);
v2df __builtin_ia32_cmpnltpd (v2df, v2df);
v2df __builtin_ia32_cmpnlepd (v2df, v2df);
v2df __builtin_ia32_cmpngtpd (v2df, v2df);
v2df __builtin_ia32_cmpngepd (v2df, v2df);
v2df __builtin_ia32_cmpordpd (v2df, v2df);
v2df __builtin_ia32_cmpeqsd (v2df, v2df);
v2df __builtin_ia32_cmpltsd (v2df, v2df);
v2df __builtin_ia32_cmplesd (v2df, v2df);
v2df __builtin_ia32_cmpunordsd (v2df, v2df);
v2df __builtin_ia32_cmpneqsd (v2df, v2df);
v2df __builtin_ia32_cmpnltsd (v2df, v2df);
v2df __builtin_ia32_cmpnlesd (v2df, v2df);
v2df __builtin_ia32_cmpordsd (v2df, v2df);
v2di __builtin_ia32_paddq (v2di, v2di);
v2di __builtin_ia32_psubq (v2di, v2di);
v2df __builtin_ia32_addpd (v2df, v2df);
v2df __builtin_ia32_subpd (v2df, v2df);
v2df __builtin_ia32_mulpd (v2df, v2df);
v2df __builtin_ia32_divpd (v2df, v2df);
v2df __builtin_ia32_addsd (v2df, v2df);
v2df __builtin_ia32_subsd (v2df, v2df);
v2df __builtin_ia32_mulsd (v2df, v2df);
v2df __builtin_ia32_divsd (v2df, v2df);
v2df __builtin_ia32_minpd (v2df, v2df);
v2df __builtin_ia32_maxpd (v2df, v2df);
v2df __builtin_ia32_minsd (v2df, v2df);
v2df __builtin_ia32_maxsd (v2df, v2df);
v2df __builtin_ia32_andpd (v2df, v2df);
v2df __builtin_ia32_andnpd (v2df, v2df);
v2df __builtin_ia32_orpd (v2df, v2df);
v2df __builtin_ia32_xorpd (v2df, v2df);
v2df __builtin_ia32_movsd (v2df, v2df);
v2df __builtin_ia32_unpckhpd (v2df, v2df);
v2df __builtin_ia32_unpcklpd (v2df, v2df);
v16qi __builtin_ia32_paddb128 (v16qi, v16qi);
v8hi __builtin_ia32_paddw128 (v8hi, v8hi);
v4si __builtin_ia32_paddd128 (v4si, v4si);
v2di __builtin_ia32_paddq128 (v2di, v2di);
v16qi __builtin_ia32_psubb128 (v16qi, v16qi);
v8hi __builtin_ia32_psubw128 (v8hi, v8hi);
v4si __builtin_ia32_psubd128 (v4si, v4si);
v2di __builtin_ia32_psubq128 (v2di, v2di);
v8hi __builtin_ia32_pmullw128 (v8hi, v8hi);
v8hi __builtin_ia32_pmulhw128 (v8hi, v8hi);
v2di __builtin_ia32_pand128 (v2di, v2di);
v2di __builtin_ia32_pandn128 (v2di, v2di);
v2di __builtin_ia32_por128 (v2di, v2di);
v2di __builtin_ia32_pxor128 (v2di, v2di);
v16qi __builtin_ia32_pavgb128 (v16qi, v16qi);
v8hi __builtin_ia32_pavgw128 (v8hi, v8hi);
v16qi __builtin_ia32_pcmpeqb128 (v16qi, v16qi);
v8hi __builtin_ia32_pcmpeqw128 (v8hi, v8hi);
v4si __builtin_ia32_pcmpeqd128 (v4si, v4si);
v16qi __builtin_ia32_pcmpgtb128 (v16qi, v16qi);
v8hi __builtin_ia32_pcmpgtw128 (v8hi, v8hi);
v4si __builtin_ia32_pcmpgtd128 (v4si, v4si);
v16qi __builtin_ia32_pmaxub128 (v16qi, v16qi);
v8hi __builtin_ia32_pmaxsw128 (v8hi, v8hi);
v16qi __builtin_ia32_pminub128 (v16qi, v16qi);
v8hi __builtin_ia32_pminsw128 (v8hi, v8hi);
v16qi __builtin_ia32_punpckhbw128 (v16qi, v16qi);
v8hi __builtin_ia32_punpckhwd128 (v8hi, v8hi);
v4si __builtin_ia32_punpckhdq128 (v4si, v4si);
v2di __builtin_ia32_punpckhqdq128 (v2di, v2di);
v16qi __builtin_ia32_punpcklbw128 (v16qi, v16qi);
v8hi __builtin_ia32_punpcklwd128 (v8hi, v8hi);
v4si __builtin_ia32_punpckldq128 (v4si, v4si);
v2di __builtin_ia32_punpcklqdq128 (v2di, v2di);
v16qi __builtin_ia32_packsswb128 (v8hi, v8hi);
v8hi __builtin_ia32_packssdw128 (v4si, v4si);
v16qi __builtin_ia32_packuswb128 (v8hi, v8hi);
v8hi __builtin_ia32_pmulhuw128 (v8hi, v8hi);
void __builtin_ia32_maskmovdqu (v16qi, v16qi);
v2df __builtin_ia32_loadupd (double *);
void __builtin_ia32_storeupd (double *, v2df);
v2df __builtin_ia32_loadhpd (v2df, double const *);
v2df __builtin_ia32_loadlpd (v2df, double const *);
int __builtin_ia32_movmskpd (v2df);
int __builtin_ia32_pmovmskb128 (v16qi);
void __builtin_ia32_movnti (int *, int);
void __builtin_ia32_movnti64 (long long int *, long long int);
void __builtin_ia32_movntpd (double *, v2df);
void __builtin_ia32_movntdq (v2df *, v2df);
v4si __builtin_ia32_pshufd (v4si, int);
v8hi __builtin_ia32_pshuflw (v8hi, int);
v8hi __builtin_ia32_pshufhw (v8hi, int);
v2di __builtin_ia32_psadbw128 (v16qi, v16qi);
v2df __builtin_ia32_sqrtpd (v2df);
v2df __builtin_ia32_sqrtsd (v2df);
v2df __builtin_ia32_shufpd (v2df, v2df, int);
v2df __builtin_ia32_cvtdq2pd (v4si);
v4sf __builtin_ia32_cvtdq2ps (v4si);
v4si __builtin_ia32_cvtpd2dq (v2df);
v2si __builtin_ia32_cvtpd2pi (v2df);
v4sf __builtin_ia32_cvtpd2ps (v2df);
v4si __builtin_ia32_cvttpd2dq (v2df);
v2si __builtin_ia32_cvttpd2pi (v2df);
v2df __builtin_ia32_cvtpi2pd (v2si);
int __builtin_ia32_cvtsd2si (v2df);
int __builtin_ia32_cvttsd2si (v2df);
long long __builtin_ia32_cvtsd2si64 (v2df);
long long __builtin_ia32_cvttsd2si64 (v2df);
v4si __builtin_ia32_cvtps2dq (v4sf);
v2df __builtin_ia32_cvtps2pd (v4sf);
v4si __builtin_ia32_cvttps2dq (v4sf);
v2df __builtin_ia32_cvtsi2sd (v2df, int);
v2df __builtin_ia32_cvtsi642sd (v2df, long long);
v4sf __builtin_ia32_cvtsd2ss (v4sf, v2df);
v2df __builtin_ia32_cvtss2sd (v2df, v4sf);
void __builtin_ia32_clflush (const void *);
void __builtin_ia32_lfence (void);
void __builtin_ia32_mfence (void);
v16qi __builtin_ia32_loaddqu (const char *);
void __builtin_ia32_storedqu (char *, v16qi);
v1di __builtin_ia32_pmuludq (v2si, v2si);
v2di __builtin_ia32_pmuludq128 (v4si, v4si);
v8hi __builtin_ia32_psllw128 (v8hi, v8hi);
v4si __builtin_ia32_pslld128 (v4si, v4si);
v2di __builtin_ia32_psllq128 (v2di, v2di);
v8hi __builtin_ia32_psrlw128 (v8hi, v8hi);
```

<!-- Bloque 0333, extend.texi 29488–29715 -->

<a id="bloque-0333"></a>

```c
v4si __builtin_ia32_psrld128 (v4si, v4si);
v2di __builtin_ia32_psrlq128 (v2di, v2di);
v8hi __builtin_ia32_psraw128 (v8hi, v8hi);
v4si __builtin_ia32_psrad128 (v4si, v4si);
v2di __builtin_ia32_pslldqi128 (v2di, int);
v8hi __builtin_ia32_psllwi128 (v8hi, int);
v4si __builtin_ia32_pslldi128 (v4si, int);
v2di __builtin_ia32_psllqi128 (v2di, int);
v2di __builtin_ia32_psrldqi128 (v2di, int);
v8hi __builtin_ia32_psrlwi128 (v8hi, int);
v4si __builtin_ia32_psrldi128 (v4si, int);
v2di __builtin_ia32_psrlqi128 (v2di, int);
v8hi __builtin_ia32_psrawi128 (v8hi, int);
v4si __builtin_ia32_psradi128 (v4si, int);
v4si __builtin_ia32_pmaddwd128 (v8hi, v8hi);
v2di __builtin_ia32_movq128 (v2di);
```

Las siguientes funciones integradas están disponibles con `-msse3`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v2df __builtin_ia32_addsubpd (v2df, v2df);
v4sf __builtin_ia32_addsubps (v4sf, v4sf);
v2df __builtin_ia32_haddpd (v2df, v2df);
v4sf __builtin_ia32_haddps (v4sf, v4sf);
v2df __builtin_ia32_hsubpd (v2df, v2df);
v4sf __builtin_ia32_hsubps (v4sf, v4sf);
v16qi __builtin_ia32_lddqu (char const *);
void __builtin_ia32_monitor (void *, unsigned int, unsigned int);
v4sf __builtin_ia32_movshdup (v4sf);
v4sf __builtin_ia32_movsldup (v4sf);
void __builtin_ia32_mwait (unsigned int, unsigned int);
```

Las siguientes funciones integradas están disponibles con `-mssse3`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v2si __builtin_ia32_phaddd (v2si, v2si);
v4hi __builtin_ia32_phaddw (v4hi, v4hi);
v4hi __builtin_ia32_phaddsw (v4hi, v4hi);
v2si __builtin_ia32_phsubd (v2si, v2si);
v4hi __builtin_ia32_phsubw (v4hi, v4hi);
v4hi __builtin_ia32_phsubsw (v4hi, v4hi);
v4hi __builtin_ia32_pmaddubsw (v8qi, v8qi);
v4hi __builtin_ia32_pmulhrsw (v4hi, v4hi);
v8qi __builtin_ia32_pshufb (v8qi, v8qi);
v8qi __builtin_ia32_psignb (v8qi, v8qi);
v2si __builtin_ia32_psignd (v2si, v2si);
v4hi __builtin_ia32_psignw (v4hi, v4hi);
v1di __builtin_ia32_palignr (v1di, v1di, int);
v8qi __builtin_ia32_pabsb (v8qi);
v2si __builtin_ia32_pabsd (v2si);
v4hi __builtin_ia32_pabsw (v4hi);
```

Las siguientes funciones integradas están disponibles con `-mssse3`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v4si __builtin_ia32_phaddd128 (v4si, v4si);
v8hi __builtin_ia32_phaddw128 (v8hi, v8hi);
v8hi __builtin_ia32_phaddsw128 (v8hi, v8hi);
v4si __builtin_ia32_phsubd128 (v4si, v4si);
v8hi __builtin_ia32_phsubw128 (v8hi, v8hi);
v8hi __builtin_ia32_phsubsw128 (v8hi, v8hi);
v8hi __builtin_ia32_pmaddubsw128 (v16qi, v16qi);
v8hi __builtin_ia32_pmulhrsw128 (v8hi, v8hi);
v16qi __builtin_ia32_pshufb128 (v16qi, v16qi);
v16qi __builtin_ia32_psignb128 (v16qi, v16qi);
v4si __builtin_ia32_psignd128 (v4si, v4si);
v8hi __builtin_ia32_psignw128 (v8hi, v8hi);
v2di __builtin_ia32_palignr128 (v2di, v2di, int);
v16qi __builtin_ia32_pabsb128 (v16qi);
v4si __builtin_ia32_pabsd128 (v4si);
v8hi __builtin_ia32_pabsw128 (v8hi);
```

Las siguientes funciones integradas están disponibles con `-msse4.1`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v2df __builtin_ia32_blendpd (v2df, v2df, const int);
v4sf __builtin_ia32_blendps (v4sf, v4sf, const int);
v2df __builtin_ia32_blendvpd (v2df, v2df, v2df);
v4sf __builtin_ia32_blendvps (v4sf, v4sf, v4sf);
v2df __builtin_ia32_dppd (v2df, v2df, const int);
v4sf __builtin_ia32_dpps (v4sf, v4sf, const int);
v4sf __builtin_ia32_insertps128 (v4sf, v4sf, const int);
v2di __builtin_ia32_movntdqa (v2di *);
v16qi __builtin_ia32_mpsadbw128 (v16qi, v16qi, const int);
v8hi __builtin_ia32_packusdw128 (v4si, v4si);
v16qi __builtin_ia32_pblendvb128 (v16qi, v16qi, v16qi);
v8hi __builtin_ia32_pblendw128 (v8hi, v8hi, const int);
v2di __builtin_ia32_pcmpeqq (v2di, v2di);
v8hi __builtin_ia32_phminposuw128 (v8hi);
v16qi __builtin_ia32_pmaxsb128 (v16qi, v16qi);
v4si __builtin_ia32_pmaxsd128 (v4si, v4si);
v4si __builtin_ia32_pmaxud128 (v4si, v4si);
v8hi __builtin_ia32_pmaxuw128 (v8hi, v8hi);
v16qi __builtin_ia32_pminsb128 (v16qi, v16qi);
v4si __builtin_ia32_pminsd128 (v4si, v4si);
v4si __builtin_ia32_pminud128 (v4si, v4si);
v8hi __builtin_ia32_pminuw128 (v8hi, v8hi);
v4si __builtin_ia32_pmovsxbd128 (v16qi);
v2di __builtin_ia32_pmovsxbq128 (v16qi);
v8hi __builtin_ia32_pmovsxbw128 (v16qi);
v2di __builtin_ia32_pmovsxdq128 (v4si);
v4si __builtin_ia32_pmovsxwd128 (v8hi);
v2di __builtin_ia32_pmovsxwq128 (v8hi);
v4si __builtin_ia32_pmovzxbd128 (v16qi);
v2di __builtin_ia32_pmovzxbq128 (v16qi);
v8hi __builtin_ia32_pmovzxbw128 (v16qi);
v2di __builtin_ia32_pmovzxdq128 (v4si);
v4si __builtin_ia32_pmovzxwd128 (v8hi);
v2di __builtin_ia32_pmovzxwq128 (v8hi);
v2di __builtin_ia32_pmuldq128 (v4si, v4si);
v4si __builtin_ia32_pmulld128 (v4si, v4si);
int __builtin_ia32_ptestc128 (v2di, v2di);
int __builtin_ia32_ptestnzc128 (v2di, v2di);
int __builtin_ia32_ptestz128 (v2di, v2di);
v2df __builtin_ia32_roundpd (v2df, const int);
v4sf __builtin_ia32_roundps (v4sf, const int);
v2df __builtin_ia32_roundsd (v2df, v2df, const int);
v4sf __builtin_ia32_roundss (v4sf, v4sf, const int);
```

Las siguientes funciones integradas están disponibles con `-msse4.1`.

`v4sf __builtin_ia32_vec_set_v4sf (v4sf, float, const int)`

Genera la instrucción `insertps`.

`int __builtin_ia32_vec_ext_v16qi (v16qi, const int)`

Genera la instrucción `pextrb`.

`v16qi __builtin_ia32_vec_set_v16qi (v16qi, int, const int)`

Genera la instrucción `pinsrb`.

`v4si __builtin_ia32_vec_set_v4si (v4si, int, const int)`

Genera la instrucción `pinsrd`.

`v2di __builtin_ia32_vec_set_v2di (v2di, long long, const int)`

Genera la instrucción `pinsrq` en modo de 64 bits.

Con `-msse4.1` las siguientes funciones integradas pasan a generar nuevas instrucciones SSE4.1.

`float __builtin_ia32_vec_ext_v4sf (v4sf, const int)`

Genera la instrucción `extractps`.

`int __builtin_ia32_vec_ext_v4si (v4si, const int)`

Genera la instrucción `pextrd`.

`long long __builtin_ia32_vec_ext_v2di (v2di, const int)`

Genera la instrucción `pextrq` en modo de 64 bits.

Las siguientes funciones integradas están disponibles con `-msse4.2`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v16qi __builtin_ia32_pcmpestrm128 (v16qi, int, v16qi, int, const int);
int __builtin_ia32_pcmpestri128 (v16qi, int, v16qi, int, const int);
int __builtin_ia32_pcmpestria128 (v16qi, int, v16qi, int, const int);
int __builtin_ia32_pcmpestric128 (v16qi, int, v16qi, int, const int);
int __builtin_ia32_pcmpestrio128 (v16qi, int, v16qi, int, const int);
int __builtin_ia32_pcmpestris128 (v16qi, int, v16qi, int, const int);
int __builtin_ia32_pcmpestriz128 (v16qi, int, v16qi, int, const int);
v16qi __builtin_ia32_pcmpistrm128 (v16qi, v16qi, const int);
int __builtin_ia32_pcmpistri128 (v16qi, v16qi, const int);
int __builtin_ia32_pcmpistria128 (v16qi, v16qi, const int);
int __builtin_ia32_pcmpistric128 (v16qi, v16qi, const int);
int __builtin_ia32_pcmpistrio128 (v16qi, v16qi, const int);
int __builtin_ia32_pcmpistris128 (v16qi, v16qi, const int);
int __builtin_ia32_pcmpistriz128 (v16qi, v16qi, const int);
v2di __builtin_ia32_pcmpgtq (v2di, v2di);
```

Las siguientes funciones integradas están disponibles con `-msse4.2`.

`unsigned int __builtin_ia32_crc32qi (unsigned int, unsigned char)`

Genera la instrucción `crc32b`.

`unsigned int __builtin_ia32_crc32hi (unsigned int, unsigned short)`

Genera la instrucción `crc32w`.

`unsigned int __builtin_ia32_crc32si (unsigned int, unsigned int)`

Genera la instrucción `crc32l`.

`unsigned long long __builtin_ia32_crc32di (unsigned long long, unsigned long long)`

Genera la instrucción `crc32q`.

Con `-msse4.2` las siguientes funciones integradas pasan a generar nuevas instrucciones SSE4.2.

`int __builtin_popcount (unsigned int)`

Genera la instrucción `popcntl`.

`int __builtin_popcountl (unsigned long)`

Genera la instrucción `popcntl` o `popcntq`, según el tamaño de `unsigned long`.

`int __builtin_popcountll (unsigned long long)`

Genera la instrucción `popcntq`.

Las siguientes funciones integradas están disponibles con `-mavx`. Todas generan la instrucción de máquina que figura en su nombre.

<!-- Bloque 0334, extend.texi 29716–29850 -->

<a id="bloque-0334"></a>

```c
v4df __builtin_ia32_addpd256 (v4df,v4df);
v8sf __builtin_ia32_addps256 (v8sf,v8sf);
v4df __builtin_ia32_addsubpd256 (v4df,v4df);
v8sf __builtin_ia32_addsubps256 (v8sf,v8sf);
v4df __builtin_ia32_andnpd256 (v4df,v4df);
v8sf __builtin_ia32_andnps256 (v8sf,v8sf);
v4df __builtin_ia32_andpd256 (v4df,v4df);
v8sf __builtin_ia32_andps256 (v8sf,v8sf);
v4df __builtin_ia32_blendpd256 (v4df,v4df,int);
v8sf __builtin_ia32_blendps256 (v8sf,v8sf,int);
v4df __builtin_ia32_blendvpd256 (v4df,v4df,v4df);
v8sf __builtin_ia32_blendvps256 (v8sf,v8sf,v8sf);
v2df __builtin_ia32_cmppd (v2df,v2df,int);
v4df __builtin_ia32_cmppd256 (v4df,v4df,int);
v4sf __builtin_ia32_cmpps (v4sf,v4sf,int);
v8sf __builtin_ia32_cmpps256 (v8sf,v8sf,int);
v2df __builtin_ia32_cmpsd (v2df,v2df,int);
v4sf __builtin_ia32_cmpss (v4sf,v4sf,int);
v4df __builtin_ia32_cvtdq2pd256 (v4si);
v8sf __builtin_ia32_cvtdq2ps256 (v8si);
v4si __builtin_ia32_cvtpd2dq256 (v4df);
v4sf __builtin_ia32_cvtpd2ps256 (v4df);
v8si __builtin_ia32_cvtps2dq256 (v8sf);
v4df __builtin_ia32_cvtps2pd256 (v4sf);
v4si __builtin_ia32_cvttpd2dq256 (v4df);
v8si __builtin_ia32_cvttps2dq256 (v8sf);
v4df __builtin_ia32_divpd256 (v4df,v4df);
v8sf __builtin_ia32_divps256 (v8sf,v8sf);
v8sf __builtin_ia32_dpps256 (v8sf,v8sf,int);
v4df __builtin_ia32_haddpd256 (v4df,v4df);
v8sf __builtin_ia32_haddps256 (v8sf,v8sf);
v4df __builtin_ia32_hsubpd256 (v4df,v4df);
v8sf __builtin_ia32_hsubps256 (v8sf,v8sf);
v32qi __builtin_ia32_lddqu256 (pcchar);
v32qi __builtin_ia32_loaddqu256 (pcchar);
v4df __builtin_ia32_loadupd256 (pcdouble);
v8sf __builtin_ia32_loadups256 (pcfloat);
v2df __builtin_ia32_maskloadpd (pcv2df,v2df);
v4df __builtin_ia32_maskloadpd256 (pcv4df,v4df);
v4sf __builtin_ia32_maskloadps (pcv4sf,v4sf);
v8sf __builtin_ia32_maskloadps256 (pcv8sf,v8sf);
void __builtin_ia32_maskstorepd (pv2df,v2df,v2df);
void __builtin_ia32_maskstorepd256 (pv4df,v4df,v4df);
void __builtin_ia32_maskstoreps (pv4sf,v4sf,v4sf);
void __builtin_ia32_maskstoreps256 (pv8sf,v8sf,v8sf);
v4df __builtin_ia32_maxpd256 (v4df,v4df);
v8sf __builtin_ia32_maxps256 (v8sf,v8sf);
v4df __builtin_ia32_minpd256 (v4df,v4df);
v8sf __builtin_ia32_minps256 (v8sf,v8sf);
v4df __builtin_ia32_movddup256 (v4df);
int __builtin_ia32_movmskpd256 (v4df);
int __builtin_ia32_movmskps256 (v8sf);
v8sf __builtin_ia32_movshdup256 (v8sf);
v8sf __builtin_ia32_movsldup256 (v8sf);
v4df __builtin_ia32_mulpd256 (v4df,v4df);
v8sf __builtin_ia32_mulps256 (v8sf,v8sf);
v4df __builtin_ia32_orpd256 (v4df,v4df);
v8sf __builtin_ia32_orps256 (v8sf,v8sf);
v2df __builtin_ia32_pd_pd256 (v4df);
v4df __builtin_ia32_pd256_pd (v2df);
v4sf __builtin_ia32_ps_ps256 (v8sf);
v8sf __builtin_ia32_ps256_ps (v4sf);
int __builtin_ia32_ptestc256 (v4di,v4di,ptest);
int __builtin_ia32_ptestnzc256 (v4di,v4di,ptest);
int __builtin_ia32_ptestz256 (v4di,v4di,ptest);
v8sf __builtin_ia32_rcpps256 (v8sf);
v4df __builtin_ia32_roundpd256 (v4df,int);
v8sf __builtin_ia32_roundps256 (v8sf,int);
v8sf __builtin_ia32_rsqrtps_nr256 (v8sf);
v8sf __builtin_ia32_rsqrtps256 (v8sf);
v4df __builtin_ia32_shufpd256 (v4df,v4df,int);
v8sf __builtin_ia32_shufps256 (v8sf,v8sf,int);
v4si __builtin_ia32_si_si256 (v8si);
v8si __builtin_ia32_si256_si (v4si);
v4df __builtin_ia32_sqrtpd256 (v4df);
v8sf __builtin_ia32_sqrtps_nr256 (v8sf);
v8sf __builtin_ia32_sqrtps256 (v8sf);
void __builtin_ia32_storedqu256 (pchar,v32qi);
void __builtin_ia32_storeupd256 (pdouble,v4df);
void __builtin_ia32_storeups256 (pfloat,v8sf);
v4df __builtin_ia32_subpd256 (v4df,v4df);
v8sf __builtin_ia32_subps256 (v8sf,v8sf);
v4df __builtin_ia32_unpckhpd256 (v4df,v4df);
v8sf __builtin_ia32_unpckhps256 (v8sf,v8sf);
v4df __builtin_ia32_unpcklpd256 (v4df,v4df);
v8sf __builtin_ia32_unpcklps256 (v8sf,v8sf);
v4df __builtin_ia32_vbroadcastf128_pd256 (pcv2df);
v8sf __builtin_ia32_vbroadcastf128_ps256 (pcv4sf);
v4df __builtin_ia32_vbroadcastsd256 (pcdouble);
v4sf __builtin_ia32_vbroadcastss (pcfloat);
v8sf __builtin_ia32_vbroadcastss256 (pcfloat);
v2df __builtin_ia32_vextractf128_pd256 (v4df,int);
v4sf __builtin_ia32_vextractf128_ps256 (v8sf,int);
v4si __builtin_ia32_vextractf128_si256 (v8si,int);
v4df __builtin_ia32_vinsertf128_pd256 (v4df,v2df,int);
v8sf __builtin_ia32_vinsertf128_ps256 (v8sf,v4sf,int);
v8si __builtin_ia32_vinsertf128_si256 (v8si,v4si,int);
v4df __builtin_ia32_vperm2f128_pd256 (v4df,v4df,int);
v8sf __builtin_ia32_vperm2f128_ps256 (v8sf,v8sf,int);
v8si __builtin_ia32_vperm2f128_si256 (v8si,v8si,int);
v2df __builtin_ia32_vpermil2pd (v2df,v2df,v2di,int);
v4df __builtin_ia32_vpermil2pd256 (v4df,v4df,v4di,int);
v4sf __builtin_ia32_vpermil2ps (v4sf,v4sf,v4si,int);
v8sf __builtin_ia32_vpermil2ps256 (v8sf,v8sf,v8si,int);
v2df __builtin_ia32_vpermilpd (v2df,int);
v4df __builtin_ia32_vpermilpd256 (v4df,int);
v4sf __builtin_ia32_vpermilps (v4sf,int);
v8sf __builtin_ia32_vpermilps256 (v8sf,int);
v2df __builtin_ia32_vpermilvarpd (v2df,v2di);
v4df __builtin_ia32_vpermilvarpd256 (v4df,v4di);
v4sf __builtin_ia32_vpermilvarps (v4sf,v4si);
v8sf __builtin_ia32_vpermilvarps256 (v8sf,v8si);
int __builtin_ia32_vtestcpd (v2df,v2df,ptest);
int __builtin_ia32_vtestcpd256 (v4df,v4df,ptest);
int __builtin_ia32_vtestcps (v4sf,v4sf,ptest);
int __builtin_ia32_vtestcps256 (v8sf,v8sf,ptest);
int __builtin_ia32_vtestnzcpd (v2df,v2df,ptest);
int __builtin_ia32_vtestnzcpd256 (v4df,v4df,ptest);
int __builtin_ia32_vtestnzcps (v4sf,v4sf,ptest);
int __builtin_ia32_vtestnzcps256 (v8sf,v8sf,ptest);
int __builtin_ia32_vtestzpd (v2df,v2df,ptest);
int __builtin_ia32_vtestzpd256 (v4df,v4df,ptest);
int __builtin_ia32_vtestzps (v4sf,v4sf,ptest);
int __builtin_ia32_vtestzps256 (v8sf,v8sf,ptest);
void __builtin_ia32_vzeroall (void);
void __builtin_ia32_vzeroupper (void);
v4df __builtin_ia32_xorpd256 (v4df,v4df);
v8sf __builtin_ia32_xorps256 (v8sf,v8sf);
```

Las siguientes funciones integradas están disponibles con `-mavx2`. Todas generan la instrucción de máquina que figura en su nombre.

<!-- Bloque 0335, extend.texi 29851–30081 -->

<a id="bloque-0335"></a>

```c
v32qi __builtin_ia32_mpsadbw256 (v32qi,v32qi,int);
v32qi __builtin_ia32_pabsb256 (v32qi);
v16hi __builtin_ia32_pabsw256 (v16hi);
v8si __builtin_ia32_pabsd256 (v8si);
v16hi __builtin_ia32_packssdw256 (v8si,v8si);
v32qi __builtin_ia32_packsswb256 (v16hi,v16hi);
v16hi __builtin_ia32_packusdw256 (v8si,v8si);
v32qi __builtin_ia32_packuswb256 (v16hi,v16hi);
v32qi __builtin_ia32_paddb256 (v32qi,v32qi);
v16hi __builtin_ia32_paddw256 (v16hi,v16hi);
v8si __builtin_ia32_paddd256 (v8si,v8si);
v4di __builtin_ia32_paddq256 (v4di,v4di);
v32qi __builtin_ia32_paddsb256 (v32qi,v32qi);
v16hi __builtin_ia32_paddsw256 (v16hi,v16hi);
v32qi __builtin_ia32_paddusb256 (v32qi,v32qi);
v16hi __builtin_ia32_paddusw256 (v16hi,v16hi);
v4di __builtin_ia32_palignr256 (v4di,v4di,int);
v4di __builtin_ia32_andsi256 (v4di,v4di);
v4di __builtin_ia32_andnotsi256 (v4di,v4di);
v32qi __builtin_ia32_pavgb256 (v32qi,v32qi);
v16hi __builtin_ia32_pavgw256 (v16hi,v16hi);
v32qi __builtin_ia32_pblendvb256 (v32qi,v32qi,v32qi);
v16hi __builtin_ia32_pblendw256 (v16hi,v16hi,int);
v32qi __builtin_ia32_pcmpeqb256 (v32qi,v32qi);
v16hi __builtin_ia32_pcmpeqw256 (v16hi,v16hi);
v8si __builtin_ia32_pcmpeqd256 (c8si,v8si);
v4di __builtin_ia32_pcmpeqq256 (v4di,v4di);
v32qi __builtin_ia32_pcmpgtb256 (v32qi,v32qi);
v16hi __builtin_ia32_pcmpgtw256 (16hi,v16hi);
v8si __builtin_ia32_pcmpgtd256 (v8si,v8si);
v4di __builtin_ia32_pcmpgtq256 (v4di,v4di);
v16hi __builtin_ia32_phaddw256 (v16hi,v16hi);
v8si __builtin_ia32_phaddd256 (v8si,v8si);
v16hi __builtin_ia32_phaddsw256 (v16hi,v16hi);
v16hi __builtin_ia32_phsubw256 (v16hi,v16hi);
v8si __builtin_ia32_phsubd256 (v8si,v8si);
v16hi __builtin_ia32_phsubsw256 (v16hi,v16hi);
v32qi __builtin_ia32_pmaddubsw256 (v32qi,v32qi);
v16hi __builtin_ia32_pmaddwd256 (v16hi,v16hi);
v32qi __builtin_ia32_pmaxsb256 (v32qi,v32qi);
v16hi __builtin_ia32_pmaxsw256 (v16hi,v16hi);
v8si __builtin_ia32_pmaxsd256 (v8si,v8si);
v32qi __builtin_ia32_pmaxub256 (v32qi,v32qi);
v16hi __builtin_ia32_pmaxuw256 (v16hi,v16hi);
v8si __builtin_ia32_pmaxud256 (v8si,v8si);
v32qi __builtin_ia32_pminsb256 (v32qi,v32qi);
v16hi __builtin_ia32_pminsw256 (v16hi,v16hi);
v8si __builtin_ia32_pminsd256 (v8si,v8si);
v32qi __builtin_ia32_pminub256 (v32qi,v32qi);
v16hi __builtin_ia32_pminuw256 (v16hi,v16hi);
v8si __builtin_ia32_pminud256 (v8si,v8si);
int __builtin_ia32_pmovmskb256 (v32qi);
v16hi __builtin_ia32_pmovsxbw256 (v16qi);
v8si __builtin_ia32_pmovsxbd256 (v16qi);
v4di __builtin_ia32_pmovsxbq256 (v16qi);
v8si __builtin_ia32_pmovsxwd256 (v8hi);
v4di __builtin_ia32_pmovsxwq256 (v8hi);
v4di __builtin_ia32_pmovsxdq256 (v4si);
v16hi __builtin_ia32_pmovzxbw256 (v16qi);
v8si __builtin_ia32_pmovzxbd256 (v16qi);
v4di __builtin_ia32_pmovzxbq256 (v16qi);
v8si __builtin_ia32_pmovzxwd256 (v8hi);
v4di __builtin_ia32_pmovzxwq256 (v8hi);
v4di __builtin_ia32_pmovzxdq256 (v4si);
v4di __builtin_ia32_pmuldq256 (v8si,v8si);
v16hi __builtin_ia32_pmulhrsw256 (v16hi, v16hi);
v16hi __builtin_ia32_pmulhuw256 (v16hi,v16hi);
v16hi __builtin_ia32_pmulhw256 (v16hi,v16hi);
v16hi __builtin_ia32_pmullw256 (v16hi,v16hi);
v8si __builtin_ia32_pmulld256 (v8si,v8si);
v4di __builtin_ia32_pmuludq256 (v8si,v8si);
v4di __builtin_ia32_por256 (v4di,v4di);
v16hi __builtin_ia32_psadbw256 (v32qi,v32qi);
v32qi __builtin_ia32_pshufb256 (v32qi,v32qi);
v8si __builtin_ia32_pshufd256 (v8si,int);
v16hi __builtin_ia32_pshufhw256 (v16hi,int);
v16hi __builtin_ia32_pshuflw256 (v16hi,int);
v32qi __builtin_ia32_psignb256 (v32qi,v32qi);
v16hi __builtin_ia32_psignw256 (v16hi,v16hi);
v8si __builtin_ia32_psignd256 (v8si,v8si);
v4di __builtin_ia32_pslldqi256 (v4di,int);
v16hi __builtin_ia32_psllwi256 (16hi,int);
v16hi __builtin_ia32_psllw256(v16hi,v8hi);
v8si __builtin_ia32_pslldi256 (v8si,int);
v8si __builtin_ia32_pslld256(v8si,v4si);
v4di __builtin_ia32_psllqi256 (v4di,int);
v4di __builtin_ia32_psllq256(v4di,v2di);
v16hi __builtin_ia32_psrawi256 (v16hi,int);
v16hi __builtin_ia32_psraw256 (v16hi,v8hi);
v8si __builtin_ia32_psradi256 (v8si,int);
v8si __builtin_ia32_psrad256 (v8si,v4si);
v4di __builtin_ia32_psrldqi256 (v4di, int);
v16hi __builtin_ia32_psrlwi256 (v16hi,int);
v16hi __builtin_ia32_psrlw256 (v16hi,v8hi);
v8si __builtin_ia32_psrldi256 (v8si,int);
v8si __builtin_ia32_psrld256 (v8si,v4si);
v4di __builtin_ia32_psrlqi256 (v4di,int);
v4di __builtin_ia32_psrlq256(v4di,v2di);
v32qi __builtin_ia32_psubb256 (v32qi,v32qi);
v32hi __builtin_ia32_psubw256 (v16hi,v16hi);
v8si __builtin_ia32_psubd256 (v8si,v8si);
v4di __builtin_ia32_psubq256 (v4di,v4di);
v32qi __builtin_ia32_psubsb256 (v32qi,v32qi);
v16hi __builtin_ia32_psubsw256 (v16hi,v16hi);
v32qi __builtin_ia32_psubusb256 (v32qi,v32qi);
v16hi __builtin_ia32_psubusw256 (v16hi,v16hi);
v32qi __builtin_ia32_punpckhbw256 (v32qi,v32qi);
v16hi __builtin_ia32_punpckhwd256 (v16hi,v16hi);
v8si __builtin_ia32_punpckhdq256 (v8si,v8si);
v4di __builtin_ia32_punpckhqdq256 (v4di,v4di);
v32qi __builtin_ia32_punpcklbw256 (v32qi,v32qi);
v16hi __builtin_ia32_punpcklwd256 (v16hi,v16hi);
v8si __builtin_ia32_punpckldq256 (v8si,v8si);
v4di __builtin_ia32_punpcklqdq256 (v4di,v4di);
v4di __builtin_ia32_pxor256 (v4di,v4di);
v4di __builtin_ia32_movntdqa256 (pv4di);
v4sf __builtin_ia32_vbroadcastss_ps (v4sf);
v8sf __builtin_ia32_vbroadcastss_ps256 (v4sf);
v4df __builtin_ia32_vbroadcastsd_pd256 (v2df);
v4di __builtin_ia32_vbroadcastsi256 (v2di);
v4si __builtin_ia32_pblendd128 (v4si,v4si);
v8si __builtin_ia32_pblendd256 (v8si,v8si);
v32qi __builtin_ia32_pbroadcastb256 (v16qi);
v16hi __builtin_ia32_pbroadcastw256 (v8hi);
v8si __builtin_ia32_pbroadcastd256 (v4si);
v4di __builtin_ia32_pbroadcastq256 (v2di);
v16qi __builtin_ia32_pbroadcastb128 (v16qi);
v8hi __builtin_ia32_pbroadcastw128 (v8hi);
v4si __builtin_ia32_pbroadcastd128 (v4si);
v2di __builtin_ia32_pbroadcastq128 (v2di);
v8si __builtin_ia32_permvarsi256 (v8si,v8si);
v4df __builtin_ia32_permdf256 (v4df,int);
v8sf __builtin_ia32_permvarsf256 (v8sf,v8sf);
v4di __builtin_ia32_permdi256 (v4di,int);
v4di __builtin_ia32_permti256 (v4di,v4di,int);
v4di __builtin_ia32_extract128i256 (v4di,int);
v4di __builtin_ia32_insert128i256 (v4di,v2di,int);
v8si __builtin_ia32_maskloadd256 (pcv8si,v8si);
v4di __builtin_ia32_maskloadq256 (pcv4di,v4di);
v4si __builtin_ia32_maskloadd (pcv4si,v4si);
v2di __builtin_ia32_maskloadq (pcv2di,v2di);
void __builtin_ia32_maskstored256 (pv8si,v8si,v8si);
void __builtin_ia32_maskstoreq256 (pv4di,v4di,v4di);
void __builtin_ia32_maskstored (pv4si,v4si,v4si);
void __builtin_ia32_maskstoreq (pv2di,v2di,v2di);
v8si __builtin_ia32_psllv8si (v8si,v8si);
v4si __builtin_ia32_psllv4si (v4si,v4si);
v4di __builtin_ia32_psllv4di (v4di,v4di);
v2di __builtin_ia32_psllv2di (v2di,v2di);
v8si __builtin_ia32_psrav8si (v8si,v8si);
v4si __builtin_ia32_psrav4si (v4si,v4si);
v8si __builtin_ia32_psrlv8si (v8si,v8si);
v4si __builtin_ia32_psrlv4si (v4si,v4si);
v4di __builtin_ia32_psrlv4di (v4di,v4di);
v2di __builtin_ia32_psrlv2di (v2di,v2di);
v2df __builtin_ia32_gathersiv2df (v2df, pcdouble,v4si,v2df,int);
v4df __builtin_ia32_gathersiv4df (v4df, pcdouble,v4si,v4df,int);
v2df __builtin_ia32_gatherdiv2df (v2df, pcdouble,v2di,v2df,int);
v4df __builtin_ia32_gatherdiv4df (v4df, pcdouble,v4di,v4df,int);
v4sf __builtin_ia32_gathersiv4sf (v4sf, pcfloat,v4si,v4sf,int);
v8sf __builtin_ia32_gathersiv8sf (v8sf, pcfloat,v8si,v8sf,int);
v4sf __builtin_ia32_gatherdiv4sf (v4sf, pcfloat,v2di,v4sf,int);
v4sf __builtin_ia32_gatherdiv4sf256 (v4sf, pcfloat,v4di,v4sf,int);
v2di __builtin_ia32_gathersiv2di (v2di, pcint64,v4si,v2di,int);
v4di __builtin_ia32_gathersiv4di (v4di, pcint64,v4si,v4di,int);
v2di __builtin_ia32_gatherdiv2di (v2di, pcint64,v2di,v2di,int);
v4di __builtin_ia32_gatherdiv4di (v4di, pcint64,v4di,v4di,int);
v4si __builtin_ia32_gathersiv4si (v4si, pcint,v4si,v4si,int);
v8si __builtin_ia32_gathersiv8si (v8si, pcint,v8si,v8si,int);
v4si __builtin_ia32_gatherdiv4si (v4si, pcint,v2di,v4si,int);
v4si __builtin_ia32_gatherdiv4si256 (v4si, pcint,v4di,v4si,int);
```

Las siguientes funciones integradas están disponibles con `-maes`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v2di __builtin_ia32_aesenc128 (v2di, v2di);
v2di __builtin_ia32_aesenclast128 (v2di, v2di);
v2di __builtin_ia32_aesdec128 (v2di, v2di);
v2di __builtin_ia32_aesdeclast128 (v2di, v2di);
v2di __builtin_ia32_aeskeygenassist128 (v2di, const int);
v2di __builtin_ia32_aesimc128 (v2di);
```

La siguiente función integrada está disponible con `-mpclmul`.

`v2di __builtin_ia32_pclmulqdq128 (v2di, v2di, const int)`

Genera la instrucción `pclmulqdq`.

La siguiente función integrada está disponible con `-mfsgsbase`. Genera la instrucción de máquina que figura en su nombre.

```c
unsigned int __builtin_ia32_rdfsbase32 (void);
unsigned long long __builtin_ia32_rdfsbase64 (void);
unsigned int __builtin_ia32_rdgsbase32 (void);
unsigned long long __builtin_ia32_rdgsbase64 (void);
void _writefsbase_u32 (unsigned int);
void _writefsbase_u64 (unsigned long long);
void _writegsbase_u32 (unsigned int);
void _writegsbase_u64 (unsigned long long);
```

La siguiente función integrada está disponible con `-mrdrnd`. Genera la instrucción de máquina que figura en su nombre.

```c
unsigned int __builtin_ia32_rdrand16_step (unsigned short *);
unsigned int __builtin_ia32_rdrand32_step (unsigned int *);
unsigned int __builtin_ia32_rdrand64_step (unsigned long long *);
```

La siguiente función integrada está disponible con `-mptwrite`. Genera la instrucción de máquina que figura en su nombre.

```c
void __builtin_ia32_ptwrite32 (unsigned);
void __builtin_ia32_ptwrite64 (unsigned long long);
```

Las siguientes funciones integradas están disponibles con `-msse4a`. Todas generan la instrucción de máquina que figura en su nombre.

<!-- Bloque 0336, extend.texi 30082–30300 -->

<a id="bloque-0336"></a>

```c
void __builtin_ia32_movntsd (double *, v2df);
void __builtin_ia32_movntss (float *, v4sf);
v2di __builtin_ia32_extrq  (v2di, v16qi);
v2di __builtin_ia32_extrqi (v2di, const unsigned int, const unsigned int);
v2di __builtin_ia32_insertq (v2di, v2di);
v2di __builtin_ia32_insertqi (v2di, v2di, const unsigned int, const unsigned int);
```

Las siguientes funciones integradas están disponibles con `-mxop`.

```c
v2df __builtin_ia32_vfrczpd (v2df);
v4sf __builtin_ia32_vfrczps (v4sf);
v2df __builtin_ia32_vfrczsd (v2df);
v4sf __builtin_ia32_vfrczss (v4sf);
v4df __builtin_ia32_vfrczpd256 (v4df);
v8sf __builtin_ia32_vfrczps256 (v8sf);
v2di __builtin_ia32_vpcmov (v2di, v2di, v2di);
v2di __builtin_ia32_vpcmov_v2di (v2di, v2di, v2di);
v4si __builtin_ia32_vpcmov_v4si (v4si, v4si, v4si);
v8hi __builtin_ia32_vpcmov_v8hi (v8hi, v8hi, v8hi);
v16qi __builtin_ia32_vpcmov_v16qi (v16qi, v16qi, v16qi);
v2df __builtin_ia32_vpcmov_v2df (v2df, v2df, v2df);
v4sf __builtin_ia32_vpcmov_v4sf (v4sf, v4sf, v4sf);
v4di __builtin_ia32_vpcmov_v4di256 (v4di, v4di, v4di);
v8si __builtin_ia32_vpcmov_v8si256 (v8si, v8si, v8si);
v16hi __builtin_ia32_vpcmov_v16hi256 (v16hi, v16hi, v16hi);
v32qi __builtin_ia32_vpcmov_v32qi256 (v32qi, v32qi, v32qi);
v4df __builtin_ia32_vpcmov_v4df256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vpcmov_v8sf256 (v8sf, v8sf, v8sf);
v16qi __builtin_ia32_vpcomeqb (v16qi, v16qi);
v8hi __builtin_ia32_vpcomeqw (v8hi, v8hi);
v4si __builtin_ia32_vpcomeqd (v4si, v4si);
v2di __builtin_ia32_vpcomeqq (v2di, v2di);
v16qi __builtin_ia32_vpcomequb (v16qi, v16qi);
v4si __builtin_ia32_vpcomequd (v4si, v4si);
v2di __builtin_ia32_vpcomequq (v2di, v2di);
v8hi __builtin_ia32_vpcomequw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomeqw (v8hi, v8hi);
v16qi __builtin_ia32_vpcomfalseb (v16qi, v16qi);
v4si __builtin_ia32_vpcomfalsed (v4si, v4si);
v2di __builtin_ia32_vpcomfalseq (v2di, v2di);
v16qi __builtin_ia32_vpcomfalseub (v16qi, v16qi);
v4si __builtin_ia32_vpcomfalseud (v4si, v4si);
v2di __builtin_ia32_vpcomfalseuq (v2di, v2di);
v8hi __builtin_ia32_vpcomfalseuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomfalsew (v8hi, v8hi);
v16qi __builtin_ia32_vpcomgeb (v16qi, v16qi);
v4si __builtin_ia32_vpcomged (v4si, v4si);
v2di __builtin_ia32_vpcomgeq (v2di, v2di);
v16qi __builtin_ia32_vpcomgeub (v16qi, v16qi);
v4si __builtin_ia32_vpcomgeud (v4si, v4si);
v2di __builtin_ia32_vpcomgeuq (v2di, v2di);
v8hi __builtin_ia32_vpcomgeuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomgew (v8hi, v8hi);
v16qi __builtin_ia32_vpcomgtb (v16qi, v16qi);
v4si __builtin_ia32_vpcomgtd (v4si, v4si);
v2di __builtin_ia32_vpcomgtq (v2di, v2di);
v16qi __builtin_ia32_vpcomgtub (v16qi, v16qi);
v4si __builtin_ia32_vpcomgtud (v4si, v4si);
v2di __builtin_ia32_vpcomgtuq (v2di, v2di);
v8hi __builtin_ia32_vpcomgtuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomgtw (v8hi, v8hi);
v16qi __builtin_ia32_vpcomleb (v16qi, v16qi);
v4si __builtin_ia32_vpcomled (v4si, v4si);
v2di __builtin_ia32_vpcomleq (v2di, v2di);
v16qi __builtin_ia32_vpcomleub (v16qi, v16qi);
v4si __builtin_ia32_vpcomleud (v4si, v4si);
v2di __builtin_ia32_vpcomleuq (v2di, v2di);
v8hi __builtin_ia32_vpcomleuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomlew (v8hi, v8hi);
v16qi __builtin_ia32_vpcomltb (v16qi, v16qi);
v4si __builtin_ia32_vpcomltd (v4si, v4si);
v2di __builtin_ia32_vpcomltq (v2di, v2di);
v16qi __builtin_ia32_vpcomltub (v16qi, v16qi);
v4si __builtin_ia32_vpcomltud (v4si, v4si);
v2di __builtin_ia32_vpcomltuq (v2di, v2di);
v8hi __builtin_ia32_vpcomltuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomltw (v8hi, v8hi);
v16qi __builtin_ia32_vpcomneb (v16qi, v16qi);
v4si __builtin_ia32_vpcomned (v4si, v4si);
v2di __builtin_ia32_vpcomneq (v2di, v2di);
v16qi __builtin_ia32_vpcomneub (v16qi, v16qi);
v4si __builtin_ia32_vpcomneud (v4si, v4si);
v2di __builtin_ia32_vpcomneuq (v2di, v2di);
v8hi __builtin_ia32_vpcomneuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomnew (v8hi, v8hi);
v16qi __builtin_ia32_vpcomtrueb (v16qi, v16qi);
v4si __builtin_ia32_vpcomtrued (v4si, v4si);
v2di __builtin_ia32_vpcomtrueq (v2di, v2di);
v16qi __builtin_ia32_vpcomtrueub (v16qi, v16qi);
v4si __builtin_ia32_vpcomtrueud (v4si, v4si);
v2di __builtin_ia32_vpcomtrueuq (v2di, v2di);
v8hi __builtin_ia32_vpcomtrueuw (v8hi, v8hi);
v8hi __builtin_ia32_vpcomtruew (v8hi, v8hi);
v4si __builtin_ia32_vphaddbd (v16qi);
v2di __builtin_ia32_vphaddbq (v16qi);
v8hi __builtin_ia32_vphaddbw (v16qi);
v2di __builtin_ia32_vphadddq (v4si);
v4si __builtin_ia32_vphaddubd (v16qi);
v2di __builtin_ia32_vphaddubq (v16qi);
v8hi __builtin_ia32_vphaddubw (v16qi);
v2di __builtin_ia32_vphaddudq (v4si);
v4si __builtin_ia32_vphadduwd (v8hi);
v2di __builtin_ia32_vphadduwq (v8hi);
v4si __builtin_ia32_vphaddwd (v8hi);
v2di __builtin_ia32_vphaddwq (v8hi);
v8hi __builtin_ia32_vphsubbw (v16qi);
v2di __builtin_ia32_vphsubdq (v4si);
v4si __builtin_ia32_vphsubwd (v8hi);
v4si __builtin_ia32_vpmacsdd (v4si, v4si, v4si);
v2di __builtin_ia32_vpmacsdqh (v4si, v4si, v2di);
v2di __builtin_ia32_vpmacsdql (v4si, v4si, v2di);
v4si __builtin_ia32_vpmacssdd (v4si, v4si, v4si);
v2di __builtin_ia32_vpmacssdqh (v4si, v4si, v2di);
v2di __builtin_ia32_vpmacssdql (v4si, v4si, v2di);
v4si __builtin_ia32_vpmacsswd (v8hi, v8hi, v4si);
v8hi __builtin_ia32_vpmacssww (v8hi, v8hi, v8hi);
v4si __builtin_ia32_vpmacswd (v8hi, v8hi, v4si);
v8hi __builtin_ia32_vpmacsww (v8hi, v8hi, v8hi);
v4si __builtin_ia32_vpmadcsswd (v8hi, v8hi, v4si);
v4si __builtin_ia32_vpmadcswd (v8hi, v8hi, v4si);
v16qi __builtin_ia32_vpperm (v16qi, v16qi, v16qi);
v16qi __builtin_ia32_vprotb (v16qi, v16qi);
v4si __builtin_ia32_vprotd (v4si, v4si);
v2di __builtin_ia32_vprotq (v2di, v2di);
v8hi __builtin_ia32_vprotw (v8hi, v8hi);
v16qi __builtin_ia32_vpshab (v16qi, v16qi);
v4si __builtin_ia32_vpshad (v4si, v4si);
v2di __builtin_ia32_vpshaq (v2di, v2di);
v8hi __builtin_ia32_vpshaw (v8hi, v8hi);
v16qi __builtin_ia32_vpshlb (v16qi, v16qi);
v4si __builtin_ia32_vpshld (v4si, v4si);
v2di __builtin_ia32_vpshlq (v2di, v2di);
v8hi __builtin_ia32_vpshlw (v8hi, v8hi);
```

Las siguientes funciones integradas están disponibles con `-mfma4`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v2df __builtin_ia32_vfmaddpd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfmaddps (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfmaddsd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfmaddss (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfmsubpd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfmsubps (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfmsubsd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfmsubss (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfnmaddpd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfnmaddps (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfnmaddsd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfnmaddss (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfnmsubpd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfnmsubps (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfnmsubsd (v2df, v2df, v2df);
v4sf __builtin_ia32_vfnmsubss (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfmaddsubpd  (v2df, v2df, v2df);
v4sf __builtin_ia32_vfmaddsubps  (v4sf, v4sf, v4sf);
v2df __builtin_ia32_vfmsubaddpd  (v2df, v2df, v2df);
v4sf __builtin_ia32_vfmsubaddps  (v4sf, v4sf, v4sf);
v4df __builtin_ia32_vfmaddpd256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vfmaddps256 (v8sf, v8sf, v8sf);
v4df __builtin_ia32_vfmsubpd256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vfmsubps256 (v8sf, v8sf, v8sf);
v4df __builtin_ia32_vfnmaddpd256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vfnmaddps256 (v8sf, v8sf, v8sf);
v4df __builtin_ia32_vfnmsubpd256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vfnmsubps256 (v8sf, v8sf, v8sf);
v4df __builtin_ia32_vfmaddsubpd256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vfmaddsubps256 (v8sf, v8sf, v8sf);
v4df __builtin_ia32_vfmsubaddpd256 (v4df, v4df, v4df);
v8sf __builtin_ia32_vfmsubaddps256 (v8sf, v8sf, v8sf);

```

Las siguientes funciones integradas están disponibles con `-mlwp`.

```c
void __builtin_ia32_llwpcb16 (void *);
void __builtin_ia32_llwpcb32 (void *);
void __builtin_ia32_llwpcb64 (void *);
void * __builtin_ia32_llwpcb16 (void);
void * __builtin_ia32_llwpcb32 (void);
void * __builtin_ia32_llwpcb64 (void);
void __builtin_ia32_lwpval16 (unsigned short, unsigned int, unsigned short);
void __builtin_ia32_lwpval32 (unsigned int, unsigned int, unsigned int);
void __builtin_ia32_lwpval64 (unsigned __int64, unsigned int, unsigned int);
unsigned char __builtin_ia32_lwpins16 (unsigned short, unsigned int, unsigned short);
unsigned char __builtin_ia32_lwpins32 (unsigned int, unsigned int, unsigned int);
unsigned char __builtin_ia32_lwpins64 (unsigned __int64, unsigned int, unsigned int);
```

Las siguientes funciones integradas están disponibles con `-mbmi`. Todas generan la instrucción de máquina que figura en su nombre.

```c
unsigned int __builtin_ia32_bextr_u32(unsigned int, unsigned int);
unsigned long long __builtin_ia32_bextr_u64 (unsigned long long, unsigned long long);
```

Las siguientes funciones integradas están disponibles con `-mbmi2`. Todas generan la instrucción de máquina que figura en su nombre.

```c
unsigned int _bzhi_u32 (unsigned int, unsigned int);
unsigned int _pdep_u32 (unsigned int, unsigned int);
unsigned int _pext_u32 (unsigned int, unsigned int);
unsigned long long _bzhi_u64 (unsigned long long, unsigned long long);
unsigned long long _pdep_u64 (unsigned long long, unsigned long long);
unsigned long long _pext_u64 (unsigned long long, unsigned long long);
```

Las siguientes funciones integradas están disponibles con `-mlzcnt`. Todas generan la instrucción de máquina que figura en su nombre.

```c
unsigned short __builtin_ia32_lzcnt_u16(unsigned short);
unsigned int __builtin_ia32_lzcnt_u32(unsigned int);
unsigned long long __builtin_ia32_lzcnt_u64 (unsigned long long);
```

<!-- Bloque 0337, extend.texi 30301–30576 -->

<a id="bloque-0337"></a>

Las siguientes funciones integradas están disponibles con `-mfxsr`. Todas generan la instrucción de máquina que figura en su nombre.

```c
void __builtin_ia32_fxsave (void *);
void __builtin_ia32_fxrstor (void *);
void __builtin_ia32_fxsave64 (void *);
void __builtin_ia32_fxrstor64 (void *);
```

Las siguientes funciones integradas están disponibles con `-mxsave`. Todas generan la instrucción de máquina que figura en su nombre.

```c
void __builtin_ia32_xsave (void *, long long);
void __builtin_ia32_xrstor (void *, long long);
void __builtin_ia32_xsave64 (void *, long long);
void __builtin_ia32_xrstor64 (void *, long long);
```

Las siguientes funciones integradas están disponibles con `-mxsaveopt`. Todas generan la instrucción de máquina que figura en su nombre.

```c
void __builtin_ia32_xsaveopt (void *, long long);
void __builtin_ia32_xsaveopt64 (void *, long long);
```

Las siguientes funciones integradas están disponibles con `-mtbm`. Ambas generan la forma inmediata de la instrucción `bextr`.

```c
unsigned int __builtin_ia32_bextri_u32 (unsigned int,
                                        const unsigned int);
unsigned long long __builtin_ia32_bextri_u64 (unsigned long long,
                                              const unsigned long long);
```

Las siguientes funciones integradas están disponibles con `-m3dnow`. Todas generan la instrucción de máquina que figura en su nombre.

```c
void __builtin_ia32_femms (void);
v8qi __builtin_ia32_pavgusb (v8qi, v8qi);
v2si __builtin_ia32_pf2id (v2sf);
v2sf __builtin_ia32_pfacc (v2sf, v2sf);
v2sf __builtin_ia32_pfadd (v2sf, v2sf);
v2si __builtin_ia32_pfcmpeq (v2sf, v2sf);
v2si __builtin_ia32_pfcmpge (v2sf, v2sf);
v2si __builtin_ia32_pfcmpgt (v2sf, v2sf);
v2sf __builtin_ia32_pfmax (v2sf, v2sf);
v2sf __builtin_ia32_pfmin (v2sf, v2sf);
v2sf __builtin_ia32_pfmul (v2sf, v2sf);
v2sf __builtin_ia32_pfrcp (v2sf);
v2sf __builtin_ia32_pfrcpit1 (v2sf, v2sf);
v2sf __builtin_ia32_pfrcpit2 (v2sf, v2sf);
v2sf __builtin_ia32_pfrsqrt (v2sf);
v2sf __builtin_ia32_pfsub (v2sf, v2sf);
v2sf __builtin_ia32_pfsubr (v2sf, v2sf);
v2sf __builtin_ia32_pi2fd (v2si);
v4hi __builtin_ia32_pmulhrw (v4hi, v4hi);
```

Las siguientes funciones integradas están disponibles con `-m3dnowa`. Todas generan la instrucción de máquina que figura en su nombre.

```c
v2si __builtin_ia32_pf2iw (v2sf);
v2sf __builtin_ia32_pfnacc (v2sf, v2sf);
v2sf __builtin_ia32_pfpnacc (v2sf, v2sf);
v2sf __builtin_ia32_pi2fw (v2si);
v2sf __builtin_ia32_pswapdsf (v2sf);
v2si __builtin_ia32_pswapdsi (v2si);
```

Las siguientes funciones integradas están disponibles con `-mrtm` y se usan para la memoria transaccional restringida. Son funciones internas de bajo nivel. Normalmente deben usarse en su lugar las [intrínsecas de memoria transaccional de x86](#71338-intrínsecas-de-memoria-transaccional-de-x86).

```c
int __builtin_ia32_xbegin ();
void __builtin_ia32_xend ();
void __builtin_ia32_xabort (status);
int __builtin_ia32_xtest ();
```

Las siguientes funciones integradas están disponibles con `-mmwaitx`. Todas generan la instrucción de máquina que figura en su nombre.

```c
void __builtin_ia32_monitorx (void *, unsigned int, unsigned int);
void __builtin_ia32_mwaitx (unsigned int, unsigned int, unsigned int);
```

Las siguientes funciones integradas están disponibles con `-mclzero`. Todas generan la instrucción de máquina que figura en su nombre.

```c
void __builtin_i32_clzero (void *);
```

Las siguientes funciones integradas están disponibles con `-mpku`. Generan lecturas y escrituras de PKRU.

```c
void __builtin_ia32_wrpkru (unsigned int);
unsigned int __builtin_ia32_rdpkru ();
```

Las siguientes funciones integradas están disponibles con `-mshstk`. Dan acceso a las instrucciones de pila sombra de Intel CET (*Control-flow Enforcement Technology*). Cada función genera la instrucción de máquina que figura en su nombre. Son funciones internas de bajo nivel. Normalmente deben usarse en su lugar las [intrínsecas de protección del flujo de control de x86](#71339-intrínsecas-de-protección-del-flujo-de-control-de-x86).

```c
unsigned int __builtin_ia32_rdsspd (void);
unsigned long long __builtin_ia32_rdsspq (void);
void __builtin_ia32_incsspd (unsigned int);
void __builtin_ia32_incsspq (unsigned long long);
void __builtin_ia32_saveprevssp(void);
void __builtin_ia32_rstorssp(void *);
void __builtin_ia32_wrssd(unsigned int, void *);
void __builtin_ia32_wrssq(unsigned long long, void *);
void __builtin_ia32_wrussd(unsigned int, void *);
void __builtin_ia32_wrussq(unsigned long long, void *);
void __builtin_ia32_setssbsy(void);
void __builtin_ia32_clrssbsy(void *);
```

<!-- @node x86 transactional memory intrinsics -->

<!-- @subsection x86 Transactional Memory Intrinsics -->

### 7.13.38. Intrínsecas de memoria transaccional de x86

Estas funciones intrínsecas permiten usar transacciones de memoria por hardware en x86 mediante RTM (*Restricted Transactional Memory*). Este soporte se habilita con `-mrtm`. Para HLE (*Hardware Lock Elision*), véanse las [extensiones del modelo de memoria de x86 para memoria transaccional](#hle-x86-referencia).

Una transacción confirma de forma atómica todos los cambios en memoria, tal como los observan los demás hilos. Si falla, se revierte y se descartan todos sus efectos.

En general, no se garantiza que una transacción llegue a completarse; siempre debe preverse una ruta alternativa válida.

`unsigned _xbegin ()`

Inicia una transacción RTM. Devuelve `_XBEGIN_STARTED` cuando se inicia correctamente. Este valor no es 0, por lo que debe comprobarse explícitamente la constante.

Si se aborta la transacción, se deshacen todos los efectos y se devuelve un código de aborto codificado como máscara de bits. Se definen las siguientes macros:

`_XABORT_EXPLICIT`: la transacción se abortó de forma explícita con `_xabort`. El argumento pasado a `_xabort` se obtiene mediante `_XABORT_CODE(status)`.

`_XABORT_RETRY`: es posible reintentar la transacción.

`_XABORT_CONFLICT`: aborto por un conflicto de memoria con otro hilo.

`_XABORT_CAPACITY`: aborto por el uso de demasiada memoria en la transacción.

`_XABORT_DEBUG`: aborto por una trampa de depuración.

`_XABORT_NESTED`: aborto en una transacción anidada interna.

No se garantiza que ninguna transacción llegue a completarse; siempre debe haber una ruta alternativa válida.

`void _xend ()`

Confirma la transacción actual. Si no hay ninguna activa, provoca una excepción. Todos los efectos de la transacción en memoria se hacen visibles de forma atómica para los demás hilos.

`int _xtest ()`

Devuelve un valor distinto de cero si hay una transacción activa y 0 en caso contrario.

`void _xabort (status)`

Aborta la transacción actual. Si no hay ninguna activa, no tiene efecto. `status` es una constante de ocho bits codificada en el valor devuelto por `_xbegin`.

Este ejemplo muestra el tratamiento de `_XABORT_RETRY` y una ruta alternativa para otros fallos:

```c
#include <immintrin.h>

int n_tries, max_tries;
unsigned status = _XABORT_EXPLICIT;
...

for (n_tries = 0; n_tries < max_tries; n_tries++) 
  {
    status = _xbegin ();
    if (status == _XBEGIN_STARTED || !(status & _XABORT_RETRY))
      break;
  }
if (status == _XBEGIN_STARTED) 
  {
    ... transaction code...
    _xend ();
  } 
else 
  {
    ... non-transactional fallback path...
  }
```

En la mayoría de los casos, el código transaccional y el no transaccional deben sincronizarse entre sí para mantener la coherencia.

<!-- @node x86 control-flow protection intrinsics -->

<!-- @subsection x86 Control-Flow Protection Intrinsics -->

### 7.13.39. Intrínsecas de protección del flujo de control de x86

`ret_type _get_ssp (void)`

Obtiene el valor actual del puntero de la pila sombra si el hardware tiene habilitada esta función de Intel CET; en caso contrario, devuelve `0`. `ret_type` es `unsigned long long` en objetivos de 64 bits y `unsigned int` en objetivos de 32 bits.

`void _inc_ssp (unsigned int)`

Incrementa el puntero de la pila sombra en la cantidad que especifica el argumento. Por seguridad, se aplica una máscara de ocho bits al argumento. Para incrementarlo en más de 255 bytes, debe llamarse a la función varias veces.

El código de desenrollado de la pila sombra es el siguiente:

```c
#include <immintrin.h>

/* Unwind the shadow stack for EH.  */
#define _Unwind_Frames_Extra(x)       \
  do                                  \
    {                                \
      _Unwind_Word ssp = _get_ssp (); \
      if (ssp != 0)                   \
        {                            \
          _Unwind_Word tmp = (x);     \
          while (tmp > 255)           \
            {                        \
              _inc_ssp (tmp);         \
              tmp -= 255;             \
            }                        \
          _inc_ssp (tmp);             \
        }                            \
    }                                \
    while (0)
```

Este código se ejecuta sin condiciones en todos los procesadores de 64 bits. En los de 32 bits se ejecuta en aquellos que admiten instrucciones NOP de varios bytes.

**Fin del capítulo 7.** El bloque `0338` abre el [capítulo 8, Extensiones del lenguaje C++](08-extensiones-cpp.md), a partir de la línea 30577 de `extend.texi`.

---

[Anterior: capítulo 6, Extensiones de la familia del lenguaje C](06-extensiones-c.md) · [Índice](README.md)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
