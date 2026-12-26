# vmsplice(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/vmsplice.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Jens Axboe <axboe@kernel.dk>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/vmsplice.2`; SHA-256 `3b8eb4a66616fadb4e00cc77fe529ddf9d91ea1f5ae74e08a0342ea84f2fcd44`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`vmsplice` - transferir páginas de usuario hacia o desde una tubería mediante splice

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <fcntl.h>
```

```
ssize_t vmsplice(int fd, const struct iovec *iov,
                 size_t nr_segs, unsigned int flags);
```

## Descripción

Si `fd` se abrió para escritura, la llamada al sistema `vmsplice()` mapea en una tubería los `nr_segs` intervalos de memoria de usuario descritos por `iov`. Si `fd` se abrió para lectura, `vmsplice()` llena esos `nr_segs` intervalos con datos de una tubería. El descriptor `fd` debe referirse a una tubería.

El puntero `iov` apunta a una matriz de estructuras `iovec` como se describe en `iovec(3type)`.

El argumento `flags` es una máscara de bits que se forma combinando por OR bit a bit cero o más de los siguientes valores:

`SPLICE_F_MOVE`

: No se usa en `vmsplice()`; véase `splice(2)`.

`SPLICE_F_NONBLOCK`

: No bloquear en E/S; consulte `splice(2)` para más detalles.

`SPLICE_F_MORE`

: Actualmente no tiene ningún efecto para `vmsplice()`, pero puede ser implementado en el futuro; véase `splice(2)`.

`SPLICE_F_GIFT`

: Se ceden las páginas de usuario al kernel. La aplicación no debe volver a modificar nunca esa memoria; de lo contrario, los datos de la caché de páginas y los del disco podrían divergir. Ceder páginas al kernel permite que una operación posterior de `splice(2)` con `SPLICE_F_MOVE` las mueva; si no se especifica este indicador, una operación posterior con `SPLICE_F_MOVE` debe copiarlas. Los datos también deben estar alineados correctamente a tamaño de página, tanto en dirección como en longitud.

## Valor de retorno

En caso de éxito, `vmsplice()` devuelve el número de bytes transferidos a la tubería. En caso de error, `vmsplice()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: `SPLICE_F_NONBLOCK` fue especificado en `flags`, y la operación bloquearía.

`EBADF`

: `fd` no es válido, o no se refiere a una tubería.

`EINVAL`

: `nr_segs` es mayor que `IOV_MAX`; o la memoria no está alineada si se activa `SPLICE_F_GIFT`.

`ENOMEM`

: Fuera de memoria.

## Estándares

Linux.

## Historia

Linux 2.6.17, glibc 2.5.

## Notas

`vmsplice()` sigue las otras funciones de tipo de lectura/escritura vectorizadas cuando se trata de limitaciones en el número de segmentos que se están pasando. Este límite es `IOV_MAX` como se define en `<limits.h>`. Actualmente, este límite es 1024.

`vmsplice()` solo admite una transferencia real por splice desde memoria de usuario a una tubería. En el sentido contrario únicamente copia los datos al espacio de usuario. Esto proporciona una interfaz simétrica que permite construir sobre `vmsplice()` y deja margen para futuras mejoras de rendimiento.

## Véase también

`splice(2)`, `tee(2)`, `pipe(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
