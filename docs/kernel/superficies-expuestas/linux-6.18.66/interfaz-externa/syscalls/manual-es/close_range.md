# close_range(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/close_range.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

La llamada al sistema `close_range()` cierra todos los descriptores de archivo abiertos desde `first` hasta `last` (ambos incluidos).

Actualmente se ignoran los errores que se producen al cerrar un descriptor de archivo concreto.

`flags` es una máscara de bits que contiene 0 o más de los siguientes:

`CLOSE_RANGE_CLOEXEC` (desde Linux 5.11)

: Establece el indicador de cierre al ejecutar un nuevo programa (close-on-exec) en los descriptores especificados, en vez de cerrarlos inmediatamente.

`CLOSE_RANGE_UNSHARE`

: Deja de compartir los descriptores de archivo especificados con cualquier otro proceso antes de cerrarlos, evitando condiciones de carrera con otros hilos que comparten la tabla de descriptores.

## Valor de retorno

En caso de éxito, `close_range()` devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `flags` no es válido o `first` es mayor que `last`.

Lo siguiente puede ocurrir con `CLOSE_RANGE_UNSHARE` (cuando se construye la nueva tabla descriptor):

`EMFILE`

: El número de descriptores de archivos abiertos supera el límite especificado en `/proc/sys/fs/nr_open` (ver `proc(5)`). Este error puede ocurrir en situaciones en las que ese límite fue reducido antes de una llamada a `close_range()` donde se especifica el indicador `CLOSE_RANGE_UNSHARE`.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

## Estándares

Ninguno.

## Historia

FreeBSD. Linux 5.9, glibc 2.34.

## Notas

### Cierre todos los descriptores de archivos abiertos

Para evitar cerrar ciegamente los descriptores de archivos en la gama de posibles descriptores de archivos, esto se implementa a veces (en Linux) enumerando los descriptores de archivo abiertos en `/proc/self/fd/` y llamando a `close(2)` sobre cada uno. `close_range()` puede realizar esta operación sin necesitar `/proc` y en una sola llamada al sistema, lo cual aporta ventajas de rendimiento significativas.

### Cierre de descriptores de archivo antes de exec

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

pero puede ser más eficiente: si el intervalo que deja de compartirse se extiende más allá del máximo actual de descriptores asignados en la tabla del invocante (el caso habitual cuando `last` es `~0U`), el kernel proporciona al invocante una nueva tabla de descriptores no compartida hasta `first`, copiando el menor número posible de descriptores. Así se evitan por completo las llamadas posteriores a `close(2)`; la operación termina cuando la tabla deja de compartirse.

### Cierre de archivos al ejecutar `exec`

Esto es particularmente útil cuando varios pasos de preparación previos a `exec` pueden entrar en conflicto. Por ejemplo, configurar un perfil de `seccomp(2)` puede entrar en conflicto con una llamada a `close_range()`: si se cierran los descriptores antes de configurar el perfil, su configuración no puede utilizarlos ni controlar su cierre; si se cierran después, el perfil de seccomp no puede bloquear la llamada a `close_range()` ni los mecanismos alternativos de cierre. El uso de `CLOSE_RANGE_CLOEXEC` evita este conflicto: permite marcar los descriptores antes de configurar el perfil de `seccomp(2)`, y este puede controlar el acceso a `close_range()` sin afectar al proceso invocante.

## Ejemplos

El programa que se muestra a continuación abre los archivos nombrados en sus argumentos de línea de comandos, muestra la lista de archivos que ha abierto (recorriendo las entradas en `/proc/PID/fd`), utiliza `close_range()` para cerrar todos los descriptores de archivos mayores o iguales a 3, y luego una vez más muestra la lista de archivos abiertos del proceso. El siguiente ejemplo muestra el uso del programa:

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
