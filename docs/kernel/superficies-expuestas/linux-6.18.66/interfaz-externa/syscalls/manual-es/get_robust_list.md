# get_robust_list(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/get_robust_list.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Red Hat, Inc; Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/get_robust_list.2`; SHA-256 `227307f8dc9ec84960ee821ba852aef0357c2d383a86cbae0acf7e0a3e72385c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.

## Nombre

`get_robust_list, set_robust_list` - lista de conjuntos de robustos futexes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>   /* Definition of struct robust_list_head */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_get_robust_list, int pid,
             struct robust_list_head **head_ptr, size_t *sizep);
long syscall(SYS_set_robust_list,
             struct robust_list_head *head, size_t size);
```

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

Estos sistemas llaman a tratar con robusto por ley futex listas. Estas listas se gestionan en el espacio de usuario: el núcleo sólo sabe sobre la ubicación de la cabeza de la lista. Un hilo puede informar al núcleo de la ubicación de su robusto futex lista usando `set_robust_list()`. La dirección de un hilo es robusta futex lista se puede obtener utilizando `get_robust_list()`.

El propósito de la robusta futex lista es para asegurar que si un hilo accidentalmente no desbloquea futex antes de terminar o llamar `execve(2)`, otro hilo que está esperando en eso futex se notifica que el ex propietario del futex ha muerto. Esta notificación consta de dos piezas: `FUTEX_OWNER_DIED` bit está fijado en el futex palabra, y el núcleo realiza una `futex(2)` `FUTEX_WAKE` operación en uno de los hilos esperando en futex.

El `get_robust_list()` sistema llamada devuelve la cabeza de la robusta futex lista del hilo cuyo ID de hilo se especifica en `pid`Si `pid` es 0, el jefe de la lista para el hilo invocante es devuelto. El cabezal de la lista se almacena en el lugar señalado por `head_ptr`. El tamaño del objeto señalado por ```head_ptr` se almacena en `sizep`.

La autorización para emplear `get_robust_list()` se rige por un modo de acceso ptrace `PTRACE_MODE_READ_REALCREDS` check; ver `ptrace(2)`.

La llamada al sistema `set_robust_list()` pide al núcleo que registre el jefe de la lista de robustos futexes propiedad del hilo invocante. El argumento `head` es el cabezal de lista para grabar. El argumento `size` debe ser `sizeof(`head)*.

## Valor de retorno

El sistema `set_robust_list()` y `get_robust_list()` llama a devolver cero cuando la operación es exitosa, un código de error de otra manera.

## Errores

La llamada al sistema `set_robust_list()` puede fallar con el siguiente error:

`EINVAL`

: `size` no es igual a `sizeof(struct robust_list_head)`.

La llamada al sistema `get_robust_list()` puede fallar con los siguientes errores:

`EFAULT`

: El jefe de la lista robusta futex no se puede almacenar en la ubicación `head`.

`EPERM`

: El proceso invocante no tiene permiso para ver la robusta futex lista del hilo con el ID de hilo `pid`, y no tiene la capacidad `CAP_SYS_PTRACE`.

`ESRCH`

: No se puede encontrar ningún hilo con el ID de hilo `pid`.

## Versiones

Estas llamadas al sistema se agregaron en Linux 2.6.17.

## Notas

Estas llamadas al sistema no son necesarias por aplicaciones normales.

Un hilo puede tener sólo una lista robusta futex; por lo tanto, las aplicaciones que deseen utilizar esta funcionalidad deben utilizar los mutex robustos proporcionados por glibc.

En la implementación inicial, se notificó un hilo esperando a futex que el propietario había muerto sólo si el propietario había terminado. Empezando con Linux 2.6.28, la notificación se extendió para incluir el caso en el que el propietario realiza una `execve(2)`.

Los IDs de hilo mencionados en el texto principal son `kernel` IDs de hilo del tipo devuelto por `clone(2)` y `gettid(2)`.

## Véase también

`futex(2)`, `pthread_mutexattr_setrobust(3)`

`Documentation/robust-futexes.rst` y `Documentation/robust-futex-ABI.rst` en el árbol fuente del núcleo Linux
