# open_by_handle_at(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/open_by_handle_at.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/open_by_handle_at.2`; SHA-256 `ae863c15f0a1e9f20c31fd73e161f7879b0d999e03b23f751b7cfb86b22b341e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`name_to_handle_at, open_by_handle_at` - obtener el mango para un nombre de ruta y archivo abierto a través de un mango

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

El sistema `name_to_handle_at()` y `open_by_handle_at()` llama a dividir la funcionalidad de `openat(2)` en dos partes: `name_to_handle_at()` devuelve una manija opaca que corresponde a un archivo especificado; `open_by_handle_at()` abre el archivo correspondiente a una manija devuelta por una llamada previa a `name_to_handle_at()` y devuelve un descriptor de archivo abierto.

### `name_to_handle_at`()

La llamada al sistema `name_to_handle_at()` devuelve un mango de archivos y un ID de montaje correspondiente al archivo especificado por los argumentos `dirfd` y `path`. El mango de archivo se devuelve a través del argumento `handle`, que es un puntero a una estructura del siguiente formulario:

```
struct file_handle {

    unsigned int  handle_bytes;   /* Size of f_handle [in, out] */

    int           handle_type;    /* Handle type [out] */

    unsigned char f_handle[0];    /* File identifier (sized by

                                     caller) [out] */
};
```

Es responsabilidad del callador asignar la estructura con un tamaño suficientemente grande para mantener el mango devuelto en `f_handle`. Antes de la llamada, el campo `handle_bytes` debe ser inicializado para contener el tamaño asignado para `f_handle`. (La constante `MAX_HANDLE_SZ`, definida en `<fcntl.h>`, especifica el tamaño máximo esperado para una manija de archivo. No es un límite superior garantizado como los futuros sistemas de archivos pueden requerir más espacio.) Al regresar con éxito, el campo `handle_bytes` se actualiza para contener el número de bytes escritos a `f_handle`.

El callador puede descubrir el tamaño requerido para la estructura `file_handle` haciendo una llamada en la que `handle->handle_bytes` es cero; en este caso, la llamada falla con el error `EOVERFLOW` y `handle->handle_bytes` se establece para indicar el tamaño requerido; el callador puede entonces utilizar esta información para asignar una estructura del tamaño correcto (ver `EXAMPLES` abajo). Algunos cuidados se necesita aquí como `EOVERFLOW` también puede indicar que no hay un control de archivo disponible para este nombre de archivo Este caso se puede detectar cuando se devuelve el error `EOVERFLOW` sin que se aumente `handle_bytes`.

Aparte del uso del `handle_bytes` campo, el que llama debe tratar el `file_handle` estructura como tipo de datos opacos: el `handle_type` y `f_handle` campos se pueden utilizar en una llamada posterior a `open_by_handle_at()`. El callador también puede utilizar el opaco `file_handle` comparar la identidad de los objetos del sistema de archivos que fueron consultados en diferentes momentos y posiblemente en diferentes caminos. `fanotify(7)` subsistema puede informar de eventos con un registro de información que contenga un `file_handle` para identificar el objeto del sistema de archivos.

El argumento `flags` es una máscara de bits construida por ORing juntos cero o más de `AT_HANDLE_FID`, `AT_HANDLE_MNT_ID_UNIQUE`, `AT_HANDLE_CONNECTABLE`, `AT_EMPTY_PATH`, y `AT_SYMLINK_FOLLOW`, descritos a continuación.

Cuando `flags` contiene el indicador `AT_HANDLE_FID` (desde Linux 6.5), el callador indica que se necesita la `file_handle` devuelta para identificar el objeto del sistema de archivos, y no para abrir el archivo más tarde, por lo que se debe esperar que una llamada posterior a `open_by_handle_at()` con el devuelto `file_handle` puede fallar.

