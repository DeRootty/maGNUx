# open_by_handle_at(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open_by_handle_at.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-075.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/open_by_handle_at.2`; SHA-256 `ae863c15f0a1e9f20c31fd73e161f7879b0d999e03b23f751b7cfb86b22b341e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`name_to_handle_at`, `open_by_handle_at` — obtener un identificador de archivo a partir de una ruta y abrir un archivo mediante su identificador

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <fcntl.h>
```

```
int name_to_handle_at(int dirfd, const char *path,
                      struct file_handle *handle,
                      int *mount_id, int flags);
int open_by_handle_at(int mount_fd, struct file_handle *handle,
                      int flags);
```

## Descripción

Las llamadas al sistema `name_to_handle_at()` y `open_by_handle_at()` dividen en dos partes la funcionalidad de `openat(2)`. La primera devuelve un identificador opaco de archivo (*file handle*) que corresponde al archivo indicado. La segunda abre el archivo al que corresponde un identificador obtenido previamente con `name_to_handle_at()` y devuelve un descriptor de archivo abierto.

### `name_to_handle_at()`

`name_to_handle_at()` devuelve un identificador de archivo y un identificador de montaje para el archivo especificado mediante `dirfd` y `path`. El identificador de archivo se entrega a través de `handle`, que apunta a una estructura de esta forma.

```
struct file_handle {

    unsigned int  handle_bytes;   /* Size of f_handle [in, out] */

    int           handle_type;    /* Handle type [out] */

