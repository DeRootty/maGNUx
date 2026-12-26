# readdir(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readdir.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/readdir.2`; SHA-256 `2060a5ea67d6b97046ad7592a5ed186af119848c577a2f8f43a2f560c1d3799e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`readdir` - leer una entrada de directorio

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

Nota: no hay definición de `struct old_linux_dirent`; véase Versiones.

## Descripción

Esta no es la función que normalmente interesa. Consulte `readdir(3)` para la interfaz de la biblioteca C conforme a `POSIX`. Esta página documenta la interfaz directa de la llamada al sistema del núcleo, sustituida por `getdents(2)`.

`readdir()` lee una estructura `old_linux_dirent` del directorio al que se refiere el descriptor `fd` y la deposita en el búfer apuntado por `dirp`. Se ignora `count`; se lee como máximo una estructura `old_linux_dirent`.

La estructura `old_linux_dirent` se declara (de forma privada en el archivo `fs/readdir.c` del núcleo Linux) como sigue:

```
struct old_linux_dirent {

    unsigned long d_ino;     /* inode number */

    unsigned long d_offset;  /* offset to this old_linux_dirent */

    unsigned short d_namlen; /* length of this d_name */

    char  d_name[1];         /* filename (null-terminated) */
}
```

`d_ino` es un número de inodo. `d_offset` es la distancia desde el comienzo del directorio hasta esta estructura `old_linux_dirent`. `d_reclen` es el tamaño de `d_name`, sin contar el byte nulo final (`'\0'`). `d_name` es un nombre de archivo terminado en nulo.

Nota de cotejo: el texto original menciona `d_reclen`, pero la estructura mostrada declara `d_namlen`. Se conserva esta discrepancia del original, sin asumir que ambos campos sean intercambiables.

## Valor de retorno

En caso de éxito se devuelve 1. Al llegar al final del directorio se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EBADF`

: Descriptor de archivos inválido `fd`.

`EFAULT`

: El argumento apunta fuera del espacio de direcciones del proceso llamante.

`EINVAL`

: El búfer de resultados es demasiado pequeño.

`ENOENT`

: No hay tal directorio.

`ENOTDIR`

: El descriptor de archivos no se refiere a un directorio.

## Versiones

Será necesario definir por cuenta propia la estructura `old_linux_dirent`. Sin embargo, probablemente convenga utilizar `readdir(3)` en su lugar.

Esta llamada al sistema no existe en x86-64.

## Estándares

Linux.

## Véase también

`getdents(2)`, `readdir(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
