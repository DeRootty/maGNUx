# link(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/link.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-063.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2006-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/link.2`; SHA-256 `6ce7a25af4baf728f554a0d6e711600ec5f0946a5068c8f2116e2013f2397885`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`link, linkat` - crear un nombre adicional para un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int link(const char *oldpath, const char *newpath);
```

```
#include <fcntl.h>           /* Definition of AT_* constants */
#include <unistd.h>
```

```
int linkat(int olddirfd, const char *oldpath,
           int newdirfd, const char *newpath, int flags);
```

Macros de prueba de características que requiere glibc para `linkat()` (véase `feature_test_macros(7)`). Desde glibc 2.10 se requiere `_POSIX_C_SOURCE >= 200809L`. En versiones anteriores se requería `_ATFILE_SOURCE`.

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`link()` crea un enlace físico (también llamado enlace duro) a un archivo existente.

Si `newpath` ya existe, la llamada no lo sobrescribe.

El nuevo nombre se puede utilizar igual que el anterior en cualquier operación. Ambos nombres designan el mismo archivo y, por tanto, comparten los permisos y la titularidad. No es posible distinguir cuál de los dos nombres era el original.

### `linkat()`

La llamada al sistema `linkat()` funciona igual que `link()`, con las diferencias que se describen a continuación.

Si `oldpath` es una ruta relativa, `linkat()` la interpreta con respecto al directorio identificado por el descriptor `olddirfd`. En cambio, `link()` toma como referencia para las rutas relativas el directorio de trabajo actual del proceso invocante.

Si `oldpath` es relativa y `olddirfd` tiene el valor especial `AT_FDCWD`, la ruta se interpreta con respecto al directorio de trabajo actual del proceso invocante, como en `link()`.

Si `oldpath` es absoluta, se ignora `olddirfd`.

Para `newpath` se aplican las mismas reglas, con `newdirfd` como descriptor del directorio de referencia para las rutas relativas.

En `flags` se pueden combinar los siguientes indicadores mediante una operación OR bit a bit.

`AT_EMPTY_PATH` (desde Linux 2.6.39)

: Si `oldpath` es una cadena vacía, se crea un enlace al archivo al que hace referencia `olddirfd`. Este descriptor puede haberse obtenido mediante `open(2)` con el indicador `O_PATH`. En este caso, `olddirfd` puede referirse a cualquier tipo de archivo salvo a un directorio. Por lo general, la operación no funciona si el contador de enlaces del archivo vale cero. Una excepción son los archivos creados con `O_TMPFILE` sin `O_EXCL`. Para utilizar este indicador, el proceso invocante debe tener la capacidad `CAP_DAC_READ_SEARCH`. El indicador es específico de Linux. Para obtener su definición hay que definir `_GNU_SOURCE`.

`AT_SYMLINK_FOLLOW` (desde Linux 2.6.18)

: Por defecto, si `oldpath` designa un enlace simbólico, `linkat()` crea un enlace físico al propio enlace simbólico, igual que `link()`. Si se incluye `AT_SYMLINK_FOLLOW` en `flags`, la llamada sigue el enlace simbólico y crea el enlace físico a su destino. Si `procfs` está montado, esta opción puede utilizarse como alternativa a `AT_EMPTY_PATH` del siguiente modo.

```
linkat(AT_FDCWD, "/proc/self/fd/<fd>", newdirfd,

       newname, AT_SYMLINK_FOLLOW);
    
