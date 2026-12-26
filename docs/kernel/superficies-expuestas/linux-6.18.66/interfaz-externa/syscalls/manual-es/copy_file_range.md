# copy_file_range(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/copy_file_range.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-044.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2015, Anna Schumaker <Anna.Schumaker@Netapp.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/copy_file_range.2`; SHA-256 `2426aff5f0c3f4d847eec681254b92e3bd948facb639aa67d54ef9de19fa0e33`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 0.

## Nombre

`copy_file_range` - copiar un intervalo de datos de un archivo a otro

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include <unistd.h>
```

```
ssize_t copy_file_range(int fd_in, off_t *_Nullable off_in,
                        int fd_out, off_t *_Nullable off_out,
                        size_t size, unsigned int flags);
```

## Descripción

`copy_file_range()` copia datos entre dos descriptores de archivo dentro del núcleo. Así evita transferir los datos al espacio de usuario y devolverlos al núcleo. Copia hasta `size` bytes desde el descriptor de origen `fd_in` al de destino `fd_out` y sobrescribe los datos existentes en el intervalo de destino que se copia.

Las reglas siguientes se aplican a `off_in` para la lectura y, de forma análoga, a `off_out` para la escritura.

- Si `off_in` es `NULL`, la lectura comienza en la posición actual del archivo asociado a `fd_in`. Esa posición avanza tantos bytes como se hayan copiado.
- Si `off_in` es distinto de `NULL`, debe apuntar a una variable que indique la posición inicial de lectura en `fd_in`. La posición del archivo asociada a `fd_in` permanece intacta y el valor de `*off_in` avanza tantos bytes como se hayan copiado.

`fd_in` y `fd_out` pueden referirse al mismo archivo. En ese caso, los intervalos de origen y destino no pueden solaparse.

El argumento `flags` se reserva para futuras ampliaciones y actualmente debe valer `0`.

## Valor de retorno

En caso de éxito, `copy_file_range()` devuelve el número de bytes copiados, que puede ser inferior al solicitado. Si la posición de lectura en `fd_in` coincide con el final del archivo o lo sobrepasa, la llamada devuelve cero sin copiar ningún byte.

En caso de error, devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EBADF`

: Uno o ambos descriptores de archivo no son válidos.

`EBADF`

: `fd_in` no está abierto para lectura o `fd_out` no está abierto para escritura.

`EBADF`

: El indicador `O_APPEND` está activo en la descripción de archivo abierto a la que hace referencia `fd_out` (véase `open(2)`).

`EFBIG`

: Se intentó escribir en una posición que supera el desplazamiento máximo admitido por el núcleo.

`EFBIG`

: El intervalo de escritura superaría el tamaño máximo de archivo permitido. Este tamaño depende de la implementación del sistema de archivos y puede diferir del desplazamiento máximo permitido.

`EFBIG`

: Se intentó escribir más allá del límite de tamaño de archivo impuesto al proceso. El proceso también puede recibir la señal `SIGXFSZ`.

`EINVAL`

: `flags` es distinto de `0`.

`EINVAL`

: `fd_in` y `fd_out` se refieren al mismo archivo y los intervalos de origen y destino se solapan.

`EINVAL`

: Alguno de los descriptores `fd_in` o `fd_out` no corresponde a un archivo regular.

`EIO`

: Se produjo un error de entrada o salida de bajo nivel durante la copia.

`EISDIR`

: `fd_in` o `fd_out` hace referencia a un directorio.

`ENOMEM`

: No hay memoria suficiente.

`ENOSPC`

: El sistema de archivos de destino carece de espacio para completar la copia.

`EOPNOTSUPP` (desde Linux 5.19)

: El sistema de archivos no admite esta operación.

`EOVERFLOW`

: El intervalo de origen o de destino solicitado es demasiado grande para representarlo con los tipos de datos especificados.

`EPERM`

: `fd_out` hace referencia a un archivo inmutable.

