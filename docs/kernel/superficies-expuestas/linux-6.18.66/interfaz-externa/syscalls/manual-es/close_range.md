# close_range(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/close_range.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Stephen Kitt <steve@sk2.org>; Copyright 2021, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/close_range.2`; SHA-256 `3d06dc2fca9496d677ba9335d2881dfc3371e21e760539fed88b185f28726fc5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`close_range` - cerrar todos los descriptores de archivos en un rango dado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <unistd.h>
```

```
#include <linux/close_range.h> /* Definition of CLOSE_RANGE_*
                                  constants */
```

```
int close_range(unsigned int first, unsigned int last, int flags);
```

## Descripción

La llamada al sistema `close_range()` cierra todos los descriptores de archivos abiertos de primera a última (incluidos).

Los errores que cierran un descriptor de archivo dado son ignorados actualmente.

`flags` es una máscara de bits que contiene 0 o más de los siguientes:

`CLOSE_RANGE_CLOEXEC` (desde Linux 5.11)

: Establezca el indicador de cerca en el archivo descriptores especificados, en lugar de cerrarlos inmediatamente.

`CLOSE_RANGE_UNSHARE`

: Descomponer los descriptores de archivos especificados de cualquier otro proceso antes de cerrarlos, evitando carreras con otros hilos compartiendo la tabla de descriptor de archivos.

## Valor de retorno

En caso de éxito, `close_range()` devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `flags` no es válido, o primero es mayor que el último.

Lo siguiente puede ocurrir con `CLOSE_RANGE_UNSHARE` (cuando se construye la nueva tabla descriptor):

`EMFILE`

: El número de descriptores de archivos abiertos supera el límite especificado en `/proc/sys/fs/nr_open` (ver `proc(5)`). Este error puede ocurrir en situaciones en las que ese límite fue reducido antes de una llamada a `close_range()` donde se especifica el indicador `CLOSE_RANGE_UNSHARE`.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

## Estándares

Ninguno.

## Historia

FreeBSD. Linux 5.9, glibc 2.34.

## Notas

### Cierre todos los descriptores de archivos abiertos

Para evitar cerrar ciegamente los descriptores de archivos en la gama de posibles descriptores de archivos, esto se implementa a veces (en Linux) mediante la inclusión de descriptores de archivos abiertos en `/proc/self/fd/` y llamando a `close(2)` en cada uno. `close_range()` puede cuidar de esto sin necesidad de `/proc` y dentro de una sola llamada al sistema, que proporciona beneficios significativos de rendimiento.

### Descriptores de archivos de cierre antes de exec

Los descriptores de archivos pueden cerrarse de forma segura

```
/* we don't want anything past stderr here */
close_range(3, ~0U, CLOSE_RANGE_UNSHARE);
execve(....);
```

`CLOSE_RANGE_UNSHARE` es conceptualmente equivalente a

```
unshare(CLONE_FILES);
close_range(first, last, 0);
```

pero puede ser más eficiente: si el rango no compartido se extiende más allá del número máximo actual de descriptores de archivos asignados en la tabla descriptor de archivos del callador (el caso común cuando el último es ~0U), el kernel descompondrá una nueva tabla de descriptor de archivos para el callador hasta el primero, copiando como pocos descriptores de archivos como sea posible. Esto evita posteriores `close(2)` llamadas enteramente; toda la operación está completada una vez que la tabla des.

### Archivos de cierre en `exec`

Esto es particularmente útil en casos en que múltiples pre-`exec` la configuración de pasos arriesgan el conflicto entre sí. Por ejemplo, la creación de un `seccomp(2)` perfil puede entrar en conflicto con un `close_range()` llamada: si el descriptor de archivo está cerrado antes de la `seccomp(2)` El perfil está establecido, la configuración del perfil no puede utilizarlos en sí mismo, ni controlar su cierre; si los descriptores del archivo se cierran después, el seccomp El perfil no puede bloquear `close_range()` llama o cualquier retroceso. Utilizando `CLOSE_RANGE_CLOEXEC` evita esto: los descriptores pueden ser marcados antes de que se establezca el perfil `seccomp(2)`, y el perfil puede controlar el acceso a `close_range()` sin afectar el proceso invocante.

## Ejemplos

El programa que se muestra a continuación abre los archivos nombrados en sus argumentos de línea de comandos, muestra la lista de archivos que ha abierto (por iterating a través de las entradas en `/proc/PID/fd`), utiliza `close_range()` para cerrar todos los descriptores de archivos mayores o iguales a 3, y luego una vez más muestra la lista del proceso de archivos abiertos. El siguiente ejemplo muestra el uso del programa:

```
$ touch /tmp/a /tmp/b /tmp/c;
$ ./a.out /tmp/a /tmp/b /tmp/c;
/tmp/a opened as FD 3
/tmp/b opened as FD 4
/tmp/c opened as FD 5
/proc/self/fd/0 ==> /dev/pts/1
/proc/self/fd/1 ==> /dev/pts/1
/proc/self/fd/2 ==> /dev/pts/1
/proc/self/fd/3 ==> /tmp/a
/proc/self/fd/4 ==> /tmp/b
/proc/self/fd/5 ==> /tmp/c
/proc/self/fd/6 ==> /proc/9005/fd
========= About to call close_range() =======
/proc/self/fd/0 ==> /dev/pts/1
/proc/self/fd/1 ==> /dev/pts/1
/proc/self/fd/2 ==> /dev/pts/1
/proc/self/fd/3 ==> /proc/9005/fd
```

Tenga en cuenta que las líneas que muestran el nombre de ruta `/proc/9005/fd` resultan de las llamadas a `opendir(3)`.

### Código fuente del programa

```
#define _GNU_SOURCE
#include <dirent.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>
/* Show the contents of the symbolic links in /proc/self/fd */
static void
show_fds(void)
{

    DIR            *dirp;

    char           path[PATH_MAX], target[PATH_MAX];

    ssize_t        len;

    struct dirent  *dp;

    dirp = opendir("/proc/self/fd");

    if (dirp  == NULL) {

        perror("opendir");

        exit(EXIT_FAILURE);

    }

    for (;;) {

        dp = readdir(dirp);

        if (dp == NULL)

            break;

        if (dp->d_type == DT_LNK) {

            snprintf(path, sizeof(path), "/proc/self/fd/%s",

                     dp->d_name);

            len = readlink(path, target, sizeof(target));

            printf("%s ==> %.*s\n", path, (int) len, target);

        }

    }

    closedir(dirp);
}
int
main(int argc, char *argv[])
{

    int  fd;

    for (size_t j = 1; j < argc; j++) {

        fd = open(argv[j], O_RDONLY);

        if (fd == -1) {

            perror(argv[j]);

            exit(EXIT_FAILURE);

        }

        printf("%s opened as FD %d\n", argv[j], fd);

    }

    show_fds();

    printf("========= About to call close_range() =======\n");

    if (close_range(3, ~0U, 0) == -1) {

        perror("close_range");

        exit(EXIT_FAILURE);

    }

    show_fds();

    exit(EXIT_FAILURE);
}
```

## Véase también

`close(2)`
