# FS_IOC_SETFSLABEL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FS_IOC_SETFSLABEL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2018, Red Hat, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2const/FS_IOC_SETFSLABEL.2const`; SHA-256 `b608628da43fbd64876f5d0a0b30baf83b5c721f121aa1d6ce265270845bca60`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FS_IOC_GETFSLABEL, FS_IOC_SETFSLABEL` - conseguir o establecer una etiqueta del sistema de archivos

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

Si un sistema de archivos admite la manipulación de etiquetas en línea, estas operaciones `ioctl(2)` pueden utilizarse para obtener o establecer la etiqueta del sistema de archivos para el sistema de archivos en el que reside `fd`. La operación `FS_IOC_SETFSLABEL` requiere privilegio (`CAP_SYS_ADMIN`).

## Valor de retorno

En el éxito cero se devuelve. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los posibles errores incluyen (pero no se limitan a) los siguientes:

`EFAULT`

: `label` hace referencia a un área de memoria inaccesible.

`EINVAL`

: La etiqueta especificada supera la longitud máxima de la etiqueta para el sistema de archivos.

`ENOTTY`

: Esto puede aparecer si el sistema de archivos no admite la manipulación de etiquetas en línea.

`EPERM`

: El proceso invocante no tiene permisos suficientes para establecer la etiqueta.

## Estándares

Linux.

## Historia

Linux 4.18.

Anteriormente eran conocidos como `BTRFS_IOC_GET_FSLABEL` y `BTRFS_IOC_SET_FSLABEL` y eran privados a Btrfs.

## Notas

La longitud máxima de cadena para esta interfaz es `FSLABEL_MAX`, incluyendo el byte null final ('\0').Los sistemas de archivos tienen diferentes longitudes máximas de etiqueta, que pueden o no incluir el null final. La cadena proporcionada a `FS_IOC_SETFSLABEL` debe siempre ser null-terminated, y la cadena devuelta por `FS_IOC_GETFSLABEL` siempre será null-terminated.

## Véase también

`ioctl(2)`, `blkid(8)`
