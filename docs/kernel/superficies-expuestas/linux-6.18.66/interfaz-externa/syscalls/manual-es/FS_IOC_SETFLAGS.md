# FS_IOC_SETFLAGS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FS_IOC_SETFLAGS.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-026.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/FS_IOC_SETFLAGS.2const`; SHA-256 `6a48e9e8d0881b1f3e86caf331fb2ab72bc72deac767675a21e227020fb3bb96`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FS_IOC_GETFLAGS`, `FS_IOC_SETFLAGS` — operaciones de `ioctl()` para los indicadores de inodo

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

Varios sistemas de archivos de Linux admiten indicadores de inodo, atributos que modifican la semántica de archivos y directorios. Dos operaciones de `ioctl(2)` permiten consultarlos y modificarlos.

```
int attr;
fd = open("pathname", ...);
ioctl(fd, FS_IOC_GETFLAGS, &attr);  /* Place current flags

                                       in 'attr' */
attr |= FS_NOATIME_FL;              /* Tweak returned bit mask */
ioctl(fd, FS_IOC_SETFLAGS, &attr);  /* Update flags for inode

                                       referred to by 'fd' */
```

Las órdenes `lsattr(1)` y `chattr(1)` proporcionan interfaces para estas dos operaciones. Permiten al usuario consultar y modificar los indicadores del inodo asociado a un archivo.

Junto a cada indicador se muestra la letra que utilizan `lsattr(1)` y `chattr(1)` para representarlo.

- `FS_APPEND_FL` (`a`). El archivo solo puede abrirse con `O_APPEND`. En un directorio impide retirar archivos de él mediante `unlink()`, `rename()` y operaciones similares. La restricción afecta incluso al superusuario. Solo un proceso con la capacidad `CAP_LINUX_IMMUTABLE` puede activar o desactivar este atributo.
- `FS_COMPR_FL` (`c`). Almacena el archivo comprimido en disco. La mayoría de las implementaciones de los principales sistemas de archivos no admiten este indicador. Una excepción es `btrfs(5)`.
- `FS_DIRSYNC_FL` (`D`, desde Linux 2.6.0). Escribe de forma síncrona en disco los cambios del directorio. Equivale a la opción `MS_DIRSYNC` de `mount(2)` aplicada a un directorio individual. Solo se admite en directorios.
- `FS_IMMUTABLE_FL` (`i`). El archivo es inmutable. Ni siquiera el superusuario puede cambiar su contenido ni sus metadatos (permisos, marcas de tiempo, propietario, número de enlaces, etc.). Solo un proceso con la capacidad `CAP_LINUX_IMMUTABLE` puede activar o desactivar este atributo.
- `FS_JOURNAL_DATA_FL` (`j`). Activa el registro de los datos del archivo en el diario de `ext3(5)` y `ext4(5)`. Si el diario funciona en modo `ordered` o `writeback`, un proceso con la capacidad `CAP_SYS_RESOURCE` puede activar este indicador para registrar las actualizaciones de datos de un archivo concreto.
- `FS_NOATIME_FL` (`A`). Al acceder al archivo se omite la actualización de la hora de último acceso. Esto puede mejorar el rendimiento de E/S de las aplicaciones que prescinden de la precisión de esa marca de tiempo. El efecto es similar al de `MS_NOATIME` de `mount(2)`, aplicado a un archivo individual.
- `FS_NOCOW_FL` (`C`, desde Linux 2.6.39). Excluye el archivo de las actualizaciones mediante copia en escritura. Solo surte efecto en sistemas de archivos que admiten ese mecanismo, como Btrfs. Véanse `chattr(1)` y `btrfs(5)`.
- `FS_NODUMP_FL` (`d`). Excluye el archivo de las copias de seguridad realizadas con `dump(8)`.
- `FS_NOTAIL_FL` (`t`). Solo se admite en Reiserfs. Desactiva la función que intenta agrupar los archivos pequeños y el fragmento final de los archivos grandes en el mismo bloque de disco que los metadatos del archivo.
- `FS_PROJINHERIT_FL` (`P`, desde Linux 4.5). Los archivos y subdirectorios heredan el identificador de proyecto del directorio a efectos de cuotas. Solo se aplica a directorios.
- `FS_SECRM_FL` (`s`). Marca el archivo para su borrado seguro. Ningún sistema de archivos implementa esta función debido a la sorprendente dificultad de borrar de forma segura un archivo de un soporte de almacenamiento.
- `FS_SYNC_FL` (`S`). Hace síncronas las actualizaciones. En los archivos, todas las escrituras son síncronas, como si el archivo se abriera siempre con `O_SYNC`. En los directorios equivale a `FS_DIRSYNC_FL`.
- `FS_TOPDIR_FL` (`T`). Marca el directorio para que la estrategia de asignación de bloques de Orlov le dé un tratamiento especial. Véase `chattr(1)` para más detalles. Solo se aplica a directorios y solo surte efecto en ext2, ext3 y ext4.
- `FS_UNRM_FL` (`u`). Permite recuperar el archivo si se borra. Ningún sistema de archivos implementa esta función, pues es posible implementar mecanismos de recuperación de archivos fuera del núcleo.

En general, los archivos y subdirectorios creados dentro de un directorio heredan los indicadores que este tenga activados. Entre las excepciones están `FS_TOPDIR_FL`, que no se hereda, y `FS_DIRSYNC_FL`, que solo heredan los subdirectorios.

## Estándares

Linux.

## Notas

Para modificar los indicadores de inodo de un archivo con `FS_IOC_SETFLAGS`, el identificador de usuario efectivo del proceso que llama debe coincidir con el del propietario del archivo, o bien el proceso debe tener la capacidad `CAP_FOWNER`.

## Véase también

`ioctl(2)`, `chattr(1)`, `lsattr(1)`, `mount(2)`, `btrfs(5)`, `ext4(5)`, `xfs(5)`, `xattr(7)`, `mount(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
