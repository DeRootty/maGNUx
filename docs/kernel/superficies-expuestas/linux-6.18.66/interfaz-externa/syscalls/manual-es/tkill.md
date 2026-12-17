# tkill(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/tkill.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Abhijit Menon-Sen <ams@wiw.org>; Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/tkill.2`; SHA-256 `eb04e924082be665729e6bfcd82f7716295146c9a798c7faf6676a28fc4ffa23`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`tkill, tgkill` - enviar una señal a un hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>           /* Definition of SIG* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[deprecated]] int syscall(SYS_tkill, pid_t tid, int sig);
```

```
#include <signal.h>
```

```
int tgkill(pid_t tgid, pid_t tid, int sig);
```

`Note`: glibc no proporciona envoltura para `tkill()`, necesitando el uso de `syscall(2)`.

## Descripción

`tgkill()` envía la señal `sig` al hilo con el ID de hilo `tid` en el grupo de hilo `tgid`. (Por contraste, `kill(2)` se puede utilizar para enviar una señal sólo a un proceso (es decir, grupo de hilo) en su conjunto, y la señal será entregada a un hilo arbitrario dentro de ese proceso.)

`tkill()` es el predecesor obsoleto de `tgkill()`. Solo permite especificar el identificador de hilo de destino, lo que puede provocar el envío de la señal al hilo equivocado si un hilo termina y su identificador se reutiliza. Evite utilizar esta llamada al sistema.

Estas son las interfaces de llamada de sistema bruto, destinadas al uso de la biblioteca de hilos internos.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: Se alcanzó el límite de recursos `RLIMIT_SIGPENDING` y `sig` es una señal en tiempo real.

`EAGAIN`

: La memoria del núcleo insuficiente estaba disponible y `sig` es una señal en tiempo real.

`EINVAL`

: Se especificó un ID de hilo inválido, ID de grupo de hilos o señal.

`EPERM`

: Permiso denegado. Para los permisos requeridos, consulte `kill(2)`.

`ESRCH`

: No existe ningún proceso con el identificador de hilo especificado (y ID de grupo de hilos).

## Estándares

Linux.

## Historia

`tkill()`

: Linux 2.4.19 / 2.5.4.

`tgkill()`

: Linux 2.5.75, glibc 2.30.

## Notas

Vea la descripción de `CLONE_THREAD` en `clone(2)` para una explicación de los grupos de hilos.

## Véase también

`clone(2)`, `gettid(2)`, `kill(2)`, `rt_sigqueueinfo(2)`