```

Antes de Linux 2.6.18, el argumento `flags` no se utilizaba y debía valer `0`.

Véase `openat(2)` para entender la utilidad de `linkat()`.

## Valor de retorno

En caso de éxito, ambas llamadas devuelven cero. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`EACCES`

: Se denegó el permiso de escritura en el directorio que contendría la entrada `newpath` o el permiso de búsqueda en alguno de los directorios del prefijo de `oldpath` o `newpath`. Véase también `path_resolution(7)`.

`EDQUOT`

: El usuario ha agotado su cuota de bloques de disco en el sistema de archivos.

`EEXIST`

: `newpath` ya existe.

`EFAULT`

: `oldpath` o `newpath` apunta fuera del espacio de direcciones accesible para el proceso.

`EIO`

: Se produjo un error de entrada o salida.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al resolver `oldpath` o `newpath`.

`EMLINK`

: El archivo al que hace referencia `oldpath` ya tiene el número máximo de enlaces. Por ejemplo, en un sistema de archivos `ext4(5)` sin la característica `dir_index`, el límite es de 65 000 enlaces físicos por archivo. En `btrfs(5)` es de 65 535.

`ENAMETOOLONG`

: La ruta `oldpath` o `newpath` era demasiado larga.

`ENOENT`

: Algún componente de directorio de `oldpath` o `newpath` no existe o es un enlace simbólico cuyo destino no existe.

`ENOMEM`

: El núcleo no disponía de suficiente memoria.

`ENOSPC`

: El dispositivo que contiene el archivo carece de espacio para la nueva entrada de directorio.

`ENOTDIR`

: Algún componente de `oldpath` o `newpath` que debía ser un directorio es de otro tipo.

`EPERM`

: `oldpath` designa un directorio.

`EPERM`

: El sistema de archivos que contiene `oldpath` y `newpath` no admite la creación de enlaces físicos.

`EPERM` (desde Linux 3.6)

: El proceso invocante carece de permiso para crear un enlace físico a este archivo. Véase la descripción de `/proc/sys/fs/protected_hardlinks` en `proc_sys_fs(5)`.

`EPERM`

: El archivo indicado por `oldpath` está marcado como inmutable o solo permite añadir datos al final. Véase `FS_IOC_SETFLAGS(2const)`.

`EROFS`

: El archivo reside en un sistema de archivos de solo lectura.

`EXDEV`

: `oldpath` y `newpath` pertenecen a montajes distintos. Linux permite montar un sistema de archivos en varios puntos, pero `link()` no puede crear enlaces entre montajes distintos, aunque en ambos esté montado el mismo sistema de archivos.

En `linkat()` también pueden producirse los siguientes errores.

`EBADF`

: `oldpath` es relativa y `olddirfd` no es `AT_FDCWD` ni un descriptor válido, o se da la misma situación con `newpath` y `newdirfd`.

`EINVAL`

: Se especificó un indicador no válido en `flags`.

`ENOENT`

: Se indicó `AT_EMPTY_PATH` en `flags`, pero el proceso invocante carecía de la capacidad `CAP_DAC_READ_SEARCH`.

`ENOENT`

: Se intentó crear un enlace a través de la entrada `/proc/self/fd/NN` correspondiente a un descriptor obtenido mediante la siguiente llamada.

```
open(path, O_TMPFILE | O_EXCL, mode);
    
```

: Véase `open(2)`.

`ENOENT`

: Se intentó crear un enlace a través de una entrada `/proc/self/fd/NN` correspondiente a un archivo que ya se había eliminado.

`ENOENT`

: `oldpath` es relativa y `olddirfd` hace referencia a un directorio eliminado, o `newpath` es relativa y `newdirfd` hace referencia a un directorio eliminado.

`ENOTDIR`

: `oldpath` es relativa y `olddirfd` es un descriptor válido que hace referencia a un archivo que no es un directorio, o se da la misma situación con `newpath` y `newdirfd`.

`EPERM`

: Se indicó `AT_EMPTY_PATH` en `flags`, `oldpath` es una cadena vacía y `olddirfd` hace referencia a un directorio.

## Versiones

POSIX.1-2001 establecía que `link()` debía seguir el enlace simbólico si `oldpath` designaba uno. Desde Linux 2.0, Linux crea en `newpath` un enlace físico al propio archivo de enlace simbólico. Así, ambos nombres designan el mismo enlace simbólico. Otras implementaciones se comportan como Linux.

POSIX.1-2008 modificó la especificación de `link()` y dejó a cada implementación la decisión de seguir o no el enlace simbólico indicado por `oldpath`. Para controlar de forma explícita cómo se tratan los enlaces simbólicos al crear un enlace, utilice `linkat()`.

### glibc

En núcleos antiguos que carecen de `linkat()`, la función de glibc recurre a `link()`, salvo que se haya especificado `AT_SYMLINK_FOLLOW`. Cuando `oldpath` y `newpath` son relativas, glibc construye las rutas a partir de los enlaces simbólicos de `/proc/self/fd` que corresponden a `olddirfd` y `newdirfd`.

## Estándares

POSIX.1-2024.

## Historia

`link()`

: 4.3BSD, SVr4, POSIX.1-1988 (véase Versiones).

`linkat()`

: POSIX.1-2008, glibc 2.4, Linux 2.6.16.

## Notas

Los enlaces físicos que crea `link()` no pueden atravesar los límites de un sistema de archivos. Si necesita enlazar archivos entre sistemas de archivos distintos, utilice `symlink(2)`.

## Fallos

En NFS, el código de retorno puede ser incorrecto si el servidor crea el enlace y falla antes de comunicarlo. Utilice `stat(2)` para comprobar si se creó el enlace.

## Véase también

`ln(1)`, `open(2)`, `rename(2)`, `stat(2)`, `symlink(2)`, `unlink(2)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
