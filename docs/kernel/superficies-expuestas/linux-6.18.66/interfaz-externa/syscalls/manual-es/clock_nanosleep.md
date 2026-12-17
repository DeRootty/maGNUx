# clock_nanosleep(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/clock_nanosleep.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/clock_nanosleep.2`; SHA-256 `85c8265dd3300a492dbf0c54ef99666adb8a1184d8b33da98f3c63b105698d8e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`clock_nanosleep` - sueño de alta resolución con reloj especificable

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`), desde glibc 2.17

Antes de glibc 2.17, biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

#include יtime.h

```
int clock_nanosleep(clockid_t clockid, int flags,
                    const struct timespec *t,
                    struct timespec *_Nullable remain);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`clock_nanosleep()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

Como `nanosleep(2)`, `clock_nanosleep()` permite que el hilo invocante se duerma por un intervalo especificado con nanosegundo precisión. Diferente al permitir que el callador seleccione el reloj contra el cual se debe medir el intervalo de sueño, y al permitir que el intervalo de sueño se especifique como un valor absoluto o relativo.

Los valores de tiempo pasados y devueltos por esta llamada se especifican utilizando estructuras `timespec(3)`.

El argumento `clockid` especifica el reloj contra el cual se debe medir el intervalo de sueño. Este argumento puede tener uno de los siguientes valores:

`CLOCK_REALTIME`

: Un reloj de tiempo real para todo el sistema.

`CLOCK_TAI` (desde Linux 3.10)

: Un reloj de todo el sistema se deriva del tiempo de la pared pero contando segundos de salto.

`CLOCK_MONOTONIC`

: Un reloj no ajustable, monotonicamente creciente que mide tiempo desde algún punto no especificado en el pasado que no cambia después de la puesta en marcha del sistema.

`CLOCK_BOOTTIME` (desde Linux 2.6.39)

: Identical a `CLOCK_MONOTONIC`, excepto que también incluye cualquier momento en que el sistema está suspendido.

`CLOCK_PROCESS_CPUTIME_ID`

: Un reloj de prócesis fijo que mide `CPU` tiempo consumido por todos los hilos en el proceso.

Vea `clock_getres(2)` para más detalles sobre estos relojes. Además, los IDs `CPU` de reloj devueltos por `clock_getcpuclockid(3)` y `pthread_getcpuclockid(3)` también se pueden pasar en `clockid`.

Si `flags` es 0, el valor especificado en `t` se interpreta como un intervalo relativo al valor actual del reloj especificado por `clockid`.

Si `flags` es `TIMER_ABSTIME`, entonces `t` se interpreta como un tiempo absoluto medido por el reloj, `clockid`. Si `t` es menos o igual al valor actual del reloj, entonces `clock_nanosleep()` regresa inmediatamente sin suspender el hilo invocante.

`clock_nanosleep()` suspende la ejecución del hilo invocante hasta que al menos el tiempo especificado por `t` haya transcurrido, o se envía una señal que hace que un manipulador de señal sea llamado o que rescinda el proceso.

Si la llamada es interrumpida por un manipulador de señal, `clock_nanosleep()` falla con el error `EINTR`. Además, si `remain` no es `NULL`, y `flags` no fue `TIMER_ABSTIME`, devuelve el tiempo restante sin permiso en `remain`. Este valor se puede utilizar para llamar a `clock_nanosleep()` de nuevo y completar un (relative) sueño.

## Valor de retorno

Al dormir con éxito para el intervalo solicitado, `clock_nanosleep()` devuelve 0. Si la llamada es interrumpida por un manipulador de señal o encuentra un error, entonces devuelve uno de los números de error positivos enumerados en `ERRORS`.

## Errores

`EFAULT`

: `t` o `remain` especificaron una dirección inválida.

`EINTR`

: El sueño fue interrumpido por un manipulador de señal; ver `signal(7)`.

`EINVAL`

: El valor en el campo `tv_nsec` no estaba en el rango [0, 999999999] o `tv_sec` era negativo.

`EINVAL`

: `clockid` fue inválido. (`CLOCK_THREAD_CPUTIME_ID` no es un valor permitido para `clockid`.)

`ENOTSUP`

: El núcleo no soporta dormir contra este `clockid`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001. Linux 2.6, glibc 2.1.

## Notas

Si el intervalo especificado en `t` no es un múltiplo exacto del reloj subyacente de granularidad (ver `time(7)`), entonces el intervalo será redondeado hasta el siguiente múltiplo. Además, después de que el sueño termine, puede haber un retraso antes de que el `CPU` se vuelva libre para ejecutar nuevamente el hilo invocante.

Usar un temporizador absoluto es útil para prevenir problemas de deriva de temporizador del tipo descrito en `nanosleep(2)`. (Estos problemas se exacerban en programas que intentan reiniciar un sueño relativo que se interrumpe repetidamente por señales.) Para realizar un sueño relativo que evita estos problemas, llame a `clock_gettime(2)` para el reloj deseado, agregue el intervalo deseado al valor de tiempo devuelto, y luego llame a `clock_nanosleep()` con el indicador `TIMER_ABSTIME`.

`clock_nanosleep()` nunca se reinicia después de ser interrumpido por un manipulador de señal, independientemente del uso de el indicador `sigaction(2)` `SA_RESTART`.

El argumento `remain` no se usa, e innecesario, cuando `flags` es `TIMER_ABSTIME`. (Un sueño absoluto puede ser reiniciado utilizando el mismo argumento `t`.)

`POSIX.1` especifica que `clock_nanosleep()` no tiene efecto en las disposiciones de las señales o en la máscara de señal.

`POSIX.1` especifica que después de cambiar el valor del `CLOCK_REALTIME` reloj a través de `clock_settime(2)`, el nuevo valor del reloj se utilizará para determinar el tiempo en el que un hilo bloqueado en un absoluto `clock_nanosleep()` se despertará; si el nuevo valor del reloj cae más allá del final del intervalo de sueño, entonces la llamada `clock_nanosleep()` regresará inmediatamente.

`POSIX.1` especifica que cambiar el valor del reloj `CLOCK_REALTIME` mediante `clock_settime(2)` no tendrá efecto sobre un hilo bloqueado en una llamada relativa a `clock_nanosleep()`.

## Véase también

`clock_getres(2)`, `nanosleep(2)`, `restart_syscall(2)`, `timer_create(2)`, `sleep(3)`, `timespec(3)`, `usleep(3)`, `time(7)`