    unsigned char f_handle[0];    /* File identifier (sized by

                                     caller) [out] */
};
```

El llamante debe reservar espacio suficiente en la estructura para el identificador que se devolverá en `f_handle`. Antes de llamar, debe inicializar `handle_bytes` con el tamaño reservado para `f_handle`. La constante `MAX_HANDLE_SZ`, definida en `<fcntl.h>`, indica el tamaño máximo previsto para un identificador de archivo. No garantiza un límite superior, ya que futuros sistemas de archivos podrían requerir más espacio. Si la llamada tiene éxito, `handle_bytes` se actualiza con el número de bytes realmente escritos en `f_handle`.

Para averiguar el tamaño necesario de la estructura `file_handle`, el llamante puede hacer una primera llamada con `handle->handle_bytes` igual a cero. La llamada falla con `EOVERFLOW` y deja en `handle->handle_bytes` el tamaño necesario. Con esa información se puede reservar una estructura del tamaño adecuado (véase **Ejemplos**).

Hay que distinguir otro posible significado de `EOVERFLOW`. Aunque el sistema de archivos permita habitualmente obtener identificadores de archivo a partir de nombres, puede que no haya uno disponible para ese nombre concreto. En tal caso, se obtiene `EOVERFLOW` sin que aumente `handle_bytes`.

Salvo por el uso de `handle_bytes`, el llamante debe tratar `file_handle` como un tipo de datos opaco. Los campos `handle_type` y `f_handle` se pueden utilizar en una llamada posterior a `open_by_handle_at()`. El identificador opaco `file_handle` también permite comparar la identidad de objetos del sistema de archivos consultados en momentos diferentes y quizá a través de rutas distintas. El subsistema `fanotify(7)` puede notificar eventos con un registro de información que incluya un `file_handle` para identificar el objeto del sistema de archivos.

`flags` es una máscara de bits que se obtiene combinando mediante OR bit a bit cero o más de los indicadores `AT_HANDLE_FID`, `AT_HANDLE_MNT_ID_UNIQUE`, `AT_HANDLE_CONNECTABLE`, `AT_EMPTY_PATH` y `AT_SYMLINK_FOLLOW`, descritos a continuación.

- **`AT_HANDLE_FID` (desde Linux 6.5).** El llamante indica que necesita `file_handle` para identificar el objeto del sistema de archivos, sin intención de abrirlo después. Cabe esperar que una llamada posterior a `open_by_handle_at()` con ese identificador pueda fallar.
- **`AT_HANDLE_MNT_ID_UNIQUE` (desde Linux 6.12).** El llamante indica que el búfer `mount_id` tiene una anchura mínima de 64 bits. El identificador de montaje que se devuelve en él es el identificador único que también proporciona `statx(2)` con `STATX_MNT_ID_UNIQUE`.
- **`AT_HANDLE_CONNECTABLE` (desde Linux 6.13).** El llamante necesita `file_handle` para abrir posteriormente un archivo con una ruta conocida. Si se ha trasladado el archivo, la llamada posterior a `open_by_handle_at()` puede fallar. En caso contrario, se espera que la ruta del archivo abierto sea visible en el enlace mágico `/proc/pid/fd/*`. Este indicador no se puede combinar con `AT_HANDLE_FID` ni con `AT_EMPTY_PATH`.

`path` y `dirfd` determinan conjuntamente el archivo del que se obtiene el identificador. Se distinguen cuatro casos.

| `path` | `dirfd` y demás condiciones | Archivo identificado |
|---|---|---|
| Ruta absoluta no vacía | Se ignora `dirfd`. | El que designa la ruta absoluta. |
| Ruta relativa no vacía | `dirfd` vale `AT_FDCWD`. | El que designa la ruta respecto del directorio de trabajo actual del llamante. |
| Ruta relativa no vacía | `dirfd` es un descriptor de directorio. | El que designa la ruta respecto de ese directorio. Véase en `openat(2)` la utilidad de los descriptores de directorio. |
| Cadena vacía | `flags` incluye `AT_EMPTY_PATH`. | El objeto al que se refiere `dirfd`, que puede ser un descriptor abierto de cualquier tipo de archivo, o el directorio de trabajo actual si se indica `AT_FDCWD`. |

El argumento `mount_id` devuelve un identificador del montaje del sistema de archivos correspondiente a `path`. El identificador de montaje ordinario corresponde al primer campo de uno de los registros de `/proc/self/mountinfo`. Al abrir la ruta del quinto campo de ese registro se obtiene un descriptor del punto de montaje que puede utilizarse después en `open_by_handle_at()`. Se devuelve `mount_id` tanto si la llamada tiene éxito como si falla con `EOVERFLOW`.

Por omisión, si `path` es un enlace simbólico, `name_to_handle_at()` devuelve un identificador del propio enlace sin seguirlo. Si `flags` incluye `AT_SYMLINK_FOLLOW`, se sigue el enlace simbólico y se devuelve un identificador del archivo de destino.

`name_to_handle_at()` no provoca un montaje si el último componente de la ruta es un punto de automontaje. Cuando el sistema de archivos admite tanto identificadores de archivo como puntos de automontaje, llamar a `name_to_handle_at()` sobre uno de esos puntos devuelve `EOVERFLOW` sin aumentar `handle_bytes`. Desde Linux 4.13 esto puede ocurrir en NFS al acceder a un directorio que se encuentra en un sistema de archivos distinto en el servidor. En este caso, añadir una barra `/` al final de la ruta permite activar el automontaje.

### `open_by_handle_at()`

`open_by_handle_at()` abre el archivo al que hace referencia `handle`, un identificador de archivo devuelto por una llamada previa a `name_to_handle_at()`.

`mount_fd` es un descriptor de cualquier objeto (archivo, directorio, etc.) del sistema de archivos montado respecto del cual se debe interpretar `handle`. Se puede especificar el valor especial `AT_FDCWD` para indicar el directorio de trabajo actual del llamante.

El argumento `flags` se utiliza como en `open(2)`. Si `handle` designa un enlace simbólico, el llamante debe especificar `O_PATH` y no se sigue el enlace. Si se indica `O_NOFOLLOW`, se ignora.

El llamante debe tener la capacidad `CAP_DAC_READ_SEARCH` para invocar `open_by_handle_at()`.

## Valor de retorno

En caso de éxito, `name_to_handle_at()` devuelve 0 y `open_by_handle_at()` devuelve un descriptor de archivo, un entero no negativo. En caso de error, ambas llamadas devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`name_to_handle_at()` y `open_by_handle_at()` pueden fallar con los mismos errores que `openat(2)`. Además, pueden producirse los errores siguientes.

**Errores de `name_to_handle_at()`**

| Error | Causa |
|---|---|
| `EFAULT` | `path`, `mount_id` o `handle` apunta fuera del espacio de direcciones accesible para el llamante. |
| `EINVAL` | `flags` incluye un bit no válido o una combinación de bits no válida. |
| `EINVAL` | `handle->handle_bytes` supera `MAX_HANDLE_SZ`. |
| `ENOENT` | `path` es una cadena vacía y `flags` no incluye `AT_EMPTY_PATH`. |
| `ENOTDIR` | El descriptor `dirfd` no designa un directorio y no se cumplen simultáneamente las dos condiciones que lo permitirían, que `flags` incluya `AT_EMPTY_PATH` y que `path` sea una cadena vacía. |
| `EOPNOTSUPP` | El sistema de archivos no permite convertir una ruta en un identificador de archivo. |
| `EOVERFLOW` | El valor inicial de `handle->handle_bytes` era insuficiente. En este caso se actualiza para indicar el tamaño necesario para el identificador. |

**Errores de `open_by_handle_at()`**

| Error | Causa |
|---|---|
| `EBADF` | `mount_fd` no es un descriptor de archivo abierto. |
| `EBADF` | `path` es relativa y `dirfd` no es `AT_FDCWD` ni un descriptor de archivo válido. |
| `EFAULT` | `handle` apunta fuera del espacio de direcciones accesible para el llamante. |
| `EINVAL` | `handle->handle_bytes` supera `MAX_HANDLE_SZ` o vale cero. |
| `ELOOP` | `handle` designa un enlace simbólico y `flags` no incluye `O_PATH`. |
| `EPERM` | El llamante carece de la capacidad `CAP_DAC_READ_SEARCH`. |
| `ESTALE` | El identificador `handle` no es válido para abrir un archivo. Ocurre, por ejemplo, si se eliminó el archivo. También puede ocurrir si se obtuvo el identificador con `AT_HANDLE_FID` y el sistema de archivos no admite `open_by_handle_at()`, o si se obtuvo con `AT_HANDLE_CONNECTABLE` y el archivo se trasladó a otro directorio padre. |

> **Nota de cotejo.** Se ha respetado la ubicación de la segunda entrada de `EBADF` en el original. Los argumentos `path` y `dirfd` pertenecen a `name_to_handle_at()`. La sinopsis de `open_by_handle_at()` recibe `mount_fd`, `handle` y `flags`.

## Versiones

FreeBSD ofrece dos llamadas al sistema de funcionalidad muy parecida, `getfh()` y `fhopen()`.

## Estándares

Linux.

## Historia

Linux 2.6.39, glibc 2.14.

## Notas

Un proceso puede generar un identificador de archivo mediante `name_to_handle_at()` y otro proceso utilizarlo más adelante al llamar a `open_by_handle_at()`.

Algunos sistemas de archivos, como `/proc`, `/sys` y varios sistemas de archivos de red, no permiten convertir rutas en identificadores de archivo. Otros permiten obtener estos identificadores a partir de rutas, pero no utilizarlos en `open_by_handle_at()`.

Un identificador puede quedar obsoleto (*stale*) al eliminarse el archivo o por otros motivos propios del sistema de archivos. `open_by_handle_at()` indica que el identificador ha dejado de ser válido mediante el error `ESTALE`.

Estas llamadas están diseñadas para servidores de archivos en el espacio de usuario. Por ejemplo, un servidor NFS en el espacio de usuario puede generar un identificador de archivo y entregárselo a un cliente NFS. Cuando el cliente quiera abrir el archivo, podrá devolverle el identificador al servidor. Esto permite que el servidor funcione sin mantener estado sobre los archivos que sirve.

Si `path` designa un enlace simbólico y `flags` no incluye `AT_SYMLINK_FOLLOW`, `name_to_handle_at()` devuelve un identificador del propio enlace. El proceso que recibe el identificador puede actuar después sobre el enlace simbólico. Para ello, convierte el identificador en un descriptor mediante `open_by_handle_at()` con `O_PATH` y pasa el descriptor como argumento `dirfd` a llamadas como `readlinkat(2)` y `fchownat(2)`.

### Cómo obtener un identificador persistente del sistema de archivos

Los identificadores de montaje de `/proc/self/mountinfo` pueden reutilizarse a medida que se desmontan y montan sistemas de archivos. Por tanto, el identificador de montaje que devuelve `name_to_handle_at()` en `*mount_id` no se debe tratar como identificador persistente del sistema de archivos montado. Una aplicación puede utilizar la información del registro de `mountinfo` correspondiente a ese identificador de montaje para deducir uno persistente.

El ejemplo del original propone utilizar el nombre del dispositivo del quinto campo del registro de `mountinfo` para buscar el UUID del dispositivo correspondiente mediante los enlaces simbólicos de `/dev/disks/by-uuid`. Una forma más cómoda de obtener el UUID es utilizar la biblioteca `libblkid(3)`. Después se puede invertir el proceso, buscar el nombre del dispositivo a partir del UUID y obtener el punto de montaje correspondiente para proporcionar el argumento `mount_fd` de `open_by_handle_at()`.

> **Nota de cotejo.** El quinto campo es el punto de montaje. El origen del montaje figura después del separador `-` y del tipo de sistema de archivos. La ruta habitual de los enlaces por UUID es `/dev/disk/by-uuid`, con `disk` en singular. El [informe del lote](auditoria-semantica/cotejo-directo-075.md#identificadores-y-montajes) recoge las discrepancias del ejemplo.

## Ejemplos

Los dos programas siguientes ilustran el uso de `name_to_handle_at()` y `open_by_handle_at()`.

El primero, `t_name_to_handle_at.c`, utiliza `name_to_handle_at()` para obtener el identificador de archivo y el de montaje del archivo que se indica en la línea de órdenes. Escribe ambos identificadores en la salida estándar.

El segundo, `t_open_by_handle_at.c`, lee de la entrada estándar un identificador de montaje y uno de archivo. Después utiliza `open_by_handle_at()` para abrir el archivo a partir de su identificador. Si se proporciona un argumento opcional en la línea de órdenes, se abre el directorio que este designa para obtener el argumento `mount_fd` de `open_by_handle_at()`. De lo contrario, se busca en `/proc/self/mountinfo` el registro cuyo identificador de montaje coincide con el leído de la entrada estándar y se abre el directorio de montaje que figura en él. Estos programas no tienen en cuenta que los identificadores de montaje no son persistentes.

La siguiente sesión del intérprete de órdenes muestra cómo se utilizan ambos programas.

```
$ echo 'Can you please think about it?' > cecilia.txt;
$ ./t_name_to_handle_at cecilia.txt > fh;
$ ./t_open_by_handle_at < fh;
open_by_handle_at: Operation not permitted
$ sudo ./t_open_by_handle_at < fh;      # Need CAP_SYS_ADMIN
Read 31 bytes
$ rm cecilia.txt;
```

> **Nota de cotejo.** El comentario del ejemplo menciona `CAP_SYS_ADMIN`. La descripción y la entrada de `EPERM` indican `CAP_DAC_READ_SEARCH`. Véase el [contraste de capacidades](auditoria-semantica/cotejo-directo-075.md#capacidades-y-ejemplos). Los bloques reproducen la fuente, incluido el borrado final del primer bloque.

Ahora se elimina el archivo y se vuelve a crear rápidamente con el mismo contenido y, por casualidad, el mismo número de inodo. Pese a ello, `open_by_handle_at()` detecta que el archivo original al que hacía referencia el identificador ya no existe.

```
$ stat --printf="%i\n" cecilia.txt;     # Display inode number
4072121
$ rm cecilia.txt;
$ echo 'Can you please think about it?' > cecilia.txt;
$ stat --printf="%i\n" cecilia.txt;     # Check inode number
4072121
$ sudo ./t_open_by_handle_at < fh;
open_by_handle_at: Stale NFS file handle
```

### Código fuente de `t_name_to_handle_at.c`

```
#define _GNU_SOURCE
#include <err.h>
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
int
main(int argc, char *argv[])
{

    int                 mount_id, fhsize, flags, dirfd;

    char                *path;

    struct file_handle  *fhp;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s path\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    path = argv[1];

    /* Allocate file_handle structure.  */

    fhsize = sizeof(*fhp);

    fhp = malloc(fhsize);

    if (fhp == NULL)

        err(EXIT_FAILURE, "malloc");

    /* Make an initial call to name_to_handle_at() to discover

       the size required for file handle.  */

    dirfd = AT_FDCWD;           /* For name_to_handle_at() calls */

    flags = 0;                  /* For name_to_handle_at() calls */

    fhp->handle_bytes = 0;

    if (name_to_handle_at(dirfd, path, fhp, &mount_id, flags) != -1

        || errno != EOVERFLOW)

    {

        fprintf(stderr, "Unexpected result from name_to_handle_at()\n");

        exit(EXIT_FAILURE);

    }

    /* Reallocate file_handle structure with correct size.  */

    fhsize = sizeof(*fhp) + fhp->handle_bytes;

    fhp = realloc(fhp, fhsize);         /* Copies fhp->handle_bytes */

    if (fhp == NULL)

        err(EXIT_FAILURE, "realloc");

    /* Get file handle from pathname supplied on command line.  */

    if (name_to_handle_at(dirfd, path, fhp, &mount_id, flags) == -1)

        err(EXIT_FAILURE, "name_to_handle_at");

    /* Write mount ID, file handle size, and file handle to stdout,

       for later reuse by t_open_by_handle_at.c.  */

    printf("%d\n", mount_id);

    printf("%u %d   ", fhp->handle_bytes, fhp->handle_type);

    for (size_t j = 0; j < fhp->handle_bytes; j++)

        printf(" %02x", fhp->f_handle[j]);

    printf("\n");

    exit(EXIT_SUCCESS);
}
```

### Código fuente de `t_open_by_handle_at.c`

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <unistd.h>
#define streq(...)  (strcmp(__VA_ARGS__) == 0)
/* Scan /proc/self/mountinfo to find the line whose mount ID matches

   'mount_id'.  (An easier way to do this is to install and use the

   'libmount' library provided by the 'util-linux' project.)

   Open the corresponding mount path and return the resulting file

   descriptor.  */
static int
open_mount_path_by_id(int mount_id)
{

    int      mi_mount_id, found;

    char     mount_path[PATH_MAX];

    char     *linep;

    FILE     *fp;

    size_t   lsize;

    ssize_t  nread;

    fp = fopen("/proc/self/mountinfo", "r");

    if (fp == NULL)

        err(EXIT_FAILURE, "fopen");

    found = 0;

    linep = NULL;

    while (!found) {

        nread = getline(&linep, &lsize, fp);

        if (nread == -1)

            break;

        nread = sscanf(linep, "%d %*d %*s %*s %s",

                       &mi_mount_id, mount_path);

        if (nread != 2) {

            fprintf(stderr, "Bad sscanf()\n");

            exit(EXIT_FAILURE);

        }

        if (mi_mount_id == mount_id)

            found = 1;

    }

    free(linep);

    fclose(fp);

    if (!found) {

        fprintf(stderr, "Could not find mount point\n");

        exit(EXIT_FAILURE);

    }

    return open(mount_path, O_RDONLY);
}
int
main(int argc, char *argv[])
{

    int                 mount_id, fd, mount_fd, handle_bytes;

    char                buf[1000];
#define LINE_SIZE 100

    char                line1[LINE_SIZE], line2[LINE_SIZE];

    char                *nextp;

    ssize_t             nread;

    struct file_handle  *fhp;

    if ((argc > 1 && streq(argv[1], "--help")) || argc > 2) {

        fprintf(stderr, "Usage: %s [mount-path]\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    /* Standard input contains mount ID and file handle information:

         Line 1: <mount_id>

         Line 2: <handle_bytes> <handle_type>   <bytes of handle in hex>

    */

    if (fgets(line1, sizeof(line1), stdin) == NULL ||

        fgets(line2, sizeof(line2), stdin) == NULL)

    {

        fprintf(stderr, "Missing mount_id / file handle\n");

        exit(EXIT_FAILURE);

    }

    mount_id = atoi(line1);

    handle_bytes = strtoul(line2, &nextp, 0);

    /* Given handle_bytes, we can now allocate file_handle structure.  */

    fhp = malloc(sizeof(*fhp) + handle_bytes);

    if (fhp == NULL)

        err(EXIT_FAILURE, "malloc");

    fhp->handle_bytes = handle_bytes;

    fhp->handle_type = strtoul(nextp, &nextp, 0);

    for (size_t j = 0; j < fhp->handle_bytes; j++)

        fhp->f_handle[j] = strtoul(nextp, &nextp, 16);

    /* Obtain file descriptor for mount point, either by opening

       the pathname specified on the command line, or by scanning

       /proc/self/mounts to find a mount that matches the 'mount_id'

       that we received from stdin.  */

    if (argc > 1)

        mount_fd = open(argv[1], O_RDONLY);

    else

        mount_fd = open_mount_path_by_id(mount_id);

    if (mount_fd == -1)

        err(EXIT_FAILURE, "opening mount fd");

    /* Open file using handle and mount point.  */

    fd = open_by_handle_at(mount_fd, fhp, O_RDONLY);

    if (fd == -1)

        err(EXIT_FAILURE, "open_by_handle_at");

    /* Try reading a few bytes from the file.  */

    nread = read(fd, buf, sizeof(buf));

    if (nread == -1)

        err(EXIT_FAILURE, "read");

    printf("Read %zd bytes\n", nread);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`open(2)`, `libblkid(3)`, `blkid(8)`, `findfs(8)`, `mount(8)`

Consúltese también la documentación de `libblkid` y `libmount` en la [última versión de util-linux](https://www.kernel.org/pub/linux/utils/util-linux/).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
