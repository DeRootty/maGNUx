# getitimer(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getitimer.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Darren Senn <sinster@scintilla.santa-clara.ca.us>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2/getitimer.2`; SHA-256 `9e16d0bd86414191b3e1a2777b18e3371e3416de36009e1eb7ab47ad742e0179`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getitimer, setitimer` - obtener o establecer valor de un temporizador de intervalos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/time.h>
```

```
int getitimer(int which, struct itimerval *curr_value);
int setitimer(int which, const struct itimerval *restrict new_value,
              struct itimerval *_Nullable restrict old_value);
```

## Descripción

Estas llamadas al sistema proporcionan acceso a los temporizadores de intervalos, es decir, los temporizadores que inicialmente caducan en algún momento del futuro, y (opcionalmente) a intervalos regulares después de eso. Cuando un temporizador expira, se genera una señal para el proceso invocante, y el temporizador se restablece al intervalo especificado (si el intervalo es no cero).

Se proporcionan tres tipos de temporizadores, especificados a través del argumento `which`, cada uno de los cuales cuenta con un reloj diferente y genera una señal diferente en la caducidad del temporizador:

`ITIMER_REAL`

: Este temporizador cuenta en tiempo real (es decir, reloj de pared). En cada caducidad, se genera una señal `SIGALRM`.

`ITIMER_VIRTUAL`

: Este temporizador descuenta el tiempo de CPU en modo usuario consumido por el proceso. (La medición incluye el tiempo de CPU consumido por todos los hilos del proceso.) En cada vencimiento se genera una señal `SIGVTALRM`.

`ITIMER_PROF`

: Este temporizador descuenta el tiempo total de CPU (es decir, tanto de usuario como de sistema) consumido por el proceso. (La medición incluye el tiempo de CPU consumido por todos los hilos del proceso.) En cada vencimiento se genera una señal `SIGPROF`.

: Junto con `ITIMER_VIRTUAL`, este temporizador se puede utilizar para perfilar el usuario y el sistema `CPU` tiempo consumido por el proceso.

Un proceso tiene sólo uno de cada uno de los tres tipos de temporizadores.

Los valores de temporizador se definen por las siguientes estructuras:

```
struct itimerval {

    struct timeval it_interval; /* Interval for periodic timer */

    struct timeval it_value;    /* Time until next expiration */
};
struct timeval {

    time_t      tv_sec;         /* seconds */

    suseconds_t tv_usec;        /* microseconds */
};
```

### `getitimer()`

La función `getitimer()` coloca el valor actual del temporizador especificado por `which` en el búfer apuntado por `curr_value`.

La subestructura `it_value` se pobla con la cantidad de tiempo restante hasta la siguiente expiración del temporizador especificado. Este valor cambia a medida que el temporizador se recuenta, y se restablecerá a `it_interval` cuando el temporizador expira. Si ambos campos de `it_value` son cero, entonces este temporizador está actualmente desarmado (inactivo).

La subestructura `it_interval` se pobla con el intervalo de tiempo. Si ambos campos de `it_interval` son cero, entonces este es un temporizador de una sola instantánea (es decir, expira sólo una vez).

### `setitimer()`

La función `setitimer()` arma o desarma el temporizador especificado por `which`, estableciendo el temporizador al valor especificado por `new_value`. Si `old_value` no es-`NULL`, el búfer que apunta se utiliza para devolver el valor anterior del temporizador (es decir, la misma información que se devuelve por `getitimer()`).

Si el campo en `new_value.it_value` es nozero, el temporizador está armado para expirar inicialmente en el momento especificado. Si ambos campos en `new_value.it_value` son cero, entonces el temporizador es desarmado.

El campo `new_value.it_interval` especifica el nuevo intervalo para el temporizador; si ambos subcampos son cero, el temporizador es de una sola instantánea.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `new_value`, `old_value`, o `curr_value` no es un puntero válido.

`EINVAL`

: `which` no es uno de `ITIMER_REAL`, `ITIMER_VIRTUAL`, o `ITIMER_PROF`; o (ya Linux 2.6.22) uno de los campos `tv_usec` en la estructura apuntada por `new_value` contiene un valor fuera del rango [0, 999999].

## Versiones

Las normas no guardan relación con el significado de la llamada:

```
setitimer(which, NULL, &old_value);
```

Muchos sistemas (Solaris, los BSD y tal vez otros) tratan esto como equivalente a:

```
getitimer(which, &old_value);
```

En Linux, se trata de equivalir a una llamada en la que los campos `new_value` son cero; es decir, el temporizador está desactivado. No utilice esta falta de Linux: no esportable e innecesario.

## Estándares

Ninguno.

## Historia

4.2BSD, SVr4, SUSv1, `POSIX.1`-2001. `POSIX.1`-2008 marcado `getitimer()` y `setitimer()` obsoleto, recomendando el uso de los temporizadores `POSIX` `API` (`timer_gettime(2)`, `timer_settime(2)`, etc.) en su lugar. `POSIX.1`-2024 se los quitó.

## Notas

Las máquinas nunca expirarán antes del tiempo solicitado, pero pueden expirar un poco (corto) de vez en cuando, lo que depende de la resolución del temporizador del sistema y de la carga del sistema; véase `time(7)`. (Pero véase `BUGS` abajo.) Si el temporizador expira mientras el proceso es activo (siempre es cierto para `ITIMER_VIRTUAL`), la señal será entregada inmediatamente cuando se genere.

Un niño creado a través de `fork(2)` no hereda los temporizadores de intervalo de su padre. Los temporizadores intervalorales se conservan a través de un `execve(2)`.

`POSIX.1` deja la interacción entre `setitimer()` y las tres interfaces `alarm(2)`, `sleep(3)`, y `usleep(3)` no especificada.

## Fallos

La generación y entrega de una señal son distintas, y sólo una instancia de cada una de las señales enumeradas anteriormente puede estar pendiente de un proceso. Bajo carga muy pesada, un temporizador `ITIMER_REAL` puede expirar antes de que la señal de una caducidad anterior haya sido entregada. La segunda señal en tal evento se perderá.

Antes de Linux 2.6.16, los valores de temporizador están representados en jiffies. Si se hace una solicitud establece un temporizador con un valor cuya representación jiffies excede `MAX_SEC_IN_JIFFIES` (definido en `include/linux/jiffies.h`), entonces el temporizador se trunca silenciosamente a este valor de techo. En Linux/i386 (donde, desde Linux 2.6.13, el jiffy predeterminado es 0.004 segundos), esto significa que el valor de techo para un temporizador es aproximadamente 99.42 días. Desde Linux 2.6.16, el núcleo utiliza una representación interna diferente para los tiempos, y este techo se elimina.

En ciertos sistemas (incluyendo i386), los kernels de Linux antes de Linux 2.6.12 tienen un error que producirá vencimientos de temporizador prematuros de hasta un jiffy bajo algunas circunstancias. Este fallo está fijado en Linux 2.6.12.

`POSIX.1`-2001 dice que `setitimer()` debe fallar si un `tv_usec` valor se especifica que está fuera del rango [0, 999999]. Sin embargo, hasta e incluyendo Linux 2.6.21, Linux no da un error, pero en cambio silenciosamente ajusta el valor de segundos correspondiente para el temporizador. 2.6.22 a continuación, esta no conformidad se ha reparado: un impropio `tv_usec` valor resultados en un `EINVAL` error.

## Véase también

`gettimeofday(2)`, `sigaction(2)`, `signal(2)`, `timer_create(2)`, `timerfd_create(2)`, `time(7)`
