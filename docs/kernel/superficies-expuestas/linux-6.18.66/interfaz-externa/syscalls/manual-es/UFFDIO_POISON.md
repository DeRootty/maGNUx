# UFFDIO_POISON(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_POISON.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_POISON.2const`; SHA-256 `90615c8ac2b542ef220a9f7b9b0e8b8e965a45e219f817c20d38622befc3d66a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_POISON` - marcar un intervalo de direcciones como "envenenado"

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

Marca un intervalo de direcciones como «envenenado». Los accesos posteriores a estas direcciones provocarán una señal `SIGBUS`. A diferencia de `MADV_HWPOISON`, esto funciona instalando entradas en la tabla de páginas en vez de envenenar efectivamente las páginas físicas subyacentes. Por tanto, solo afecta a ese espacio de direcciones concreto.

El siguiente valor puede ser combinado mediante OR bit a bit en `mode` para cambiar el comportamiento de la operación `UFFDIO_POISON`:

`UFFDIO_POISON_MODE_DONTWAKE`

: No despierta al hilo que está esperando la resolución del fallo de página.

El núcleo utiliza `updated` para devolver el número de bytes efectivamente envenenados o un error, del mismo modo que en `UFFDIO_COPY`. Si el valor de retorno en el campo `updated` no coincide con el valor que se especificó en `range.len`, la operación falla con el error `EAGAIN`. El campo `updated` es exclusivamente de salida: la operación `UFFDIO_POISON` no lo lee.

## Valor de retorno

En caso de éxito se devuelve 0. En este caso, toda la zona fue envenenada.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EAGAIN`

: El número de bytes mapeados (es decir, el valor de retorno en el campo `updated`) no equivale al valor especificado en el campo `range.len`.

`EINVAL`

: `range.start` o `range.len` no eran múltiplos del tamaño de página del sistema; `range.len` era cero; o el intervalo indicado no era válido.

`EINVAL`

: Se especificó un bit inválido en el campo `mode`.

`EEXIST`

: Una o más páginas ya fueron mapeadas en el rango dado.

`ENOENT`

: El proceso que provocó el fallo de página ha cambiado la disposición de su memoria virtual mientras había una operación `UFFDIO_POISON` pendiente.

`ENOMEM`

: Falló la asignación de memoria para las entradas de la tabla de páginas.

`ESRCH`

: El proceso que provocó el fallo de página ha terminado en el momento de una operación `UFFDIO_POISON`.

## Estándares

Linux.

## Historia

Linux 6.6.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
