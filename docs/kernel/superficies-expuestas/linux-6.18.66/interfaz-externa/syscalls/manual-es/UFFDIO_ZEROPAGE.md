# UFFDIO_ZEROPAGE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_ZEROPAGE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_ZEROPAGE.2const`; SHA-256 `075f2b21c900da84a17dcb02ae59c65210ebc9632f85d261a383f4c315d7d1d3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_ZEROPAGE` - poner a cero un intervalo de memoria registrado con userfaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_ZEROPAGE, struct uffdio_zeropage *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_zeropage {
    struct uffdio_range  range;
    __u64                mode;      /* Flags controlling behavior */
    __s64                zeropage;  /* Number of bytes zeroed */
};
```

## Descripción

Pone a cero un intervalo de memoria registrado con userfaultfd.

El siguiente valor puede ser combinado mediante OR bit a bit en `mode` para cambiar el comportamiento de la operación `UFFDIO_ZEROPAGE`:

`UFFDIO_ZEROPAGE_MODE_DONTWAKE`

: No despierta al hilo que está esperando la resolución del fallo de página.

El campo `zeropage` es utilizado por el kernel para devolver el número de bytes efectivamente puestos a cero, o un error de la misma manera que `UFFDIO_COPY`. Si el valor de retorno en el campo `zeropage` no coincide con el valor que se especificó en `range.len`, la operación falla con el error `EAGAIN`. El campo `zeropage` es solo de salida: la operación `UFFDIO_ZEROPAGE` no lo lee.

## Valor de retorno

Esta operación de `ioctl(2)` devuelve 0 en caso de éxito. En ese caso se ha puesto a cero toda el área. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EAGAIN`

: El número de bytes puestos a cero (es decir, el valor de retorno en el campo `zeropage`) no equivale al valor especificado en el campo `range.len`.

`EINVAL`

: `range.start` o `range.len` no era múltiplo del tamaño de página del sistema; o `range.len` era cero; o el intervalo indicado no era válido.

`EINVAL`

: Se especificó un bit inválido en el campo `mode`.

`ESRCH` (desde Linux 4.13)

: El proceso que sufrió el fallo de página ya había terminado en el momento de la operación `UFFDIO_ZEROPAGE`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
