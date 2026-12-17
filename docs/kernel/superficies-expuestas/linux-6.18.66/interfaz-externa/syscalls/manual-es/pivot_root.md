# pivot_root(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pivot_root.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pivot_root.2`; SHA-256 `d3b1291f2a23157a182c7683102a15cf140d0f41d90ddf5e6e2210b3f42c6a4c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pivot_root` - cambiar el montaje de la raíz

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_pivot_root, const char *new_root, const char *put_old);
```

`Note`: glibc no proporciona envoltura para `pivot_root()`, necesitando el uso de `syscall(2)`.

## Descripción

`pivot_root()` cambia el montaje raíz en el espacio de nombres del montaje del proceso invocante. Más precisamente, mueve el montaje raíz al directorio `put_old` y hace `new_root` el nuevo montaje raíz. El proceso invocante debe tener la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario que posee el espacio de nombres del callador.

`pivot_root()` cambia el directorio raíz y el directorio de trabajo actual de cada proceso o hilo en el mismo espacio de nombres de montaje a `new_root` si apuntan al antiguo directorio raíz. (Ver también `NOTES`.) Por otro lado, `pivot_root()` no cambia el directorio de trabajo actual del callador (a menos que esté en el antiguo directorio raíz), y por lo tanto debe ser seguido por una llamada `chdir("/")`.

Se aplican las siguientes restricciones:

•

: `new_root` y `put_old` deben ser directorios.

•

: `new_root` y `put_old` no deben estar en el mismo montaje que la raíz actual.

•

: `put_old` debe estar en o debajo `new_root`; es decir, añadir un número no negativo de sufijos "`/..`" al nombre de ruta apuntado por `put_old` debe producir el mismo directorio que `new_root`.

•

: `new_root` debe ser un camino a un punto de montaje, pero no puede ser `"/"`. Un camino que no es ya un punto de montaje se puede convertir en uno al atar el camino hacia sí mismo.

•

: El tipo de propagación del montaje padre de `new_root` y el montaje padre del directorio raíz actual no debe ser `MS_SHARED`; de forma similar, si `put_old` es un punto de montaje existente, su tipo de propagación no debe ser `MS_SHARED`. Estas restricciones aseguran que `pivot_root()` nunca propaga ningún cambio a otro espacio de nombres de montaje.

•

: El directorio raíz actual debe ser un punto de montaje.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`pivot_root()` puede fallar con cualquiera de los mismos errores que `stat(2)`. Además, puede fallar con los siguientes errores:

`EBUSY`

: `new_root` o `put_old` está en el montaje de raíz actual. (Este error cubre el caso patológico donde `new_root` es `"/"`.)

`EINVAL`

: `new_root` no es un punto de montaje.

`EINVAL`

: `put_old` no está en o debajo `new_root`.

`EINVAL`

: El directorio raíz actual no es un punto de montaje (por causa de un `chroot(2)` anterior).

`EINVAL`

: La raíz actual está en el montaje de rootfs (arripos iniciales); véase `NOTES`.

`EINVAL`

: O el punto de montaje en `new_root`, o el montaje de los padres de ese punto de montaje, tiene el tipo de propagación `MS_SHARED`.

`EINVAL`

: `put_old` es un punto de montaje y tiene el tipo de propagación `MS_SHARED`.

`ENOTDIR`

: `new_root` o `put_old` no es un directorio.

`EPERM`

: El proceso invocante no tiene la capacidad `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 2.3.41.

## Notas

Una interfaz de línea de comandos para esta llamada al sistema es proporcionada por `pivot_root(8)`.

`pivot_root()` permite que el callador cambie a un nuevo sistema de ficheros raíz, al mismo tiempo colocando el antiguo montura raíz en una ubicación bajo `new_root` desde donde posteriormente puede ser desmontado. (El hecho de que mueve todos los procesos que tienen un directorio raíz o un directorio de trabajo actual en el antiguo directorio raíz a la nueva raíz libera el antiguo directorio raíz de los usuarios, permitiendo que el antiguo montaje raíz sea desmontado más fácilmente.)

Un uso de `pivot_root()` es durante la puesta en marcha del sistema, cuando el sistema monta un sistema de ficheros de raíz temporal (por ejemplo, un `initrd(4)`), luego monta el sistema de archivos raíz real, y finalmente convierte a este último en el directorio raíz de todos los procesos e hilos pertinentes. Un uso moderno es configurar un sistema de archivos raíz durante la creación de un contenedor.

El hecho de que `pivot_root()` modifique la raíz del proceso y los directorios de trabajo actuales de la manera indicada en `DESCRIPTION` es necesario para evitar que los hilos del núcleo mantengan el antiguo montaje de raíz ocupado con sus directorios de trabajo raíz y actual, incluso si nunca acceden al sistema de archivos de ninguna manera.

Los rootfs (arripos iniciales) no pueden ser `pivot_root()`ed. El método recomendado para cambiar el sistema de archivos raíz en este caso es eliminar todo en rootfs, rootfs sobremontes con la nueva raíz, adjuntar `stdin`/`stdout`/`stderr` al nuevo `/dev/console`, y exec los nuevos `init(1)`. Programas de ayuda para este proceso existen; ver `switch_root(8)`.

### `pivot_root`(".", ".")

`new_root` y `put_old` pueden ser el mismo directorio. En particular, la siguiente secuencia permite una operación de pivote-root sin necesidad de crear y eliminar un directorio temporal:

```
chdir(new_root);
pivot_root(".", ".");
umount2(".", MNT_DETACH);
```

