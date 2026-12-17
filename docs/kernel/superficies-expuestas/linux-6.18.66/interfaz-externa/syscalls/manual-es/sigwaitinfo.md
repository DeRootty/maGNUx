# sigwaitinfo(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigwaitinfo.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigwaitinfo.2`; SHA-256 `dd2602d75e27f69196f40874268faf81503a8c59c6f882b9b0d826ccfa79e276`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`sigwaitinfo, sigtimedwait, rt_sigtimedwait` - sincronía esperar a las señales apagadas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
int sigwaitinfo(const sigset_t *restrict set,
                siginfo_t *_Nullable restrict info);
int sigtimedwait(const sigset_t *restrict set,
                siginfo_t *_Nullable restrict info,
                const struct timespec *restrict timeout);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sigwaitinfo()`, `sigtimedwait()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`sigwaitinfo()` suspende la ejecución del hilo invocante hasta que una de las señales en `set` esté pendiente (Si una de las señales en `set` ya está pendiente para el hilo invocante, `sigwaitinfo()` regresará inmediatamente.)

`sigwaitinfo()` elimina la señal del conjunto de señales pendientes y devuelve el número de señal como resultado de su función. Si el argumento `info` no es `NULL`, entonces el búfer que apunta a se utiliza para devolver una estructura de tipo `siginfo_t` (ver `sigaction(2)`) que contiene información sobre la señal.

Si hay varias señales en `set` pendientes para el callador, la señal que se recupera por `sigwaitinfo()` se determina según las reglas de orden usuales; véase `signal(7)` para más detalles.

`sigtimedwait()` funciona exactamente de la misma manera que `sigwaitinfo()` excepto que tiene un argumento adicional, `timeout`, que especifica el intervalo para el cual el hilo está suspendido esperando una señal. (Este intervalo se redondeará hasta la granularidad del reloj del sistema, y los retrasos de programación del núcleo significan que el intervalo puede sobrecorar por una pequeña cantidad.) Este argumento es una estructura `timespec(3)`.

Si ambos campos de esta estructura se especifican como 0, se realiza una encuesta: `sigtimedwait()` regresa inmediatamente, ya sea con información sobre una señal que estaba pendiente para el callador, o con un error si ninguna de las señales en `set` estaba pendiente.

## Valor de retorno

En caso de éxito, tanto `sigwaitinfo()` como `sigtimedwait()` devuelven un número de señal (es decir, un valor mayor que cero). En el fallo ambas llamadas vuelven -1, con `errno` conjunto para indicar el error.

## Errores

`EAGAIN`

: No hay señal en `set` se quedó pendiente dentro del periodo `timeout` especificado a `sigtimedwait()`.

`EINTR`

: La espera fue interrumpida por un manipulador de señal; véase `signal(7)`. (Este manejador fue para una señal que no sea una de las de `set`.)

`EINVAL`

: `timeout` era inválido.

## Versiones

### Diferencias de biblioteca/canal C

En Linux, `sigwaitinfo()` es una función de biblioteca implementada en la parte superior de `sigtimedwait()`.

Funciones de envoltura de glibc para `sigwaitinfo()` y `sigtimedwait()` ignorar silenciosamente los intentos de esperar las dos señales en tiempo real que son usadas internamente por los `NPTL` aplicación de hilo. Véase `nptl(7)` para detalles.

La llamada original del sistema Linux fue nombrada `sigtimedwait()`. Sin embargo, con la adición de señales en tiempo real en Linux 2.2, el tamaño fijo, 32-bito `sigset_t` tipo apoyado por esa llamada al sistema ya no era adecuado para su propósito. `rt_sigtimedwait()`, se añadió para apoyar una ampliación `sigset_t` La nueva llamada al sistema toma un cuarto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de la señal fijada en `set`. Este argumento es actualmente necesario para tener el valor `sizeof(sigset_t)` (o el error `EINVAL` resultados). La función glibc `sigtimedwait()` wrapper esconde estos detalles de nosotros, llamando transparentemente a `rt_sigtimedwait()` cuando el kernel lo proporciona.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Notas

En el uso normal, el programa de llamadas bloquea las señales en `set` a través de una llamada previa `sigprocmask(2)` (para que la disposición predeterminada de estas señales no ocurra si se encuentran pendientes entre llamadas sucesivas a `sigwaitinfo()` o `sigtimedwait()`) y no establece manipuladores para estas señales. En un programa multihilo, la señal debe ser bloqueada en todos los hilos, con el fin de evitar que la señal sea tratada de acuerdo a su disposición predeterminada en un hilo aparte de la que llama `sigwaitinfo()` o `sigtimedwait()`).

El conjunto de señales que está pendiente para un hilo dado es la unión del conjunto de señales que está pendiente específicamente para ese hilo y el conjunto de señales que está pendiente para el proceso en su conjunto (ver `signal(7)`).

Los intentos de esperar a `SIGKILL` y `SIGSTOP` son ignorados silenciosamente.

Si se bloquean múltiples hilos de un proceso esperando la misma señal(s) en `sigwaitinfo()` o `sigtimedwait()`, entonces exactamente uno de los hilos recibirá la señal si se queda pendiente para el proceso en su conjunto; cuál de los hilos recibe la señal es indeterminado.

`sigwaitinfo()` o `sigtimedwait()`, no se puede utilizar para recibir señales que se generan sincronizadamente, como la señal `SIGSEGV` que resulta de acceder a una dirección de memoria inválida o la señal `SIGFPE` que resulta de un error aritmético. Tales señales se pueden capturar sólo a través de controlador de señal.

`POSIX` deja el significado de un valor `NULL` para el argumento `timeout` de `sigtimedwait()` no especificado, permitiendo la posibilidad de que esto tenga el mismo significado que una llamada a `sigwaitinfo()`, y de hecho esto es lo que se hace en Linux.

## Véase también

`kill(2)`, `sigaction(2)`, `signal(2)`, `signalfd(2)`, `sigpending(2)`, `sigprocmask(2)`, `sigqueue(3)`, `sigsetops(3)`, `sigwait(3)`, `timespec(3)`, `signal(7)`, `time(7)`
