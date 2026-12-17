# UFFDIO_WRITEPROTECT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_WRITEPROTECT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_WRITEPROTECT.2const`; SHA-256 `d85e013deb035b6942ac0cf87163a3d31eb0cb4084dd6f31253a26cfda3e8e54`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_WRITEPROTECT` - protección de escritura o de escritura-desproteger un rango de memoria registrado por el usuariofaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_WRITEPROTECT, ...);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_writeprotect {
    struct uffdio_range  range;  /* Range to change write permission*/
    __u64                mode;   /* Mode to change write permission */
};
```

## Descripción

Proteger o desproteger un rango de memoria registrado por el usuariofaultfd con el modo `UFFDIO_REGISTER_MODE_WP`.

Hay dos bits de modo que se soportan en esta estructura:

`UFFDIO_WRITEPROTECT_MODE_WP`

: Cuando se establece este bit de modo, el ioctl será una operación de protección de escritura en el rango de memoria especificado por `range`. De lo contrario será una operación de desprotección de escritura en el rango especificado, que se puede utilizar para resolver un fallo de página de protección de escritura de usuario.

`UFFDIO_WRITEPROTECT_MODE_DONTWAKE`

: Cuando se establece este bit de modo, no despierte ningún hilo que espere la resolución de página por defecto después de la operación. Esto se puede especificar sólo si `UFFDIO_WRITEPROTECT_MODE_WP` no se especifica.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El campo `start` o `len` de la estructura `ufdio_range` no era un múltiplo del tamaño de la página del sistema; o `len` era cero; o el rango especificado era inválido.

`EAGAIN`

: El proceso fue interrumpido; reiniciar esta llamada.

`ENOENT`

: El rango especificado en `range` no es válido. Por ejemplo, la dirección virtual no existe, o no está registrada con el modo de protección de escritura por defecto de usuario.

`EFAULT`

: Encontramos una falla genérica durante el procesamiento.

## Estándares

Linux.

## Historia

Linux 5.7.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`Documentation/admin-guide/mm/userfaultfd.rst` en el árbol fuente del núcleo Linux
