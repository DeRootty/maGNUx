# adjtimex(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/adjtimex.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-046.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright 2014-2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/adjtimex.2`; SHA-256 `dda568d436016a32e5b40c84439123d7c004194729d9f99fc78e6a9fe1940e0a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

**Nota editorial de navegación (26-12-2026):** el enlace histórico al BIPM en el original roff es `http://www.bipm.org/en/bipm/tai/tai.html`; no se pudo recuperar esa ruta en el control HTTP. El vínculo de consulta enlaza a la página oficial vigente sobre metrología del tiempo, que explica la relación TAI–UTC. Se conserva el original, sin alterar la traducción semántica.

## Nombre

`adjtimex, clock_adjtime, ntp_adjtime` - ajustar el reloj del núcleo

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

Linux utiliza el algoritmo de ajuste del reloj de David L. Mills (véase la RFC 5905). La llamada al sistema `adjtimex()` lee los parámetros de ajuste de este algoritmo y, opcionalmente, los modifica. Recibe un puntero a una estructura `timex`, actualiza los parámetros del núcleo a partir de los campos seleccionados y devuelve en la misma estructura los valores actuales del núcleo. La estructura se declara de la siguiente forma.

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

El campo `modes` determina qué parámetros se deben modificar, si procede. Como se explica más adelante, `ntp_adjtime()` emplea constantes equivalentes con nombres distintos. La máscara `modes` se forma mediante el OR bit a bit de cero o más de los siguientes bits.

| Bit | Efecto |
|---|---|
| `ADJ_OFFSET` | Fija el desfase del reloj a partir de `buf.offset`. Desde Linux 2.6.26, el valor se limita al intervalo `(-0.5s, +0.5s)`. Los núcleos anteriores devuelven el error `EINVAL` si se excede el intervalo. |
| `ADJ_FREQUENCY` | Fija la desviación de frecuencia a partir de `buf.freq`. Desde Linux 2.6.26, el valor se limita al intervalo `(-32768000, +32768000)`. En núcleos anteriores, un valor fuera del intervalo produce `EINVAL`. |
| `ADJ_MAXERROR` | Fija el error temporal máximo a partir de `buf.maxerror`. |
| `ADJ_ESTERROR` | Fija el error temporal estimado a partir de `buf.esterror`. |
| `ADJ_STATUS` | Establece los bits de estado del reloj a partir de `buf.status`. Se describen más adelante. |
| `ADJ_TIMECONST` | Fija la constante de tiempo del bucle de enganche de fase (PLL) a partir de `buf.constant`. Si el indicador de estado `STA_NANO` está desactivado, el núcleo suma 4 a este valor. |
| `ADJ_SETOFFSET` (desde Linux 2.6.39) | Suma `buf.time` a la hora actual. Si `buf.status` incluye el indicador `ADJ_NANO`, se interpreta `buf.time.tv_usec` en nanosegundos. En caso contrario, se interpreta en microsegundos. |

El valor de `buf.time` es la suma de sus dos campos, pero `buf.time.tv_usec` siempre debe ser mayor o igual que cero. El siguiente ejemplo muestra cómo normalizar un `timeval` con resolución de nanosegundos.

```
while (buf.time.tv_usec < 0) {

    buf.time.tv_sec  -= 1;

    buf.time.tv_usec += 1000000000;
}
    
```

