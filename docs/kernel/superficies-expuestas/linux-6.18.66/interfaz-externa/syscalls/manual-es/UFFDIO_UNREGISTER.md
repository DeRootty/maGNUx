# UFFDIO_UNREGISTER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_UNREGISTER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_UNREGISTER.2const`; SHA-256 `8f0503ee3016e7b548145a832f0498d32a28606d78bd2d09675fddf7ff0dff28`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_UNREGISTER` - sin registrar un rango de dirección de memoria desde userfaultfd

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

Desregistre un rango de dirección de memoria desde userfaultfd. Las páginas en el rango deben ser “compatibles” (ver `UFFDIO_REGISTER(2const)`).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Ya sea `argp->start` o los campos `argp->len` no eran múltiples del tamaño de la página del sistema; o el campo `argp->len` era cero; o estos campos eran inválidos de otra manera.

`EINVAL`

: Allí como una asignación incompatible en el rango de direcciones especificado.

`EINVAL`

: No había ningún mapeo en el rango de direcciones especificado.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `UFFDIO_REGISTER(2const)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
