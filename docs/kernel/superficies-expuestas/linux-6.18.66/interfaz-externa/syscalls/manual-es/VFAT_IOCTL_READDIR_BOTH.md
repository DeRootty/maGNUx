# VFAT_IOCTL_READDIR_BOTH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/VFAT_IOCTL_READDIR_BOTH.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/VFAT_IOCTL_READDIR_BOTH.2const`; SHA-256 `a5b31a4dd94960a81060326341336a40a3a350c36d5045e47eb700096479b99d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`VFAT_IOCTL_READDIR_BOTH, VFAT_IOCTL_READDIR_SHORT` - leer nombres de archivo de un directorio en un sistema de archivos `FAT`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/msdos_fs.h>  /* Definition of VFAT_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, VFAT_IOCTL_READDIR_BOTH,
          struct __fat_dirent entry[2]);
int ioctl(int fd, VFAT_IOCTL_READDIR_SHORT,
          struct __fat_dirent entry[2]);
```

## Descripción

Un archivo o directorio en un sistema de archivos `FAT` siempre tiene un nombre de archivo corto que consiste en hasta 8 mayúsculas, seguido opcionalmente por un período y hasta 3 mayúsculas para la extensión de archivo. Si el nombre de archivo real no encaja en este esquema, se almacena como un nombre de archivo largo de hasta 255 `UTF`-16 caracteres.

Los nombres de archivo cortos en un directorio se pueden leer con `VFAT_IOCTL_READDIR_SHORT`. `VFAT_IOCTL_READDIR_BOTH` lee tanto los nombres cortos como los largos de los archivos.

El argumento `fd` debe ser un descriptor de archivos para un directorio. Es suficiente para crear el descriptor de archivos llamando a `open(2)` con el indicador `O_RDONLY`. El descriptor de archivos se puede utilizar sólo una vez para iterar sobre las entradas del directorio llamando a `ioctl(2)` repetidamente.

El argumento `entry` es un conjunto de dos elementos de las siguientes estructuras:

```
struct __fat_dirent {

    long            d_ino;

    __kernel_off_t  d_off;

    uint32_t short  d_reclen;

    char            d_name[256];
};
```

La primera entrada en el array es para el nombre de archivo corto. La segunda entrada es para el nombre de archivo largo.

Los campos `d_ino` y `d_off` se llenan sólo para nombres de ficheros largos. El campo `d_ino` tiene el número de inodo del directorio. El campo `d_off` tiene el offset de la entrada de archivo en el directorio. Como estos valores no están disponibles para nombres de archivo cortos, el código de usuario debe simplemente ignorarlos.

El campo `d_reclen` contiene la longitud del nombre de archivo en el campo `d_name`. Para mantener la compatibilidad atrasada, una longitud 0 para las señales de nombre de archivo corto que se ha alcanzado el final del directorio. Sin embargo, el método preferido para detectar el final del directorio es probar el `ioctl(2)` valor de retorno. Si no existe un nombre de archivo largo, campo `d_reclen` está listo 0 y `d_name` es una cadena de caracteres de longitud 0 por el largo nombre de archivo.

## Valor de retorno

Un valor de retorno de 1 indica que se ha leído una nueva entrada de directorio y un valor de retorno de 0 señales que se ha alcanzado el final del directorio.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`ENOENT`

: `fd` se refiere a un directorio eliminado, pero todavía abierto.

`ENOTDIR`

: `fd` no se refiere a un directorio.

## Estándares

Linux.

## Historia

Linux 2.0.

## Ejemplos

El siguiente programa demuestra el uso de `ioctl(2)` para enumerar un directorio.

Se registró lo siguiente al aplicar el programa al directorio `/mnt/user`:

```
$ ./fat_dir /mnt/user;
. -> ''
.. -> ''
ALONGF~1.TXT -> 'a long filename.txt'
UPPER.TXT -> ''
LOWER.TXT -> 'lower.txt'
```

### Código fuente del programa

```
#include <fcntl.h>
#include <linux/msdos_fs.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ioctl.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int                  fd;

    int                  ret;

    struct __fat_dirent  entry[2];

    if (argc != 2) {

        printf("Usage: %s DIRECTORY\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    /*

     * Open file descriptor for the directory.

     */

    fd = open(argv[1], O_RDONLY | O_DIRECTORY);

    if (fd == -1) {

        perror("open");

        exit(EXIT_FAILURE);

    }

    for (;;) {

        /*

         * Read next directory entry.

         */

        ret = ioctl(fd, VFAT_IOCTL_READDIR_BOTH, entry);

        /*

         * If an error occurs, the return value is -1.

         * If the end of the directory list has been reached,

         * the return value is 0.

         * For backward compatibility the end of the directory

         * list is also signaled by d_reclen == 0.

         */

        if (ret < 1)

            break;

        /*

         * Write both the short name and the long name.

         */

        printf("%s -> '%s'\n", entry[0].d_name, entry[1].d_name);

    }

    if (ret == -1) {

        perror("VFAT_IOCTL_READDIR_BOTH");

        exit(EXIT_FAILURE);

    }

    /*

     * Close the file descriptor.

     */

    close(fd);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`ioctl(2)`, `ioctl_fat(2)`