| Bit | Efecto |
|---|---|
| `ADJ_MICRO` (desde Linux 2.6.26) | Selecciona la resolución de microsegundos. |
| `ADJ_NANO` (desde Linux 2.6.26) | Selecciona la resolución de nanosegundos. Solo se debe especificar uno de los dos indicadores `ADJ_MICRO` y `ADJ_NANO`. |
| `ADJ_TAI` (desde Linux 2.6.26) | Fija el desfase del tiempo atómico internacional (TAI) a partir de `buf.constant`. No debe combinarse con `ADJ_TIMECONST`, pues ambos modos utilizan el mismo campo. El [BIPM](https://www.bipm.org/en/time-metrology) explica el TAI y su diferencia con el UTC. |
| `ADJ_TICK` | Fija la duración de un pulso del reloj a partir de `buf.tick`. |

También puede asignarse a `modes` una de las dos máscaras de varios bits que se describen a continuación. En ese caso no se deben especificar otros bits en `modes`.

- `ADJ_OFFSET_SINGLESHOT` reproduce el comportamiento tradicional de `adjtime(3)`. Ajusta la hora gradualmente en la cantidad de microsegundos indicada en `buf.offset`.
- `ADJ_OFFSET_SS_READ` devuelve en `buf.offset` la cantidad de tiempo que aún queda por ajustar tras una operación `ADJ_OFFSET_SINGLESHOT` anterior. Esta función se incorporó en Linux 2.6.24, pero solo funciona correctamente desde Linux 2.6.28.

Los usuarios ordinarios solo pueden asignar a `modes` el valor 0 o `ADJ_OFFSET_SS_READ`. Solo el superusuario puede modificar los parámetros.

El campo `buf.status` es una máscara que permite establecer o consultar los bits de estado de la implementación de NTP. Algunos admiten lectura y escritura, mientras que otros son de solo lectura.

| Bit | Acceso | Significado |
|---|---|---|
| `STA_PLL` | Lectura y escritura | Habilita las actualizaciones del PLL mediante `ADJ_OFFSET`. |
| `STA_PPSFREQ` | Lectura y escritura | Habilita la regulación de la frecuencia mediante una señal de un pulso por segundo (PPS). |
| `STA_PPSTIME` | Lectura y escritura | Habilita la regulación de la hora mediante PPS. |
| `STA_FLL` | Lectura y escritura | Selecciona el modo de bucle de enganche de frecuencia (FLL). |
| `STA_INS` | Lectura y escritura | Inserta un segundo intercalar después del último segundo del día UTC y alarga en un segundo el último minuto. La inserción se repite a diario mientras el bit siga activado. |
| `STA_DEL` | Lectura y escritura | Suprime el último segundo del día UTC como ajuste de segundo intercalar. La supresión se repite a diario mientras el bit siga activado. |
| `STA_UNSYNC` | Lectura y escritura | El reloj no está sincronizado. |
| `STA_FREQHOLD` | Lectura y escritura | Mantiene la frecuencia. Normalmente, `ADJ_OFFSET` también introduce una pequeña corrección amortiguada de la frecuencia. Una llamada corrige el desfase actual y, al repetir las correcciones en el mismo sentido, los pequeños ajustes de frecuencia se acumulan y corrigen la deriva a largo plazo. Este indicador impide ese pequeño ajuste de frecuencia al corregir el desfase con `ADJ_OFFSET`. |
| `STA_PPSSIGNAL` | Solo lectura | Hay una señal PPS válida. |
| `STA_PPSJITTER` | Solo lectura | La fluctuación rápida (*jitter*) de la señal PPS ha superado el límite. |
| `STA_PPSWANDER` | Solo lectura | La deriva lenta (*wander*) de la señal PPS ha superado el límite. |
| `STA_PPSERROR` | Solo lectura | Error de calibración de la señal PPS. |
| `STA_CLOCKERR` | Solo lectura | Fallo del hardware del reloj. |
| `STA_NANO` (desde Linux 2.6.26) | Solo lectura | Resolución en microsegundos (0) o nanosegundos (1). Se activa con `ADJ_NANO` y se desactiva con `ADJ_MICRO`. |
| `STA_MODE` (desde Linux 2.6.26) | — | Modo de enganche de fase (0) o de frecuencia (1). |
| `STA_CLK` (desde Linux 2.6.26) | Solo lectura | Fuente del reloj A (0) o B (1). Actualmente no se utiliza. |

Los intentos de modificar los bits de solo lectura de `status` se ignoran sin aviso.

### `clock_adjtime()`

La llamada al sistema `clock_adjtime()`, incorporada en Linux 2.6.39, funciona como `adjtimex()` y admite un argumento adicional, `clk_id`, que identifica el reloj sobre el que se desea actuar.

### `ntp_adjtime()`

La función de biblioteca `ntp_adjtime()`, descrita en la «Kernel Application Program API» (KAPI) de NTP, ofrece una interfaz más portable para realizar la misma tarea que `adjtimex()`. Ambas son idénticas salvo por estas diferencias.

- Las constantes de `modes` llevan el prefijo `MOD_` en vez de `ADJ_`. Conservan los sufijos, como en `MOD_OFFSET` y `MOD_FREQUENCY`, con las excepciones siguientes.
- `MOD_CLKA` equivale a `ADJ_OFFSET_SINGLESHOT`.
- `MOD_CLKB` equivale a `ADJ_TICK`.
- No hay equivalente de `ADJ_OFFSET_SS_READ`, que la KAPI no describe.

## Valor de retorno

En caso de éxito, `adjtimex()` y `ntp_adjtime()` devuelven uno de los siguientes estados del reloj.

| Estado | Significado |
|---|---|
| `TIME_OK` | El reloj está sincronizado y no hay ajustes de segundos intercalares pendientes. |
| `TIME_INS` | Se añadirá un segundo intercalar al final del día UTC. |
| `TIME_DEL` | Se suprimirá un segundo al final del día UTC. |
| `TIME_OOP` | Se está insertando un segundo intercalar. |
| `TIME_WAIT` | Ha terminado la inserción o supresión. Se devuelve este valor hasta que la siguiente operación `ADJ_STATUS` desactive los indicadores `STA_INS` y `STA_DEL`. |
| `TIME_ERROR` | El reloj del sistema no está sincronizado con un servidor fiable. |

Se devuelve `TIME_ERROR` si se cumple cualquiera de estas condiciones.

- Está activo `STA_UNSYNC` o `STA_CLOCKERR`.
- `STA_PPSSIGNAL` está desactivado y está activo al menos uno de los indicadores `STA_PPSFREQ` y `STA_PPSTIME`.
- Están activos tanto `STA_PPSTIME` como `STA_PPSJITTER`.
- Está activo `STA_PPSFREQ` y también lo está al menos uno de los indicadores `STA_PPSWANDER` y `STA_PPSJITTER`.

Por compatibilidad con versiones anteriores, `TIME_BAD` es sinónimo de `TIME_ERROR`.

Desde Linux 3.4, la llamada opera de forma asíncrona y el valor devuelto normalmente no refleja un cambio de estado provocado por la propia llamada.

Si fallan, estas llamadas devuelven `-1` y asignan a `errno` el valor que indica el error.

## Errores

| Error | Causa |
|---|---|
| `EFAULT` | `buf` no apunta a memoria en la que se pueda escribir. |
| `EINVAL` (antes de Linux 2.6.26) | Se intentó asignar a `buf.freq` un valor fuera del intervalo `(-33554432, +33554432)`. |
| `EINVAL` (antes de Linux 2.6.26) | Se intentó asignar a `buf.offset` un valor fuera del intervalo permitido. Antes de Linux 2.0 era `(-131072, +131072)`. A partir de Linux 2.0 era `(-512000, +512000)`. |
| `EINVAL` | Se intentó asignar a `buf.status` un valor distinto de los enumerados anteriormente. |
| `EINVAL` | El `clk_id` pasado a `clock_adjtime()` no es válido. El identificador positivo de reloj fijado en el código al estilo de System V está fuera de rango o el `clk_id` dinámico no hace referencia a una instancia válida de un objeto de reloj. Véase `clock_gettime(2)` sobre los relojes dinámicos. |
| `EINVAL` | Se intentó asignar a `buf.tick` un valor fuera del intervalo de `900000/HZ` a `1100000/HZ`. `HZ` es la frecuencia de las interrupciones del temporizador del sistema. |
| `ENODEV` | El dispositivo que admite conexión en caliente (por ejemplo, USB) identificado por un `clk_id` dinámico desapareció después de abrirse su dispositivo de caracteres. Véase `clock_gettime(2)` sobre los relojes dinámicos. |
| `EOPNOTSUPP` | El reloj identificado por `clk_id` no admite ajustes. |
| `EPERM` | `buf.modes` no vale ni 0 ni `ADJ_OFFSET_SS_READ` y quien llama carece de privilegios suficientes. En Linux se requiere la capacidad `CAP_SYS_TIME`. |

## Atributos

Los términos de esta sección se explican en `attributes(7)`.

| Interfaz | Atributo | Valor |
|---|---|---|
| `ntp_adjtime()` | Seguridad entre hilos | `MT-Safe` |

## Estándares

`adjtimex()` y `clock_adjtime()` son específicas de Linux.

La API preferida para el demonio NTP es `ntp_adjtime()`.

## Notas

En `struct timex`, los campos `freq`, `ppsfreq` y `stabil` se expresan en partes por millón (ppm) con 16 bits de parte fraccionaria. El valor 1 en cualquiera de ellos representa 2⁻¹⁶ ppm y 2¹⁶ = 65536 representa 1 ppm. Esto se aplica tanto a los valores de entrada (en el caso de `freq`) como a los de salida.

El núcleo procesa los ajustes de segundo intercalar solicitados con `STA_INS` y `STA_DEL` en el contexto del temporizador. Por ello, la inserción o supresión se produce una vez transcurrido un pulso de reloj desde el comienzo del segundo.

## Véase también

`clock_gettime(2)`, `clock_settime(2)`, `settimeofday(2)`, `adjtime(3)`, `ntp_gettime(3)`, `capabilities(7)`, `time(7)`, `adjtimex(8)`, `hwclock(8)`

[NTP "Kernel Application Program Interface"](http://www.slac.stanford.edu/comp/unix/package/rtems/src/ssrlApps/ntpNanoclock/api.htm)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
