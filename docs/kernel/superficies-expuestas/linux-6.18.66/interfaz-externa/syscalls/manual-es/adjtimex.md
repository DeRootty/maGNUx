# adjtimex(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/adjtimex.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright 2014-2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/adjtimex.2`; SHA-256 `dda568d436016a32e5b40c84439123d7c004194729d9f99fc78e6a9fe1940e0a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`adjtimex, clock_adjtime, ntp_adjtime` - reloj de núcleo de melodía

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/timex.h>
```

```
int adjtimex(struct timex *buf);
```

```
int clock_adjtime(clockid_t clk_id, struct timex *buf);
```

```
int ntp_adjtime(struct timex *buf);
```

## Descripción

Linux utiliza el algoritmo de ajuste del reloj David L. Mills (ver `RFC` 5905). El sistema llama `adjtimex()` lee y establece opcionalmente parámetros de ajuste para este algoritmo. Se necesita un puntero a una estructura `timex`, actualiza los parámetros del kernel de los valores de campo (seleccionados) y devuelve la misma estructura actualizada con los valores del kernel actual.

```
struct timex {

    int  modes;      /* Mode selector */

    long offset;     /* Time offset; nanoseconds, if STA_NANO

                        status flag is set, otherwise

                        microseconds */

    long freq;       /* Frequency offset; see NOTES for units */

    long maxerror;   /* Maximum error (microseconds) */

    long esterror;   /* Estimated error (microseconds) */

    int  status;     /* Clock command/status */

    long constant;   /* PLL (phase-locked loop) time constant */

    long precision;  /* Clock precision

                        (microseconds, read-only) */

    long tolerance;  /* Clock frequency tolerance (read-only);

                        see NOTES for units */

    struct timeval time;

                     /* Current time (read-only, except for

                        ADJ_SETOFFSET); upon return, time.tv_usec

                        contains nanoseconds, if STA_NANO status

                        flag is set, otherwise microseconds */

    long tick;       /* Microseconds between clock ticks */

    long ppsfreq;    /* PPS (pulse per second) frequency

                        (read-only); see NOTES for units */

    long jitter;     /* PPS jitter (read-only); nanoseconds, if

                        STA_NANO status flag is set, otherwise

                        microseconds */

    int  shift;      /* PPS interval duration

                        (seconds, read-only) */

    long stabil;     /* PPS stability (read-only);

                        see NOTES for units */

    long jitcnt;     /* PPS count of jitter limit exceeded

                        events (read-only) */

    long calcnt;     /* PPS count of calibration intervals

                        (read-only) */

    long errcnt;     /* PPS count of calibration errors

                        (read-only) */

    long stbcnt;     /* PPS count of stability limit exceeded

                        events (read-only) */

    int tai;         /* TAI offset, as set by previous ADJ_TAI

                        operation (seconds, read-only,

                        since Linux 2.6.26) */

