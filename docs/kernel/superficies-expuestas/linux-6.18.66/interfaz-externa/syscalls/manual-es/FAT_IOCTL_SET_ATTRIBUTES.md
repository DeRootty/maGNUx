# FAT_IOCTL_SET_ATTRIBUTES(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FAT_IOCTL_SET_ATTRIBUTES.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/FAT_IOCTL_SET_ATTRIBUTES.2const`; SHA-256 `042b8132f5d6b61ff5a5d793ceb2f9e39c2c03ba248c13daaed6da50b5e69cf1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FAT_IOCTL_GET_ATTRIBUTES, FAT_IOCTL_SET_ATTRIBUTES` - conseguir y establecer atributos de archivo en un sistema de archivos `FAT`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/msdos_fs.h>  /* Definition of FAT_* and
                                ATTR_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, FAT_IOCTL_GET_ATTRIBUTES, uint32_t *attr);
int ioctl(int fd, FAT_IOCTL_SET_ATTRIBUTES, uint32_t *attr);
```

## Descripción

Los archivos y directorios del sistema de archivos `FAT` poseen una máscara de bit atributo que se puede leer con `FAT_IOCTL_GET_ATTRIBUTES` y escrita con `FAT_IOCTL_SET_ATTRIBUTES`.

El argumento `fd` contiene un descriptor de archivos para un archivo o directorio. Es suficiente para crear el descriptor de archivos llamando a `open(2)` con el indicador `O_RDONLY`.

El argumento `attr` contiene un puntero a una máscara de bits. Los bits de la máscara de bits son:

`ATTR_RO`

: Este bit especifica que el archivo o directorio es sólo lectura.

`ATTR_HIDDEN`

: Este bit especifica que el archivo o directorio está oculto.

`ATTR_SYS`

: Este bit especifica que el archivo es un archivo del sistema.

`ATTR_VOLUME`

: Este bit especifica que el archivo es una etiqueta de volumen. Este atributo es sólo lectura.

`ATTR_DIR`

: Este bit especifica que este es un directorio. Este atributo es sólo lectura.

`ATTR_ARCH`

: Este bit indica que este archivo o directorio debe ser archivado. Se establece cuando se crea o modifica un archivo. Se restablece por un sistema de archivo.

El valor cero `ATTR_NONE` se puede utilizar para indicar que no se establece un bit de atributo.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.6.12.

## Ejemplos

El siguiente programa demuestra el uso de `ioctl(2)` para manipular atributos de archivo. El programa lee y muestra el atributo de archivo de un archivo. Después de invertir el valor del atributo, el programa lee y muestra el atributo de nuevo.

Se registró lo siguiente al aplicar el programa para el archivo `/mnt/user/foo`:

```
# ./toggle_fat_archive_flag /mnt/user/foo
Archive flag is set
Toggling archive flag
Archive flag is not set
```

### Fuente del programa (`toggle_fat_archive_flag`.c)

```
#include <fcntl.h>
#include <linux/msdos_fs.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ioctl.h>
#include <unistd.h>
/*

 * Read file attributes of a file on a FAT filesystem.

 * Output the state of the archive flag.

 */
static uint32_t
readattr(int fd)
{

    int       ret;

    uint32_t  attr;

    ret = ioctl(fd, FAT_IOCTL_GET_ATTRIBUTES, &attr);

    if (ret == -1) {

        perror("ioctl");

        exit(EXIT_FAILURE);

    }

    if (attr & ATTR_ARCH)

        printf("Archive flag is set\n");

    else

        printf("Archive flag is not set\n");

    return attr;
}
int
main(int argc, char *argv[])
{

    int       fd;

    int       ret;

    uint32_t  attr;

    if (argc != 2) {

        printf("Usage: %s FILENAME\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd = open(argv[1], O_RDONLY);

    if (fd == -1) {

        perror("open");

        exit(EXIT_FAILURE);

    }

    /*

     * Read and display the FAT file attributes.

     */

    attr = readattr(fd);

    /*

     * Invert archive attribute.

     */

    printf("Toggling archive flag\n");

    attr ^= ATTR_ARCH;

    /*

     * Write the changed FAT file attributes.

     */

    ret = ioctl(fd, FAT_IOCTL_SET_ATTRIBUTES, &attr);

    if (ret == -1) {

        perror("ioctl");

        exit(EXIT_FAILURE);

    }

    /*

     * Read and display the FAT file attributes.

     */

    readattr(fd);

    close(fd);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`ioctl(2)`, `ioctl_fat(2)`
