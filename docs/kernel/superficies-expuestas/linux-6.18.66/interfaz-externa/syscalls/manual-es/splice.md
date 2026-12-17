# splice(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/splice.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Jens Axboe <axboe@kernel.dk>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/splice.2`; SHA-256 `f3c832e9ce611078d7f44c386dd7798bd2ec47f96e79be01bededa4a49e72ad8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`splice` - datos de empalme a/desde una tubería

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#define _FILE_OFFSET_BITS 64
#include <fcntl.h>
```

```
ssize_t splice(int fd_in, off_t *_Nullable off_in,
               int fd_out, off_t *_Nullable off_out,
               size_t size, unsigned int flags);
```

## Descripción

`splice()` mueve datos entre dos descriptores de archivos sin copiar entre el espacio de dirección del kernel y el espacio de dirección del usuario. Transfiere hasta `size` bytes de datos del descriptor de archivos `fd_in` al descriptor de archivos `fd_out`, donde uno de los descriptores de archivos debe referirse a una tubería.

Los siguientes semánticos se aplican para `fd_in` y `off_in`:

•

: Si `fd_in` se refiere a una tubería, entonces `off_in` debe ser `NULL`.

•

: Si `fd_in` no se refiere a una tubería y `off_in` es `NULL`, entonces los bytes se leen desde `fd_in` comenzando desde el offset del archivo, y el offset del archivo se ajusta adecuadamente.

•

: Si `fd_in` no se refiere a una tubería y `off_in` no es `NULL`, entonces `off_in` debe apuntar a un búfer que especifica el offset inicial de el cual los bytes serán leídos desde `fd_in`; en este caso, el desplazamiento del archivo de `fd_in` no se cambia, y el offset apuntado por `off_in` se ajusta apropiadamente en su lugar.

Se solicitan declaraciones analógicas para `fd_out` y `off_out`.

El argumento `flags` es una máscara de bits que se compone por ORing juntos cero o más de los siguientes valores:

`SPLICE_F_MOVE`

: Intento mover páginas en lugar de copiar. Esto es sólo una pista al núcleo: las páginas pueden ser copiadas si el núcleo no puede mover las páginas de la tubería, o si los búferes de tubería no se refieren a páginas completas. La implementación inicial de esta indicador fue despreocupada: por lo tanto, comenzando en Linux 2.6.21 es un no-op (pero todavía está permitido en una llamada `splice()`); en el futuro, se puede restaurar una implementación correcta.

`SPLICE_F_NONBLOCK`

: No bloquee en I/O. Esto hace que las operaciones de tuberías de empalme no se bloqueen, pero `splice()` puede bloquearse sin embargo porque los descriptores de archivo que son a/desde el bloque de la barra (a menos que tengan el conjunto de el indicador `O_NONBLOCK`).

`SPLICE_F_MORE`

: Más datos vendrán en un empalme posterior. Esto es un consejo útil cuando el `fd_out` se refiere a un socket (ver también la descripción de `MSG_MORE` en `send(2)`, y la descripción de `TCP_CORK` en `tcp(7)`).

`SPLICE_F_GIFT`

: Desuso para `splice()`; véase `vmsplice(2)`.

## Valor de retorno

En caso de éxito, `splice()` devuelve el número de bytes transferidos hacia o desde la tubería.

Un valor de retorno de 0 significa final de entrada. Si `fd_in` se refiere a una tubería, entonces esto significa que no había datos para transferir, y no tendría sentido bloquear porque no hay escritores conectados al final de la tubería.

En caso de error, `splice()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: `SPLICE_F_NONBLOCK` se especificó en `flags` o uno de los descriptores de archivos se había marcado como no bloque (`O_NONBLOCK`)`,` y la operación bloquearía.

`EBADF`

: Uno o ambos descriptores de archivos no son válidos, o no tienen el modo de escritura de lectura adecuado.

`EINVAL`

: El sistema de archivos objetivo no soporta el espolvoreo.

`EINVAL`

: El archivo objetivo se abre en modo de apéndice.

`EINVAL`

: Ninguno de los descriptores de archivo se refiere a una tubería.

`EINVAL`

: Se dio un offset para dispositivo no sembrable (por ejemplo, una tubería).

`EINVAL`

: `fd_in` y `fd_out` se refieren a la misma tubería.

`ENOMEM`

: Fuera de memoria.

`ESPIPE`

: O `off_in` o `off_out` no fue `NULL`, pero el descriptor de archivo correspondiente se refiere a una tubería.

## Estándares

Linux.

## Historia

Linux 2.6.17, glibc 2.5.

En Linux 2.6.30 y antes, se requiere exactamente uno de `fd_in` y `fd_out` para ser una tubería. Desde Linux 2.6.31, ambos argumentos pueden referirse a tuberías.

## Notas

Los tres sistemas llaman `splice()`, `vmsplice(2)` y `tee(2)`, proporcionan programas de espacio-usuario con control completo sobre un buffer de núcleo arbitrario, implementado dentro del núcleo utilizando el mismo tipo de buffer que se utiliza para una tubería. En resumen, estas llamadas al sistema realizan las siguientes tareas:

`splice()`

: mueve datos del búfer a un descriptor de archivos arbitrarios, o viceversa, o de un búfer a otro.

`tee(2)`

: "copias" los datos de un búfer a otro.

`vmsplice(2)`

: Datos de "copias" desde el espacio de usuario hasta el búfer.

Aunque hablamos de copiar, generalmente se evitan copias reales. El núcleo lo hace mediante la implementación de un búfer de tubería como un conjunto de punteros con referencia a páginas de memoria del núcleo. El núcleo crea "copies" de páginas en un búfer creando nuevos punteros (para el búfer de salida) que se refieren a las páginas, y aumentando los recuentos de referencia para las páginas: sólo se copian los punteros, no las páginas del búfer.

`_FILE_OFFSET_BITS` debe definirse para ser 64 en código que utiliza no-null `off_in` o `off_out` o que toma la dirección de `splice`, si el código está destinado a ser portátil a las plataformas tradicionales 32-bit x86 y `ARM` donde el ancho de `off_t` se predetermina a 32 bits.

## Ejemplos

Vea `tee(2)` por otro ejemplo.

```

#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include <err.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>
int
main(void)
{

        int         fd;

        int         pfd[2];

        off_t       off;

        [[gnu::nonstring]]
	const char  s[12] = "Hello, world";

        fd = open("out", O_WRONLY | O_CREAT | O_EXCL, 0666);

        if (fd == -1)

                err(EXIT_FAILURE, "open");

        if (pipe(pfd) == -1)

                err(EXIT_FAILURE, "pipe");

        if (write(pfd[1], s, sizeof(s)) != sizeof(s))

                err(EXIT_FAILURE, "write");

        if (close(pfd[1]) == -1)

                err(EXIT_FAILURE, "close");

        off = 10;

        if (splice(pfd[0], NULL, fd, &off, sizeof(s), 0) != sizeof(s))

                err(EXIT_FAILURE, "splice");

        if (close(pfd[0]) == -1)

                err(EXIT_FAILURE, "close");

        printf("New offset is %jd\n", (intmax_t) off);

        if (close(fd) == -1)

                err(EXIT_FAILURE, "close");

        exit(EXIT_SUCCESS);
}
```

## Véase también

`copy_file_range(2)`, `sendfile(2)`, `tee(2)`, `vmsplice(2)`, `pipe(7)`
