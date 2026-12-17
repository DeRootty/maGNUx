# UFFDIO_COPY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_COPY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_COPY.2const`; SHA-256 `9b2519de3bb6fac965ed0807db8ab5ad2b7380ee80185b90ffb9d09f4dd46cae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_COPY` - copia atómicamente un remanente continuo en el rango registrado por el usuario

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

Copia atómicamente un trozo de memoria continuo en el rango registrado por el usuario y despierte opcionalmente el hilo bloqueado.

El siguiente valor puede ser combinado mediante OR bit a bit en `mode` para cambiar el comportamiento de la operación `UFFDIO_COPY`:

`UFFDIO_COPY_MODE_DONTWAKE`

: No despierte el hilo que espera para la resolución por página

`UFFDIO_COPY_MODE_WP`

: Copiar la página con permiso de sólo lectura. Esto permite al usuario atrapar el siguiente escrito a la página, que bloqueará y generará otro mensaje de usuario por defecto de escritura. Esto se utiliza sólo cuando tanto `UFFDIO_REGISTER_MODE_MISSING` como `UFFDIO_REGISTER_MODE_WP` modos están habilitados para el rango registrado.

El campo `copy` es utilizado por el kernel para devolver el número de bytes que se copiaron en realidad, o un error (un valor negado `errno`-style).El campo `copy` es sólo de salida; no es leído por la operación `UFFDIO_COPY`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En este caso, toda la zona fue copiada.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El número de bytes copiados (es decir, el valor de retorno en el campo `copy`) no equivale al valor especificado en el campo `len`.

`EINVAL`

: Ya sea `dst` o `len` no era un múltiplo del tamaño de la página del sistema, o el rango especificado por `src` y `len` o `dst` y `len` fue inválido.

`EINVAL`

: Se especificó un bit inválido en el campo `mode`.

`ENOENT` (desde Linux 4.11)

: El proceso de defectuoso ha cambiado su diseño de memoria virtual simultáneamente con una operación `UFFDIO_COPY` excepcional.

`ENOSPC` (desde Linux 4.11 hasta Linux 4.13)

: El proceso de descomposición ha salido en el momento de una operación `UFFDIO_COPY`.

`ESRCH` (desde Linux 4.13)

: El proceso de descomposición ha salido en el momento de una operación `UFFDIO_COPY`.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
