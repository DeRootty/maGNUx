# setns(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setns.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2011, Eric W. Biederman <ebiederm@xmission.com>; Copyright 2011-2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-only](licencias/GPL-2.0-only.txt)

Fuente exacta: `man/man2/setns.2`; SHA-256 `34777281034954bfe461ed3a8a7197ac8252426a3bd497100765049bf4083ab5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setns` - reasociar hilo con un espacio de nombres

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sched.h>
```

```
int setns(int fd, int nstype);
```

## Descripción

La llamada al sistema `setns()` permite que el hilo invocante se mueva en diferentes espacios de nombres. El argumento `fd` es uno de los siguientes:

•

: un descriptor de archivos que se refiere a uno de los enlaces mágicos en un directorio `/proc/`pid`/ns/` (o un montaje de bind a tal enlace);

•

: a `PID` descriptor de archivos (ver `pidfd_open(2)`).

El argumento `nstype` se interpreta de manera diferente en cada caso.

### fd se refiere a un enlace `/proc/`pid`/ns/`

Si `fd` se refiere a un enlace `/proc/`pid`/ns/`, entonces `setns()` reasocia el hilo invocante con el espacio de nombres asociado con ese enlace, sujeto a cualquier limitación impuesta por el argumento `nstype`. En este uso, cada llamada a `setns()` cambia sólo una de las membresías del espacio de nombres del callador.

El argumento `nstype` especifica qué tipo de espacio de nombres puede reasociarse con el hilo invocante. Este argumento puede tener uno de los siguientes valores:

`0`

: Permitir que cualquier tipo de espacio de nombres se une.

`CLONE_NEWCGROUP` (desde Linux 4.6)

: `fd` debe referirse a un espacio de nombres de grupo.

`CLONE_NEWIPC` (desde Linux 3.0)

: `fd` debe referirse a un espacio de nombres `IPC`.

`CLONE_NEWNET` (desde Linux 3.0)

: `fd` debe referirse a un espacio de nombres de red.

`CLONE_NEWNS` (desde Linux 3.8)

: `fd` debe referirse a un espacio de nombres de montaje.

`CLONE_NEWPID` (desde Linux 3.8)

: `fd` debe referirse a un espacio de nombres descendente `PID`.

`CLONE_NEWTIME` (desde Linux 5.8)

: `fd` debe referirse a un espacio de nombres de tiempo.

`CLONE_NEWUSER` (desde Linux 3.8)

: `fd` debe referirse a un espacio de nombres de usuario.

`CLONE_NEWUTS` (desde Linux 3.0)

: `fd` debe referirse a un espacio de nombres `UTS`.

Especificar `nstype` como 0 basta si el callador sabe (o no le importa) a qué tipo de espacio de nombres se refiere `fd`. Especificar un valor no cero para `nstype` es útil si el callador no sabe a qué tipo de espacio de nombre se refiere `fd` y quiere asegurar que el espacio de nombres sea de un tipo particular. (El callador puede no saber el tipo del espacio de nombres a que se refiere `fd` si el descriptor de archivos fue abierto por otro proceso y, por ejemplo, pasó al callador a través de un dominio `UNIX` socket.)

### fd es un descriptor de archivos `PID`

Desde Linux 5.8, `fd` puede referirse a un descriptor de archivos `PID` obtenido de `pidfd_open(2)` o `clone(2)`. En este uso, `setns()` atomically mueve el hilo invocante en uno o más de los mismos espacios de nombres como el hilo referido por `fd`.

El argumento `nstype` es una máscara de bits especificada por ORing juntos una o más de las constantes `CLONE_NEW`* namespace enumeradas anteriormente. El caller se mueve en cada uno de los espacios de nombres de los hilos de destino que se especifican en `nstype`; los miembros del callador en los espacios de nombres restantes se quedan sin cambios.

Por ejemplo, el siguiente código trasladaría al callador al mismo usuario, red y `UTS` namespaces como `PID` 1234, pero dejaría sin cambios los otros miembros del espacio de nombres del callador:

```
int fd = pidfd_open(1234, 0);
setns(fd, CLONE_NEWUSER | CLONE_NEWNET | CLONE_NEWUTS);
```

### Detalles para tipos de espacio de nombres específicos

Observe los siguientes detalles y restricciones al reasociarse con tipos de espacio de nombres específicos:

Espacios de nombres de usuario

: Un proceso que se reasocia con un espacio de nombres de usuario debe tener la capacidad `CAP_SYS_ADMIN` en el espacio de nombres de usuario objetivo. (Esto implica necesariamente que sólo es posible unir un espacio de nombres de usuario descendente.) Al unir con éxito un espacio de nombres de usuario, se otorga un proceso todas las capacidades en ese espacio de nombres, independientemente de sus IDs de usuario y grupo.

: Un proceso multitelector puede no cambiar el espacio de nombres de usuario con `setns()`.

: No se permite utilizar `setns()` para reingresar el espacio de nombres de usuario actual del callador. Esto evita que un callador que haya dejado de recuperar las capacidades mediante una llamada a `setns()`.

: Por razones de seguridad, un proceso no puede unirse a un nuevo espacio de nombres de usuario si está compartiendo atributos relacionados con el sistema de archivos (los atributos cuyo compartir está controlado por la `clone(2)` `CLONE_FS` flag) con otro proceso.

: Para más detalles sobre los espacios de nombres de usuario, consulte `user_namespaces(7)`.

Espacios de nombre de montaje

: Cambiar el espacio de nombres de montaje requiere que el callador posea tanto las capacidades `CAP_SYS_CHROOT` como `CAP_SYS_ADMIN` en su propio espacio de nombres de usuario y `CAP_SYS_ADMIN` en el espacio de nombres de usuario que posee el espacio de nombres de montaje de destino.

: Un proceso no puede unirse a un nuevo espacio de nombres de montaje si está compartiendo atributos relacionados con el sistema de archivos (los atributos cuyo compartir está controlado por la `clone(2)` `CLONE_FS` flag) con otro proceso.

: Vea `user_namespaces(7)` para más detalles sobre la interacción de los espacios de nombres de usuario y los espacios de montaje.

`PID` namespaces

: Para reasociarse con un nuevo espacio de nombres `PID`, el callador debe tener la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario que posee el objetivo `PID` namespace.

: La reasociación del espacio de nombres `PID` tiene algo diferente de otros tipos de espacio de nombres. La reasociación del hilo invocante con un `PID` namespace cambia solamente el espacio `PID` que posteriormente creó procesos infantiles del callador será colocado en; no cambia el espacio de nombre `PID` del propio callador.

: La reasociación con un `PID` namespace se permite solamente si el objetivo `PID` namespace es un descendiente (hijo, nieto, etc.) de, o es el mismo que, el actual `PID` namespace del callador.

: Para más detalles sobre `PID` namespaces, consulte `pid_namespaces(7)`.

Espacios de nombres de grupos

: Para reasociarse con un nuevo espacio de nombres de grupo, el callador debe tener la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario que posee el espacio de nombres de grupo de destino.

: Utilizar `setns()` para cambiar el espacio de nombres de grupo de llamadas no cambia la membresía de los grupos de llamadas.

Espacios de nombre del tiempo

: Para reasociarse con un nuevo espacio de nombres de tiempo, el callador debe tener la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario que posee el espacio de nombres de destino.

: Un proceso multiteleada puede no cambiar el espacio de nombres de tiempo con `setns()`.

Red, `IPC`, y `UTS` namespaces

: Para reasociarse con una nueva red, `IPC`, tiempo, o `UTS` namespace, el callador debe tener la capacidad `CAP_SYS_ADMIN` tanto en su propio espacio de nombres de usuario como en el espacio de nombres de usuario que posee el espacio de destino.

## Valor de retorno

En caso de éxito, `setns()` regresa 0. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EINVAL`