    /* Further padding bytes to allow for future expansion */
};
```

El campo `modes` determina qué parámetros, si los hay, establecer. (Como se describe más adelante en esta página, las constantes utilizadas para `ntp_adjtime()` son equivalentes pero de diferente nombre).Es una máscara de bit que contiene una combinación de bitwise OR de cero o más de los siguientes bits:

`ADJ_OFFSET`

: Establecer tiempo offset desde `buf.offset`. Desde Linux 2.6.26, el valor suministrado se sujeta a la gama (-0.5s, +0.5s). En núcleos antiguos, se produce un error `EINVAL` si el valor suministrado está fuera de rango.

`ADJ_FREQUENCY`

: Ajuste la frecuencia offset de `buf.freq`. Desde Linux 2.6.26, el valor suministrado se sujeta a la gama (-32768000, +32768000). En núcleos antiguos, se produce un error `EINVAL` si el valor suministrado está fuera de rango.

`ADJ_MAXERROR`

: Establecer el error de tiempo máximo de `buf.maxerror`.

`ADJ_ESTERROR`

: Establecer el error de tiempo estimado de `buf.esterror`.

`ADJ_STATUS`

: Establecer el estado del reloj bits de `buf.status`. A continuación se proporciona una descripción de estos bits.

`ADJ_TIMECONST`

: Establecer `PLL` tiempo constante desde `buf.constant`. Si el indicador `STA_NANO` (ver abajo) es clara, el kernel añade 4 a este valor.

`ADJ_SETOFFSET` (desde Linux 2.6.39)

: Agregue `buf.time` al momento actual. Si `buf.status` incluye el indicador `ADJ_NANO`, entonces `buf.time.tv_usec` se interpreta como un valor nanosegundo; de lo contrario se interpreta como microsegundos.

: El valor de `buf.time` es la suma de sus dos campos, pero el campo `buf.time.tv_usec` debe ser siempre no negativo. El siguiente ejemplo muestra cómo normalizar un `timeval` con resolución nanosegundo. :

```
while (buf.time.tv_usec < 0) {

    buf.time.tv_sec  -= 1;

    buf.time.tv_usec += 1000000000;
}
    
