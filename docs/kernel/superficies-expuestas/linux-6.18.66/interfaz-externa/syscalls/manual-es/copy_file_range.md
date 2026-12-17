# copy_file_range(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/copy_file_range.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2015, Anna Schumaker <Anna.Schumaker@Netapp.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/copy_file_range.2`; SHA-256 `2426aff5f0c3f4d847eec681254b92e3bd948facb639aa67d54ef9de19fa0e33`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 0.

## Nombre

`copy_file_range` - Copiar una gama de datos de un archivo a otro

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

La llamada al sistema `copy_file_range()` realiza una copia en el canal entre dos descriptores de archivos sin el costo adicional de transferir datos del kernel al espacio de usuario y luego volver al núcleo. Copia hasta `size` bytes de datos del descriptor de archivo fuente `fd_in` al descriptor de archivo de destino `fd_out`, sobrescribiendo cualquier dato que exista dentro del rango solicitado del archivo de destino.

Los siguientes semánticos se aplican para `off_in`, y declaraciones similares se aplican a `off_out`:

•

: Si `off_in` es `NULL`, entonces los bytes se leen desde `fd_in` comenzando desde el offset del archivo, y el offset del archivo se ajusta por el número de bytes copiados.

•

: Si `off_in` no es `NULL`, entonces `off_in` debe apuntar a un búfer que especifica el offset inicial donde se leerán los bytes de `fd_in`. El desplazamiento del archivo de `fd_in` no se cambia, pero `off_in` se ajusta adecuadamente.

`fd_in` y `fd_out` pueden consultar el mismo archivo. Si se refieren al mismo archivo, entonces no se permite que los rangos fuente y destino se superpongan.

El argumento `flags` se proporciona para permitir futuras extensiones y actualmente debe ser fijado a 0.

## Valor de retorno

Una vez terminado el éxito, `copy_file_range()` devolverá el número de bytes copiados entre archivos. Esto podría ser inferior al tamaño originalmente solicitado. Si el desplazamiento del archivo de `fd_in` está en o pasado el final del archivo, no se copian bytes, y `copy_file_range()` devuelve cero.

En caso de error, `copy_file_range()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EBADF`

: Uno o más descriptores de archivos no son válidos.

`EBADF`

: `fd_in` no está abierto para la lectura; o `fd_out` no está abierto para la escritura.

`EBADF`

: La indicador `O_APPEND` se establece para la descripción de archivos abiertos (ver `open(2)`) a la que se refiere el descriptor de archivos `fd_out`.

`EFBIG`

: Se intentó escribir en una posición más allá del archivo máximo que compensó el núcleo soporta.

`EFBIG`

: Se intentó escribir un rango que supera el tamaño máximo permitido del archivo. El tamaño máximo del archivo difiere entre las implementaciones del sistema de archivos y puede ser diferente del offset máximo permitido del archivo.

`EFBIG`

: Se intentó escribir más allá del límite de recursos del tamaño de archivo del proceso. Esto también puede resultar en el proceso recibiendo una señal `SIGXFSZ`.

`EINVAL`

: El argumento `flags` no es 0.

`EINVAL`

: `fd_in` y `fd_out` se refieren al mismo archivo y los rangos fuente y destino se superponen.

`EINVAL`

: Ya sea `fd_in` o `fd_out` no es un archivo regular.

`EIO`

: Se produjo un error de I/O de bajo nivel mientras se copiaba.

`EISDIR`

: Tanto `fd_in` como `fd_out` se refiere a un directorio.

`ENOMEM`

: Fuera de memoria.

`ENOSPC`

: No hay suficiente espacio en el sistema de archivos de destino para completar la copia.

`EOPNOTSUPP` (desde Linux 5.19)

: El sistema de archivos no admite esta operación.

`EOVERFLOW`

: El rango de fuente o destino solicitado es demasiado grande para representar en los tipos de datos especificados.

`EPERM`

: `fd_out` se refiere a un archivo inmutable.

`ETXTBSY`

: Tanto `fd_in` como `fd_out` se refieren a un archivo de swap activo.

`EXDEV` (antes Linux 5.3)

: Los archivos a los que se refiere `fd_in` y `fd_out` no están en el mismo sistema de archivos.

`EXDEV` (desde Linux 5.19)

: Los archivos a los que se refiere `fd_in` y `fd_out` no están en el mismo sistema de archivos, y los sistemas de archivos fuente y destino no son del mismo tipo, o no admiten copia de archivo cruzado.

## Versiones

Una importante retrabajo de la implementación del kernel ocurrió en Linux 5.3. Áreas de la `API` que no estaban claramente definidas fueron aclaradas y los límites `API` son mucho más estrictamente verificados que en los kernels anteriores.

Desde Linux 5.19, se pueden conseguir copias de sistema de archivos cruzados cuando ambos sistemas de archivos son del mismo tipo, y ese sistema de archivos implementa soporte para él. Ver `BUGS` para comportamiento antes de Linux 5.19.

Las aplicaciones deben apuntar el comportamiento y los requisitos de Linux 5.19, que también fue respaldado a los kernels estables anteriores.

## Estándares

Linux, `GNU`.

## Historia

Linux 4.5.

Antes de glibc 2.30, comenzando con glibc 2.27, la función glibc wrapper proporcionó una implementación de la caída del espacio-usuario cuando el núcleo no implementó esta llamada al sistema. Desde glibc 2.30, que el retroceso se ha eliminado; la función ahora falla con `ENOSYS` si el núcleo carece de soporte para `copy_file_range()`.

## Notas

Si `fd_in` es un archivo de espacias, entonces `copy_file_range()` puede ampliar cualquier agujero existente en el rango solicitado. Los usuarios pueden beneficiarse de llamar a `copy_file_range()` en un bucle, y utilizar las operaciones `lseek(2)` `SEEK_DATA` y `SEEK_HOLE` para encontrar los lugares de segmentos de datos.

`copy_file_range()` da a los sistemas de archivos la oportunidad de implementar técnicas de "aceleración de copia", como el uso de parpadeos (es decir, dos o más inodes que comparten punteros a los mismos bloques de disco de copia-en-escritura) o copiado lado-sier (en el caso de `NFS`).

`_FILE_OFFSET_BITS` debe definirse para ser 64 en código que utiliza no-null `off_in` o `off_out` o que toma la dirección de `copy_file_range`, si el código está destinado a ser portátil a las plataformas tradicionales 32-bit x86 y `ARM` donde el ancho de `off_t` se predetermina a 32 bits.

## Fallos

En Linux 5.3 a Linux 5.18, el núcleo implementó copias de sistemas de ficheros cruzados, si la operación no fue apoyada por sistemas de archivos individuales. Sin embargo, en algunos sistemas de archivos virtuales, la llamada no pudo copiar, mientras que todavía reportó éxito.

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
