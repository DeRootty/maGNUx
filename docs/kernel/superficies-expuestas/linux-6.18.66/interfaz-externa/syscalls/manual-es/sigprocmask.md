# sigprocmask(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigprocmask.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigprocmask.2`; SHA-256 `919d953f89187b7346ce943ac5cadff0cf5562bd071c9a19538657c4dccb1d34`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`sigprocmask, rt_sigprocmask` - examinar y cambiar las señales bloqueadas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
/* Prototype for the glibc wrapper function */
int sigprocmask(int how, const sigset_t *_Nullable restrict set,
                           sigset_t *_Nullable restrict oldset);
```

```
#include <signal.h>           /* Definition of SIG_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
/* Prototype for the underlying system call */
int syscall(SYS_rt_sigprocmask, int how,
                           const kernel_sigset_t *_Nullable set,
                           kernel_sigset_t *_Nullable oldset,
                           size_t sigsetsize);
```

```
/* Prototype for the legacy system call */
[[deprecated]] int syscall(SYS_sigprocmask, int how,
                           const old_kernel_sigset_t *_Nullable set,
                           old_kernel_sigset_t *_Nullable oldset);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`sigprocmask()`:

```


    _POSIX_C_SOURCE
```

## Descripción

`sigprocmask()` se utiliza para consultar o modificar (o ambas cosas) la máscara de señales del hilo invocante. La máscara de señales es el conjunto de señales cuya entrega está actualmente bloqueada para el invocante (ver también `signal(7)` para más detalles).

El comportamiento de la llamada depende del valor de `how`, como sigue.

`SIG_BLOCK`

: El conjunto de señales bloqueadas es la unión del conjunto actual y el argumento `set`.

`SIG_UNBLOCK`

: Las señales en `set` se eliminan del conjunto actual de señales bloqueadas. Es permisible intentar desbloquear una señal que no está bloqueada.

`SIG_SETMASK`

: El conjunto de señales bloqueadas se sustituye por el indicado en `set`.

Si `oldset` no es `NULL`, el valor anterior de la máscara de señal se almacena en `oldset`.

Si `set` es `NULL`, entonces la máscara de señal no se cambia (es decir, `how` es ignorada), pero el valor actual de la máscara de señal se devuelve en `oldset` (si no es `NULL`).

En `sigsetops(3)` se describe un conjunto de funciones para modificar e inspeccionar variables de tipo `sigset_t` («conjuntos de señales»).

El uso de `sigprocmask()` no se especifica en un proceso multihilo; véase `pthread_sigmask(3)`.

## Valor de retorno

`sigprocmask()` devuelve 0 en el éxito. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: El argumento `set` u `oldset` apunta fuera del espacio de direcciones asignado al proceso.

`EINVAL`

: El valor especificado en `how` no es válido o el kernel no admite el tamaño pasado en `sigsetsize`.

## Versiones

### Diferencias entre la biblioteca C y el kernel

La definición del núcleo de `sigset_t` difiere en tamaño de la utilizada por la biblioteca C. En esta página manual, la primera se denomina `kernel_sigset_t` (no obstante se llama `sigset_t` en las fuentes del núcleo).

La función envoltorio `sigprocmask()` de glibc ignora silenciosamente los intentos de bloquear las dos señales en tiempo real usadas internamente por la implementación de hilos NPTL. Véase `nptl(7)` para detalles.

La llamada al sistema original de Linux se denominaba `sigprocmask()`. Con la incorporación de señales en tiempo real en Linux 2.2, el tipo `sigset_t` de tamaño fijo de 32 bits admitido por esa llamada (denominado `old_kernel_sigset_t` en esta página) dejó de ser suficiente. Se añadió `rt_sigprocmask()` para admitir un tipo `sigset_t` ampliado (denominado `kernel_sigset_t` en esta página). La nueva llamada recibe un cuarto argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de los conjuntos de señales en `set` y `oldset`. Actualmente se exige que ese argumento tenga un valor fijo específico de la arquitectura, igual a `sizeof(kernel_sigset_t)`.

La función envoltorio `sigprocmask()` de glibc oculta esos detalles e invoca transparentemente `rt_sigprocmask()` cuando el kernel la proporciona.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Notas

No es posible bloquear `SIGKILL` o `SIGSTOP`. Los intentos de hacerlo son ignorados silenciosamente.

Cada uno de los hilos en un proceso tiene su propia máscara de señal.

Un proceso hijo creado mediante `fork(2)` hereda una copia de la máscara de señales de su padre; la máscara se conserva tras `execve(2)`.

Si `SIGBUS`, `SIGFPE`, `SIGILL`, o `SIGSEGV` son generados mientras están bloqueados, el resultado no está definido, a menos que la señal haya sido generada por `kill(2)`, `sigqueue(3)`, o `raise(3)`.

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

Tenga en cuenta que es permisible (aunque no muy útil) especificar tanto `set` como `oldset` como `NULL`.

## Véase también

`kill(2)`, `pause(2)`, `sigaction(2)`, `signal(2)`, `sigpending(2)`, `sigsuspend(2)`, `pthread_sigmask(3)`, `sigqueue(3)`, `sigsetops(3)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
