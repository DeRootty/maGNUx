# UFFDIO_WAKE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_WAKE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_WAKE.2const`; SHA-256 `663aad3d6acca13052f9f2bbc3702225ad1975fd0d4a0dc8276f413344474962`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_WAKE` - Desperta un hilo esperando la resolución por página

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

Desperta el hilo esperando la resolución de página por defecto en un rango de dirección de memoria especificado.

La operación `UFFDIO_WAKE` se utiliza en conjunto con `UFFDIO_COPY` y `UFFDIO_ZEROPAGE` operaciones que tienen la `UFFDIO_COPY_MODE_DONTWAKE` o `UFFDIO_ZEROPAGE_MODE_DONTWAKE` bits en el campo `mode`. El monitor de usuario puede realizar varias operaciones `UFFDIO_COPY` y `UFFDIO_ZEROPAGE` en un lote y luego despertar explícitamente el hilo de falla utilizando `UFFDIO_WAKE`.

## Valor de retorno

Esta operación `ioctl(2)` devuelve 0 en el éxito. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El campo `start` o `len` de la estructura `ufdio_range` no era un múltiplo del tamaño de la página del sistema; o `len` era cero; o el rango especificado era inválido.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `UFFDIO_REGISTER(2const)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
