# ustat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ustat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/ustat.2`; SHA-256 `46239dee805daa9698ffa444968d9e43ab06e90a54731a8bdcfbc7ec5bc4cfd0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ustat` - obtener estadísticas de sistemas de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/types.h>
#include <unistd.h>    /* libc[45] */
#include <ustat.h>     /* glibc2 */
```

```
[[deprecated]] int ustat(dev_t dev, struct ustat *ubuf);
```

## Descripción

`ustat()` devuelve información sobre un sistema de archivos montado. `dev` es un número de dispositivo que identifica un dispositivo que contiene un sistema de archivos montado. `ubuf` es un puntero a una estructura `ustat` que contiene los siguientes miembros:

```
daddr_t f_tfree;      /* Total free blocks */
ino_t   f_tinode;     /* Number of free inodes */
char    f_fname[6];   /* Filsys name */
char    f_fpack[6];   /* Filsys pack name */
```

Los dos últimos campos, `f_fname` y `f_fpack`, no se implementan y siempre se llenarán de bytes null ('\0').

## Valor de retorno

En caso de éxito, se devuelve cero y se llenará la estructura `ustat` señalada por `ubuf`. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `ubuf` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: `dev` no se refiere a un dispositivo que contiene un sistema de archivos montado.

`ENOSYS`

: El sistema de archivos montado a la que se hace referencia `dev` no soporta esta operación, ni ninguna versión de Linux antes de Linux 1.3.16.

## Estándares

Ninguno.

## Historia

SVr4. Removido en glibc 2.28.

`ustat()` es deprecatado y sólo se ha proporcionado para compatibilidad. Todos los programas nuevos deben utilizar `statfs(2)` en lugar.

### Notas HP-UX

La versión HP-UX de la estructura `ustat` tiene un campo adicional, `f_blksize`, que es desconocido en otros lugares. HP-UX advierte: Para algunos sistemas de archivos, el número de inodes libres no cambia. Tales sistemas de archivos devolverán -1 en el campo `f_tinode`. Para algunos sistemas de archivos, los inodes están asignados dinámicamente.

## Véase también

`stat(2)`, `statfs(2)`
