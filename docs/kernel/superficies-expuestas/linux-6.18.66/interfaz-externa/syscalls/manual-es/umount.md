# umount(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/umount.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1994, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2002-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/umount.2`; SHA-256 `5048cff71a24a0208a3b8b5d4cee9a032bbe16fa0a2d3223265beaacf6c577da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`umount, umount2` - sistema de archivos no montado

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

`umount()` y `umount2()` eliminar el accesorio del sistema de archivos (topmost) montado en `target`.

El privilegio apropiado (Linux: la capacidad `CAP_SYS_ADMIN`) es necesario para inscribir los sistemas de archivos.

Linux 2.1.116 agregó la llamada al sistema `umount2()`, que, como `umount()`, desmonta un objetivo, pero permite un control adicional `flags` del comportamiento de la operación:

`MNT_FORCE` (desde Linux 2.1.116)

: Pida al sistema de archivos que aborte las solicitudes pendientes antes de intentar el desmontaje. Esto puede permitir que el incontable se complete sin esperar un servidor inaccesible, pero podría causar la pérdida de datos. Si, después de abortar las solicitudes, algunos procesos todavía tienen referencias activas al sistema de archivos, el incontable aún fallará. Como Linux 4.12, `MNT_FORCE` solo se soporta en los siguientes sistemas de archivos: 9p (desde Linux 2.6.16), ceph (desde Linux 2.6.34), cifs (desde Linux 2.6.12), fuse (desde Linux 2.6.16), lustre (desde Linux 3.11), y `NFS` (desde Linux 2.1.116).

`MNT_DETACH` (desde Linux 2.4.11)

: Realizar un desmontaje perezoso: hacer que el montaje no esté disponible para nuevos accesos, desconectar inmediatamente el sistema de archivos y todos los sistemas de archivos montados debajo de él uno del otro y de la tabla de montaje, y realizar realmente el desmontaje cuando el montaje deja de estar ocupado.

`MNT_EXPIRE` (desde Linux 2.6.8)

: Marca el montaje como expirado. Si un montaje no está actualmente en uso, entonces una llamada inicial a `umount2()` con esta indicador falla con el error `EAGAIN`, pero marca el montaje como vencido. El montaje permanece caducado mientras no se accede por cualquier proceso. Una segunda llamada `umount2()` especificando `MNT_EXPIRE` unmounts un montaje vencido. Esta indicador no se puede especificar con `MNT_FORCE` o `MNT_DETACH`.

`UMOUNT_NOFOLLOW` (desde Linux 2.6.34)

: No dereference `target` si es un enlace simbólico. Esta indicador permite evitar problemas de seguridad en programas set-user-ID-`root` que permiten a los usuarios no privilegiados desmontar sistemas de archivos.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los valores de error que se indican a continuación son el resultado de errores independientes tipo filesystem. Cada tipo de sistema de archivos puede tener sus propios errores especiales y su propio comportamiento especial.

`EAGAIN`

: Una llamada a `umount2()` especificando `MNT_EXPIRE` marcó con éxito un sistema de archivos inbuses como vencido.

`EBUSY`

: `target` no se puede desmontar porque está ocupado.

`EFAULT`

: `target` puntos fuera del espacio de dirección del usuario.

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

: El núcleo no pudo asignar una página gratuita para copiar nombres de archivo o datos en.

`EPERM`

: El que llama no tiene los privilegios necesarios.

## Estándares

Linux.

## Historia

`MNT_DETACH` y `MNT_EXPIRE` están disponibles desde glibc 2.11.

La función original `umount()` se llamó como `umount(device)` y volvería `ENOTBLK` cuando se llama con algo más que un dispositivo de bloque. En Linux 0.98p4, se agregó una llamada `umount(dir)` para apoyar dispositivos anónimos. En Linux 2.3.99-pre7, se removió la llamada `umount(device)`, dejando sólo `umount(dir)` (ya que ahora los dispositivos pueden ser montados en más de un lugar, por lo que especificar el dispositivo no basta).

## Notas

### `umount()` y montajes compartidos

Los montajes compartidos hacen que cualquier actividad de montaje en un montaje, incluyendo `umount()` operaciones, sea reenviada a cada montaje compartido en el grupo de pares y cada montaje esclavo de ese grupo de pares. Esto significa que `umount()` de cualquier par en un conjunto de monturas compartidas hará que todos sus pares sean inexplorados y todos sus esclavos no montados también.

Esta propagación de las operaciones de desmontaje puede resultar especialmente sorprendente en sistemas en los que todos los montajes son compartidos por defecto. En esos sistemas, montar recursivamente mediante bind el directorio raíz del sistema de archivos en un subdirectorio y, posteriormente, desmontar ese subdirectorio con `MNT_DETACH` provocará el desmontaje diferido (lazy unmount) de todos los montajes del espacio de nombres de montaje.

Para asegurar que `umount()` no se propaga de esta manera, el montaje puede ser remontado utilizando una llamada `mount(2)` con un argumento `mount_flags` que incluye tanto `MS_REC` como `MS_PRIVATE` antes de `umount()`.

## Véase también

`mount(2)`, `mount_namespaces(7)`, `path_resolution(7)`, `mount(8)`, `umount(8)`