`ETXTBSY`

: `fd_in` o `fd_out` hace referencia a un archivo de intercambio activo.

`EXDEV` (antes de Linux 5.3)

: Los archivos correspondientes a `fd_in` y `fd_out` pertenecen a sistemas de archivos distintos.

`EXDEV` (desde Linux 5.19)

: Los archivos correspondientes a `fd_in` y `fd_out` pertenecen a sistemas de archivos distintos y estos son de tipos diferentes o carecen de soporte para copiar entre sistemas de archivos.

## Versiones

En Linux 5.3 se revisó a fondo la implementación en el núcleo. Se aclararon aspectos imprecisos de la API y se reforzó la comprobación de sus límites.

Desde Linux 5.19 se puede copiar entre sistemas de archivos distintos si ambos son del mismo tipo y la implementación de ese tipo admite la operación. Para versiones anteriores a Linux 5.19, véase el apartado Fallos.

Las aplicaciones deben ajustarse al comportamiento y los requisitos de Linux 5.19. Estos cambios también se incorporaron a versiones estables anteriores del núcleo.

## Estándares

Linux, GNU.

## Historia

Linux 4.5.

Desde glibc 2.27 hasta glibc 2.29 inclusive, la función de biblioteca recurría a una implementación alternativa en el espacio de usuario cuando el núcleo no ofrecía esta llamada al sistema. En glibc 2.30 se eliminó esa alternativa. Desde entonces, si el núcleo no admite `copy_file_range()`, la función falla con `ENOSYS`.

## Notas

Si `fd_in` corresponde a un archivo disperso, `copy_file_range()` puede hacer que los huecos del intervalo copiado ocupen espacio en el destino. Puede resultar útil localizar los tramos de datos con las operaciones `SEEK_DATA` y `SEEK_HOLE` de `lseek(2)` y llamar a `copy_file_range()` en un bucle.

Los sistemas de archivos pueden acelerar la copia mediante `reflinks`, que permiten a dos o más inodos compartir punteros a los mismos bloques de disco con copia en escritura. Otra posibilidad, en NFS, es efectuar la copia en el servidor.

Para que el código sea portable a plataformas tradicionales x86 y ARM de 32 bits donde `off_t` tiene por defecto 32 bits, se debe definir `_FILE_OFFSET_BITS` con el valor `64` si se utiliza un puntero distinto de `NULL` en `off_in` u `off_out`, o si se toma la dirección de la función `copy_file_range`.

## Fallos

Desde Linux 5.3 hasta Linux 5.18, el núcleo se encargaba de copiar entre sistemas de archivos cuando estos carecían de soporte propio para la operación. En algunos sistemas de archivos virtuales, la llamada indicaba que había tenido éxito aunque no hubiera copiado los datos.

## Ejemplos

```
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int          fd_in, fd_out;

    off_t        size, ret;

    struct stat  stat;

    if (argc != 3) {

        fprintf(stderr, "Usage: %s <source> <destination>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd_in = open(argv[1], O_RDONLY);

    if (fd_in == -1) {

        perror("open (argv[1])");

        exit(EXIT_FAILURE);

    }

    if (fstat(fd_in, &stat) == -1) {

        perror("fstat");

        exit(EXIT_FAILURE);

    }

    size = stat.st_size;

    fd_out = open(argv[2], O_CREAT | O_WRONLY | O_TRUNC, 0644);

    if (fd_out == -1) {

        perror("open (argv[2])");

        exit(EXIT_FAILURE);

    }

    do {

        ret = copy_file_range(fd_in, NULL, fd_out, NULL, size, 0);

        if (ret == -1) {

            perror("copy_file_range");

            exit(EXIT_FAILURE);

        }

        size -= ret;

    } while (size > 0 && ret > 0);

    close(fd_in);

    close(fd_out);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`lseek(2)`, `sendfile(2)`, `splice(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
