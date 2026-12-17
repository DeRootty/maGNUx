# sigprocmask(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigprocmask.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigprocmask.2`; SHA-256 `919d953f89187b7346ce943ac5cadff0cf5562bd071c9a19538657c4dccb1d34`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`sigprocmask, rt_sigprocmask` - examinar y cambiar las señales bloqueadas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

#include Identificacional.h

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sigprocmask()`:

```


    _POSIX_C_SOURCE
```

## Descripción

`sigprocmask()` se utiliza para buscar y/o cambiar la máscara de señal del hilo invocante. La máscara de señal es el conjunto de señales cuya entrega está bloqueada actualmente para el callador (ver también `signal(7)` para más detalles).

El comportamiento de la llamada depende del valor de `how`, como sigue.

`SIG_BLOCK`

: El conjunto de señales bloqueadas es la unión del conjunto actual y el argumento `set`.

`SIG_UNBLOCK`

: Las señales en `set` se eliminan del conjunto actual de señales bloqueadas. Es permisible intentar desbloquear una señal que no está bloqueada.

`SIG_SETMASK`

: El conjunto de señales bloqueadas se establece en el argumento `set`.

Si `oldset` no es-`NULL`, el valor anterior de la máscara de señal se almacena en `oldset`.

Si `set` es `NULL`, entonces la máscara de señal no se cambia (es decir, `how` es ignorada), pero el valor actual de la máscara de señal se devuelve en `oldset` (si no es `NULL`).

En `sigsetops(3)` se describe un conjunto de funciones para modificar e inspeccionar variables de tipo `sigset_t` ("grupos de firma").

El uso de `sigprocmask()` no se especifica en un proceso multihilo; véase `pthread_sigmask(3)`.

## Valor de retorno

`sigprocmask()` devuelve 0 en el éxito. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: El argumento `set` o `oldset` apunta fuera del espacio de dirección asignado del proceso.

`EINVAL`

: O el valor especificado en `how` fue inválido o el kernel no soporta el tamaño que se pasa en `sigsetsize.`

## Versiones

### Diferencias de biblioteca/canal C

La definición del núcleo de `sigset_t` difiere en tamaño de la utilizada por la biblioteca C. En esta página manual, la primera se denomina `kernel_sigset_t` (no obstante se llama `sigset_t` en las fuentes del núcleo).

La función de envoltura glibc para `sigprocmask()` silenciosamente ignora los intentos de bloquear las dos señales en tiempo real que son usadas internamente por los `NPTL` aplicación de hilo. Véase `nptl(7)` para detalles.

La llamada original del sistema Linux fue nombrada `sigprocmask()`. Sin embargo, con la adición de señales en tiempo real en Linux 2.2, el tamaño fijo, 32-bito `sigset_t` (referido a como `old_kernel_sigset_t` en esta página manual) tipo apoyado por esa llamada al sistema ya no era adecuado para su propósito. `rt_sigprocmask()`, se añadió para apoyar una ampliación `sigset_t` tipo (referido a `kernel_sigset_t` en esta página manual). La nueva llamada al sistema toma un cuarto argumento, `size_t sigsetsize`, que especifica el tamaño de los bytes de la señal fija en `set` y `oldset`. Este argumento es actualmente necesario para tener un valor específico de arquitectura fija (igual a `sizeof(kernel_sigset_t)`).

La función glibc `sigprocmask()` wrapper esconde estos detalles de nosotros, llamando transparentemente a `rt_sigprocmask()` cuando el kernel lo proporciona.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Notas

No es posible bloquear `SIGKILL` o `SIGSTOP`. Los intentos de hacerlo son ignorados silenciosamente.

Cada uno de los hilos en un proceso tiene su propia máscara de señal.

Un niño creado a través de `fork(2)` hereda una copia de la máscara de señal de su padre; la máscara de señal se conserva a través de `execve(2)`.

Si `SIGBUS`, `SIGFPE`, `SIGILL`, o `SIGSEGV` son generados mientras están bloqueados, el resultado no está definido, a menos que la señal haya sido generada por `kill(2)`, `sigqueue(3)`, o `raise(3)`.

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

Tenga en cuenta que es permisible (aunque no muy útil) especificar tanto `set` como `oldset` como `NULL`.

## Véase también

`kill(2)`, `pause(2)`, `sigaction(2)`, `signal(2)`, `sigpending(2)`, `sigsuspend(2)`, `pthread_sigmask(3)`, `sigqueue(3)`, `sigsetops(3)`, `signal(7)`
