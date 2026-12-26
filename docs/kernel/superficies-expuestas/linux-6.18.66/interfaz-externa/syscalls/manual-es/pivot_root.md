# pivot_root(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pivot_root.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-036.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pivot_root.2`; SHA-256 `d3b1291f2a23157a182c7683102a15cf140d0f41d90ddf5e6e2210b3f42c6a4c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.


## Nombre

`pivot_root` — cambiar el montaje raíz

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

**Nota:** glibc no proporciona un envoltorio para `pivot_root()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

`pivot_root()` cambia el montaje raíz en el espacio de nombres de montaje del proceso invocante. Más concretamente, mueve el montaje raíz al directorio `put_old` y convierte `new_root` en el nuevo montaje raíz. El proceso invocante debe tener la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario propietario del espacio de nombres de montaje del invocante.

`pivot_root()` cambia el directorio raíz y el directorio de trabajo actual de cada proceso o hilo del mismo espacio de nombres de montaje a `new_root` si apuntan al antiguo directorio raíz (véase también Notas). Por otra parte, `pivot_root()` no cambia el directorio de trabajo actual del invocante (salvo si está en el antiguo directorio raíz), por lo que debería ir seguido de una llamada a `chdir("/")`.

Se aplican las restricciones siguientes:

- `new_root` y `put_old` deben ser directorios.
- `new_root` y `put_old` no deben estar en el mismo montaje que la raíz actual.
- `put_old` debe estar en `new_root` o por debajo de él; es decir, añadir un número no negativo de sufijos `/..` al nombre de ruta apuntado por `put_old` debe dar como resultado el mismo directorio que `new_root`.
- `new_root` debe ser una ruta a un punto de montaje, pero no puede ser `"/"`. Una ruta que no sea ya un punto de montaje se puede convertir en uno realizando un montaje bind de la ruta sobre sí misma.
- El tipo de propagación del montaje padre de `new_root` y del montaje padre del directorio raíz actual no debe ser `MS_SHARED`; de manera similar, si `put_old` es un punto de montaje existente, su tipo de propagación tampoco debe ser `MS_SHARED`. Estas restricciones garantizan que `pivot_root()` nunca propague ningún cambio a otro espacio de nombres de montaje.
- El directorio raíz actual debe ser un punto de montaje.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`pivot_root()` puede fallar con cualquiera de los mismos errores que `stat(2)`. Además, puede fallar con los siguientes errores:

- `EBUSY`: `new_root` o `put_old` está en el montaje raíz actual. (Este error abarca el caso patológico en el que `new_root` es `"/"`).
- `EINVAL`: `new_root` no es un punto de montaje.
- `EINVAL`: `put_old` no está en `new_root` ni por debajo de él.
- `EINVAL`: el directorio raíz actual no es un punto de montaje (debido a un `chroot(2)` anterior).
- `EINVAL`: la raíz actual está en el montaje rootfs (ramfs inicial); véase Notas.
- `EINVAL`: el punto de montaje de `new_root` o el montaje padre de dicho punto de montaje tiene el tipo de propagación `MS_SHARED`.
- `EINVAL`: `put_old` es un punto de montaje y tiene el tipo de propagación `MS_SHARED`.
- `ENOTDIR`: `new_root` o `put_old` no es un directorio.
- `EPERM`: el proceso invocante no tiene la capacidad `CAP_SYS_ADMIN`.

## Estándares

Linux.

## Historia

Linux 2.3.41.

## Notas

`pivot_root(8)` proporciona una interfaz de línea de órdenes para esta llamada al sistema.

`pivot_root()` permite al invocante cambiar a un nuevo sistema de archivos raíz y, al mismo tiempo, colocar el montaje raíz antiguo en una ubicación bajo `new_root` desde la que posteriormente se puede desmontar. (El hecho de trasladar a la nueva raíz todos los procesos cuyo directorio raíz o directorio de trabajo actual está en el antiguo directorio raíz libera este último de usuarios, lo que facilita el desmontaje del antiguo montaje raíz).

Un uso de `pivot_root()` tiene lugar durante el arranque del sistema, cuando este monta un sistema de archivos raíz temporal (por ejemplo, un `initrd(4)`), monta después el sistema de archivos raíz real y, finalmente, convierte este último en el directorio raíz de todos los procesos e hilos pertinentes. Un uso moderno es preparar un sistema de archivos raíz durante la creación de un contenedor.

El hecho de que `pivot_root()` modifique los directorios raíz y de trabajo actuales de los procesos de la forma explicada en Descripción es necesario para evitar que los hilos del núcleo mantengan ocupado el antiguo montaje raíz mediante sus directorios raíz y de trabajo actuales, incluso si nunca acceden al sistema de archivos de ninguna manera.

No se puede aplicar `pivot_root()` a rootfs (ramfs inicial). El método recomendado en ese caso para cambiar el sistema de archivos raíz consiste en eliminar todo el contenido de rootfs, montar la nueva raíz sobre rootfs, conectar `stdin`/`stdout`/`stderr` al nuevo `/dev/console` y ejecutar el nuevo `init(1)` mediante exec. Existen programas auxiliares para este proceso; véase `switch_root(8)`.

### `pivot_root(".", ".")`

`new_root` y `put_old` pueden ser el mismo directorio. En particular, la secuencia siguiente permite efectuar una operación pivot-root sin tener que crear y eliminar un directorio temporal:

```
chdir(new_root);
pivot_root(".", ".");
umount2(".", MNT_DETACH);
```

Esta secuencia funciona porque la llamada a `pivot_root()` apila el antiguo punto de montaje raíz encima del nuevo punto de montaje raíz en `/`. En ese momento, el directorio raíz y el directorio de trabajo actual del proceso invocante hacen referencia al nuevo punto de montaje raíz (`new_root`). Durante la llamada posterior a `umount()`, la resolución de `"."` comienza en `new_root` y luego asciende por la lista de montajes apilados en `/`, con el resultado de que se desmonta el antiguo punto de montaje raíz.

### Notas históricas

Durante muchos años, esta página de manual contenía el texto siguiente:

> `pivot_root()` puede cambiar o no la raíz actual y el directorio de trabajo actual de cualesquiera procesos o hilos que utilicen el antiguo directorio raíz. El invocante de `pivot_root()` debe asegurarse de que los procesos cuyo directorio raíz o de trabajo actual esté en la antigua raíz funcionen correctamente en ambos casos. Una forma sencilla de garantizarlo consiste en cambiar su directorio raíz y su directorio de trabajo actual a `new_root` antes de invocar `pivot_root()`.

Este texto, escrito antes incluso de que se finalizara la implementación de la llamada al sistema en el núcleo, probablemente pretendía advertir a los usuarios de aquel momento de que la implementación podía cambiar antes de su publicación definitiva. Sin embargo, el comportamiento expuesto en Descripción se ha mantenido constante desde la primera implementación de esta llamada al sistema y no cambiará ahora.

## Ejemplos

El programa siguiente demuestra el uso de `pivot_root()` dentro de un espacio de nombres de montaje creado mediante `clone(2)`. Tras cambiar la raíz al directorio indicado en el primer argumento de la línea de órdenes del programa, el proceso hijo creado por `clone(2)` ejecuta el programa indicado en los argumentos restantes de la línea de órdenes.

Se demuestra el programa creando un directorio que servirá como nuevo sistema de archivos raíz y colocando en él una copia del ejecutable `busybox(1)` enlazado estáticamente.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
