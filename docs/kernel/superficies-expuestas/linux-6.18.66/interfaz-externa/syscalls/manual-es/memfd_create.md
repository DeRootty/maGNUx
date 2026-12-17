# memfd_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/memfd_create.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, David Herrmann <dh.herrmann@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/memfd_create.2`; SHA-256 `0460566981b17925a43b01b943a5ff40d93851476dc02c0550a0daed31cc7962`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`memfd_create` - crear un archivo anónimo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <sys/mman.h>
```

```
int memfd_create(const char *name, unsigned int flags);
```

## Descripción

`memfd_create()` crea un archivo anónimo y devuelve un descriptor de archivos que se refiere a él. El archivo se comporta como un archivo regular, y así puede ser modificado, truncado, memoria-mapped, y así sucesivamente. Sin embargo, a diferencia de un archivo regular, vive en `RAM` y tiene un almacenamiento de respaldo volátil. Una vez que todas las referencias al archivo se eliminan, se libera automáticamente. Por lo tanto, los archivos creados por `memfd_create()` tienen la misma semántica que otras asignaciones de memoria anónimas como las asignadas utilizando `mmap(2)` con el indicador `MAP_ANONYMOUS`.

El tamaño inicial del archivo se establece a 0. Después de la llamada, el tamaño del archivo debe ser establecido utilizando `ftruncate(2)`. (Alternativamente, el archivo puede ser poblado por llamadas a `write(2)` o similar.)

El nombre suministrado en `name` se utiliza como nombre de archivo y se mostrará como el objetivo del enlace simbólico correspondiente en el directorio `/proc/self/fd/`. El nombre mostrado siempre está prefijado con `memfd:` y sirve sólo para fines de depuración. Los nombres no afectan el comportamiento del descriptor de archivos, y como tales archivos múltiples pueden tener el mismo nombre sin ningún efecto secundario.

Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para cambiar el comportamiento de `memfd_create()`:

`MFD_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

`MFD_ALLOW_SEALING`

: Permitir operaciones de sellado en este archivo. Vea la discusión de las operaciones `F_ADD_SEALS` y `F_GET_SEALS` en `fcntl(2)`, y también `NOTES`, a continuación. El conjunto inicial de sellos está vacío. Si esta indicador no está establecida, el conjunto inicial de sellos será `F_SEAL_SEAL`, lo que significa que no se pueden establecer otros sellos en el archivo.

`MFD_HUGETLB` (desde Linux 4.14)

: El archivo anónimo se creará en el sistema de archivos de bigtlbfs utilizando páginas enormes. Vea el archivo fuente del kernel de Linux `Documentation/admin-guide/mm/hugetlbpage.rst` para más información sobre bigtlbfs. Especificar tanto `MFD_HUGETLB` como `MFD_ALLOW_SEALING` en `flags` es compatible desde Linux 4.16.

`MFD_HUGE_2MB`

`MFD_HUGE_1GB`

...

: Utilizado en conjunto con `MFD_HUGETLB` para seleccionar tamaños de página de bigtlb alternativos (respectivamente, 2 MB, 1 GB, ...) en sistemas que soportan múltiples tamaños de página de bigtlb. Definiciones para tamaños de página grandes conocidos se incluyen en el archivo de encabezado `<linux/memfd.h>.`

: Para más detalles sobre la codificación de grandes tamaños de página no incluidos en el archivo de encabezado, vea la discusión de las constantes de nombre similar en `mmap(2)`.

Los bits no utilizados en `flags` deben ser 0.

Como su valor de retorno, `memfd_create()` devuelve un nuevo descriptor de archivos que puede ser utilizado para referirse al archivo. Este descriptor de archivo se abre tanto para lectura como para escritura (`O_RDWR`) y `O_LARGEFILE` se establece para el descriptor de archivos.

Con respecto a `fork(2)` y `execve(2)`, la semántica habitual solicita el descriptor de fichero creado por `memfd_create()`. Una copia del descriptor de fichero es hereditaria por el niño producido por `fork(2)` y se refiere al mismo fichero. El descriptor de fichero se conserva a través de `execve(2)`, a menos que se haya fijado el indicador de close-on-exec.

## Valor de retorno

En caso de éxito, `memfd_create()` devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: La dirección en `name` apunta a la memoria inválida.

`EINVAL`

: `flags` incluye bits desconocidos.

`EINVAL`

: `name` era demasiado largo. (El límite es 249 bytes, excluyendo el byte null terminante.)

`EINVAL`