Cuando `flags` contiene el indicador `AT_HANDLE_MNT_ID_UNIQUE` (desde Linux 6.12), el callador indica que la anchura del buffer `mount_id` es al menos 64 bits, y luego el montaje id devuelto en ese búfer es el montaje único id como el que regresa `statx(2)` con el indicador `STATX_MNT_ID_UNIQUE`.

Cuando `flags` contiene el indicador `AT_HANDLE_CONNECTABLE` (desde Linux 6.13), el callador indica que se necesita la `file_handle` devuelta para abrir un archivo con ruta conocida más adelante, por lo que se debe esperar que una llamada posterior a `open_by_handle_at()` con la devuelto `file_handle` puede fallar si el archivo fue movido, pero de lo contrario, se espera que la ruta del archivo abierto sea visible desde el enlace `/proc/`pid`/fd/` magic* Esta indicador no se puede utilizar en combinación con los indicadores `AT_HANDLE_FID` y/o `AT_EMPTY_PATH`.

Los argumentos `path` y `dirfd` identifican conjuntamente el archivo del que se desea obtener un identificador de archivo (file handle). Hay cuatro casos distintos:

•

: Si `path` es una cadena no vacía que contiene un nombre de ruta absoluto, entonces se devuelve un mango para el archivo a que se refiere ese nombre de ruta. En este caso, `dirfd` es ignorado.

•

: Si `path` es una cadena no vacía que contiene un nombre de ruta relativo y `dirfd` tiene el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del callador, y se devuelve un mango para el archivo al que se refiere.

•

: Si `path` es una cadena no vacía que contiene un nombre relativo y `dirfd` es un descriptor de archivos que se refiere a un directorio, entonces `path` se interpreta en relación con el directorio a que se refiere `dirfd`, y se devuelve una manija para el archivo al que se refiere. (Ver `openat(2)` para una explicación de por qué "directory descriptors de archivo" son útiles.)

•

: Si `path` es una cadena vacía y `flags` especifica el valor `AT_EMPTY_PATH`, entonces `dirfd` puede ser un descriptor de fichero abierto que se refiere a cualquier tipo de archivo, o `AT_FDCWD`, que significa el directorio de trabajo actual, y un mango es devuelto para el archivo al que se refiere.

El `mount_id` argumenta devuelve un identificador para el montaje del sistema de archivos que corresponde a `path`. Esto corresponde al primer campo en uno de los registros en `/proc/self/mountinfo`. Abrir el nombre de ruta en el quinto campo de ese registro produce un descriptor de archivos para el punto de montaje; ese descriptor de archivo se puede utilizar en una llamada posterior a `open_by_handle_at()`. `mount_id` se devuelve tanto para una llamada exitosa como para una llamada que resulta en el error `EOVERFLOW`.

Por defecto, `name_to_handle_at()` no dereference `path` si es un enlace simbólico, y por lo tanto devuelve un mango para el enlace en sí mismo. Si `AT_SYMLINK_FOLLOW` se especifica en `flags`, `path` es dereferido si es un enlace simbólico (para que la llamada devuelve un mango para el archivo a que se refiere el enlace).

`name_to_handle_at()` no activa un montaje cuando el componente final del nombre de ruta es un punto de automontaje. Cuando un sistema de archivos soporta tanto los mangos de archivos como los puntos de automontaje, una llamada `name_to_handle_at()` en un punto de automontaje volverá con error `EOVERFLOW` sin haber aumentado `handle_bytes`. Esto puede suceder desde Linux 4.13 con `NFS` al acceder a un directorio que está en un sistema de archivos separado en el servidor.

### `open_by_handle_at`()

La llamada al sistema `open_by_handle_at()` abre el archivo a que se refiere `handle`, una manija de archivo devuelta por una llamada anterior a `name_to_handle_at()`.

El argumento `mount_fd` es un descriptor de archivos para cualquier objeto (archivo, directorio, etc.) en el sistema de archivos montado con respecto a el cual `handle` debe ser interpretado. El valor especial `AT_FDCWD` se puede especificar, lo que significa el directorio de trabajo actual del callador.

