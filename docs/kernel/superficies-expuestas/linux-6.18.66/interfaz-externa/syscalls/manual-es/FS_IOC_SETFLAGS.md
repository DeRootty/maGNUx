# FS_IOC_SETFLAGS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FS_IOC_SETFLAGS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/FS_IOC_SETFLAGS.2const`; SHA-256 `6a48e9e8d0881b1f3e86caf331fb2ab72bc72deac767675a21e227020fb3bb96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FS_IOC_GETFLAGS, FS_IOC_SETFLAGS` - `ioctl()` operaciones para indicadores de inode

## Sinopsis

```
#include <linux/fs.h>  /* Definition of FS_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, FS_IOC_GETFLAGS, int *attr);
int ioctl(int fd, FS_IOC_SETFLAGS, const int *attr);
```

## Descripción

Varios sistemas de archivos Linux soportan la noción de indicadores inode —atributos que modifican la semántica de archivos y directorios. Estas indicadores pueden ser recuperadas y modificadas usando dos operaciones `ioctl(2)`:

```
int attr;
fd = open("pathname", ...);
ioctl(fd, FS_IOC_GETFLAGS, &attr);  /* Place current flags

                                       in 'attr' */
attr |= FS_NOATIME_FL;              /* Tweak returned bit mask */
ioctl(fd, FS_IOC_SETFLAGS, &attr);  /* Update flags for inode

                                       referred to by 'fd' */
```

Los comandos `lsattr(1)` y `chattr(1)` shell proporcionan interfaces a estas dos operaciones, permitiendo a un usuario ver y modificar los indicadores de inodo asociadas con un archivo.

Se admiten las siguientes indicadores (seguidas con la correspondiente carta utilizada para indicar el indicador por `lsattr(1)` y `chattr(1)`):

`FS_APPEND_FL`a

: El archivo se puede abrir solamente con el indicador `O_APPEND`. Si se aplica a un directorio, prohíbe eliminar archivos del directorio (a través de `unlink()`, `rename()` y similares). (Esta restricción se aplica incluso al superusuario.) Sólo un proceso privilegiado (`CAP_LINUX_IMMUTABLE`) puede establecer o limpiar este atributo.

`FS_COMPR_FL`'c

: Almacene el archivo en formato comprimido en disco. Esta indicador no está soportada por la mayoría de las implementaciones del sistema de archivos principales; una excepción es `btrfs(5)`.

`FS_DIRSYNC_FL` 'D' (desde Linux 2.6.0)

: Escribe cambios de directorio sincronizadamente en el disco. Esta indicador proporciona semántica equivalente a la opción `mount(2)` `MS_DIRSYNC`, pero en una base por directorio. Esta indicador se puede aplicar sólo a los directorios.

`FS_IMMUTABLE_FL`'i

: El archivo es inmutable: no se permiten cambios en el contenido del archivo o metadatos (permisiones, timetamps, propiedad, conteo de enlaces, etc.). (Esta restricción se aplica incluso al superusuario.) Sólo un proceso privilegiado (`CAP_LINUX_IMMUTABLE`) puede establecer o aclarar este atributo.

`FS_JOURNAL_DATA_FL` 'j'

: Activar la publicación de datos de archivos en `ext3(5)` y `ext4(5)`. En un sistema de archivos que se está publicando en `ordered` o `writeback` modo, un proceso privilegiado (`CAP_SYS_RESOURCE`) puede configurar esta indicador para permitir la publicación de actualizaciones de datos en una base por archivo.

`FS_NOATIME_FL`'A'

: No actualice el archivo el último tiempo de acceso cuando se accede al archivo. Esto puede proporcionar beneficios de rendimiento I/O para aplicaciones que no se preocupan por la exactitud de este timetamp. Esta indicador proporciona funcionalidad similar a el indicador `mount(2)` `MS_NOATIME`, pero en una base per-file.

`FS_NOCOW_FL` 'C' (desde Linux 2.6.39)

: El archivo no estará sujeto a actualizaciones de copia-en-escritura. Esta indicador tiene un efecto sólo en los sistemas de archivos que soportan semántica de copia-en-escritura, como Btrfs. Ver `chattr(1)` y `btrfs(5)`.

`FS_NODUMP_FL`d

: No incluya este archivo en copias de seguridad hechas con `dump(8)`.

`FS_NOTAIL_FL`t

: Esta indicador se soporta sólo en Reiserfs. Desactiva la función de embalaje de cola Reiserfs, que trata de empaquetar pequeños archivos (y el fragmento final de archivos más grandes) en el mismo bloque de disco que los metadatos de archivo.

`FS_PROJINHERIT_FL` 'P' (desde Linux 4.5)

: Inhered the quota project ID. Archivos y subdirectorios heredarán el ID del proyecto del directorio. Esta indicador se puede aplicar sólo a directorios.

`FS_SECRM_FL`s

: Marca el archivo para la eliminación segura. Esta característica no es implementada por ningún sistema de archivos, ya que la tarea de borrar de forma segura un archivo de un medio de grabación es sorprendentemente difícil.

`FS_SYNC_FL` 'S'

: Para los archivos, esto hace que todos escriban sincrónicos (como si todos los abiertos del archivo estuvieran con el indicador `O_SYNC`). Para los directorios, esto tiene el mismo efecto que el indicador `FS_DIRSYNC_FL`.

`FS_TOPDIR_FL`'T'

: Marcar un directorio para tratamiento especial bajo la estrategia de bloqueo de Orlov. Ver `chattr(1)` para detalles. Esta indicador se puede aplicar sólo a directorios y tiene un efecto sólo para ext2, ext3, y ext4.

`FS_UNRM_FL`u'

: Permitir que el archivo no se delegue si se elimina. Esta característica no es implementada por ningún sistema de archivos, ya que es posible implementar mecanismos de recuperación de archivos fuera del núcleo.

En la mayoría de los casos, cuando cualquiera de los indicadores anteriores se establece en un directorio, el indicador es heredada por archivos y subdirectorios creados dentro de ese directorio. Las excepciones incluyen `FS_TOPDIR_FL`, que no es heredable, y `FS_DIRSYNC_FL`, que es heredado sólo por subdirectorios.

## Estándares

Linux.

## Notas

Para cambiar los indicadores de inodo de un archivo utilizando la operación `FS_IOC_SETFLAGS`, el ID de usuario eficaz del callador debe coincidir con el propietario del archivo, o el callador debe tener la capacidad `CAP_FOWNER`.

## Véase también

`ioctl(2)`, `chattr(1)`, `lsattr(1)`, `mount(2)`, `btrfs(5)`, `ext4(5)`, `xfs(5)`, `xattr(7)`, `mount(8)`