: Tanto `MFD_HUGETLB` como `MFD_ALLOW_SEALING` fueron especificados en `flags`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOMEM`

: No había suficiente memoria para crear un nuevo archivo anónimo.

`EPERM`

: La indicador `MFD_HUGETLB` fue especificada, pero el callador no fue privilegiado (no tenía la capacidad `CAP_IPC_LOCK`) y no es miembro del grupo `hugetlb_shm_group`; vea la descripción de `/proc/sys/vm/hugetlb_shm_group` en `proc_sys_vm(5)`.

## Estándares

Linux.

## Historia

Linux 3.17, glibc 2.27.

## Notas

La llamada al sistema `memfd_create()` proporciona una alternativa sencilla para montar manualmente un sistema de archivos `tmpfs(5)` y crear y abrir un archivo en ese sistema de archivos. El propósito principal de `memfd_create()` es crear archivos y descriptores de archivos asociados que se utilizan con las API de sellado de archivos proporcionados por `fcntl(2)`.

La llamada al sistema `memfd_create()` también tiene usos sin sellado de archivos (por eso se desactiva el sellado de archivos, a menos que se solicite explícitamente con el indicador `MFD_ALLOW_SEALING`). En particular, puede ser utilizado como alternativa para crear archivos en `tmp` o como alternativa a usar la `open(2)` `O_TMPFILE` en casos en los que no hay intención de vincular el archivo resultante en el sistema de archivos.

### Sellado de archivos

En ausencia de sellado de archivos, los procesos que se comunican a través de memoria compartida deben confiarse mutuamente, o tomar medidas para tratar la posibilidad de que un par no confiado pueda manipular la región de memoria compartida de maneras problemáticas. Por ejemplo, un par no confiable puede modificar el contenido de la memoria compartida en cualquier momento, o reducir la región de memoria compartida. La primera posibilidad deja el proceso local vulnerable a la hora de comprobar la carrera (en inglés) Esta última posibilidad deja el proceso local vulnerable a las señales `SIGBUS` cuando se intenta acceder a una ubicación ya inexistente en la región de memoria compartida. (Dealar con esta posibilidad requiere el uso de un manejador para la señal `SIGBUS`.)

Tratar con pares no confiados impone una complejidad extra en el código que emplea la memoria compartida. La sellación de memoria permite eliminar esa complejidad extra, permitiendo que un proceso funcione seguro en el conocimiento de que su par no puede modificar la memoria compartida de una manera no deseada.

Un ejemplo de la utilización del mecanismo de sellado es el siguiente:

(1)

: El primer proceso crea un archivo `tmpfs(5)` utilizando `memfd_create()`. La llamada produce un descriptor de archivos usado en pasos posteriores.

(2)

: El primer proceso tamaño el archivo creado en el paso anterior utilizando `ftruncate(2)`, mapea con `mmap(2)`, y pobla la memoria compartida con los datos deseados.

(3)

: El primer proceso utiliza el `fcntl(2)` `F_ADD_SEALS` operación para colocar una o más sellos en el archivo, con el fin de restringir nuevas modificaciones en el archivo. (Si coloca el sello `F_SEAL_WRITE`, entonces será necesario primero deshacer la cartografía compartida de escritura creada en el paso anterior. De lo contrario, comportamiento similar a `F_SEAL_WRITE` se puede lograr utilizando `F_SEAL_FUTURE_WRITE`, que evitará futuros escritos a través `mmap(2)` y `write(2)` de tener éxito manteniendo las cartografías comunes existentes).

(4)

: Un segundo proceso obtiene un descriptor de archivos para el archivo `tmpfs(5)` y lo mapea. Entre las posibles formas en que esto podría suceder son las siguientes:

•

: El proceso que llamó a `memfd_create()` podría transferir el descriptor de archivos resultante al segundo proceso a través de un dominio `UNIX` socket (ver `unix(7)` y `cmsg(3)`). El segundo proceso luego mapea el archivo utilizando `mmap(2)`.

•

: El segundo proceso se crea a través de `fork(2)` y así automáticamente hereda el descriptor de archivos y la asignación. (Nota que en este caso y el siguiente, hay una relación de confianza natural entre los dos procesos, ya que se ejecutan bajo el mismo ID de usuario. Por lo tanto, sellado de archivos no sería normalmente necesario.)

•

: El segundo proceso abre el archivo `/proc/`pid`/fd/`fd, donde `<pid>` es el `PID` del primer proceso (el que llamó `memfd_create()`), y `<fd>` es el número del descriptor de archivo devuelto por la llamada a `memfd_create()` en ese proceso. El segundo proceso luego mapea el archivo utilizando `mmap(2)`.

(5)

: El segundo proceso utiliza la operación `fcntl(2)` `F_GET_SEALS` para recuperar la máscara de bits de sellos que se ha aplicado al archivo. Esta máscara de bits se puede inspeccionar para determinar qué tipo de restricciones se han colocado en modificaciones de archivos. Si se desea, el segundo proceso puede aplicar más sellos para imponer restricciones adicionales (siempre que el sello `F_SEAL_SEAL` no se haya aplicado todavía).

## Ejemplos

A continuación se muestran dos programas de ejemplo que demuestran el uso de `memfd_create()` y el sellado de archivos `API`.

El primer programa, `t_memfd_create.c`, crea un archivo `tmpfs(5)` utilizando `memfd_create()`, establece un tamaño para el archivo, lo mapea en memoria, y opcionalmente coloca algunos sellos en el archivo. El programa acepta hasta tres argumentos de línea de comando, de los cuales se requieren los primeros dos. El primer argumento es el nombre para asociarse con el archivo, el segundo argumento es el tamaño que se establece para el archivo, y el tercer argumento opcional que se establece un stringal

El segundo programa, `t_get_seals.c`, se puede utilizar para abrir un archivo existente que fue creado a través de `memfd_create()` e inspeccionar el conjunto de sellos que se han aplicado a ese archivo.

La siguiente sesión de shell demuestra el uso de estos programas. Primero creamos un archivo `tmpfs(5)` y establecemos algunos sellos en él:

```
$ ./t_memfd_create my_memfd_file 4096 sw &
[1] 11775
PID: 11775; fd: 3; /proc/11775/fd/3
```

En este punto, el programa `t_memfd_create` continúa funcionando en segundo plano. Desde otro programa, podemos obtener un descriptor de archivos para el archivo creado por `memfd_create()` abriendo el archivo `/proc/`pid`/fd` que corresponde al descriptor de archivos abierto por `memfd_create()`. Utilizando ese nombre, inspeccionamos el contenido del enlace simbólico `/proc/`pid`/fd` y usamos el programa `t_get_seals`

```
$ readlink /proc/11775/fd/3;
/memfd:my_memfd_file (deleted)
$ ./t_get_seals /proc/11775/fd/3;
Existing seals: WRITE SHRINK
```

### Fuente del programa: `t_memfd_create`.c

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int           fd;

    char          *name, *seals_arg;

    ssize_t       size;

    unsigned int  seals;

    if (argc < 3) {

        fprintf(stderr, "%s name size [seals]\n", argv[0]);

        fprintf(stderr, "\t'seals' can contain any of the "

                "following characters:\n");

        fprintf(stderr, "\t\tg - F_SEAL_GROW\n");

        fprintf(stderr, "\t\ts - F_SEAL_SHRINK\n");

        fprintf(stderr, "\t\tw - F_SEAL_WRITE\n");

        fprintf(stderr, "\t\tW - F_SEAL_FUTURE_WRITE\n");

        fprintf(stderr, "\t\tS - F_SEAL_SEAL\n");

        exit(EXIT_FAILURE);

    }

    name = argv[1];

    size = atoi(argv[2]);

    seals_arg = argv[3];

    /* Create an anonymous file in tmpfs; allow seals to be

       placed on the file.  */

    fd = memfd_create(name, MFD_ALLOW_SEALING);

    if (fd == -1)

        err(EXIT_FAILURE, "memfd_create");

    /* Size the file as specified on the command line.  */

    if (ftruncate(fd, size) == -1)

        err(EXIT_FAILURE, "truncate");

    printf("PID: %jd; fd: %d; /proc/%jd/fd/%d\n",

           (intmax_t) getpid(), fd, (intmax_t) getpid(), fd);

    /* Code to map the file and populate the mapping with data

       omitted.  */

    /* If a 'seals' command-line argument was supplied, set some

       seals on the file.  */

    if (seals_arg != NULL) {

        seals = 0;

        if (strchr(seals_arg, 'g') != NULL)

            seals |= F_SEAL_GROW;

        if (strchr(seals_arg, 's') != NULL)

            seals |= F_SEAL_SHRINK;

        if (strchr(seals_arg, 'w') != NULL)

            seals |= F_SEAL_WRITE;

        if (strchr(seals_arg, 'W') != NULL)

            seals |= F_SEAL_FUTURE_WRITE;

        if (strchr(seals_arg, 'S') != NULL)

            seals |= F_SEAL_SEAL;

        if (fcntl(fd, F_ADD_SEALS, seals) == -1)

            err(EXIT_FAILURE, "fcntl");

    }

    /* Keep running, so that the file created by memfd_create()

       continues to exist.  */

    pause();

    exit(EXIT_SUCCESS);
}
```

### Fuente del programa: `t_get_seals`.c

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
int
main(int argc, char *argv[])
{

    int           fd;

    unsigned int  seals;

    if (argc != 2) {

        fprintf(stderr, "%s /proc/PID/fd/FD\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd = open(argv[1], O_RDWR);

    if (fd == -1)

        err(EXIT_FAILURE, "open");

    seals = fcntl(fd, F_GET_SEALS);

    if (seals == -1)

        err(EXIT_FAILURE, "fcntl");

    printf("Existing seals:");

    if (seals & F_SEAL_SEAL)

        printf(" SEAL");

    if (seals & F_SEAL_GROW)

        printf(" GROW");

    if (seals & F_SEAL_WRITE)

        printf(" WRITE");

    if (seals & F_SEAL_FUTURE_WRITE)

        printf(" FUTURE_WRITE");

    if (seals & F_SEAL_SHRINK)

        printf(" SHRINK");

    printf("\n");

    /* Code to map the file and access the contents of the

       resulting mapping omitted.  */

    exit(EXIT_SUCCESS);
}
```

## Véase también

`fcntl(2)`, `ftruncate(2)`, `memfd_secret(2)`, `mmap(2)`, `shmget(2)`, `shm_open(3)`