Esta secuencia tiene éxito porque la llamada `pivot_root()` apila el antiguo punto de montaje raíz en la parte superior del nuevo punto de montaje raíz a `/`. En ese punto, el directorio raíz del proceso invocante y el directorio de trabajo actual se refieren al nuevo punto de montaje raíz (`new_root`). Durante la llamada posterior `umount()`, la resolución de `"."` comienza con `new_root` y luego se mueve la lista de montaje apilado a `/`, con el resultado un

### Notas históricas

Durante muchos años, esta página manual llevaba el siguiente texto:

`pivot_root()` puede o no cambiar la raíz actual y el directorio de trabajo actual de cualquier proceso o hilo que use el antiguo directorio raíz. El callador de `pivot_root()` debe asegurarse de que los procesos con directorio de trabajo raíz o actual en la antigua raíz funcionen correctamente en cualquier caso. Una manera fácil de asegurar que esto es cambiar su directorio de trabajo raíz y actual a `new_root` antes de invocar `pivot_root()`.

Este texto, escrito antes de que la implementación de llamadas al sistema se haya finalizado incluso en el núcleo, probablemente fue destinado a advertir a los usuarios en ese momento que la implementación podría cambiar antes de la liberación final. Sin embargo, el comportamiento declarado en `DESCRIPTION` ha seguido siendo consistente desde que esta llamada al sistema fue implementada y no cambiará ahora.

## Ejemplos

El programa que aparece a continuación demuestra el uso de `pivot_root()` dentro de un espacio de nombres de montaje creado utilizando `clone(2)`. Después de pivotar al directorio raíz nombrado en el primer argumento de línea de comandos del programa, el niño creado por `clone(2)` ejecuta el programa nombrado en los argumentos restantes de línea de comandos.

Demostramos el programa creando un directorio que servirá como el nuevo sistema de archivos raíz y colocando una copia del (estáticamente vinculado) `busybox(1)` ejecutable en ese directorio.

```
$ mkdir /tmp/rootfs;
$ ls -id /tmp/rootfs;    # Show inode number of new root directory
319459 /tmp/rootfs
$ cp $(which busybox) /tmp/rootfs;
$ PS1='bbsh$ ' sudo ./pivot_root_demo /tmp/rootfs /busybox sh;
bbsh$ PATH=/;
bbsh$ busybox ln busybox ln;
bbsh$ ln busybox echo;
bbsh$ ln busybox ls;
bbsh$ ls;
busybox  echo     ln       ls
bbsh$ ls -id /;          # Compare with inode number above
319459 /
bbsh$ echo 'hello world';
hello world
```

### Código fuente del programa

```
/* pivot_root_demo.c */
#define _GNU_SOURCE
#include <err.h>
#include <limits.h>
#include <sched.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/mount.h>
#include <sys/stat.h>
#include <sys/syscall.h>
#include <sys/wait.h>
#include <unistd.h>
static int
pivot_root(const char *new_root, const char *put_old)
{

    return syscall(SYS_pivot_root, new_root, put_old);
}
#define STACK_SIZE (1024 * 1024)
static int              /* Startup function for cloned child */
child(void *arg)
{

    char        path[PATH_MAX];

    char        **args = arg;

    char        *new_root = args[0];

    const char  *put_old = "/oldrootfs";

    /* Ensure that 'new_root' and its parent mount don't have

       shared propagation (which would cause pivot_root() to

       return an error), and prevent propagation of mount

       events to the initial mount namespace.  */

    if (mount(NULL, "/", NULL, MS_REC | MS_PRIVATE, NULL) == -1)

        err(EXIT_FAILURE, "mount-MS_PRIVATE");

    /* Ensure that 'new_root' is a mount point.  */

    if (mount(new_root, new_root, NULL, MS_BIND, NULL) == -1)

        err(EXIT_FAILURE, "mount-MS_BIND");

    /* Create directory to which old root will be pivoted.  */

    snprintf(path, sizeof(path), "%s/%s", new_root, put_old);

    if (mkdir(path, 0777) == -1)

        err(EXIT_FAILURE, "mkdir");

    /* And pivot the root filesystem.  */

    if (pivot_root(new_root, path) == -1)

        err(EXIT_FAILURE, "pivot_root");

    /* Switch the current working directory to "/".  */

    if (chdir("/") == -1)

        err(EXIT_FAILURE, "chdir");

    /* Unmount old root and remove mount point.  */

    if (umount2(put_old, MNT_DETACH) == -1)

        perror("umount2");

    if (rmdir(put_old) == -1)

        perror("rmdir");

    /* Execute the command specified in argv[1]...  */

    execv(args[1], &args[1]);

    err(EXIT_FAILURE, "execv");
}
int
main(int argc, char *argv[])
{

    char *stack;

    /* Create a child process in a new mount namespace.  */

    stack = mmap(NULL, STACK_SIZE, PROT_READ | PROT_WRITE,

                 MAP_PRIVATE | MAP_ANONYMOUS | MAP_STACK, -1, 0);

    if (stack == MAP_FAILED)

        err(EXIT_FAILURE, "mmap");

    if (clone(child, stack + STACK_SIZE,

              CLONE_NEWNS | SIGCHLD, &argv[1]) == -1)

        err(EXIT_FAILURE, "clone");

    /* Parent falls through to here; wait for child.  */

    if (wait(NULL) == -1)

        err(EXIT_FAILURE, "wait");

    exit(EXIT_SUCCESS);
}
```

## Véase también

`chdir(2)`, `chroot(2)`, `mount(2)`, `stat(2)`, `initrd(4)`, `mount_namespaces(7)`, `pivot_root(8)`, `switch_root(8)`
