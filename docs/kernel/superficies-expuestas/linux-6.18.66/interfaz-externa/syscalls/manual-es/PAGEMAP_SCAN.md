# PAGEMAP_SCAN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PAGEMAP_SCAN.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-112). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-112.md).

Autoría: Copyright 2023, Collabora; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PAGEMAP_SCAN.2const`; SHA-256 `5512419abdbf983c1cbf8aecf5b719a3d231c2a812403ed3350b492b16a08f16`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PAGEMAP_SCAN` — obtener y/o borrar indicadores de página

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/fs.h>  /* Definition of PAGE* and PM_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int pagemap_fd, PAGEMAP_SCAN, struct pm_scan_arg *arg);
```

```
#include <linux/fs.h>
```

```

```

```
struct pm_scan_arg {
    __u64  size;
    __u64  flags;
    __u64  start;
    __u64  end;
    __u64  walk_end;
    __u64  vec;
    __u64  vec_len;
    __u64  max_pages;
    __u64  category_inverted;
    __u64  category_mask;
    __u64  category_anyof_mask;
    __u64  return_mask;
};
```

```
struct page_region {
    __u64  start;
    __u64  end;
    __u64  categories;
};
```

## Descripción

Esta operación `ioctl(2)` se utiliza para obtener y, opcionalmente, borrar determinados indicadores de las entradas de la tabla de páginas. La información se devuelve con una granularidad de `PAGE_SIZE`.

Para comenzar a realizar el seguimiento del estado de escritura (indicador) de una página o rango de memoria, debe habilitarse `UFFD_FEATURE_WP_ASYNC` mediante la operación `ioctl(2)` `UFFDIO_API` sobre userfaultfd, y debe registrarse el rango de memoria mediante la operación `ioctl(2)` `UFFDIO_REGISTER` en modo `UFFDIO_REGISTER_MODE_WP`.

### Indicadores de página admitidos

Se admiten los siguientes indicadores de las entradas de la tabla de páginas:

`PAGE_IS_WPALLOWED`

: La página tiene habilitada la protección asíncrona contra escritura.

`PAGE_IS_WRITTEN`

: Se ha escrito en la página desde que se protegió contra escritura.

`PAGE_IS_FILE`

: La página está respaldada por un archivo.

`PAGE_IS_PRESENT`

: La página está presente en memoria.

`PAGE_IS_SWAPPED`

: La página se encuentra en el espacio de intercambio.

`PAGE_IS_PFNZERO`

: La página tiene un PFN igual a cero.

`PAGE_IS_HUGE`

: La página está respaldada por THP o Hugetlb.

### Operaciones admitidas

La operación de obtención siempre se realiza si se especifica el búfer de salida. Las demás operaciones son las siguientes:

`PM_SCAN_WP_MATCHING`

: Protege contra escritura las páginas que coinciden con los criterios de selección.

`PM_SCAN_CHECK_WPASYNC`

: Interrumpe el recorrido cuando se encuentra una página que no tiene habilitada la protección asíncrona contra escritura de userfaultfd.

### El argumento `struct pm_scan_arg`

`size`

: Este campo debe establecerse al tamaño de la estructura en bytes, como en `sizeof(struct pm_scan_arg)`.

`flags`

: Especifica las operaciones que deben realizarse.

`start`

: Especifica la dirección inicial del recorrido.

`end`

: Especifica la dirección final del recorrido.

`walk_end`

: El núcleo devuelve en este campo la dirección en la que ha terminado el recorrido. Que `walk_end` sea igual a `end` significa que el recorrido ha abarcado todo el rango.

`vec`

: Dirección del array de estructuras `page_region` destinado a la salida.

`vec_len`

: Longitud del array de estructuras `page_region`.

`max_pages`

: Límite opcional del número de páginas de salida solicitado.

`category_inverted`

: Categorías `PAGE_IS_*` cuyos valores coinciden con el criterio de selección si son 0 en vez de 1.

`category_mask`

: Omite las páginas para las que alguna de las categorías `PAGE_IS_*` seleccionadas no coincide.

`category_anyof_mask`

: Omite las páginas para las que ninguna de las categorías `PAGE_IS_*` seleccionadas coincide.

`return_mask`

: Categorías `PAGE_IS_*` que deben comunicarse en `page_region`.

## Valor de retorno

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Los códigos de error pueden ser, entre otros, los siguientes:

`EINVAL`

: Argumentos no válidos: por ejemplo, `size` del argumento no válido, `flags` no válidos, `categories` no válidas, la dirección `start` no está alineada con `PAGE_SIZE` o se especifica `vec_len` cuando `vec` es `NULL`.

`EFAULT`

: Puntero `arg` no válido, puntero `vec` no válido o rango de direcciones no válido especificado mediante `start` y `end`.

`ENOMEM`

: No hay memoria disponible.

`EINTR`

: Hay una señal fatal pendiente.

## Estándares

Linux.

## Historia

Linux 6.7.

## Véase también

`ioctl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
