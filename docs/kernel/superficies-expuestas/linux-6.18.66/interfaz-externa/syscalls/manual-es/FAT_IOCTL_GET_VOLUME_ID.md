# FAT_IOCTL_GET_VOLUME_ID(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/FAT_IOCTL_GET_VOLUME_ID.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/FAT_IOCTL_GET_VOLUME_ID.2const`; SHA-256 `021b214d2942416c6cf9bdd7f2116e2958a6e34a36397444f33986cbd3121402`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`FAT_IOCTL_GET_VOLUME_ID` - leer el ID de volumen en un sistema de archivos `FAT`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/msdos_fs.h>  /* Definition of FAT_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, FAT_IOCTL_GET_VOLUME_ID, uint32_t *id);
```

## Descripción

Los sistemas de archivos `FAT` se identifican mediante un ID de volumen. El ID de volumen se puede leer con `FAT_IOCTL_GET_VOLUME_ID`.

El argumento `fd` puede ser un descriptor de archivo de cualquier archivo o directorio del sistema de archivos. Basta crear el descriptor mediante `open(2)` con el indicador `O_RDONLY`.

El argumento `id` es un puntero al campo que se rellenará con el ID de volumen. El ID de volumen suele mostrarse al usuario como dos campos de 16 bits:

```
printf("Volume ID %04x-%04x\n", id >> 16, id & 0xFFFF);
```

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 3.11.

## Ejemplos

El siguiente programa demuestra el uso de `ioctl(2)` para mostrar el ID de volumen de un sistema de archivos `FAT`.

La siguiente salida se registró al ejecutar el programa sobre el directorio `/mnt/user`:

```
$ ./display_fat_volume_id /mnt/user
Volume ID 6443-6241
```

### Código fuente del programa (`display_fat_volume_id.c`)

```
#include <fcntl.h>
#include <linux/msdos_fs.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ioctl.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int       fd;

    int       ret;

    uint32_t  id;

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

     * Read volume ID.

     */

    ret = ioctl(fd, FAT_IOCTL_GET_VOLUME_ID, &id);

    if (ret == -1) {

        perror("ioctl");

        exit(EXIT_FAILURE);

    }

    /*

     * Format the output as two groups of 16 bits each.

     */

    printf("Volume ID %04x-%04x\n", id >> 16, id & 0xFFFF);

    close(fd);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`ioctl(2)`, `ioctl_fat(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
