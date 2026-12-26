# tee(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/tee.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Jens Axboe <axboe@kernel.dk>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/tee.2`; SHA-256 `0123c45c34d049adadb382388b1c569a51f705275a50007655dfc0da775f4319`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`tee` - duplicar el contenido de una tubería

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <fcntl.h>
```

```
ssize_t tee(int fd_in, int fd_out, size_t size, unsigned int flags);
```

## Descripción

`tee()` duplica hasta `size` bytes de datos de la tubería a la que se refiere el descriptor de ficheros `fd_in` a la tubería a la que se refiere el descriptor de ficheros `fd_out`. No consume los datos duplicados de `fd_in`, por lo que estos pueden copiarse mediante una llamada posterior a `splice(2)`.

`flags` es una máscara de bits que se forma aplicando OR bit a bit a cero o más de los siguientes valores:

`SPLICE_F_MOVE`

: Actualmente no tiene efecto para `tee()`; véase `splice(2)`.

`SPLICE_F_NONBLOCK`

: No bloquear en E/S; véase `splice(2)` para más detalles.

`SPLICE_F_MORE`

: Actualmente no tiene ningún efecto para `tee()`, pero puede ser implementado en el futuro; véase `splice(2)`.

`SPLICE_F_GIFT`

: No se usa en `tee()`; véase `vmsplice(2)`.

## Valor de retorno

En caso de éxito, `tee()` devuelve el número de bytes duplicados entre la entrada y la salida. Un valor de retorno de 0 significa que no había datos que transferir y que no tendría sentido bloquearse porque no hay escritores conectados al extremo de escritura de la tubería indicada por `fd_in`.

En caso de error, `tee()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: `SPLICE_F_NONBLOCK` se especificó en `flags` o uno de los descriptores de archivo estaba marcado como no bloqueante (`O_NONBLOCK`), y la operación provocaría un bloqueo.

`EINVAL`

: `fd_in` o `fd_out` no se refiere a una tubería; o `fd_in` y `fd_out` se refieren a la misma tubería.

`ENOMEM`

: Fuera de memoria.

## Estándares

Linux.

## Historia

Linux 2.6.17, glibc 2.5.

## Notas

Conceptualmente, `tee()` copia los datos entre las dos tuberías. En realidad no se copian los datos: internamente, `tee()` asigna los datos a la salida simplemente tomando una referencia a la entrada.

## Ejemplos

El ejemplo a continuación implementa un programa `tee(1)` básico utilizando la llamada al sistema `tee()`. Aquí está un ejemplo de su uso:

```
$ date | ./a.out out.log | cat;
Tue Oct 28 10:06:00 CET 2014
$ cat out.log;
Tue Oct 28 10:06:00 CET 2014
```

### Código fuente del programa

```
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int      fd;

    ssize_t  size, ssize;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s <file>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd = open(argv[1], O_WRONLY | O_CREAT | O_TRUNC, 0644);

    if (fd == -1) {

        perror("open");

        exit(EXIT_FAILURE);

    }

    for (;;) {

        /*

         * tee stdin to stdout.

         */

        size = tee(STDIN_FILENO, STDOUT_FILENO,

                  INT_MAX, SPLICE_F_NONBLOCK);

        if (size < 0) {

            if (errno == EAGAIN)

                continue;

            perror("tee");

            exit(EXIT_FAILURE);

        }

        if (size == 0)

            break;

        /*

         * Consume stdin by splicing it to a file.

         */

        while (size > 0) {

            ssize = splice(STDIN_FILENO, NULL, fd, NULL,

                          size, SPLICE_F_MOVE);

            if (ssize < 0) {

                perror("splice");

                exit(EXIT_FAILURE);

            }

            size -= ssize;

        }

    }

    close(fd);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`splice(2)`, `vmsplice(2)`, `pipe(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
