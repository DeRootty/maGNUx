# UFFDIO_WAKE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_WAKE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_WAKE.2const`; SHA-256 `663aad3d6acca13052f9f2bbc3702225ad1975fd0d4a0dc8276f413344474962`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_WAKE` - despertar un hilo que espera la resolución de un fallo de página

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_WAKE, const struct uffdio_range *argp);
```

## Descripción

Despierta el hilo que espera la resolución de un fallo de página en un intervalo especificado de direcciones de memoria.

La operación `UFFDIO_WAKE` se utiliza junto con las operaciones `UFFDIO_COPY` y `UFFDIO_ZEROPAGE` que tienen activado en el campo `mode` el bit `UFFDIO_COPY_MODE_DONTWAKE` o `UFFDIO_ZEROPAGE_MODE_DONTWAKE`. El monitor de userfault puede realizar varias operaciones `UFFDIO_COPY` y `UFFDIO_ZEROPAGE` en lote y después despertar explícitamente al hilo que sufrió el fallo mediante `UFFDIO_WAKE`.

## Valor de retorno

Esta operación `ioctl(2)` devuelve 0 en caso de éxito. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El campo `start` o el campo `len` de la estructura `ufdio_range` no era un múltiplo del tamaño de página del sistema; o `len` era cero; o el intervalo indicado era inválido por otro motivo.

Nota de cotejo: la descripción de `EINVAL` del original escribe `ufdio_range`, mientras que la sinopsis declara `struct uffdio_range`. Se conserva esta discrepancia del original.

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
