# signal(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/signal.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2000, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/signal.2`; SHA-256 `8b49c8e6502bd31f34e4372bfc8d558db9069f3f3006dcd046db4cda851ef082`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`signal` - `ANSI` C señalización de manejo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
typedef typeof(void (int))  *sighandler_t;
```

```
sighandler_t signal(int signum, sighandler_t handler);
```

## Descripción

`WARNING`: el comportamiento de `signal()` variando por `UNIX` versiones, y también ha variado históricamente a través de diferentes versiones de Linux. Evite su uso: use `sigaction(2)` En vez de eso, veamos. `Portability` abajo.

`signal()` establece la disposición de la señal `signum` a `handler`, que es o `SIG_IGN`, `SIG_DFL`, o la dirección de una función definida por programador (un "accionador de señal").

Si la señal `signum` se entrega al proceso, entonces uno de los siguientes sucede:

*

: Si la disposición se establece a `SIG_IGN`, entonces la señal es ignorada.

*

: Si la disposición se establece a `SIG_DFL`, entonces se produce la acción predeterminada asociada a la señal (ver `signal(7)`).

*

: Si la disposición se establece a una función, entonces primero se reajusta a `SIG_DFL`, o la señal se bloquea (ver `Portability` abajo), y luego `handler` se llama con argumento `signum`. Si la invocación del manejador causó que la señal se bloquee, entonces la señal se desbloquea al regresar del manejador.

Las señales `SIGKILL` y `SIGSTOP` no pueden ser capturadas o ignoradas.

## Valor de retorno

`signal()` devuelve el valor anterior del manipulador de señal. Al fallar, devuelve `SIG_ERR`, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `signum` es inválido.

## Versiones

El uso de `sighandler_t` es una extensión `GNU`, expuesta si `_GNU_SOURCE` se define; glibc también define (el `BSD`-derived) `sig_t` si `_BSD_SOURCE` (glibc 2.19 y anterior) o `_DEFAULT_SOURCE` (glibc 2.19 y posterior) se define. La definición estándar de `signal()` es:

```
typeof(void (int)) *signal(int signum, typeof(void (int)) *handler);
```

### Portabilidad

El único uso portátil de `signal()` es establecer la disposición de una señal a `SIG_DFL` o `SIG_IGN`. La semántica al utilizar `signal()` para establecer un manipulador de señal varía a través de sistemas (y `POSIX.1` permite explícitamente esta variación); no la use para este propósito.

`POSIX.1` resolvió el desorden portabilidad especificando `sigaction(2)`, que proporciona control explícito de la semántica cuando se invoca un manipulador de señal; use esa interfaz en lugar de `signal()`.

## Estándares

`C11`, `POSIX.1`-2024.

## Historia

`C89`, `POSIX.1`-2001.

En los sistemas `UNIX` originales, cuando un manejador establecido utilizando `signal()` fue invocado por la entrega de una señal, la disposición de la señal se restablecería a `SIG_DFL`, y el sistema no bloqueó la entrega de nuevos casos de la señal. Esto equivale a llamar a `sigaction(2)` con las siguientes indicadores:

```
sa.sa_flags = SA_RESETHAND | SA_NODEFER;
```

El sistema V también proporciona estos semánticos para `signal()`. Esto fue malo porque la señal podría ser entregada de nuevo antes de que el manejador tuviera la oportunidad de restablecerse. Además, las entregas rápidas de la misma señal podrían resultar en invocaciones recursivas del manejador.

`BSD` mejoró esta situación, pero lamentablemente también cambió la semántica de la `signal()` interfaz mientras lo hace. `BSD`, cuando se invoca un manipulador de señal, la disposición de señal no se resetea, y otras instancias de la señal se bloquean de ser entregados mientras el manejador está ejecutando. Además, ciertas llamadas de sistema de bloqueo se reinician automáticamente si se interrumpe por un manipulador de señal (ver `signal(7)`). El `BSD` semántica equivale a llamar `sigaction(2)` con las siguientes indicadores:

```
sa.sa_flags = SA_RESTART;
```

La situación en Linux es la siguiente:

•

: La llamada al sistema `signal()` del kernel proporciona semántica del sistema V.

•

: Por defecto, en glibc 2 y más tarde, la función `signal()` wrapper no invoca la llamada al sistema del núcleo. En cambio, llama a `sigaction(2)` utilizando indicadores que suministran `BSD` semántica. Este comportamiento predeterminado se proporciona siempre y cuando se defina una macro de prueba de características adecuadas: `_BSD_SOURCE` en glibc 2.19 y anterior o `_DEFAULT_SOURCE` en glibc 2.19 y posterior. ver `feature_test_macros(7)` para más detalles.) Si tal macro de prueba de características no se define, entonces `signal()` proporciona semántica del sistema V.

## Notas

Los efectos de `signal()` en un proceso multihilo son inespecíficos.

Según `POSIX`, el comportamiento de un proceso no se define después de que ignore a `SIGFPE`, `SIGILL`, o `SIGSEGV` señal que no fue generada por `kill(2)` o `raise(3)`. La división entero por cero tiene un resultado indefinido. En algunas arquitecturas generará una señal `SIGFPE`. (También dividir el entero más negativo por -1 puede generar `SIGFPE` señal.) Igno

Vea `sigaction(2)` para más detalles sobre lo que sucede cuando la disposición `SIGCHLD` se establece a `SIG_IGN`.

Vea `signal-safety(7)` para una lista de las funciones asinc-signal-safe que se pueden llamar de forma segura desde dentro de un controlador de señal.

## Véase también

`kill(1)`, `alarm(2)`, `kill(2)`, `pause(2)`, `sigaction(2)`, `signalfd(2)`, `sigpending(2)`, `sigprocmask(2)`, `sigsuspend(2)`, `bsd_signal(3)`, `killpg(3)`, `raise(3)`, `siginterrupt(3)`, `sigqueue(3)`, `sigsetops(3)`, `sigvec(3)`, `sysv_signal(3)`, `signal(7)`
