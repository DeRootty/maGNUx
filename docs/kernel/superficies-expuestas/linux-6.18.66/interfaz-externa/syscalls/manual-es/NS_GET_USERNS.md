# NS_GET_USERNS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/NS_GET_USERNS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/NS_GET_USERNS.2const`; SHA-256 `12142c9da55b0667647752bdc22c2bd6d185f0964c0f7ab882ff0068c08942a8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`NS_GET_USERNS, NS_GET_PARENT` - descubrir relaciones de espacio de nombres

## Sinopsis

```
#include <linux/nsfs.h>  /* Definition of NS_GET_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, unsigned long op);
```

## Descripción

Se proporcionan las siguientes operaciones `ioctl(2)` para permitir el descubrimiento de relaciones de espacio de nombres (ver `user_namespaces(7)` y `pid_namespaces(7)`).

En cada caso, `fd` se refiere a un archivo `/proc/`pid*`/ns`/**. Ambas operaciones devuelven un nuevo descriptor de archivos sobre el éxito.

`NS_GET_USERNS`

: Devuelve un descriptor de archivos que se refiere al espacio de nombres de usuario propio para el espacio de nombres a que se refiere `fd`.

`NS_GET_PARENT`

: Devuelve un descriptor de archivos que se refiere al espacio de nombres de padres del espacio de nombres mencionado por `fd`. Esta operación es válida sólo para espacios de nombres jerárquicos (es decir, `PID` y espacios de nombres de usuario). Para espacios de nombres de usuario, `NS_GET_PARENT` es sinónimo de `NS_GET_USERNS`.

El nuevo descriptor de archivos devuelto por estas operaciones se abre con los indicadores `O_RDONLY` y `O_CLOEXEC` (close-on-exec; véase `fcntl(2)`).

Al aplicar `fstat(2)` al descriptor de archivos devuelto, se obtiene una estructura `stat` cuyo `st_dev` (dispositivo residente) y `st_ino` (número de registro) campos juntos identifican el espacio de nombres propio/padre. Este número de inodo puede ser igualado con el número de inodo de otro `/proc/`pid`/ns/`{`pid`,`user`} archivo para determinar si ese es el nombre propio.

## Valor de retorno

En caso de éxito, se devuelve un descriptor de archivos. O error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: El espacio de nombres solicitado está fuera del alcance del espacio de nombres del callador. Este error puede ocurrir si, por ejemplo, el espacio de nombres de usuario que posee es un ancestro del espacio de nombres de usuario actual del callador. También puede ocurrir en intentos de obtener el padre del usuario inicial o `PID` namespace.

`ENOTTY`

: La operación no está respaldada por esta versión del kernel.

Además, la operación `NS_GET_PARENT` puede fallar con el siguiente error:

`EINVAL`

: `fd` se refiere a un espacio de nombres no jerárquico.

## Estándares

Linux.

## Historia

`NS_GET_USERNS`

: Linux 4.9.

`NS_GET_PARENT`

: Linux 4.9.

## Ejemplos

El ejemplo que se muestra a continuación utiliza las operaciones `ioctl(2)` descritas anteriormente para realizar un simple descubrimiento de relaciones de espacio de nombres. Las siguientes sesiones de shell muestran varios ejemplos del uso de este programa.

Intentar que el padre del espacio de nombres de usuario inicial falle, ya que no tiene padre:

```
$ ./ns_show /proc/self/ns/user p;
The parent namespace is outside your namespace scope
```

Crear un proceso que funcione `sleep(1)` que reside en nuevos espacios de usuario y `UTS` y mostrar que el nuevo `UTS` namespace se asocia con el nuevo espacio de nombres de usuario:

```
$ unshare -Uu sleep 1000 &
[1] 23235
$ ./ns_show /proc/23235/ns/uts u;
Device/Inode of owning user namespace is: [0,3] / 4026532448
$ readlink /proc/23235/ns/user;
user:[4026532448]
```

A continuación, mostrar que el padre del nuevo espacio de nombres de usuario en el ejemplo anterior es el espacio de nombres de usuario inicial:

```
$ readlink /proc/self/ns/user;
user:[4026531837]
$ ./ns_show /proc/23235/ns/user p;
Device/Inode of parent namespace is: [0,3] / 4026531837
```

Comience una shell en un nuevo espacio de nombres de usuario, y muestre que desde dentro de esta concha, el espacio de nombres de usuario padre no puede ser descubierto. De manera similar, el `UTS` namespace (que está asociado con el espacio de nombres de usuario inicial) no se puede descubrir.

```
$ PS1="sh2$ " unshare -U bash;
sh2$ ./ns_show /proc/self/ns/user p;
The parent namespace is outside your namespace scope
sh2$ ./ns_show /proc/self/ns/uts u;
The owning user namespace is outside your namespace scope
```

### Código fuente del programa

```
/* ns_show.c

   Licensed under the GNU General Public License v2 or later.
*/
#include <errno.h>
#include <fcntl.h>
#include <linux/nsfs.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/stat.h>
#include <sys/sysmacros.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int          fd, userns_fd, parent_fd;

    struct stat  sb;

    if (argc < 2) {

        fprintf(stderr, "Usage: %s /proc/[pid]/ns/[file] [p|u]\n",

                argv[0]);

        fprintf(stderr, "\nDisplay the result of one or both "

                "of NS_GET_USERNS (u) or NS_GET_PARENT (p)\n"

                "for the specified /proc/[pid]/ns/[file].  If neither "

                "'p' nor 'u' is specified,\n"

                "NS_GET_USERNS is the default.\n");

        exit(EXIT_FAILURE);

    }

    /* Obtain a file descriptor for the 'ns' file specified

       in argv[1].  */

    fd = open(argv[1], O_RDONLY);

    if (fd == -1) {

        perror("open");

        exit(EXIT_FAILURE);

    }

    /* Obtain a file descriptor for the owning user namespace and

       then obtain and display the inode number of that namespace.  */

    if (argc < 3 || strchr(argv[2], 'u')) {

        userns_fd = ioctl(fd, NS_GET_USERNS);

        if (userns_fd == -1) {

            if (errno == EPERM)

                printf("The owning user namespace is outside "

                       "your namespace scope\n");

            else

               perror("ioctl-NS_GET_USERNS");

            exit(EXIT_FAILURE);

         }

        if (fstat(userns_fd, &sb) == -1) {

            perror("fstat-userns");

            exit(EXIT_FAILURE);

        }

        printf("Device/Inode of owning user namespace is: "

               "[%x,%x] / %ju\n",

               major(sb.st_dev),

               minor(sb.st_dev),

               (uintmax_t) sb.st_ino);

        close(userns_fd);

    }

    /* Obtain a file descriptor for the parent namespace and

       then obtain and display the inode number of that namespace.  */

    if (argc > 2 && strchr(argv[2], 'p')) {

        parent_fd = ioctl(fd, NS_GET_PARENT);

        if (parent_fd == -1) {

            if (errno == EINVAL)

                printf("Can' get parent namespace of a "

                       "nonhierarchical namespace\n");

            else if (errno == EPERM)

                printf("The parent namespace is outside "

                       "your namespace scope\n");

            else

                perror("ioctl-NS_GET_PARENT");

            exit(EXIT_FAILURE);

        }

        if (fstat(parent_fd, &sb) == -1) {

            perror("fstat-parentns");

            exit(EXIT_FAILURE);

        }

        printf("Device/Inode of parent namespace is: [%x,%x] / %ju\n",

               major(sb.st_dev),

               minor(sb.st_dev),

               (uintmax_t) sb.st_ino);

        close(parent_fd);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`ioctl(2)`, `ioctl_nsfs(2)`
