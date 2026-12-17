# gettimeofday(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/gettimeofday.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/gettimeofday.2`; SHA-256 `fc444e5b4a3d565ed0f14413314f6388c27173084045aceb6bc2b8745f69c1d2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`gettimeofday, settimeofday` - conseguir / tiempo de configuración

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/time.h>
```

```
[[deprecated]]
int gettimeofday(struct timeval *restrict tv,
                 struct timezone *_Nullable restrict tz);
[[deprecated]]
int settimeofday(const struct timeval *tv,
                 const struct timezone *_Nullable tz);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`settimeofday()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

Las funciones `gettimeofday()` y `settimeofday()` pueden conseguir y establecer el tiempo, así como una zona horaria.

El argumento `tv` es un cronograma struct (como se especifica en `<sys/time.h>`):

```
struct timeval {

    time_t      tv_sec;     /* seconds */

    suseconds_t tv_usec;    /* microseconds */
};
```

y da el número de segundos y microsegundos desde la época (ver `time(2)`).

El argumento `tz` es una zona horaria struct:

```
struct timezone {

    int tz_minuteswest;     /* minutes west of Greenwich */

    int tz_dsttime;         /* type of DST correction */
};
```

Si `tv` o `tz` es `NULL`, la estructura correspondiente no está fijada o devuelta. (Sin embargo, las advertencias de compilación resultarán si `tv` es `NULL`.)

El uso de la estructura `timezone` es obsoleto; el argumento `tz` normalmente debe ser especificado como `NULL`. Véase `VERSIONS`.

Bajo Linux, hay una semántica peculiar "mart reloj" asociada a la llamada al sistema `settimeofday()` si en la primera llamada (después de arrancar) que tiene un argumento no-`NULL` `tz`, el argumento `tv` es `NULL` y el campo `tz_minuteswest` es nonzero. (El campo `tz_dsttime` debe ser cero para este caso.) En tal caso se supone que el reloj `CMOS` está en tiempo local, y que tiene que ser incrementado por esta cantidad para obtener `UTC` tiempo del sistema. Sin duda es una mala idea para utilizar esta característica.

## Valor de retorno

`gettimeofday()` y `settimeofday()` volver 0 para el éxito. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Uno de `tv` o `tz` apuntaba fuera del espacio de dirección accesible.

`EINVAL`

: (`settimeofday()`): `timezone` es inválido.

`EINVAL`

: (`settimeofday()`): `tv.tv_sec` es negativo o `tv.tv_usec` está fuera de la gama [0, 999,999].

`EINVAL` (desde Linux 4.3)

: (`settimeofday()`): Se intentó fijar el tiempo a un valor inferior al valor actual del reloj `CLOCK_MONOTONIC` (ver `clock_gettime(2)`).

`EPERM`

: El proceso de convocatoria no tiene suficientes privilegios para llamar a `settimeofday()`; bajo Linux se requiere la capacidad `CAP_SYS_TIME`.

## Versiones

### Diferencias de biblioteca/canal C

En algunas arquitecturas, se proporciona una implementación de `gettimeofday()` en la `vdso(7)`.

El núcleo acepta `NULL` para `tv` y `tz`. El argumento de la zona horaria es ignorado por glibc y musl, y no pasa a/desde el núcleo. La bionica de Android pasa el argumento de la zona horaria al/desde el núcleo, pero Android no actualiza la zona horaria del núcleo basado en la zona horaria del dispositivo en Ajustes, por lo que la zona horaria del kernel es típicamente `UTC`.

## Estándares

Ninguno.

## Historia

4.3BSDSVr4. SUSv1 y `POSIX.1`-2001 `XSI` descrito `gettimeofday()` pero no `settimeofday()`. `POSIX.1`-2008 `XSI` marcado `gettimeofday()` como obsoleto, recomendando el uso de `clock_gettime(2)` en lugar de eso, también, `clock_settime(2)` debe ser utilizado en lugar de `settimeofday()`. `POSIX.1`-2024 Retirada `gettimeofday()`.

Tradicionalmente, los campos de la estructura temporal eran de tipo `long`.

### El campo `tz_dsttime`

En un kernel no Linux, con glibc, el `tz_dsttime` campo de la estructura de la zona temporal se establecerá a un valor no cero por `gettimeofday()` si la zona horaria actual ha tenido o tendrá una regla de ahorro de luz del día aplicada. En este sentido, refleja exactamente el significado de `daylight(3)` para la zona actual. En Linux, con glibc, el ajuste de la `tz_dsttime` el campo de la estructura de la zona temporal nunca ha sido utilizado por `settimeofday()` o `gettimeofday()`. Así, lo siguiente es puramente de interés histórico.

En sistemas antiguos, el campo `tz_dsttime` contiene una constante simbólica (los valores se dan a continuación) que indica en qué parte del año Hora de Ahorro de la Luz de Día está en vigor. (Nota: este valor es constante durante todo el año: no indica que `DST` está en vigor, sólo selecciona un algoritmo.) Los algoritmos de tiempo de ahorro de la luz de día definidos son los siguientes:

```
DST_NONE     /* not on DST */
DST_USA      /* USA style DST */
DST_AUST     /* Australian style DST */
DST_WET      /* Western European DST */
DST_MET      /* Middle European DST */
DST_EET      /* Eastern European DST */
DST_CAN      /* Canada */
DST_GB       /* Great Britain and Eire */
DST_RUM      /* Romania */
DST_TUR      /* Turkey */
DST_AUSTALT  /* Australian style with shift in 1986 */
```

Por supuesto, resultó que el período en que el Tiempo de Ahorro de la Luz no puede ser dado por un simple algoritmo, uno por país; de hecho, este período está determinado por decisiones políticas impredecibles. Así que este método de representar las zonas temporales ha sido abandonado.

## Notas

El tiempo devuelto por `gettimeofday()` `is` afectado por saltos discontinuous en el tiempo del sistema (por ejemplo, si el administrador del sistema cambia manualmente el tiempo del sistema). Si necesita un reloj monotonicamente creciente, consulte `clock_gettime(2)`.

Los macros para operar en `timeval` estructuras se describen en `timeradd(3)`.

## Véase también

`date(1)`, `adjtimex(2)`, `clock_gettime(2)`, `time(2)`, `ctime(3)`, `ftime(3)`, `timeradd(3)`, `capabilities(7)`, `time(7)`, `vdso(7)`, `hwclock(8)`