```

`ADJ_MICRO` (desde Linux 2.6.26)

: Seleccione la resolución del microsegundo.

`ADJ_NANO` (desde Linux 2.6.26)

: Seleccione la resolución nanosegundo. Sólo se debe especificar una de `ADJ_MICRO` y `ADJ_NANO`.

`ADJ_TAI` (desde Linux 2.6.26)

: Juego `TAI` (tiempo internacional atómico) offset desde `buf.constant`.

: `ADJ_TAI` no debe ser utilizado en conjunto con `ADJ_TIMECONST`, ya que este último modo también emplea el campo `buf.constant`.

: Para una explicación completa de `TAI` y la diferencia entre `TAI` y `UTC`, vea [*BIPM*](http://www.bipm.org/en/bipm/tai/tai.html)

`ADJ_TICK`

: Establecer valor de garrapatas desde `buf.tick`.

Alternativamente, `modes` puede ser especificado como cualquiera de los siguientes valores (mascara multibit), en cuyo caso no se deben especificar otros bits en `modes`:

`ADJ_OFFSET_SINGLESHOT`

: `adjtime(3)`: (gradualmente) ajuste tiempo por valor especificado en `buf.offset`, que especifica un ajuste en microsegundos.

`ADJ_OFFSET_SS_READ` (funcional desde Linux 2.6.28)

: Regresar (en `buf.offset`) la cantidad restante de tiempo para ser ajustada después de una operación `ADJ_OFFSET_SINGLESHOT` anterior. Esta característica se agregó en Linux 2.6.24, pero no funcionó correctamente hasta Linux 2.6.28.

Los usuarios ordinarios están restringidos a un valor de 0 o `ADJ_OFFSET_SS_READ` para `modes`. Sólo el superusuario puede establecer cualquier parámetro.

El campo `buf.status` es una máscara de bits que se utiliza para configurar y/o recuperar los bits de estado asociados con la implementación `NTP`. Algunos bits en la máscara son tanto legibles como estables, mientras que otros son sólo lectura.

`STA_PLL` (read-write)

: Activar actualizaciones de bucles bloqueados por fase (`PLL`) a través de `ADJ_OFFSET`.

`STA_PPSFREQ` (read-write)

: Permite `PPS` (pulse-per-second) disciplina de frecuencia.

`STA_PPSTIME` (read-write)

: Permite `PPS` disciplina temporal.

`STA_FLL` (read-write)

: Seleccione el modo de bucle bloqueado por frecuencia (`FLL`).

`STA_INS` (read-write)

: Insertar un salto segundo después del último segundo del `UTC` día, ampliando así el último minuto del día por un segundo. La inserción de segundo salto se producirá cada día, siempre y cuando esta indicador permanezca fija.

`STA_DEL` (read-write)

: Eliminar un salto segundo en el último segundo del día `UTC`. El segundo salto de eliminación se producirá cada día, siempre y cuando esta indicador permanezca fija.

`STA_UNSYNC` (read-write)

: Reloj desnronizado.

`STA_FREQHOLD` (read-write)

: Frecuencia de retención. Normalmente se hacen ajustes a través de `ADJ_OFFSET` resultado en ajustes de frecuencia amortiguados también se están haciendo. Por lo tanto, una sola llamada corrige el offset actual, pero como se hacen repetidamente los offsets en la misma dirección, los ajustes de frecuencia pequeña se acumularán para fijar el corte a largo plazo.

: Esta indicador evita que se haga el ajuste de frecuencia pequeña al corregir un valor `ADJ_OFFSET`.

`STA_PPSSIGNAL` (sólo para leer)

: Está presente una señal válida `PPS` (pulse-per-second).

`STA_PPSJITTER` (sólo para leer)

: `PPS` señal jitter superó.

`STA_PPSWANDER` (sólo para leer)

: `PPS` señal vagabunda.

`STA_PPSERROR` (sólo para leer)

: error de calibración de señal `PPS`.

`STA_CLOCKERR` (sólo para leer)

: Cierra la falla del hardware.

`STA_NANO` (sólo lectura; desde Linux 2.6.26)

: Resolución (0 = microsegundo, 1 = nanosegundos). Se establece a través de `ADJ_NANO`, despejado a través de `ADJ_MICRO`.

`STA_MODE` (desde Linux 2.6.26)

: Modo (0 = Fase de bloqueo de lazo, 1 = Frecuencia de bloqueo de la vuelta).

`STA_CLK` (sólo lectura; desde Linux 2.6.26)

: Fuente de bloqueo (0 = A, 1 = B); actualmente no utilizada.

Los intentos de establecer sólo lectura `status` bits son ignorados silenciosamente.

### `clock_adjtime` ()

La llamada al sistema `clock_adjtime()` (added in Linux 2.6.39) se comporta como `adjtimex()`, pero toma un argumento adicional `clk_id` para especificar el reloj en particular en el que actuar.

### `ntp_adjtime` ()

La función `ntp_adjtime()`teca (descrita en el `NTP` "Kernel Application Program `API`", `KAPI`) es una interfaz más portátil para realizar la misma tarea que `adjtimex()`. Aparte de los siguientes puntos, es idéntica a `adjtimex()`:

•

: Las constantes utilizadas en `modes` son prefijadas con "`MOD`_" en lugar de "`ADJ`_", y tienen los mismos sufijos (por ejemplo, `MOD_OFFSET`, `MOD_FREQUENCY`, etc.), además de las excepciones señaladas en los siguientes puntos.

•

: `MOD_CLKA` es el sinónimo de `ADJ_OFFSET_SINGLESHOT`.

•

: `MOD_CLKB` es el sinónimo de `ADJ_TICK`.

•

: El no es sinónimo de `ADJ_OFFSET_SS_READ`, que no se describe en el `KAPI`.

## Valor de retorno

En caso de éxito, `adjtimex()` y `ntp_adjtime()` devuelven el estado del reloj; es decir, uno de los siguientes valores:

`TIME_OK`

: Reloj sincronizado, sin salto de segundo ajuste pendiente.

`TIME_INS`

: Indica que un segundo salto será añadido al final del día `UTC`.

`TIME_DEL`

: Indica que un segundo salto será eliminado al final del `UTC` día.

`TIME_OOP`

: La inserción de un segundo salto está en marcha.

`TIME_WAIT`

: Se ha completado una inserción o eliminación de saltos de segundo. Este valor se devolverá hasta que la siguiente operación `ADJ_STATUS` despeje los indicadores `STA_INS` y `STA_DEL`.

`TIME_ERROR`

: El reloj del sistema no se sincroniza con un servidor confiable. Este valor se devuelve cuando cualquiera de los siguientes se mantiene fiel:

•

: Se establece `STA_UNSYNC` o `STA_CLOCKERR`.

•

: `STA_PPSSIGNAL` es clara y se establece `STA_PPSFREQ` o `STA_PPSTIME`.

•

: `STA_PPSTIME` y `STA_PPSJITTER` están ambos fijados.

•

: `STA_PPSFREQ` está establecido y se establece `STA_PPSWANDER` o `STA_PPSJITTER`.

: El nombre simbólico `TIME_BAD` es un sinónimo de `TIME_ERROR`, provisto para compatibilidad atrasada.

Tenga en cuenta que a partir de Linux 3.4, la llamada funciona de forma asincrónica y el valor de retorno generalmente no reflejará un cambio de estado causado por la llamada misma.

Al fallar, estas llamadas vuelven -1 y se establecen `errno` para indicar el error.

## Errores

`EFAULT`

: `buf` no apunta a la memoria desdichada.

`EINVAL` (antes Linux 2.6.26)

: Se intentó establecer `buf.freq` un valor fuera de la gama (-33554432, +33554432).

`EINVAL` (antes Linux 2.6.26)

: Se intentó establecer `buf.offset` a un valor fuera del rango permitido. Antes de Linux 2.0, el rango permitido era (-131072, +131072). Desde Linux 2.0 en adelante, el rango permitido era (-512000, +512000).

`EINVAL`

: Se intentó establecer `buf.status` un valor distinto a los enumerados anteriormente.

`EINVAL`

: El `clk_id` dado a `clock_adjtime()` es inválido por una de dos razones. O el valor de identificación de reloj positivo de estilo System-V está fuera de rango, o la dinámica `clk_id` no se refiere a una instancia válida de un objeto de reloj. Véase `clock_gettime(2)` para una discusión de relojes dinámicos.

`EINVAL`

: Se hizo un intento de establecer `buf.tick` a un valor fuera de la gama 900000/`HZ` a 1100000/`HZ`, donde `HZ` es el temporizador del sistema interrumpe la frecuencia.

`ENODEV`

: El dispositivo de alta velocidad (como `USB` por ejemplo) representado por una dinámica `clk_id` ha desaparecido después de que se abrió su dispositivo de carácter. Vea `clock_gettime(2)` para una discusión de relojes dinámicos.

`EOPNOTSUPP`

: El `clk_id` dado no soporta el ajuste.

`EPERM`

: `buf.modes` no es 0 ni `ADJ_OFFSET_SS_READ`, y el callador no tiene suficiente privilegio. Bajo Linux, se requiere la capacidad `CAP_SYS_TIME`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `ntp_adjtime` () | Seguridad de los panes | MT-Safe |

## Estándares

`adjtimex()`

`clock_adjtime()`

: Linux.

El `API` preferido para el daemon `NTP` es `ntp_adjtime()`.

## Notas

En la estructura `timex`, `freq`, `ppsfreq`, y `stabil` son ppm (partes por millón) con a 16- parte fraccional bit, lo que significa que un valor 1 en uno de esos campos significa realmente 2^-16 ppm, and 2^16=65536 es 1 ppm. Este es el caso de ambos valores de entrada (en el caso de `freq`) y valores de salida.

El procesamiento de salto-segundo iniciado por `STA_INS` y `STA_DEL` es hecho por el núcleo en contexto timer. Por lo tanto, se tomará una garrapata en el segundo para el salto segundo para ser insertado o eliminado.

## Véase también

`clock_gettime(2)`, `clock_settime(2)`, `settimeofday(2)`, `adjtime(3)`, `ntp_gettime(3)`, `capabilities(7)`, `time(7)`, `adjtimex(8)`, `hwclock(8)`

[NTP "Kernel Application Program Interface"](http://www.slac.stanford.edu/comp/unix/package/rtems/src/ssrlApps/ntpNanoclock/api.htm)