El argumento `flags` es como para `open(2)`. Si `handle` se refiere a un enlace simbólico, el callador debe especificar el indicador `O_PATH`, y el enlace simbólico no se derreferenció; el indicador `O_NOFOLLOW`, si se especifica, es ignorada.

El callador debe tener la capacidad `CAP_DAC_READ_SEARCH` para invocar `open_by_handle_at()`.

## Valor de retorno

En caso de éxito, `name_to_handle_at()` devuelve 0, y `open_by_handle_at()` devuelve un descriptor de archivos (un entero no negativo).

En caso de error, ambos sistemas llaman a devolver -1 y establecer `errno` para indicar el error.

## Errores

`name_to_handle_at()` y `open_by_handle_at()` pueden fallar por los mismos errores que `openat(2)`. Además, pueden fallar con los errores indicados a continuación.

`name_to_handle_at()` puede fallar con los siguientes errores:

`EFAULT`

: `path`, `mount_id`, o `handle` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: `flags` incluye un valor nulo o una combinación nula de bits.

`EINVAL`

: `handle->handle_bytes` es mayor que `MAX_HANDLE_SZ`.

`ENOENT`

: `path` es una cadena vacía, pero `AT_EMPTY_PATH` no se especificó en `flags`.

`ENOTDIR`

: El descriptor de archivos suministrado en `dirfd` no se refiere a un directorio, y no es el caso que tanto `flags` incluye `AT_EMPTY_PATH` y `path` es una cadena vacía.

`EOPNOTSUPP`

: El sistema de archivos no admite la decodificación de un nombre de ruta a una manija de archivos.

`EOVERFLOW`

: El valor `handle->handle_bytes` pasado a la llamada era demasiado pequeño. Cuando este error ocurre, `handle->handle_bytes` se actualiza para indicar el tamaño requerido para el mango.

`open_by_handle_at()` puede fallar con los siguientes errores:

`EBADF`

: `mount_fd` no es un descriptor de archivos abierto.

`EBADF`

