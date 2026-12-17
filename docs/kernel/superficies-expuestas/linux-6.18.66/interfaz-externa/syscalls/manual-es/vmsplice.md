# vmsplice(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/vmsplice.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Jens Axboe <axboe@kernel.dk>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/vmsplice.2`; SHA-256 `3b8eb4a66616fadb4e00cc77fe529ddf9d91ea1f5ae74e08a0342ea84f2fcd44`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`vmsplice` - página de usuario de empalme a/desde una tubería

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

Si `fd` se abre para escribir, el sistema `vmsplice()` llama mapas `nr_segs` rangos de memoria de usuario descritos por `iov` en una tubería. Si `fd` se abre para la lectura, la llamada al sistema `vmsplice()` llena `nr_segs` rangos de memoria de usuario descritos por `iov` desde una tubería. El descriptor de archivos `fd` debe referirse a una tubería.

El puntero `iov` apunta a una matriz de estructuras `iovec` como se describe en `iovec(3type)`.

El argumento `flags` es una máscara de bits que se compone por ORing juntos cero o más de los siguientes valores:

`SPLICE_F_MOVE`

: Desuso para `vmsplice()`; véase `splice(2)`.

`SPLICE_F_NONBLOCK`

: No bloquee en I/O; consulte `splice(2)` para más detalles.

`SPLICE_F_MORE`

: Actualmente no tiene ningún efecto para `vmsplice()`, pero puede ser implementado en el futuro; véase `splice(2)`.

`SPLICE_F_GIFT`

: Las páginas de usuario son un regalo para el núcleo. La aplicación puede no modificar esta memoria nunca, de lo contrario la página caché y datos on-disk pueden diferir. Las páginas de regalo al núcleo significa que un `splice(2)` `SPLICE_F_MOVE` posterior puede mover con éxito las páginas; si esta indicador no se especifica, entonces un `splice(2)` `SPLICE_F_MOVE` posterior debe copiar las páginas. Los datos también deben estar correctamente alineados en la página, tanto en memoria como en longitud.

## Valor de retorno

Al finalizar el éxito, `vmsplice()` devuelve el número de bytes transferidos a la tubería. En caso de error, `vmsplice()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: `SPLICE_F_NONBLOCK` fue especificado en `flags`, y la operación bloquearía.

`EBADF`

: `fd` no es válido, o no se refiere a una tubería.

`EINVAL`

: `nr_segs` es mayor que `IOV_MAX`; o la memoria no alineada si `SPLICE_F_GIFT` set.

`ENOMEM`

: Fuera de memoria.

## Estándares

Linux.

## Historia

Linux 2.6.17, glibc 2.5.

## Notas

`vmsplice()` sigue las otras funciones de tipo de lectura/escritura vectorizadas cuando se trata de limitaciones en el número de segmentos que se están pasando. Este límite es `IOV_MAX` como se define en `<limits.h>`. Actualmente, este límite es 1024.

`vmsplice()` realmente soporta el verdadero espolvoreo sólo desde la memoria del usuario a una tubería. En la dirección opuesta, en realidad sólo copia los datos al espacio del usuario. Pero esto hace que la interfaz sea agradable y simétrica y permite a la gente construir en `vmsplice()` con espacio para la mejora futura en el rendimiento.

## Véase también

`splice(2)`, `tee(2)`, `pipe(7)`
