# ustat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ustat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Los dos últimos campos, `f_fname` y `f_fpack`, no se implementan y siempre estarán rellenos de bytes nulos (`'\0'`).

## Valor de retorno

En caso de éxito, se devuelve cero y se rellenará la estructura `ustat` a la que apunta `ubuf`. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `ubuf` apunta fuera del espacio de direcciones accesible.

`EINVAL`

: `dev` no se refiere a un dispositivo que contiene un sistema de archivos montado.

`ENOSYS`

: El sistema de archivos montado al que hace referencia `dev` no admite esta operación, o se utiliza una versión de Linux anterior a 1.3.16.

## Estándares

Ninguno.

## Historia

SVr4. Eliminada en glibc 2.28.

`ustat()` está obsoleta y se proporciona únicamente por compatibilidad. Todos los programas nuevos deben utilizar `statfs(2)` en su lugar.

### Notas HP-UX

La versión HP-UX de la estructura `ustat` tiene un campo adicional, `f_blksize`, que es desconocido en otros lugares. HP-UX advierte que en algunos sistemas de archivos el número de inodos libres no cambia: devuelven -1 en `f_tinode`. En otros sistemas de archivos los inodos se asignan dinámicamente; estos devuelven el número actual de inodos libres.

## Véase también

`stat(2)`, `statfs(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
