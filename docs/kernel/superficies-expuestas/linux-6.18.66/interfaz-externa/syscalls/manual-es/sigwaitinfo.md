# sigwaitinfo(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigwaitinfo.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigwaitinfo.2`; SHA-256 `dd2602d75e27f69196f40874268faf81503a8c59c6f882b9b0d826ccfa79e276`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`sigwaitinfo`, `sigtimedwait`, `rt_sigtimedwait` — esperar sincrónicamente señales encoladas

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`sigwaitinfo()`, `sigtimedwait()`:

```


    _POSIX_C_SOURCE >= 199309L
```

## Descripción

`sigwaitinfo()` suspende la ejecución del hilo invocante hasta que una de las señales incluidas en `set` esté pendiente. (Si una de esas señales ya está pendiente para el hilo invocante, `sigwaitinfo()` retorna inmediatamente.)

`sigwaitinfo()` elimina la señal del conjunto de señales pendientes y devuelve el número de señal como resultado de la función. Si `info` no es `NULL`, el búfer al que apunta se utiliza para devolver una estructura de tipo `siginfo_t` (véase `sigaction(2)`) que contiene información sobre la señal.

Si varias señales de `set` están pendientes para el invocante, la señal que recupera `sigwaitinfo()` viene determinada por las reglas habituales de ordenación; véase `signal(7)`.

`sigtimedwait()` funciona exactamente igual que `sigwaitinfo()`, salvo que tiene un argumento adicional, `timeout`, que especifica el intervalo durante el cual se suspende el hilo a la espera de una señal. (El intervalo se redondea hacia arriba a la granularidad del reloj del sistema, y las demoras de planificación del núcleo pueden hacer que se rebase ligeramente.) Ese argumento es una estructura `timespec(3)`.

Si ambos campos de esta estructura se especifican como 0, se realiza un sondeo: `sigtimedwait()` retorna inmediatamente, bien con información sobre una señal que estaba pendiente para el invocante, bien con un error si ninguna señal de `set` estaba pendiente.

## Valor de retorno

En caso de éxito, tanto `sigwaitinfo()` como `sigtimedwait()` devuelven un número de señal (un valor mayor que cero). En caso de fallo ambas llamadas devuelven -1 y establecen `errno` para indicar el error.

## Errores

`EAGAIN`

: Ninguna señal de `set` pasó a estar pendiente dentro del intervalo `timeout` especificado a `sigtimedwait()`.

`EINTR`

: Un manejador de señales interrumpió la espera; véase `signal(7)`. (Dicho manejador correspondía a una señal distinta de las incluidas en `set`.)

`EINVAL`

: `timeout` no era válido.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

En Linux, `sigwaitinfo()` es una función de biblioteca implementada sobre `sigtimedwait()`.

Las funciones envoltorio de glibc para `sigwaitinfo()` y `sigtimedwait()` ignoran silenciosamente los intentos de esperar las dos señales de tiempo real utilizadas internamente por la implementación de hilos NPTL. Véase `nptl(7)`.

La llamada al sistema original de Linux se denominaba `sigtimedwait()`. Sin embargo, con la incorporación de señales de tiempo real en Linux 2.2, el tipo `sigset_t` de tamaño fijo de 32 bits admitido por esa llamada dejó de ser adecuado. Por ello se añadió una nueva llamada al sistema, `rt_sigtimedwait()`, para admitir un tipo `sigset_t` ampliado. La nueva llamada al sistema recibe un cuarto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes del conjunto de señales de `set`. Actualmente este argumento debe tener el valor `sizeof(sigset_t)` (de lo contrario se produce el error `EINVAL`). La función envoltorio `sigtimedwait()` de glibc oculta esos detalles, llamando transparentemente a `rt_sigtimedwait()` cuando el núcleo la proporciona.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Notas

En el uso normal, el programa invocante bloquea las señales incluidas en `set` mediante una llamada previa a `sigprocmask(2)` (para que no se aplique la disposición predeterminada de estas señales si pasan a estar pendientes entre llamadas sucesivas a `sigwaitinfo()` o `sigtimedwait()`) y no establece manejadores para ellas. En un programa multihilo, la señal debería bloquearse en todos los hilos para impedir que se trate según su disposición predeterminada en un hilo distinto del que llama a `sigwaitinfo()` o `sigtimedwait()`.

El conjunto de señales pendientes para un hilo determinado es la unión del conjunto de señales pendientes específicamente para ese hilo y del conjunto de señales pendientes para el proceso en su totalidad (véase `signal(7)`).

Los intentos de esperar `SIGKILL` y `SIGSTOP` se ignoran silenciosamente.

Si varios hilos de un proceso están bloqueados esperando la misma señal o señales en `sigwaitinfo()` o `sigtimedwait()`, exactamente uno de ellos recibirá efectivamente la señal si esta pasa a estar pendiente para el proceso en su totalidad; es indeterminado cuál de los hilos la recibe.

`sigwaitinfo()` y `sigtimedwait()` no se pueden utilizar para recibir señales generadas de manera síncrona, como la señal `SIGSEGV` resultante de acceder a una dirección de memoria inválida o `SIGFPE` resultante de un error aritmético. Estas señales solo se pueden capturar mediante un manejador de señales.

POSIX deja sin especificar el significado de un valor `NULL` para el argumento `timeout` de `sigtimedwait()`, permitiendo que tenga el mismo significado que una llamada a `sigwaitinfo()`; efectivamente, así se hace en Linux.

## Véase también

`kill(2)`, `sigaction(2)`, `signal(2)`, `signalfd(2)`, `sigpending(2)`, `sigprocmask(2)`, `sigqueue(3)`, `sigsetops(3)`, `sigwait(3)`, `timespec(3)`, `signal(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
