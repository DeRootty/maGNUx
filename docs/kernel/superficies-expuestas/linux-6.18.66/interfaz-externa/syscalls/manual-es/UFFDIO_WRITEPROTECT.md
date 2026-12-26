# UFFDIO_WRITEPROTECT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_WRITEPROTECT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_WRITEPROTECT.2const`; SHA-256 `d85e013deb035b6942ac0cf87163a3d31eb0cb4084dd6f31253a26cfda3e8e54`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_WRITEPROTECT` - proteger o desproteger contra escritura un intervalo de memoria registrado con userfaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_WRITEPROTECT, ...);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_writeprotect {
    struct uffdio_range  range;  /* Range to change write permission*/
    __u64                mode;   /* Mode to change write permission */
};
```

## Descripción

Protege o desprotege contra escritura un intervalo de memoria registrado con userfaultfd en modo `UFFDIO_REGISTER_MODE_WP`.

Esta estructura admite dos bits de modo:

`UFFDIO_WRITEPROTECT_MODE_WP`

: Si está activado este bit, el ioctl protege contra escritura el intervalo de memoria indicado en `range`. Si no, elimina dicha protección, lo que permite resolver un fallo de página por protección de escritura de userfaultfd.

`UFFDIO_WRITEPROTECT_MODE_DONTWAKE`

: Si está activado este bit, la operación no despierta a ningún hilo que espere la resolución de un fallo de página. Solo puede especificarse cuando no se especifica `UFFDIO_WRITEPROTECT_MODE_WP`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El campo `start` o `len` de la estructura `uffdio_range` (el roff contiene la errata `ufdio_range`) no era un múltiplo del tamaño de la página del sistema; o `len` era cero; o el rango especificado era inválido.

`EAGAIN`

: El proceso fue interrumpido; reinténtese la llamada.

`ENOENT`

: El rango especificado en `range` no es válido. Por ejemplo, la dirección virtual no existe, o no está registrada con el modo de protección contra escritura de userfaultfd.

`EFAULT`

: Se produjo un fallo genérico durante el procesamiento.

## Estándares

Linux.

## Historia

Linux 5.7.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`Documentation/admin-guide/mm/userfaultfd.rst` en el árbol fuente del núcleo Linux

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
