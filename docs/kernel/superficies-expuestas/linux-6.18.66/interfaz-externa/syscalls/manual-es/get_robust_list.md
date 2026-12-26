# get_robust_list(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/get_robust_list.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Red Hat, Inc; Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/get_robust_list.2`; SHA-256 `227307f8dc9ec84960ee821ba852aef0357c2d383a86cbae0acf7e0a3e72385c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.

## Nombre

`get_robust_list, set_robust_list` - obtener o establecer la lista de futex robustos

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

Nota: glibc no proporciona funciones envoltorio para estas llamadas al sistema, por lo que debe utilizarse `syscall(2)`.

## Descripción

Estas llamadas al sistema gestionan las listas de futex robustos de cada hilo. Las listas se administran en espacio de usuario: el kernel solo conoce la ubicación de la cabeza de la lista. Un hilo puede comunicar al kernel dónde está su lista de futex robustos mediante `set_robust_list()`. Se puede obtener la dirección de la lista de un hilo mediante `get_robust_list()`.

La finalidad de la lista de futex robustos es garantizar que, si un hilo deja por accidente un futex sin desbloquear antes de terminar o de llamar a `execve(2)`, se notifique a otro hilo que espera en dicho futex que el anterior propietario ha terminado. La notificación consta de dos partes: se activa el bit `FUTEX_OWNER_DIED` en la palabra futex y el kernel efectúa una operación `FUTEX_WAKE` de `futex(2)` sobre uno de los hilos que esperan en el futex.

La llamada al sistema `get_robust_list()` devuelve la cabeza de la lista de futex robustos del hilo identificado en `pid`. Si `pid` vale 0, devuelve la cabeza de la lista del hilo invocante. La cabeza se almacena en la ubicación apuntada por `head_ptr`. El tamaño del objeto apuntado por `**head_ptr` se almacena en `sizep`.

El permiso para emplear `get_robust_list()` se rige por la comprobación de modo de acceso de ptrace `PTRACE_MODE_READ_REALCREDS`; véase `ptrace(2)`.

La llamada al sistema `set_robust_list()` solicita al kernel que registre la cabeza de la lista de futex robustos del hilo invocante. El argumento `head` es la cabeza de lista que debe registrar. El argumento `size` debería ser `sizeof(*head)`.

## Valor de retorno

Las llamadas al sistema `set_robust_list()` y `get_robust_list()` devuelven cero cuando la operación tiene éxito y, en otro caso, un código de error, según el enunciado del original.

## Errores

La llamada al sistema `set_robust_list()` puede fallar con el siguiente error:

`EINVAL`

: `size` no es igual a `sizeof(struct robust_list_head)`.

La llamada al sistema `get_robust_list()` puede fallar con los siguientes errores:

`EFAULT`

: No puede almacenarse la cabeza de la lista de futex robustos en la ubicación `head` (nombre usado en el apartado de errores del original; el argumento de salida de get_robust_list es `head_ptr`).

`EPERM`

: El proceso invocante no tiene permiso para consultar la lista de futex robustos del hilo identificado por `pid` y carece de `CAP_SYS_PTRACE`.

`ESRCH`

: No se puede encontrar ningún hilo con el ID de hilo `pid`.

## Versiones

Estas llamadas al sistema se agregaron en Linux 2.6.17.

## Notas

Estas llamadas al sistema no son necesarias por aplicaciones normales.

Cada hilo solo puede tener una lista de futex robustos; por ello, las aplicaciones que quieran usar esta funcionalidad deberían emplear los mutex robustos de glibc.

En la implementación inicial solo se notificaba al hilo en espera que el propietario había terminado cuando este finalizaba. Desde Linux 2.6.28 se amplió la notificación al caso en que el propietario llama a `execve(2)`.

Los IDs de hilo mencionados en el texto principal son identificadores de hilo del kernel del tipo devuelto por `clone(2)` y `gettid(2)`.

## Véase también

`futex(2)`, `pthread_mutexattr_setrobust(3)`

`Documentation/robust-futexes.rst` y `Documentation/robust-futex-ABI.rst` en el árbol fuente del núcleo Linux

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