: `fd` se refiere a un espacio de nombres cuyo tipo no coincide con el especificado en `nstype`.

`EINVAL`

: Hay un problema con la reasociación del hilo con el espacio de nombres especificado.

`EINVAL`

: El callador intentó unirse a un antepasado (padre, abuelo, etc.) `PID` espacio de nombres.

`EINVAL`

: El callador intentó unirse al espacio de nombres de usuario en el que ya es miembro.

`EINVAL`

: El caller comparte el sistema de archivos (`CLONE_FS`) estado (en particular, el directorio raíz) con otros procesos e intentó unirse a un nuevo espacio de nombres de usuario.

`EINVAL`

: El callador está multihilo e intentó unirse a un nuevo espacio de nombres de usuario.

`EINVAL`

: `fd` es un descriptor de archivos `PID` y `nstype` es inválido (por ejemplo, es 0).

`ENOMEM`

: No puede asignar suficiente memoria para cambiar el espacio de nombre especificado.

`EPERM`

: El hilo invocante no tenía la capacidad necesaria para esta operación.

`ESRCH`

: `fd` es un descriptor de archivos `PID` pero el proceso que se refiere ya no existe (es decir, ha terminado y ha sido esperado).

## Estándares

Linux.

## Versiones

Linux 3.0, glibc 2.14.

## Notas

Para más información sobre los enlaces mágicos `/proc/`pid`/ns/`, consulte `namespaces(7)`.

No todos los atributos que se pueden compartir cuando se crea un nuevo hilo usando `clone(2)` se puede cambiar usando `setns()`.

## Ejemplos

El programa de abajo toma dos o más argumentos. El primer argumento especifica el nombre de ruta de un archivo namespace en un directorio `/proc/`pid`/ns/`. Los argumentos restantes especifican un comando y sus argumentos. El programa abre el archivo namespace, se une a ese espacio de nombres utilizando `setns()`, y ejecuta el comando especificado dentro de ese espacio de nombres.

La siguiente sesión de shell demuestra el uso de este programa (compilado como un binario llamado `ns_exec`) en conjunto con el programa `CLONE_NEWUTS` ejemplo en la página `clone(2)` hombre (compliado como un binario llamado `newuts`).

Comenzamos ejecutando el programa de ejemplo en `clone(2)` en segundo plano. Ese programa crea un niño en un espacio de nombres `UTS` separado. El niño cambia el nombre de host en su espacio de nombres, y luego ambos procesos muestran los nombres de host en sus espacios de nombres `UTS`, para que podamos ver que son diferentes.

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

Luego ejecutamos el programa que se muestra a continuación, utilizando para ejecutar una concha. Dentro de esa concha, verificamos que el nombre de host es el que el niño creó por el primer programa:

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
