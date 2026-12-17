# UFFDIO_POISON(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_POISON.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_POISON.2const`; SHA-256 `90615c8ac2b542ef220a9f7b9b0e8b8e965a45e219f817c20d38622befc3d66a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_POISON` - marcar un rango de dirección como "envenenado"

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_POISON, ...);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_poison {
	struct uffdio_range  range;
	                  /* Range to install poison PTE markers in */
	__u64   mode;     /* Flags controlling the behavior of poison */
	__s64   updated;  /* Number of bytes poisoned, or negated error */
};
```

## Descripción

Marcar un rango de dirección como "envenenado". Los futuros accesos a estas direcciones aumentarán una señal `SIGBUS`. A diferencia de `MADV_HWPOISON` esto funciona instalando entradas de la página, en lugar de "realmente" envenenando las páginas físicas subyacentes. Esto significa que sólo afecta este espacio de dirección particular.

El siguiente valor puede ser combinado mediante OR bit a bit en `mode` para cambiar el comportamiento de la operación `UFFDIO_POISON`:

`UFFDIO_POISON_MODE_DONTWAKE`

: No despierte el hilo que espera para la resolución de página por defecto.

El campo `updated` es utilizado por el kernel para devolver el número de bytes que fueron envenenados en realidad, o un error de la misma manera que `UFFDIO_COPY`. Si el valor de retorno en el campo `updated` no coincide con el valor que se especificó en `range.len`, la operación falla con el error `EAGAIN`. El campo `updated` es sólo salida; no se lee por la operación `UFFDIO_POISON`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En este caso, toda la zona fue envenenada.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El número de bytes mapeados (es decir, el valor de retorno en el campo `updated`) no equivale al valor especificado en el campo `range.len`.

`EINVAL`

: O `range.start` o `range.len` no era un múltiplo del tamaño de la página del sistema; o `range.len` era cero; o el rango especificado era inválido.

`EINVAL`

: Se especificó un bit inválido en el campo `mode`.

`EEXIST`

: Una o más páginas ya fueron mapeadas en el rango dado.

`ENOENT`

: El proceso de defectuoso ha cambiado su diseño de memoria virtual simultáneamente con una operación `UFFDIO_POISON` excepcional.

`ENOMEM`

: No se pudo localizar la memoria para las entradas de la tabla de páginas.

`ESRCH`

: El proceso de descomposición ha salido en el momento de una operación `UFFDIO_POISON`.

## Estándares

Linux.

## Historia

Linux 6.6.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