: `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `handle` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: `handle->handle_bytes` es mayor que `MAX_HANDLE_SZ` o es igual a cero.

`ELOOP`

: `handle` se refiere a un enlace simbólico, pero `O_PATH` no fue especificado en `flags`.

`EPERM`

: El callador no tiene la capacidad `CAP_DAC_READ_SEARCH`.

`ESTALE`

: El `handle` especificado no es válido para abrir un archivo. Este error se producirá si, por ejemplo, el archivo ha sido eliminado. Este error también puede ocurrir si el `handle` fue adquirido utilizando el indicador `AT_HANDLE_FID` y el sistema de archivos no admite `open_by_handle_at()`. Este error también puede ocurrir si el `handle` fue adquirido utilizando el indicador `AT_HANDLE_CONNECTABLE` y el archivo fue trasladado a otro padre.

## Versiones

FreeBSD tiene un par de llamadas de sistema muy similar en forma de `getfh()` y `fhopen()`.

## Estándares

Linux.

## Historia

Linux 2.6.39, glibc 2.14.

## Notas

Un mango de archivos se puede generar en un proceso utilizando `name_to_handle_at()` y posteriormente se utiliza en un proceso diferente que llama `open_by_handle_at()`.

Algunos sistemas de archivos no soportan la traducción de los nombres de ruta a los mangos de archivos, por ejemplo, `/proc`, `/sys`, y varios sistemas de archivos de red. Algunos sistemas de archivos soportan la traducción de los nombres de ruta a mangos de archivos, pero no soportan el uso de los mangos de archivos en `open_by_handle_at()`.

Un mango de archivo puede ser inválido ("stale") si se elimina un archivo, o por otras razones específicas del sistema de archivos. Las manijas inválidas son notificadas por un error `ESTALE` de `open_by_handle_at()`.

Estas llamadas al sistema están diseñadas para ser utilizadas por servidores de archivos de espacio-usuario. Por ejemplo, un servidor `NFS` puede generar un mango de archivos y pasarlo a un cliente `NFS`. Más tarde, cuando el cliente quiere abrir el archivo, podría pasar el mango de nuevo al servidor. Esta clase de funcionalidad permite que un servidor de archivos de espacio-usuario funcione de forma apátrida con respecto a los archivos que sirve.

Si `path` se refiere a un enlace simbólico y `flags` no especifica `AT_SYMLINK_FOLLOW`Entonces `name_to_handle_at()` devuelve un mango para el enlace (en lugar del archivo al que se refiere). El proceso que recibe el mango puede realizar operaciones más adelante en el enlace simbólico mediante la conversión del mango a un descriptor de archivo utilizando `open_by_handle_at()` con el `O_PATH` indicador, y luego pasar el descriptor de archivo como el `dirfd` argumentación en llamadas de sistema como `readlinkat(2)` y `fchownat(2)`.

### Obtener un ID persistente del sistema de archivos

Los IDs de montaje en `/proc/self/mountinfo` pueden ser reutilizados como sistemas de archivos no montados y montados. Por lo tanto, el ID de montaje devuelto por `name_to_handle_at()` (en ``mount_id) no debe ser tratado como un identificador persistente para el sistema de archivos montado correspondiente. Sin embargo, una aplicación puede utilizar la información en el registro de montaje* que corresponde al ID de montaje para obtener un identificador persistente.

Por ejemplo, se puede utilizar el nombre del dispositivo en el quinto campo del `mountinfo` registro para buscar el dispositivo correspondiente `UUID` a través de los enlaces simbólicos `/dev/disks/by-uuid`. (Una manera más cómoda de obtener el `UUID` es utilizar el `libblkid(3)` biblioteca.) Ese proceso puede ser revertido, utilizando el `UUID` para buscar el nombre del dispositivo, y luego obtener el punto de montaje correspondiente, con el fin de producir el `mount_fd` argumentación utilizada por `open_by_handle_at()`.

## Ejemplos

Los dos programas que aparecen a continuación muestran el uso de `name_to_handle_at()` y `open_by_handle_at()`. El primer programa (`t_name_to_handle_at.c`) utiliza `name_to_handle_at()` para obtener el mango de archivos y el ID de montaje para el archivo especificado en su argumento de línea de comandos; el mango y el ID de montaje se escriben a la salida estándar.

El segundo programa (`t_open_by_handle_at.c`) lee un ID de montaje y mango de archivos de entrada estándar. El programa emplea luego `open_by_handle_at()` para abrir el archivo utilizando ese mango. Si se suministra un argumento opcional de línea de comandos, entonces el argumento `mount_fd` para `open_by_handle_at()` se obtiene abriendo el directorio nombrado en ese argumento. De lo contrario, `mount_fd` se obtiene escaneando `/proc/self/mountinfo` para encontrar un registro cuyo ID de montaje coincide con el directorio de entrada especificado, (Estos programas no se ocupan del hecho de que los IDs de montaje no son persistentes.)

La siguiente sesión de shell demuestra el uso de estos dos programas:

```
$ echo 'Can you please think about it?' > cecilia.txt;
$ ./t_name_to_handle_at cecilia.txt > fh;
$ ./t_open_by_handle_at < fh;
open_by_handle_at: Operation not permitted
$ sudo ./t_open_by_handle_at < fh;      # Need CAP_SYS_ADMIN
Read 31 bytes
$ rm cecilia.txt;
```

Ahora eliminamos y (quickly) re-creamos el archivo para que tenga el mismo contenido y (por casualidad) el mismo inodo. Sin embargo, `open_by_handle_at()` reconoce que el archivo original a que se refiere el mango del archivo ya no existe.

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

### Fuente del programa: `t_name_to_handle_at`.c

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

### Fuente del programa: `t_open_by_handle_at`.c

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

La documentación de libblkid y libmount en la última versión de util-linux: <https://www.kernel.org/pub/linux/utils/util-linux/>.
