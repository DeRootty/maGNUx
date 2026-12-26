# UFFDIO_UNREGISTER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_UNREGISTER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_UNREGISTER.2const`; SHA-256 `8f0503ee3016e7b548145a832f0498d32a28606d78bd2d09675fddf7ff0dff28`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_UNREGISTER` - anular el registro de un intervalo de direcciones de memoria de userfaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_UNREGISTER, const struct uffdio_range *argp);
```

## Descripción

Anula el registro de un intervalo de direcciones de memoria de userfaultfd. Las páginas del intervalo deben ser «compatibles» (véase `UFFDIO_REGISTER(2const)`).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El campo `argp->start` o el campo `argp->len` no era un múltiplo del tamaño de página del sistema; o `argp->len` era cero; o estos campos eran inválidos por otro motivo.

`EINVAL`

: Había un mapeo incompatible en el intervalo de direcciones indicado.

`EINVAL`

: No había ningún mapeo en el intervalo de direcciones indicado.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `UFFDIO_REGISTER(2const)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
