# pidfd_getfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pidfd_getfd.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pidfd_getfd.2`; SHA-256 `02d1bd7cba2d31718c49d717ed6758ac1463d3ab9e8e0600aa65bb6296d8ad02`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pidfd_getfd` — obtener un duplicado de un descriptor de archivo de otro proceso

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

La llamada al sistema `pidfd_getfd()` asigna un nuevo descriptor de archivo en el proceso invocante. Este nuevo descriptor es un duplicado de un descriptor de archivo existente, `targetfd`, en el proceso al que hace referencia el descriptor de archivo de PID `pidfd`.

El descriptor duplicado hace referencia a la misma descripción de archivo abierto (véase `open(2)`) que el descriptor original del proceso al que hace referencia `pidfd`. Por ello, ambos descriptores comparten los indicadores de estado del archivo y su desplazamiento. Además, las operaciones sobre el objeto de archivo subyacente (por ejemplo, asignar una dirección a un objeto socket mediante `bind(2)`) pueden efectuarse igualmente a través del descriptor duplicado.

El indicador de cierre al ejecutar (`FD_CLOEXEC`; véase `fcntl(2)`) queda establecido en el descriptor de archivo devuelto por `pidfd_getfd()`.

El argumento `flags` se reserva para uso futuro. Actualmente debe especificarse como 0.

El permiso para duplicar un descriptor de archivo de otro proceso está regido por una comprobación del modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS` (véase `ptrace(2)`).

## Valor de retorno

En caso de éxito, `pidfd_getfd()` devuelve un descriptor de archivo (entero no negativo). En caso de error devuelve -1 y establece `errno` para indicar el error.

## Errores

`EBADF`

: `pidfd` no es un descriptor de archivo de PID válido.

`EBADF`

: `targetfd` no es un descriptor de archivo abierto en el proceso al que hace referencia `pidfd`.

`EINVAL`

: `flags` no es 0.

`EMFILE`

: Se alcanzó el límite por proceso del número de descriptores de archivo abiertos (véase la descripción de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENFILE`

: Se alcanzó el límite global del sistema para el número total de archivos abiertos.

`EPERM`

: El proceso invocante carecía de permisos `PTRACE_MODE_ATTACH_REALCREDS` (véase `ptrace(2)`) sobre el proceso al que hace referencia `pidfd`.

`ESRCH`

: El proceso al que hace referencia `pidfd` no existe (es decir, ha terminado y se ha recogido su estado mediante una espera).

## Estándares

Linux.

## Historia

Linux 5.6.

## Notas

Para una descripción de los descriptores de archivo de PID, véase `pidfd_open(2)`.

El efecto de `pidfd_getfd()` es similar al uso de mensajes `SCM_RIGHTS` descrito en `unix(7)`, pero difiere en los siguientes aspectos:

- Para pasar un descriptor de archivo mediante un mensaje `SCM_RIGHTS`, ambos procesos deben establecer primero una conexión por socket del dominio UNIX.
- El uso de `SCM_RIGHTS` requiere la cooperación del proceso cuyo descriptor de archivo se copia. Por el contrario, no se requiere tal cooperación cuando se utiliza `pidfd_getfd()`.
- La posibilidad de utilizar `pidfd_getfd()` está restringida por una comprobación del modo de acceso ptrace `PTRACE_MODE_ATTACH_REALCREDS`.

## Véase también

`clone3(2)`, `dup(2)`, `kcmp(2)`, `pidfd_open(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
