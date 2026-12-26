# umount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/umount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1994, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2002-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/umount.2`; SHA-256 `5048cff71a24a0208a3b8b5d4cee9a032bbe16fa0a2d3223265beaacf6c577da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`umount, umount2` - desmontar un sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mount.h>
```

```
int umount(const char *target);
int umount2(const char *target, int flags);
```

## Descripción

`umount()` y `umount2()` deshacen la vinculación del sistema de archivos montado en `target` que se encuentra en la parte superior (el montaje superior).

Se requiere el privilegio adecuado (en Linux, la capacidad `CAP_SYS_ADMIN`) para desmontar sistemas de archivos.

Linux 2.1.116 agregó la llamada al sistema `umount2()`, que, como `umount()`, desmonta un objetivo, pero permite un control adicional `flags` del comportamiento de la operación:

`MNT_FORCE` (desde Linux 2.1.116)

: Pida al sistema de archivos que aborte las solicitudes pendientes antes de intentar el desmontaje. Esto puede permitir que el desmontaje se complete sin esperar a un servidor inaccesible, pero podría producir pérdida de datos. Si, después de abortar las solicitudes, algunos procesos todavía mantienen referencias activas al sistema de archivos, el desmontaje seguirá fallando. A fecha de Linux 4.12, `MNT_FORCE` solo se admite en los siguientes sistemas de archivos: 9p (desde Linux 2.6.16), ceph (desde Linux 2.6.34), cifs (desde Linux 2.6.12), fuse (desde Linux 2.6.16), lustre (desde Linux 3.11), y `NFS` (desde Linux 2.1.116).

`MNT_DETACH` (desde Linux 2.4.11)

: Realizar un desmontaje diferido (lazy unmount): hacer que el montaje no esté disponible para nuevos accesos, desconectar inmediatamente el sistema de archivos y todos los sistemas de archivos montados debajo de él uno del otro y de la tabla de montaje, y realizar realmente el desmontaje cuando el montaje deja de estar ocupado.

`MNT_EXPIRE` (desde Linux 2.6.8)

: Marca el montaje como expirado. Si un montaje no está actualmente en uso, entonces una llamada inicial a `umount2()` con esta indicador falla con el error `EAGAIN`, pero marca el montaje como vencido. El montaje permanece marcado como expirado mientras ningún proceso acceda a él. Una segunda llamada a `umount2()` con `MNT_EXPIRE` desmonta un montaje expirado. Este indicador no puede combinarse ni con `MNT_FORCE` ni con `MNT_DETACH`.

`UMOUNT_NOFOLLOW` (desde Linux 2.6.34)

: No seguir (desreferenciar) `target` si es un enlace simbólico. Este indicador permite evitar problemas de seguridad en programas set-user-ID-root que permiten desmontar sistemas de archivos a usuarios sin privilegios.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los siguientes valores de error son resultado de errores independientes del tipo de sistema de archivos. Cada tipo puede tener sus propios errores y comportamiento particulares. Véase el código fuente del kernel Linux para más detalles.

`EAGAIN`

: Una llamada a `umount2()` especificando `MNT_EXPIRE` marcó con éxito como expirado un sistema de archivos que no estaba ocupado.

`EBUSY`

: `target` no se puede desmontar porque está ocupado.

`EFAULT`

: `target` apunta fuera del espacio de direcciones de usuario.

`EINVAL`

: `target` no es un punto de montaje.

`EINVAL`

: `target` está bloqueado; ver `mount_namespaces(7)`.

`EINVAL`

: `umount2()` fue llamado con `MNT_EXPIRE` y ya sea `MNT_DETACH` o `MNT_FORCE`.

`EINVAL` (desde Linux 2.6.34)

: `umount2()` fue llamado con un valor de indicador inválido en `flags`.

`ENAMETOOLONG`

: Un nombre de ruta fue más largo que `MAXPATHLEN`.

`ENOENT`

: Un nombre de ruta estaba vacío o tenía un componente inexistente.

`ENOMEM`

: El kernel no pudo asignar una página libre en la que copiar nombres de archivo o datos.

`EPERM`

: El que llama no tiene los privilegios necesarios.

## Estándares

Linux.

## Historia

`MNT_DETACH` y `MNT_EXPIRE` están disponibles desde glibc 2.11.

La función original `umount()` se llamó como `umount(device)` y devolvía `ENOTBLK` cuando se invocaba con algo distinto de un dispositivo de bloques. En Linux 0.98p4, se agregó una llamada `umount(dir)` para apoyar dispositivos anónimos. En Linux 2.3.99-pre7, se removió la llamada `umount(device)`, dejando sólo `umount(dir)` (ya que ahora los dispositivos pueden ser montados en más de un lugar, por lo que especificar el dispositivo no basta).

## Notas

### `umount()` y montajes compartidos

Los montajes compartidos hacen que cualquier actividad en un montaje, incluidas las operaciones `umount()`, se propague a todos los montajes compartidos del grupo de pares y a todos los montajes esclavos de ese grupo. Esto significa que `umount()` de cualquier par de un conjunto de montajes compartidos hará que también se desmonten todos sus pares y todos sus esclavos.

Esta propagación de las operaciones de desmontaje puede resultar especialmente sorprendente en sistemas en los que todos los montajes son compartidos por defecto. En esos sistemas, montar recursivamente mediante bind el directorio raíz del sistema de archivos en un subdirectorio y, posteriormente, desmontar ese subdirectorio con `MNT_DETACH` provocará el desmontaje diferido (lazy unmount) de todos los montajes del espacio de nombres de montaje.

Para garantizar que `umount()` no se propague de esta manera, antes de invocarla se puede remontar el montaje mediante `mount(2)` con un argumento `mount_flags` que incluya tanto `MS_REC` como `MS_PRIVATE`.

## Véase también

`mount(2)`, `mount_namespaces(7)`, `path_resolution(7)`, `mount(8)`, `umount(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
