# FS_IOC_SETFSLABEL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FS_IOC_SETFSLABEL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2018, Red Hat, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/FS_IOC_SETFSLABEL.2const`; SHA-256 `b608628da43fbd64876f5d0a0b30baf83b5c721f121aa1d6ce265270845bca60`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FS_IOC_GETFSLABEL, FS_IOC_SETFSLABEL` - obtener o establecer una etiqueta de un sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/fs.h>  /* Definition of *FSLABEL* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, FS_IOC_GETFSLABEL, char label[FSLABEL_MAX]);
int ioctl(int fd, FS_IOC_SETFSLABEL, char label[FSLABEL_MAX]);
```

## Descripción

Si el sistema de archivos admite modificar su etiqueta mientras está en uso, estas operaciones de `ioctl(2)` permiten obtener o establecer la etiqueta del sistema de archivos al que pertenece `fd`. La operación `FS_IOC_SETFSLABEL` requiere privilegios (`CAP_SYS_ADMIN`).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Los posibles errores incluyen (pero no se limitan a) los siguientes:

`EFAULT`

: `label` hace referencia a un área de memoria inaccesible.

`EINVAL`

: La etiqueta especificada supera la longitud máxima de la etiqueta para el sistema de archivos.

`ENOTTY`

: Puede ocurrir si el sistema de archivos no admite modificar la etiqueta mientras está en uso.

`EPERM`

: El proceso invocante no tiene permisos suficientes para establecer la etiqueta.

## Estándares

Linux.

## Historia

Linux 4.18.

Anteriormente eran conocidos como `BTRFS_IOC_GET_FSLABEL` y `BTRFS_IOC_SET_FSLABEL` y eran exclusivos de Btrfs.

## Notas

La longitud máxima de cadena de esta interfaz es `FSLABEL_MAX`, incluido el byte nulo final (`'\0'`). Los sistemas de archivos tienen diferentes longitudes máximas de etiqueta, que pueden incluir o no dicho byte. La cadena suministrada a `FS_IOC_SETFSLABEL` debe terminar siempre en nulo y la devuelta por `FS_IOC_GETFSLABEL` siempre termina en nulo.

## Véase también

`ioctl(2)`, `blkid(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
