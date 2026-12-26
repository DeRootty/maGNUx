# setns(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setns.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-089](auditoria-semantica/cotejo-directo-089.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 2011, Eric W. Biederman <ebiederm@xmission.com>; Copyright 2011-2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-only](licencias/GPL-2.0-only.txt)

Fuente exacta: `man/man2/setns.2`; SHA-256 `34777281034954bfe461ed3a8a7197ac8252426a3bd497100765049bf4083ab5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setns` — reasociar un hilo con un espacio de nombres

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sched.h>
```

```
int setns(int fd, int nstype);
```

## Descripción

La llamada al sistema `setns()` permite al hilo invocante trasladarse a otros espacios de nombres. El argumento `fd` es uno de los siguientes:

- Un descriptor de archivo que hace referencia a uno de los enlaces mágicos de un directorio `/proc/pid/ns/` (o a un montaje de enlace, bind mount, de dicho enlace).
- Un descriptor de archivo PID (véase `pidfd_open(2)`).

El argumento `nstype` se interpreta de manera diferente en cada caso.

### fd hace referencia a un enlace /proc/pid/ns/

Si `fd` hace referencia a un enlace `/proc/pid/ns/`, `setns()` reasocia al hilo invocante con el espacio de nombres asociado a ese enlace, con sujeción a las restricciones que imponga el argumento `nstype`. En este uso, cada llamada a `setns()` modifica la pertenencia del invocante a un solo espacio de nombres.

El argumento `nstype` especifica el tipo de espacio de nombres con el que puede reasociarse el hilo invocante. Este argumento puede tener *uno* de los siguientes valores:

`0`

: Permite incorporarse a cualquier tipo de espacio de nombres.

`CLONE_NEWCGROUP` (desde Linux 4.6)

: `fd` debe hacer referencia a un espacio de nombres de cgroup.

`CLONE_NEWIPC` (desde Linux 3.0)

: `fd` debe hacer referencia a un espacio de nombres IPC.

`CLONE_NEWNET` (desde Linux 3.0)

: `fd` debe hacer referencia a un espacio de nombres de red.

`CLONE_NEWNS` (desde Linux 3.8)

: `fd` debe hacer referencia a un espacio de nombres de montaje.

`CLONE_NEWPID` (desde Linux 3.8)

: `fd` debe hacer referencia a un espacio de nombres PID descendiente.

`CLONE_NEWTIME` (desde Linux 5.8)

: `fd` debe hacer referencia a un espacio de nombres de tiempo.

`CLONE_NEWUSER` (desde Linux 3.8)

: `fd` debe hacer referencia a un espacio de nombres de usuario.

`CLONE_NEWUTS` (desde Linux 3.0)

: `fd` debe hacer referencia a un espacio de nombres UTS.

Especificar 0 para `nstype` es suficiente si el invocante sabe (o no le importa) a qué tipo de espacio de nombres hace referencia `fd`. Especificar un valor distinto de cero para `nstype` resulta útil si el invocante no sabe a qué tipo de espacio de nombres hace referencia `fd` y quiere asegurarse de que el espacio de nombres es de un tipo determinado. (El invocante podría no conocer el tipo de espacio de nombres al que hace referencia `fd` si otro proceso abrió el descriptor de archivo y, por ejemplo, se lo pasó mediante un socket de dominio UNIX).

### fd es un descriptor de archivo PID

Desde Linux 5.8, `fd` puede hacer referencia a un descriptor de archivo PID obtenido mediante `pidfd_open(2)` o `clone(2)`. En este uso, `setns()` traslada atómicamente al hilo invocante a uno o más de los mismos espacios de nombres que el hilo al que hace referencia `fd`.

El argumento `nstype` es una máscara de bits que se especifica combinando mediante OR *una o más* de las constantes de espacio de nombres `CLONE_NEW*` enumeradas más arriba. El invocante se traslada a cada uno de los espacios de nombres del hilo de destino que se especifican en `nstype`; su pertenencia a los demás espacios de nombres permanece inalterada.

Por ejemplo, el código siguiente trasladaría al invocante a los mismos espacios de nombres de usuario, red y UTS que PID 1234, pero dejaría inalterada su pertenencia a los demás espacios de nombres:

```
int fd = pidfd_open(1234, 0);
setns(fd, CLONE_NEWUSER | CLONE_NEWNET | CLONE_NEWUTS);
```

### Detalles de tipos específicos de espacios de nombres

Obsérvense los detalles y las restricciones siguientes al reasociarse con tipos específicos de espacios de nombres:

Espacios de nombres de usuario

: Un proceso que se reasocia con un espacio de nombres de usuario debe poseer la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario de destino. (Esto implica necesariamente que solo es posible incorporarse a un espacio de nombres de usuario descendiente). Cuando un proceso se incorpora con éxito a un espacio de nombres de usuario, obtiene todas las capacidades en dicho espacio de nombres, con independencia de sus identificadores de usuario y grupo.

: Un proceso multihilo no puede cambiar de espacio de nombres de usuario mediante `setns()`.

: No está permitido utilizar `setns()` para volver a entrar en el espacio de nombres de usuario actual del invocante. Esto impide que un invocante que haya renunciado a capacidades las recupere mediante una llamada a `setns()`.

: Por razones de seguridad, un proceso no puede incorporarse a un nuevo espacio de nombres de usuario si está compartiendo con otro proceso atributos relacionados con el sistema de archivos (los atributos cuyo uso compartido controla el indicador `CLONE_FS` de `clone(2)`).

: Para más detalles sobre los espacios de nombres de usuario, véase `user_namespaces(7)`.

Espacios de nombres de montaje

: Cambiar de espacio de nombres de montaje requiere que el invocante posea tanto la capacidad `CAP_SYS_CHROOT` como `CAP_SYS_ADMIN` en su propio espacio de nombres de usuario y, además, `CAP_SYS_ADMIN` en el espacio de nombres de usuario propietario del espacio de nombres de montaje de destino.

: Un proceso no puede incorporarse a un nuevo espacio de nombres de montaje si está compartiendo con otro proceso atributos relacionados con el sistema de archivos (los atributos cuyo uso compartido controla el indicador `CLONE_FS` de `clone(2)`).

: Véase `user_namespaces(7)` para más detalles sobre la interacción entre los espacios de nombres de usuario y los espacios de nombres de montaje.

Espacios de nombres PID

: Para reasociarse con un nuevo espacio de nombres PID, el invocante debe poseer la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario propietario del espacio de nombres PID de destino.

: La reasociación del espacio de nombres PID difiere en cierto modo de la de los otros tipos de espacios de nombres. Reasociar el hilo invocante con un espacio de nombres PID solo cambia el espacio de nombres PID en el que se situarán los procesos hijos que cree posteriormente el invocante; no cambia el espacio de nombres PID del propio invocante.

: Solo se permite reasociarse con un espacio de nombres PID si el espacio de nombres PID de destino es descendiente (hijo, nieto, etc.) del espacio de nombres PID actual del invocante, o es ese mismo espacio de nombres.

: Para más detalles sobre los espacios de nombres PID, véase `pid_namespaces(7)`.

Espacios de nombres de cgroup

: Para reasociarse con un nuevo espacio de nombres de cgroup, el invocante debe poseer la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario propietario del espacio de nombres de cgroup de destino.

: Utilizar `setns()` para cambiar el espacio de nombres de cgroup del invocante no cambia su pertenencia a los cgroups.

Espacios de nombres de tiempo

: Para reasociarse con un nuevo espacio de nombres de tiempo, el invocante debe poseer la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario propietario del espacio de nombres de destino.

: Un proceso multihilo no puede cambiar de espacio de nombres de tiempo mediante `setns()`.

Espacios de nombres de red, IPC y UTS

: Para reasociarse con un nuevo espacio de nombres de red, IPC, tiempo o UTS, el invocante debe poseer la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario propietario del espacio de nombres de destino.

## Valor de retorno

En caso de éxito, `setns()` devuelve 0. En caso de fallo se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivo válido.

`EINVAL`

: `fd` hace referencia a un espacio de nombres cuyo tipo no coincide con el especificado en `nstype`.

`EINVAL`

: Hay un problema al reasociar el hilo con el espacio de nombres especificado.

`EINVAL`

: El invocante intentó incorporarse a un espacio de nombres PID antecesor (padre, abuelo, etc.).

`EINVAL`

: El invocante intentó incorporarse al espacio de nombres de usuario del que ya es miembro.

`EINVAL`

: El invocante comparte el estado del sistema de archivos (`CLONE_FS`), en particular el directorio raíz, con otros procesos e intentó incorporarse a un nuevo espacio de nombres de usuario.

`EINVAL`

: El invocante es multihilo e intentó incorporarse a un nuevo espacio de nombres de usuario.

`EINVAL`

: `fd` es un descriptor de archivo PID y `nstype` no es válido (por ejemplo, es 0).

`ENOMEM`

: No se puede asignar memoria suficiente para cambiar el espacio de nombres especificado.

`EPERM`

: El hilo invocante no poseía la capacidad requerida para esta operación.

`ESRCH`

: `fd` es un descriptor de archivo PID, pero el proceso al que hace referencia ya no existe (es decir, ha terminado y su terminación ya se ha recogido mediante una operación de espera).

## Estándares

Linux.

## Versiones

Linux 3.0, glibc 2.14.

## Notas

Para más información sobre los enlaces mágicos `/proc/pid/ns/`, véase `namespaces(7)`.

No todos los atributos que se pueden compartir al crear un nuevo hilo mediante `clone(2)` se pueden cambiar mediante `setns()`.

## Ejemplos

El programa que se muestra a continuación recibe dos o más argumentos. El primer argumento especifica la ruta de un archivo de espacio de nombres de un directorio `/proc/pid/ns/` existente. Los demás argumentos especifican un comando y sus argumentos. El programa abre el archivo de espacio de nombres, se incorpora a ese espacio mediante `setns()` y ejecuta el comando especificado dentro de dicho espacio de nombres.

La siguiente sesión del intérprete de órdenes demuestra el uso de este programa (compilado como un binario denominado `ns_exec`) junto con el programa de ejemplo de `CLONE_NEWUTS` de la página de manual `clone(2)` (compilado como un binario denominado `newuts`).

Comenzamos ejecutando en segundo plano el programa de ejemplo de `clone(2)`. Dicho programa crea un proceso hijo en un espacio de nombres UTS separado. El hijo modifica el nombre del equipo (hostname) en su espacio de nombres y, a continuación, ambos procesos muestran los nombres de equipo de sus respectivos espacios de nombres UTS, de modo que podemos ver que son diferentes.

```
$ su;                   # Need privilege for namespace operations
Password:
# ./newuts bizarro &
[1] 3549
clone() returned 3550
uts.nodename in child:  bizarro
uts.nodename in parent: antero
# uname -n;             # Verify hostname in the shell
antero
```

A continuación ejecutamos el programa que se muestra más abajo, utilizándolo para ejecutar un intérprete de órdenes. Dentro de ese intérprete comprobamos que el nombre del equipo es el que estableció el proceso hijo creado por el primer programa:

```
# ./ns_exec /proc/3550/ns/uts /bin/bash;
# uname -n;             # Executed in shell started by ns_exec
bizarro
```

### Código fuente del programa

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int fd;

    if (argc < 3) {

        fprintf(stderr, "%s /proc/PID/ns/FILE cmd args...\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    /* Get file descriptor for namespace; the file descriptor is opened

       with O_CLOEXEC so as to ensure that it is not inherited by the

       program that is later executed.  */

    fd = open(argv[1], O_RDONLY | O_CLOEXEC);

    if (fd == -1)

        err(EXIT_FAILURE, "open");

    if (setns(fd, 0) == -1)       /* Join that namespace */

        err(EXIT_FAILURE, "setns");

    execvp(argv[2], &argv[2]);    /* Execute a command in namespace */

    err(EXIT_FAILURE, "execvp");
}
```

## Véase también

`nsenter(1)`, `clone(2)`, `fork(2)`, `unshare(2)`, `vfork(2)`, `namespaces(7)`, `unix(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
