# UFFDIO_COPY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_COPY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_COPY.2const`; SHA-256 `9b2519de3bb6fac965ed0807db8ab5ad2b7380ee80185b90ffb9d09f4dd46cae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_COPY` - copia atómicamente un bloque contiguo de memoria al intervalo registrado con userfault

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_COPY, struct uffdio_copy *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_copy {
    __u64  dst;   /* Destination of copy */
    __u64  src;   /* Source of copy */
    __u64  len;   /* Number of bytes to copy */
    __u64  mode;  /* Flags controlling behavior of copy */
    __s64  copy;  /* Number of bytes copied, or negated error */
};
```

## Descripción

Copia atómicamente un bloque contiguo de memoria al intervalo registrado con userfault y, opcionalmente, despierta al hilo bloqueado.

El siguiente valor puede ser combinado mediante OR bit a bit en `mode` para cambiar el comportamiento de la operación `UFFDIO_COPY`:

`UFFDIO_COPY_MODE_DONTWAKE`

: No despierta al hilo que espera la resolución del fallo de página.

`UFFDIO_COPY_MODE_WP`

: Copia la página con permiso de solo lectura. Permite al usuario interceptar la siguiente escritura en la página, que se bloqueará y generará otro mensaje userfault por protección de escritura. Solo se utiliza cuando están habilitados ambos modos, `UFFDIO_REGISTER_MODE_MISSING` y `UFFDIO_REGISTER_MODE_WP`, para el intervalo registrado.

El núcleo utiliza el campo `copy` para devolver el número de bytes efectivamente copiados o un error (un valor negativo del tipo `errno`). El campo `copy` es exclusivamente de salida: la operación `UFFDIO_COPY` no lo lee.

## Valor de retorno

En caso de éxito se devuelve 0. En este caso, toda la zona fue copiada.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EAGAIN`

: El número de bytes copiados (es decir, el valor de retorno en el campo `copy`) no equivale al valor especificado en el campo `len`.

`EINVAL`

: `dst` o `len` no eran múltiplos del tamaño de página del sistema, o el intervalo especificado por `src` y `len`, o por `dst` y `len`, no era válido.

`EINVAL`

: Se especificó un bit inválido en el campo `mode`.

`ENOENT` (desde Linux 4.11)

: El proceso que provocó el fallo de página ha cambiado la disposición de su memoria virtual mientras había una operación `UFFDIO_COPY` pendiente.

`ENOSPC` (desde Linux 4.11 hasta Linux 4.13)

: El proceso que provocó el fallo de página ha terminado en el momento de una operación `UFFDIO_COPY`.

`ESRCH` (desde Linux 4.13)

: El proceso que provocó el fallo de página ha terminado en el momento de una operación `UFFDIO_COPY`.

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
