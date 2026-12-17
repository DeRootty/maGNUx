# readdir(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readdir.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/readdir.2`; SHA-256 `2060a5ea67d6b97046ad7592a5ed186af119848c577a2f8f43a2f560c1d3799e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`readdir` - leer entrada del directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_readdir, unsigned int fd,
            struct old_linux_dirent *dirp, unsigned int count);
```

`Note`: No hay definición de `struct old_linux_dirent`; véase `VERSIONS`.

## Descripción

Esta no es la función que te interesa. Mira `readdir(3)` para la interfaz de biblioteca `POSIX` que conforma C. Esta página documenta la interfaz de llamada al sistema del núcleo desnudo, que es superada por `getdents(2)`.

`readdir()` lee una estructura `old_linux_dirent` del directorio a que se refiere el descriptor de fichero `fd` en el buffer a que se refiere `dirp`. Se ignora el argumento `count`; en la mayoría de una estructura `old_linux_dirent`.

La estructura `old_linux_dirent` se declara (privadamente en el archivo Linux kernel `fs/readdir.c`) como sigue:

```
struct old_linux_dirent {

    unsigned long d_ino;     /* inode number */

    unsigned long d_offset;  /* offset to this old_linux_dirent */

    unsigned short d_namlen; /* length of this d_name */

    char  d_name[1];         /* filename (null-terminated) */
}
```

`d_ino` es un número de inodo. `d_offset` es la distancia desde el inicio del directorio a este `old_linux_dirent`. `d_reclen` es el tamaño de `d_name`, sin contar el byte de cancelación null ('\0'). `d_name` es un nombre de archivo null-terminated.

## Valor de retorno

En caso de éxito, 1 es devuelto. Al final del directorio, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: Descriptor de archivos inválido `fd`.

`EFAULT`

: El argumento apunta fuera del espacio de dirección del proceso invocante.

`EINVAL`

: El búfer de resultados es demasiado pequeño.

`ENOENT`

: No hay tal directorio.

`ENOTDIR`

: El descriptor de archivos no se refiere a un directorio.

## Versiones

Usted necesitará definir la estructura `old_linux_dirent` usted mismo. Sin embargo, probablemente debe utilizar `readdir(3)` en lugar.

Esta llamada no existe en x86-64.

## Estándares

Linux.

## Véase también

`getdents(2)`, `readdir(3)`
