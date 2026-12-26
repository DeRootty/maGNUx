# getitimer(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getitimer.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-025.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1993, Darren Senn <sinster@scintilla.santa-clara.ca.us>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: Permiso literal FREELY_REDISTRIBUTABLE (original adjunto: modificación y redistribución libres; sin SPDX declarado).

Fuente exacta: `man/man2/getitimer.2`; SHA-256 `9e16d0bd86414191b3e1a2777b18e3371e3416de36009e1eb7ab47ad742e0179`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getitimer`, `setitimer` — consultar o establecer el valor de un temporizador de intervalos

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

Estas llamadas permiten acceder a temporizadores de intervalos, que vencen por primera vez en un momento futuro y después, opcionalmente, a intervalos regulares. Al vencer, el temporizador genera una señal para el proceso invocante y se recarga con el intervalo indicado si este es distinto de cero.

El argumento `which` selecciona uno de tres tipos de temporizador. Cada uno descuenta tiempo de un reloj distinto y genera una señal diferente en cada vencimiento.

- `ITIMER_REAL` descuenta tiempo real (tiempo de reloj de pared) y genera `SIGALRM`.
- `ITIMER_VIRTUAL` descuenta el tiempo de CPU consumido en modo usuario por todos los hilos del proceso y genera `SIGVTALRM`.
- `ITIMER_PROF` descuenta el tiempo total de CPU, tanto de usuario como de sistema, consumido por todos los hilos del proceso y genera `SIGPROF`. Junto con `ITIMER_VIRTUAL` permite analizar el consumo de CPU del proceso en modo usuario y en modo sistema.

Cada proceso dispone de un solo temporizador de cada tipo. Las siguientes estructuras definen sus valores.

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

### getitimer()

`getitimer()` deposita el valor actual del temporizador seleccionado por `which` en el búfer al que apunta `curr_value`.

La subestructura `it_value` contiene el tiempo restante hasta el próximo vencimiento. Este valor disminuye durante la cuenta atrás y vuelve a tomar el valor de `it_interval` al vencer. Si los dos campos de `it_value` valen cero, el temporizador está desactivado.

La subestructura `it_interval` contiene el intervalo del temporizador. Si sus dos campos valen cero, el temporizador es de un solo disparo, es decir, vence una sola vez.

### setitimer()

`setitimer()` activa o desactiva el temporizador seleccionado por `which` asignándole el valor indicado en `new_value`. Si `old_value` es distinto de `NULL`, el búfer al que apunta recibe el valor anterior del temporizador, con la misma información que devuelve `getitimer()`.

Si al menos uno de los dos campos de `new_value.it_value` es distinto de cero, el temporizador se activa para vencer por primera vez al cabo del tiempo indicado. Si ambos valen cero, se desactiva.

`new_value.it_interval` determina el nuevo intervalo del temporizador. Si sus dos subcampos valen cero, el temporizador es de un solo disparo.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. Alguno de los punteros `new_value`, `old_value` o `curr_value` no es válido.
- `EINVAL`. `which` no es `ITIMER_REAL`, `ITIMER_VIRTUAL` ni `ITIMER_PROF`, o bien, desde Linux 2.6.22, algún campo `tv_usec` de la estructura a la que apunta `new_value` queda fuera del intervalo [0, 999999].

## Versiones

Los estándares no especifican el significado de la siguiente llamada.

```
setitimer(which, NULL, &old_value);
```

Muchos sistemas, entre ellos Solaris, los BSD y quizá otros, la consideran equivalente a la siguiente consulta.

```
getitimer(which, &old_value);
```

Linux la interpreta como si todos los campos de `new_value` valieran cero, lo que desactiva el temporizador. Evite esta particularidad de Linux. Es innecesaria y carece de portabilidad.

## Estándares

Ninguno.

## Historia

4.2BSD, SVr4, SUSv1 y POSIX.1-2001. POSIX.1-2008 declaró obsoletas `getitimer()` y `setitimer()` y recomendó utilizar la API de temporizadores POSIX (`timer_gettime(2)`, `timer_settime(2)`, etc.). POSIX.1-2024 retiró ambas funciones.

## Notas

Los temporizadores nunca vencen antes del instante solicitado, aunque pueden vencer un poco después según la resolución del temporizador del sistema y la carga del sistema (véase `time(7)`). Véase también Fallos. Si el temporizador vence mientras el proceso está activo, como ocurre siempre con `ITIMER_VIRTUAL`, la señal se entrega en cuanto se genera.

Un hijo creado mediante `fork(2)` no hereda los temporizadores de intervalos de su padre. Estos temporizadores se conservan al ejecutar `execve(2)`.

POSIX.1 deja sin especificar la interacción de `setitimer()` con `alarm(2)`, `sleep(3)` y `usleep(3)`.

## Fallos

La generación y la entrega de una señal son sucesos distintos. Para cada proceso solo puede quedar pendiente una instancia de cada señal enumerada anteriormente. Con una carga muy elevada, un temporizador `ITIMER_REAL` puede vencer antes de que se haya entregado la señal del vencimiento anterior. En ese caso se pierde la segunda señal.

Antes de Linux 2.6.16, los valores de los temporizadores se representaban en jiffies. Si el valor solicitado, expresado en jiffies, superaba `MAX_SEC_IN_JIFFIES` (definido en `include/linux/jiffies.h`), se truncaba sin aviso a ese máximo. En Linux/i386, donde desde Linux 2.6.13 el jiffy predeterminado es de 0,004 segundos, el límite equivalía aproximadamente a 99,42 días. Desde Linux 2.6.16, el núcleo utiliza otra representación interna del tiempo y se ha eliminado ese límite.

En ciertos sistemas, incluido i386, un fallo de los núcleos anteriores a Linux 2.6.12 podía adelantar el vencimiento hasta un jiffy en determinadas circunstancias. Se corrigió en Linux 2.6.12.

Según POSIX.1-2001, `setitimer()` debería fallar si un valor de `tv_usec` queda fuera del intervalo [0, 999999]. Hasta Linux 2.6.21 inclusive, Linux ajustaba sin aviso el valor de segundos correspondiente en vez de indicar un error. Desde Linux 2.6.22 se corrigió esa desviación del estándar y un valor incorrecto de `tv_usec` produce `EINVAL`.

## Véase también

`gettimeofday(2)`, `sigaction(2)`, `signal(2)`, `timer_create(2)`, `timerfd_create(2)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
