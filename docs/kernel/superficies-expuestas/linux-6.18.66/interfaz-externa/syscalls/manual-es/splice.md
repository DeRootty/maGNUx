# splice(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/splice.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-037.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, Jens Axboe <axboe@kernel.dk>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/splice.2`; SHA-256 `f3c832e9ce611078d7f44c386dd7798bd2ec47f96e79be01bededa4a49e72ad8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`splice` - transferir datos hacia o desde una tubería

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

`splice()` mueve datos entre dos descriptores de fichero sin copiarlos entre el espacio de direcciones del núcleo y el del usuario. Transfiere hasta `size` bytes de `fd_in` a `fd_out`. Al menos uno de los descriptores debe hacer referencia a una tubería.

Para `fd_in` y `off_in` se aplican las siguientes reglas.

- Si `fd_in` hace referencia a una tubería, `off_in` debe ser `NULL`.
- Si `fd_in` no hace referencia a una tubería y `off_in` es `NULL`, se leen los bytes de `fd_in` desde la posición actual del fichero y se actualiza dicha posición en consecuencia.
- Si `fd_in` no hace referencia a una tubería y `off_in` es distinto de `NULL`, este último debe apuntar a un búfer que especifique el desplazamiento inicial desde el que se leerán los bytes de `fd_in`. En este caso se mantiene intacta la posición del fichero de `fd_in` y se actualiza en su lugar el desplazamiento al que apunta `off_in`.

Se aplican reglas análogas a `fd_out` y `off_out`.

El argumento `flags` es una máscara de bits que se obtiene combinando cero o más de los siguientes valores mediante OR bit a bit.

- **`SPLICE_F_MOVE`**. Intenta mover las páginas en lugar de copiarlas. Es solo una sugerencia al núcleo. Las páginas aún pueden copiarse si el núcleo no puede moverlas desde la tubería o si los búferes de la tubería no hacen referencia a páginas completas. La implementación inicial de este indicador tenía errores. Por ello, desde Linux 2.6.21 se admite en las llamadas a `splice()` pero carece de efecto. En el futuro podría restablecerse una implementación correcta.
- **`SPLICE_F_NONBLOCK`**. Evita el bloqueo en la E/S de la tubería. Aunque las operaciones de `splice()` sobre la tubería pasan a ser no bloqueantes, la llamada aún puede bloquearse porque los descriptores desde los que se transfieren datos o hacia los que se transfieren pueden bloquearse, salvo que tengan activado `O_NONBLOCK`.
- **`SPLICE_F_MORE`**. Se enviarán más datos en una operación posterior de `splice()`. Esta indicación resulta útil cuando `fd_out` hace referencia a un socket (véanse también `MSG_MORE` en `send(2)` y `TCP_CORK` en `tcp(7)`).
- **`SPLICE_F_GIFT`**. No se utiliza en `splice()`. Véase `vmsplice(2)`.

## Valor de retorno

En caso de éxito, `splice()` devuelve el número de bytes transferidos hacia o desde la tubería.

El valor 0 indica el final de la entrada. Si `fd_in` hace referencia a una tubería, significa que no había datos que transferir y que no tendría sentido bloquearse porque no hay escritores conectados al extremo de escritura de la tubería.

En caso de error, `splice()` devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EAGAIN`. La operación se bloquearía y se cumple al menos una de estas condiciones. Se especificó `SPLICE_F_NONBLOCK` en `flags` o se marcó alguno de los descriptores como no bloqueante (`O_NONBLOCK`).
- `EBADF`. Uno o ambos descriptores de fichero son inválidos o carecen del modo de lectura o escritura adecuado.
- `EINVAL`. El sistema de archivos de destino no admite transferencias mediante `splice()`.
- `EINVAL`. El fichero de destino está abierto en modo de adición al final (*append*).
- `EINVAL`. Ninguno de los descriptores hace referencia a una tubería.
- `EINVAL`. Se indicó un desplazamiento para un dispositivo que no permite posicionamiento (por ejemplo, una tubería).
- `EINVAL`. `fd_in` y `fd_out` hacen referencia a la misma tubería.
- `ENOMEM`. Memoria insuficiente.
- `ESPIPE`. `off_in` u `off_out` era distinto de `NULL`, pero el descriptor correspondiente hace referencia a una tubería.

## Estándares

Linux.

## Historia

Linux 2.6.17, glibc 2.5.

Hasta Linux 2.6.30 inclusive, exactamente uno de los dos descriptores, `fd_in` o `fd_out`, debía hacer referencia a una tubería. Desde Linux 2.6.31 ambos pueden hacer referencia a tuberías.

## Notas

Las tres llamadas al sistema `splice()`, `vmsplice(2)` y `tee(2)` proporcionan a los programas de espacio de usuario control completo sobre un búfer arbitrario del núcleo. El núcleo lo implementa con el mismo tipo de búfer que emplea para una tubería. En resumen, estas llamadas realizan las siguientes tareas.

- `splice()` mueve datos del búfer a un descriptor de fichero cualquiera, o viceversa, o de un búfer a otro.
- `tee(2)` «copia» los datos de un búfer a otro.
- `vmsplice(2)` «copia» datos del espacio de usuario al búfer.

Aunque se habla de copiar, generalmente se evitan las copias reales. El núcleo implementa el búfer de una tubería como un conjunto de punteros a páginas de memoria del núcleo con recuento de referencias. Para crear «copias» de las páginas de un búfer, el núcleo crea nuevos punteros a esas páginas para el búfer de salida e incrementa los contadores de referencias de las páginas. Solo se copian los punteros y las páginas del búfer permanecen sin copiar.

Si se pretende que el código sea portable a las plataformas tradicionales x86 y ARM de 32 bits donde `off_t` tiene por defecto 32 bits de anchura, se recomienda definir `_FILE_OFFSET_BITS` con el valor 64 cuando el código utilice `off_in` u `off_out` distintos de `NULL` o tome la dirección de `splice`.

## Ejemplos

Véase otro ejemplo en `tee(2)`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
