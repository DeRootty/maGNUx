# signal(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/signal.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-023.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2000, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/signal.2`; SHA-256 `8b49c8e6502bd31f34e4372bfc8d558db9069f3f3006dcd046db4cda851ef082`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`signal` — gestión de señales en C ANSI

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

**Advertencia.** El comportamiento de `signal()` varía entre versiones de UNIX y también ha cambiado históricamente entre versiones de Linux. Evite su uso y utilice `sigaction(2)` en su lugar. Véase Portabilidad.

`signal()` establece como disposición de la señal `signum` el valor de `handler`, que puede ser `SIG_IGN`, `SIG_DFL` o la dirección de una función definida por el programador (un «manejador de señales»).

Cuando el proceso recibe `signum`, ocurre una de las siguientes cosas.

- Con `SIG_IGN` se ignora la señal.
- Con `SIG_DFL` se ejecuta la acción predeterminada asociada a la señal (véase `signal(7)`).
- Si la disposición es una función, primero se restablece la disposición a `SIG_DFL` o se bloquea la señal (véase Portabilidad). A continuación se llama a `handler` con el argumento `signum`. Si la invocación del manejador hizo que se bloqueara la señal, esta se desbloquea al retornar el manejador.

Las señales `SIGKILL` y `SIGSTOP` no se pueden capturar ni ignorar.

## Valor de retorno

`signal()` devuelve el valor anterior del manejador de la señal. Si falla, devuelve `SIG_ERR` y establece `errno` para indicar el error.

## Errores

`EINVAL`

: `signum` es inválido.

## Versiones

El tipo `sighandler_t` es una extensión de GNU disponible si se define `_GNU_SOURCE`. glibc también define el tipo `sig_t`, procedente de BSD, si se define `_BSD_SOURCE` (glibc 2.19 y anteriores) o `_DEFAULT_SOURCE` (glibc 2.19 y posteriores). La definición estándar de `signal()` es la siguiente.

```
typeof(void (int)) *signal(int signum, typeof(void (int)) *handler);
```

### Portabilidad

El único uso portable de `signal()` consiste en establecer la disposición de una señal en `SIG_DFL` o `SIG_IGN`. El comportamiento de `signal()` al instalar un manejador varía según el sistema y POSIX.1 permite expresamente esa variación. **No utilice esta función para instalar manejadores.**

POSIX.1 resolvió el problema de portabilidad al especificar `sigaction(2)`, que permite controlar explícitamente el comportamiento al invocar un manejador. Utilice esa interfaz en lugar de `signal()`.

## Estándares

`C11`, `POSIX.1`-2024.

## Historia

C89, POSIX.1-2001.

En los sistemas UNIX originales, cuando la entrega de una señal provocaba la invocación de un manejador instalado con `signal()`, la disposición se restablecía a `SIG_DFL` y el sistema no bloqueaba la entrega de nuevas instancias de la misma señal. Esto equivale a llamar a `sigaction(2)` con los siguientes indicadores.

```
sa.sa_flags = SA_RESETHAND | SA_NODEFER;
```

System V también ofrece este comportamiento para `signal()`. El inconveniente era que la señal podía volver a entregarse antes de que el manejador pudiera reinstalarse. Además, varias entregas rápidas de la misma señal podían provocar invocaciones recursivas del manejador.

BSD mejoró la situación, aunque al hacerlo cambió el comportamiento de la interfaz `signal()` existente. En BSD, al invocar el manejador se conserva la disposición de la señal y se bloquea la entrega de nuevas instancias de esa señal mientras se ejecuta el manejador. Además, ciertas llamadas al sistema bloqueantes se reinician automáticamente si un manejador las interrumpe (véase `signal(7)`). El comportamiento de BSD equivale a llamar a `sigaction(2)` con estos indicadores.

```
sa.sa_flags = SA_RESTART;
```

En Linux hay que distinguir dos casos.

- La llamada al sistema `signal()` del núcleo ofrece la semántica de System V.
- Por defecto, en glibc 2 y posteriores, la función envoltorio `signal()` llama a `sigaction(2)` con indicadores que proporcionan la semántica de BSD, en vez de invocar la llamada al sistema `signal()` del núcleo. Este comportamiento depende de que se defina la macro de prueba de características adecuada, `_BSD_SOURCE` en glibc 2.19 y anteriores o `_DEFAULT_SOURCE` en glibc 2.19 y posteriores. Estas macros están definidas por defecto (véase `feature_test_macros(7)`). Si no se define la macro correspondiente, `signal()` ofrece la semántica de System V.

## Notas

Los efectos de `signal()` en un proceso multihilo no están especificados.

Según POSIX, el comportamiento de un proceso queda indefinido si ignora una señal `SIGFPE`, `SIGILL` o `SIGSEGV` que no haya sido generada por `kill(2)` ni por `raise(3)`. El resultado de la división entera por cero es indefinido. En algunas arquitecturas genera `SIGFPE`. Dividir el entero más negativo entre -1 también puede generar `SIGFPE`. Ignorar esta señal podría provocar un bucle infinito.

Véase `sigaction(2)` para conocer los efectos de establecer la disposición de `SIGCHLD` en `SIG_IGN`.

`signal-safety(7)` enumera las funciones que se pueden invocar de forma segura desde un manejador de señales asíncronas.

## Véase también

`kill(1)`, `alarm(2)`, `kill(2)`, `pause(2)`, `sigaction(2)`, `signalfd(2)`, `sigpending(2)`, `sigprocmask(2)`, `sigsuspend(2)`, `bsd_signal(3)`, `killpg(3)`, `raise(3)`, `siginterrupt(3)`, `sigqueue(3)`, `sigsetops(3)`, `sigvec(3)`, `sysv_signal(3)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
