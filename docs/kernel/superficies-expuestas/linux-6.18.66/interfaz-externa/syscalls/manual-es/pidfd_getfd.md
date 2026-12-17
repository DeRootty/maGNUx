# pidfd_getfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pidfd_getfd.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pidfd_getfd.2`; SHA-256 `02d1bd7cba2d31718c49d717ed6758ac1463d3ab9e8e0600aa65bb6296d8ad02`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pidfd_getfd` - obtener un duplicado del descriptor de archivos de otro proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_pidfd_getfd, int pidfd, int targetfd,
            unsigned int flags);
```

`Note`: glibc no proporciona envoltura para `pidfd_getfd()`, necesitando el uso de `syscall(2)`.

## Descripción

El sistema `pidfd_getfd()` asigna un nuevo descriptor de archivos en el proceso invocante. Este nuevo descriptor de archivos es un duplicado de un descriptor de archivos existente, `targetfd`, en el proceso a que se refiere el descriptor de archivos `PID` `pidfd`.

El descriptor de archivos duplicado se refiere a la misma descripción de archivo abierto (véase `open(2)`) como el descriptor de archivo original en el proceso a que se refiere `pidfd`. Los dos descriptores de archivo comparten así indicadores de estado de archivo y desplazamiento del archivo. Además, las operaciones en el objeto de archivo subyacente (por ejemplo, asignando una dirección a un objeto socket utilizando `bind(2)`) pueden ser realizadas por igual a través del descriptor de archivo duplicado.

La indicador de close-on-exec (`FD_CLOEXEC`; véase `fcntl(2)`) se establece en el descriptor de archivo devuelto por `pidfd_getfd()`.

El argumento `flags` está reservado para uso futuro. Actualmente, debe ser especificado como 0.

La autorización para duplicar el descriptor de archivos de otro proceso se rige por un modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS` check (ver `ptrace(2)`).

## Valor de retorno

En caso de éxito, `pidfd_getfd()` devuelve un descriptor de archivos (un entero no negativo). En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `pidfd` no es un descriptor válido de archivos `PID`.

`EBADF`

: `targetfd` no es un descriptor de archivos abierto en el proceso a que se refiere `pidfd`.

`EINVAL`

: `flags` no es 0.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos (véase la descripción de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`EPERM`

: El proceso de convocatoria no tenía permisos `PTRACE_MODE_ATTACH_REALCREDS` (ver `ptrace(2)`) sobre el proceso a que se refiere `pidfd`.

`ESRCH`

: El proceso a que se refiere `pidfd` no existe (es decir, ha terminado y se ha esperado).

## Estándares

Linux.

## Historia

Linux 5.6.

## Notas

Para una descripción de los descriptores de archivos `PID`, consulte `pidfd_open(2)`.

El efecto de `pidfd_getfd()` es similar al uso de los mensajes `SCM_RIGHTS` descritos en `unix(7)`, pero difiere en los siguientes aspectos:

•

: Para pasar un descriptor de archivos utilizando un mensaje `SCM_RIGHTS`, los dos procesos deben establecer primero una conexión `UNIX` dominio socket.

•

: El uso de `SCM_RIGHTS` requiere cooperación por parte del proceso cuyo descriptor de archivo está siendo copiado. Por el contrario, no es necesaria tal cooperación al utilizar `pidfd_getfd()`.

•

: La capacidad de utilizar `pidfd_getfd()` está restringida por un control de modo `PTRACE_MODE_ATTACH_REALCREDS`ptrace de acceso.

## Véase también

`clone3(2)`, `dup(2)`, `kcmp(2)`, `pidfd_open(2)`
