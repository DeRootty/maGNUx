# clock_nanosleep(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/clock_nanosleep.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-031.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/clock_nanosleep.2`; SHA-256 `85c8265dd3300a492dbf0c54ef99666adb8a1184d8b33da98f3c63b105698d8e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`clock_nanosleep` — suspender un hilo con alta resolución y un reloj seleccionable

## Biblioteca

Desde glibc 2.17, biblioteca estándar de C (`libc`, `-lc`).

Antes de glibc 2.17, biblioteca de tiempo real (`librt`, `-lrt`).

## Sinopsis

`#include <time.h>`

```
int clock_nanosleep(clockid_t clockid, int flags,
                    const struct timespec *t,
                    struct timespec *_Nullable remain);
```

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`clock_nanosleep()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

Al igual que `nanosleep(2)`, `clock_nanosleep()` permite suspender el hilo que llama durante un intervalo especificado con precisión de nanosegundos. Además, permite elegir el reloj con el que se mide la espera e indicar una duración relativa o un instante absoluto.

Los tiempos que recibe y devuelve la llamada se expresan mediante estructuras `timespec(3)`.

El argumento `clockid` selecciona el reloj que mide la espera. Admite los siguientes valores.

- `CLOCK_REALTIME`. Reloj de tiempo real ajustable y común a todo el sistema.
- `CLOCK_TAI` (desde Linux 3.10). Reloj común a todo el sistema que se deriva de la hora civil y cuenta los segundos intercalares.
- `CLOCK_MONOTONIC`. Reloj no ajustable y monótonamente creciente. Mide el tiempo desde un instante pasado no especificado que permanece fijo tras el arranque.
- `CLOCK_BOOTTIME` (desde Linux 2.6.39). Equivale a `CLOCK_MONOTONIC`, con la diferencia de que también incluye el tiempo que el sistema permanece suspendido.
- `CLOCK_PROCESS_CPUTIME_ID`. Reloj por proceso que el original describe como ajustable. Mide el tiempo de CPU consumido por todos los hilos del proceso.

Véase `clock_getres(2)` para más detalles sobre estos relojes. También se pueden pasar en `clockid` los identificadores de reloj de CPU que devuelven `clock_getcpuclockid(3)` y `pthread_getcpuclockid(3)`.

Si `flags` vale 0, `t` indica un intervalo relativo al valor actual del reloj seleccionado por `clockid`.

Si `flags` vale `TIMER_ABSTIME`, `t` indica un instante absoluto según el reloj seleccionado. Si ese instante es anterior o igual al valor actual del reloj, `clock_nanosleep()` retorna inmediatamente sin suspender el hilo.

`clock_nanosleep()` suspende el hilo hasta que se cumpla al menos el tiempo indicado en `t` o se entregue una señal que provoque la ejecución de un manejador de señales o la terminación del proceso.

Si un manejador de señales interrumpe la llamada, `clock_nanosleep()` devuelve `EINTR`. Además, si `remain` es distinto de `NULL` y `flags` no era `TIMER_ABSTIME`, se guarda en `remain` el tiempo que faltaba por esperar. Con ese valor puede volver a llamarse a `clock_nanosleep()` para completar la espera relativa.

## Valor de retorno

Si se completa la espera solicitada, `clock_nanosleep()` devuelve 0. Si un manejador de señales interrumpe la llamada o se produce un error, devuelve directamente uno de los números de error positivos del apartado siguiente.

## Errores

- `EFAULT`. `t` o `remain` especificaba una dirección no válida.
- `EINTR`. Un manejador de señales interrumpió la espera. Véase `signal(7)`.
- `EINVAL`. `tv_nsec` quedaba fuera del intervalo [0, 999999999] o `tv_sec` era negativo.
- `EINVAL`. `clockid` no era válido. No se admite `CLOCK_THREAD_CPUTIME_ID` como valor de `clockid`.
- `ENOTSUP`. El núcleo no admite esperas con el reloj identificado por `clockid`.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001. Linux 2.6, glibc 2.1.

## Notas

Si el intervalo de `t` no es múltiplo exacto de la unidad mínima del reloj subyacente (véase `time(7)`), se redondea hacia arriba hasta el siguiente múltiplo. Una vez terminada la espera, la CPU aún puede tardar en quedar libre para volver a ejecutar el hilo.

Un plazo absoluto ayuda a evitar los problemas de deriva del temporizador descritos en `nanosleep(2)`. Estos se agravan cuando un programa intenta reanudar una espera relativa interrumpida repetidamente por señales. Para esperar un intervalo relativo sin acumular esa deriva, se consulta el reloj deseado mediante `clock_gettime(2)`, se suma el intervalo al valor obtenido y se llama a `clock_nanosleep()` con `TIMER_ABSTIME`.

Tras la interrupción por un manejador de señales, `clock_nanosleep()` nunca se reinicia automáticamente, incluso si se utilizó el indicador `SA_RESTART` de `sigaction(2)`.

Cuando `flags` vale `TIMER_ABSTIME`, el argumento `remain` no se utiliza ni se necesita. Para reanudar una espera absoluta basta con repetir la llamada con el mismo `t`.

POSIX.1 establece que `clock_nanosleep()` no altera las disposiciones de las señales ni la máscara de señales.

Según POSIX.1, si se modifica `CLOCK_REALTIME` mediante `clock_settime(2)`, el nuevo valor determina cuándo se despertará un hilo bloqueado en una espera absoluta de `clock_nanosleep()` con ese reloj. Si el nuevo valor supera el instante final de la espera, la llamada retorna inmediatamente.

POSIX.1 también establece que cambiar `CLOCK_REALTIME` mediante `clock_settime(2)` no afecta a un hilo bloqueado en una espera relativa de `clock_nanosleep()`.

## Véase también

`clock_getres(2)`, `nanosleep(2)`, `restart_syscall(2)`, `timer_create(2)`, `sleep(3)`, `timespec(3)`, `usleep(3)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
