# NS_GET_OWNER_UID(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/NS_GET_OWNER_UID.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/NS_GET_OWNER_UID.2const`; SHA-256 `a584a4a0df999c0d0468225a448f234d12dbbffa929d514677f0b840aa59626e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`NS_GET_OWNER_UID` - descubrir el propietario de un espacio de nombres de usuario

## Sinopsis

```
#include <linux/nsfs.h>  /* Definition of NS_GET_OWNER_UID */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, NS_GET_OWNER_UID, uid_t *uid);
```

## Descripción

La operación `NS_GET_OWNER_UID` se puede utilizar para descubrir el ID de usuario propietario de un espacio de nombres de usuario (es decir, el ID de usuario efectivo del proceso que creó el espacio de nombres de usuario).

`fd` hace referencia a un archivo de la forma `/proc/pid/ns/user`.

El ID del usuario propietario se devuelve en el objeto `uid_t` apuntado por el tercer argumento.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `fd` no se refiere a un espacio de nombres de usuario.

## Estándares

Linux.

## Historia

Linux 4.11.

## Véase también

`ioctl(2)`, `ioctl_nsfs(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
