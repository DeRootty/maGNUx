# UFFDIO_CONTINUE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_CONTINUE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_CONTINUE.2const`; SHA-256 `cd0e9dea993bd5092f7d649f9f9c129ae3f01a356cbf537a34f31a886010f505`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_CONTINUE` - resolver una falta de página menor

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_CONTINUE, struct uffdio_continue *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_continue {
    struct uffdio_range  range;

                     /* Range to install PTEs for and continue */
    __u64   mode;    /* Flags controlling the behavior of continue */
    __s64   mapped;  /* Number of bytes mapped, or negated error */
};
```

## Descripción

Resolver una falla de página menor instalando entradas de tabla de página para páginas existentes en el caché de página.

El siguiente valor puede ser combinado mediante OR bit a bit en `mode` para cambiar el comportamiento de la operación `UFFDIO_CONTINUE`:

`UFFDIO_CONTINUE_MODE_DONTWAKE`

: No despierte el hilo que espera para la resolución de página por defecto.

El campo `mapped` es utilizado por el kernel para devolver el número de bytes que fueron realmente mapeados, o un error de la misma manera que `UFFDIO_COPY`. Si el valor de retorno en el campo `mapped` no coincide con el valor que se especificó en `range.len`, la operación falla con el error `EAGAIN`. El campo `mapped` es sólo salida; no se lee por la operación `UFFDIO_CONTINUE`.

## Valor de retorno

Esta operación `ioctl(2)` devuelve 0 en éxito. En este caso, toda la zona fue mapeada. En error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El número de bytes mapeados (es decir, el valor de retorno en el campo `mapped`) no equivale al valor especificado en el campo `range.len`.

`EEXIST`

: Una o más páginas ya fueron mapeadas en el rango dado.

`EFAULT`

: No se puede encontrar ninguna página existente en el caché de página para el rango dado.

`EINVAL`

: O `range.start` o `range.len` no era un múltiplo del tamaño de la página del sistema; o `range.len` era cero; o el rango especificado era inválido.

`EINVAL`

: Se especificó un bit inválido en el campo `mode`.

`ENOENT`

: El proceso de defectuoso ha cambiado su diseño de memoria virtual simultáneamente con una operación `UFFDIO_CONTINUE` excepcional.

`ENOMEM`

: No se pudo localizar la memoria necesaria para configurar las cartografías de la tabla de páginas.

`ESRCH`

: El proceso de descomposición ha salido en el momento de una operación `UFFDIO_CONTINUE`.

## Estándares

Linux.

## Historia

Linux 5.13.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
