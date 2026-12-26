# gettimeofday(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/gettimeofday.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-025.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/gettimeofday.2`; SHA-256 `fc444e5b4a3d565ed0f14413314f6388c27173084045aceb6bc2b8745f69c1d2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`gettimeofday`, `settimeofday` — consultar o establecer la hora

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

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`settimeofday()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

Las funciones `gettimeofday()` y `settimeofday()` permiten consultar y establecer la hora y la zona horaria.

El argumento `tv` hace referencia a una estructura `timeval` definida en `<sys/time.h>`.

```
struct timeval {

    time_t      tv_sec;     /* seconds */

    suseconds_t tv_usec;    /* microseconds */
};
```

Esta estructura expresa el número de segundos y microsegundos transcurridos desde el inicio de la época Unix (véase `time(2)`).

El argumento `tz` hace referencia a una estructura `timezone`.

```
struct timezone {

    int tz_minuteswest;     /* minutes west of Greenwich */

    int tz_dsttime;         /* type of DST correction */
};
```

Si `tv` o `tz` es `NULL`, la estructura correspondiente no se establece ni se devuelve. Sin embargo, si `tv` es `NULL`, se generan advertencias de compilación.

El uso de la estructura `timezone` está obsoleto. Normalmente se debería pasar `NULL` en `tz`. Véase Versiones.

En Linux, la llamada al sistema `settimeofday()` tiene un comportamiento especial de ajuste del reloj («warp clock»). Se aplica si, en la primera llamada tras el arranque en la que `tz` es distinto de `NULL`, se cumple que `tv` es `NULL` y `tz_minuteswest` es distinto de cero. En este caso, `tz_dsttime` debería valer cero. Se supone entonces que el reloj CMOS indica la hora local y que hay que sumarle el desplazamiento indicado para obtener la hora del sistema en UTC. Se desaconseja encarecidamente utilizar esta característica.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. `tv` o `tz` apuntaba fuera del espacio de direcciones accesible.
- `EINVAL`. En `settimeofday()`, la zona horaria (`timezone`) no es válida.
- `EINVAL`. En `settimeofday()`, `tv.tv_sec` es negativo o `tv.tv_usec` está fuera del intervalo [0, 999999].
- `EINVAL` (desde Linux 4.3). Se intentó establecer mediante `settimeofday()` una hora inferior al valor actual del reloj `CLOCK_MONOTONIC` (véase `clock_gettime(2)`).
- `EPERM`. El proceso invocante carece de privilegios suficientes para llamar a `settimeofday()`. Linux requiere la capacidad `CAP_SYS_TIME`.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

En algunas arquitecturas, la vDSO proporciona una implementación de `gettimeofday()` (véase `vdso(7)`).

El núcleo acepta `NULL` tanto en `tv` como en `tz`. glibc y musl ignoran el argumento de zona horaria y no lo intercambian con el núcleo. La biblioteca bionic de Android sí lo intercambia, pero Android no actualiza la zona horaria del núcleo en función de la seleccionada en los ajustes del dispositivo. Por ello, la zona horaria del núcleo suele ser UTC.

## Estándares

Ninguno.

## Historia

4.3BSD y SVr4. SUSv1 y POSIX.1-2001 XSI describían `gettimeofday()`, pero no `settimeofday()`. POSIX.1-2008 XSI declaró obsoleta `gettimeofday()` y recomendó utilizar `clock_gettime(2)` en su lugar. Asimismo, se debería utilizar `clock_settime(2)` en lugar de `settimeofday()`. POSIX.1-2024 retiró `gettimeofday()`.

Tradicionalmente, los campos de `struct timeval` eran de tipo `long`.

### El campo tz_dsttime

Con glibc y un núcleo distinto de Linux, `gettimeofday()` asigna un valor distinto de cero al campo `tz_dsttime` de `struct timezone` si en la zona horaria actual se ha aplicado alguna vez o se aplicará alguna regla de horario de verano. En ese sentido, refleja exactamente el significado de `daylight(3)` para la zona actual. En Linux con glibc, ni `settimeofday()` ni `gettimeofday()` han utilizado nunca el valor de ese campo. Lo que sigue tiene interés exclusivamente histórico.

En sistemas antiguos, `tz_dsttime` contiene una constante simbólica que indica en qué parte del año rige el horario de verano. Su valor permanece fijo todo el año. Solo selecciona un algoritmo, sin indicar si el horario de verano está vigente en ese momento. Se definieron los siguientes algoritmos.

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

Resultó imposible determinar el periodo de aplicación del horario de verano mediante un algoritmo sencillo por país, pues depende de decisiones políticas imprevisibles. Por ello se abandonó este método de representación de las zonas horarias.

## Notas

La hora devuelta por `gettimeofday()` se ve afectada por saltos discontinuos en la hora del sistema, por ejemplo, cuando el administrador la cambia manualmente. Si necesita un reloj que avance de forma monótona, véase `clock_gettime(2)`.

Las macros para operar con estructuras `timeval` se describen en `timeradd(3)`.

## Véase también

`date(1)`, `adjtimex(2)`, `clock_gettime(2)`, `time(2)`, `ctime(3)`, `ftime(3)`, `timeradd(3)`, `capabilities(7)`, `time(7)`, `vdso(7)`, `hwclock(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
