# PAGEMAP_SCAN(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PAGEMAP_SCAN.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2023, Collabora; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PAGEMAP_SCAN.2const`; SHA-256 `5512419abdbf983c1cbf8aecf5b719a3d231c2a812403ed3350b492b16a08f16`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PAGEMAP_SCAN` - conseguir y/o claras indicadores de página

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

Esta `ioctl(2)` se utiliza para obtener y descifrar opcionalmente algunas indicadores específicas de las entradas de la tabla de página. La información se devuelve con `PAGE_SIZE` granularidad.

Para comenzar a rastrear el estado escrito (flag) de una página o rango de memoria, el `UFFD_FEATURE_WP_ASYNC` debe ser habilitado por `UFFDIO_API` `ioctl(2)` en `userfaultfd` y el rango de memoria debe estar registrado con `UFFDIO_REGISTER` `ioctl(2)` en modo `UFFDIO_REGISTER_MODE_WP`.

### Banderas de página compatibles

Se admiten las siguientes indicadores de entrada de la página:

`PAGE_IS_WPALLOWED`

: La página tiene una protección de escritura asincrónica habilitada.

`PAGE_IS_WRITTEN`

: La página ha sido escrita desde el momento en que fue escrito protegido.

`PAGE_IS_FILE`

: La página está respaldada.

`PAGE_IS_PRESENT`

: La página está presente en la memoria.

`PAGE_IS_SWAPPED`

: La página está intercambiada.

`PAGE_IS_PFNZERO`

: La página tiene cero `PFN`.

`PAGE_IS_HUGE`

: La página es `THP` o Hugetlb respaldado.

### Operaciones de apoyo

La operación de la compra se realiza siempre si se especifica el búfer de salida. Las otras operaciones son las siguientes:

`PM_SCAN_WP_MATCHING`

: Escribe proteger las páginas concordadas.

`PM_SCAN_CHECK_WPASYNC`

: Aborta el escaneo cuando se encuentra una página que no tiene habilitada la protección de Userfaultfd Asynchronous Write.

### El argumento `struct` `pm_scan_arg`

`size`

: Este campo debe ser fijado al tamaño de la estructura en bytes, como en `sizeof(struct pm_scan_arg)`.

indicadores

: Las operaciones que se realizarán se especifican en ella.

`start`

: La dirección inicial del escaneo se especifica en ella.

`end`

: La dirección final del escaneo se especifica en él.

`walk_end`

: El núcleo devuelve la dirección final del escáner en él. El `walk_end` igual a `end` significa que el escaneo ha completado en todo el rango.

`vec`

: Dirección de `page_region` array para salida.

`vec_len`

: La longitud de la matriz `page_region` struct.

`max_pages`

: Es el límite opcional para el número de páginas de salida requeridas.

`category_inverted`

: `PAGE_IS_`*** categorías que los valores coinciden con 0 en lugar de 1.

`category_mask`

: Saltar páginas para las cuales ninguna categoría `PAGE_IS_`*** no coincide.

`category_anyof_mask`

: Saltar páginas para las que no hay partidos de categoría `PAGE_IS_`***.

`return_mask`

: `PAGE_IS_`*** categorías que se van a informar en `page_region`.

## Valor de retorno

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los códigos de error pueden ser uno de, pero no se limitan a, los siguientes:

`EINVAL`

: Inválidos argumentos i.e., inválidos `size` del argumento, inválidos `flags`, inválidos `categories`, la dirección `start` no está alineada con `PAGE_SIZE`, o `vec_len` se especifica cuando `vec` es `NULL`.

`EFAULT`

: Invalid `arg` pointer, invalid `vec` pointer, o rango de dirección inválido especificado por `start` y `end`.

`ENOMEM`

: No hay memoria disponible.

`EINTR`

: La señal fatal está pendiente.

## Estándares

Linux.

## Historia

Linux 6.7.

## Véase también

`ioctl(2)`
