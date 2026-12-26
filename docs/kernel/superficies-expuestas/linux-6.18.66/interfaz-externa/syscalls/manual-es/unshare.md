# unshare(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/unshare.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-104). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-104.md).

Autoría: Copyright 2006, Janak Desai <janak@us.ibm.com>; Copyright 2006-2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/unshare.2`; SHA-256 `7521193342c844e3549779aad58045f31706775ca018672fff3ed763f6874781`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`unshare` — disociar partes del contexto de ejecución del proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <sched.h>
```

```
int unshare(int flags);
```

## Descripción

`unshare()` permite a un proceso (o hilo) disociar partes de su contexto de ejecución que en ese momento comparte con otros procesos (o hilos). Parte del contexto de ejecución, como el espacio de nombres de montaje, se comparte implícitamente al crear un nuevo proceso mediante `fork(2)` o `vfork(2)`, mientras que otras partes, como la memoria virtual, pueden compartirse mediante una solicitud explícita al crear un proceso o hilo mediante `clone(2)`.

El uso principal de `unshare()` es permitir que un proceso controle su contexto de ejecución compartido sin crear un nuevo proceso.

El argumento `flags` es una máscara de bits que especifica qué partes del contexto de ejecución deben dejar de compartirse. Este argumento se especifica combinando mediante OR bit a bit cero o más de las siguientes constantes:

`CLONE_FILES`

: Invierte el efecto del indicador `CLONE_FILES` de `clone(2)`. Deja de compartir la tabla de descriptores de archivo, de modo que el proceso llamante deja de compartir sus descriptores de archivo con cualquier otro proceso.

`CLONE_FS`

: Invierte el efecto del indicador `CLONE_FS` de `clone(2)`. Deja de compartir los atributos del sistema de archivos, de modo que el proceso llamante deja de compartir con cualquier otro proceso los atributos de directorio raíz (`chroot(2)`), directorio actual (`chdir(2)`) o máscara de modo de creación `umask` (`umask(2)`).

`CLONE_NEWCGROUP` (desde Linux 4.6)

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWCGROUP` de `clone(2)`. Deja de compartir el espacio de nombres de cgroup. El uso de `CLONE_NEWCGROUP` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_NEWIPC` (desde Linux 2.6.19)

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWIPC` de `clone(2)`. Deja de compartir el espacio de nombres IPC, de modo que el proceso llamante tiene una copia privada del espacio de nombres IPC que no comparte con ningún otro proceso. Especificar este indicador implica también automáticamente `CLONE_SYSVSEM`. El uso de `CLONE_NEWIPC` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_NEWNET` (desde Linux 2.6.24)

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWNET` de `clone(2)`. Deja de compartir el espacio de nombres de red, de modo que el proceso llamante se traslada a un nuevo espacio de nombres de red que no comparte con ningún proceso previamente existente. El uso de `CLONE_NEWNET` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_NEWNS`

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWNS` de `clone(2)`. Deja de compartir el espacio de nombres de montaje, de modo que el proceso llamante tiene una copia privada de su espacio de nombres que no comparte con ningún otro proceso. Especificar este indicador implica también automáticamente `CLONE_FS`. El uso de `CLONE_NEWNS` requiere la capacidad `CAP_SYS_ADMIN`. Para más información, véase `mount_namespaces(7)`.

`CLONE_NEWPID` (desde Linux 3.8)

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWPID` de `clone(2)`. Deja de compartir el espacio de nombres de PID, de modo que el proceso llamante dispone de un nuevo espacio de nombres de PID para sus hijos que no comparte con ningún proceso previamente existente. El proceso llamante **no** se traslada al nuevo espacio de nombres. El primer hijo creado por el proceso llamante tendrá el identificador de proceso 1 y asumirá la función de `init(1)` en el nuevo espacio de nombres. `CLONE_NEWPID` implica también automáticamente `CLONE_THREAD`. El uso de `CLONE_NEWPID` requiere la capacidad `CAP_SYS_ADMIN`. Para más información, véase `pid_namespaces(7)`.

`CLONE_NEWTIME` (desde Linux 5.6)

: Deja de compartir el espacio de nombres de tiempo, de modo que el proceso llamante dispone de un nuevo espacio de nombres de tiempo para sus hijos que no comparte con ningún proceso previamente existente. El proceso llamante **no** se traslada al nuevo espacio de nombres. El uso de `CLONE_NEWTIME` requiere la capacidad `CAP_SYS_ADMIN`. Para más información, véase `time_namespaces(7)`.

`CLONE_NEWUSER` (desde Linux 3.8)

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWUSER` de `clone(2)`. Deja de compartir el espacio de nombres de usuario, de modo que el proceso llamante se traslada a un nuevo espacio de nombres de usuario que no comparte con ningún proceso previamente existente. Al igual que el proceso hijo creado mediante `clone(2)` con el indicador `CLONE_NEWUSER`, el llamante obtiene un conjunto completo de capacidades en el nuevo espacio de nombres.

: `CLONE_NEWUSER` requiere que el proceso llamante no sea multihilo; especificar `CLONE_NEWUSER` implica automáticamente `CLONE_THREAD`. Desde Linux 3.9, `CLONE_NEWUSER` también implica automáticamente `CLONE_FS`. `CLONE_NEWUSER` requiere que los identificadores de usuario y grupo del proceso llamante estén asignados a identificadores de usuario y grupo en el espacio de nombres de usuario del proceso llamante en el momento de la llamada.

: Para más información sobre los espacios de nombres de usuario, véase `user_namespaces(7)`.

`CLONE_NEWUTS` (desde Linux 2.6.19)

: Este indicador tiene el mismo efecto que el indicador `CLONE_NEWUTS` de `clone(2)`. Deja de compartir el espacio de nombres IPC de UTS, de modo que el proceso llamante tiene una copia privada del espacio de nombres UTS que no comparte con ningún otro proceso. El uso de `CLONE_NEWUTS` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_SYSVSEM` (desde Linux 2.6.26)

: Este indicador invierte el efecto del indicador `CLONE_SYSVSEM` de `clone(2)`. Deja de compartir los valores de ajuste de semáforos System V (`semadj`), de modo que el proceso llamante tiene una nueva lista `semadj` vacía que no comparte con ningún otro proceso. Si este es el último proceso que tiene una referencia a la lista `semadj` actual del proceso, los ajustes de esa lista se aplican a los semáforos correspondientes, como se describe en `semop(2)`.

Además, pueden especificarse `CLONE_THREAD`, `CLONE_SIGHAND` y `CLONE_VM` en `flags` si el llamante tiene un solo hilo (es decir, no comparte su espacio de direcciones con otro proceso o hilo). En este caso, estos indicadores no tienen efecto. (Nótese también que especificar `CLONE_THREAD` implica automáticamente `CLONE_VM`, y especificar `CLONE_VM` implica automáticamente `CLONE_SIGHAND`). Si el proceso es multihilo, el uso de estos indicadores provoca un error.

Si se especifica cero en `flags`, `unshare()` es una operación sin efecto; no se modifica el contexto de ejecución del proceso llamante.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de fallo se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: Se especificó un bit no válido en `flags`.

`EINVAL`

: Se especificó `CLONE_THREAD`, `CLONE_SIGHAND` o `CLONE_VM` en `flags`, y el llamante es multihilo.

`EINVAL`

: Se especificó `CLONE_NEWIPC` en `flags`, pero el núcleo no se configuró con las opciones `CONFIG_SYSVIPC` y `CONFIG_IPC_NS`.

`EINVAL`

: Se especificó `CLONE_NEWNET` en `flags`, pero el núcleo no se configuró con la opción `CONFIG_NET_NS`.

`EINVAL`

: Se especificó `CLONE_NEWPID` en `flags`, pero el núcleo no se configuró con la opción `CONFIG_PID_NS`.

`EINVAL`

: Se especificó `CLONE_NEWUSER` en `flags`, pero el núcleo no se configuró con la opción `CONFIG_USER_NS`.

`EINVAL`

: Se especificó `CLONE_NEWUTS` en `flags`, pero el núcleo no se configuró con la opción `CONFIG_UTS_NS`.

`EINVAL`

: Se especificó `CLONE_NEWPID` en `flags`, pero el proceso ya había llamado anteriormente a `unshare()` con el indicador `CLONE_NEWPID`.

`ENOMEM`

: No se puede asignar memoria suficiente para copiar las partes del contexto del llamante que deben dejar de compartirse.

`ENOSPC` (desde Linux 3.7)

: Se especificó `CLONE_NEWPID` en `flags`, pero se habría superado el límite de profundidad de anidamiento de los espacios de nombres de PID; véase `pid_namespaces(7)`.

`ENOSPC` (desde Linux 4.9; anteriormente `EUSERS`)

: Se especificó `CLONE_NEWUSER` en `flags`, y la llamada provocaría que se superase el límite del número de espacios de nombres de usuario anidados. Véase `user_namespaces(7)`.

: Desde Linux 3.11 hasta Linux 4.8, el error indicado en este caso era `EUSERS`.

`ENOSPC` (desde Linux 4.9)

: Uno de los valores en `flags` especificaba la creación de un nuevo espacio de nombres de usuario, pero hacerlo habría provocado que se superase el límite definido por el archivo correspondiente en `/proc/sys/user`. Para más detalles, véase `namespaces(7)`.

`EPERM`

: El proceso llamante no tenía los privilegios necesarios para esta operación.

`EPERM`

: Se especificó `CLONE_NEWUSER` en `flags`, pero el identificador de usuario efectivo o el identificador de grupo efectivo del llamante carece de una asignación en el espacio de nombres padre (véase `user_namespaces(7)`).

`EPERM` (desde Linux 3.9)

: Se especificó `CLONE_NEWUSER` en `flags` y el llamante está en un entorno chroot (es decir, el directorio raíz del llamante no coincide con el directorio raíz del espacio de nombres de montaje en el que reside).

`EUSERS` (desde Linux 3.11 hasta Linux 4.8)

: Se especificó `CLONE_NEWUSER` en `flags` y se superaría el límite del número de espacios de nombres de usuario anidados. Véase anteriormente la explicación del error `ENOSPC`.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Notas

No todos los atributos de proceso que pueden compartirse al crear un nuevo proceso mediante `clone(2)` pueden dejar de compartirse mediante `unshare()`. En particular, a la altura de la versión 3.8 del núcleo, `unshare()` no implementa indicadores que inviertan los efectos de `CLONE_SIGHAND`, `CLONE_THREAD` o `CLONE_VM`. Dicha funcionalidad podría añadirse en el futuro, si fuera necesario.

La creación de espacios de nombres de cualquier clase, excepto los espacios de nombres de usuario, requiere la capacidad `CAP_SYS_ADMIN`. Sin embargo, dado que crear un espacio de nombres de usuario confiere automáticamente un conjunto completo de capacidades, crear tanto un espacio de nombres de usuario como cualquier otro tipo de espacio de nombres en la misma llamada a `unshare()` no requiere la capacidad `CAP_SYS_ADMIN` en el espacio de nombres original.

## Ejemplos

El programa siguiente proporciona una implementación sencilla de la orden `unshare(1)`, que deja de compartir uno o más espacios de nombres y ejecuta la orden proporcionada mediante sus argumentos de línea de órdenes. A continuación se muestra un ejemplo de uso del programa, ejecutando un intérprete de órdenes en un nuevo espacio de nombres de montaje y verificando que el intérprete original y el nuevo están en espacios de nombres de montaje separados:

```
$ readlink /proc/$$/ns/mnt;
mnt:[4026531840]
$ sudo ./unshare -m /bin/bash;
# readlink /proc/$$/ns/mnt;
mnt:[4026532325]
```

Los distintos resultados de las dos órdenes `readlink(1)` muestran que los dos intérpretes de órdenes están en espacios de nombres de montaje distintos.

### Código fuente del programa

```
/* unshare.c

   A simple implementation of the unshare(1) command: unshare

   namespaces and execute a command.
*/
#define _GNU_SOURCE
#include <err.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
static void
usage(char *pname)
{

    fprintf(stderr, "Usage: %s [options] program [arg...]\n", pname);

    fprintf(stderr, "Options can be:\n");

    fprintf(stderr, "    -C   unshare cgroup namespace\n");

    fprintf(stderr, "    -i   unshare IPC namespace\n");

    fprintf(stderr, "    -m   unshare mount namespace\n");

    fprintf(stderr, "    -n   unshare network namespace\n");

    fprintf(stderr, "    -p   unshare PID namespace\n");

    fprintf(stderr, "    -t   unshare time namespace\n");

    fprintf(stderr, "    -u   unshare UTS namespace\n");

    fprintf(stderr, "    -U   unshare user namespace\n");

    exit(EXIT_FAILURE);
}
int
main(int argc, char *argv[])
{

    int flags, opt;

    flags = 0;

    while ((opt = getopt(argc, argv, "CimnptuU")) != -1) {

        switch (opt) {

        case 'C': flags |= CLONE_NEWCGROUP;     break;

        case 'i': flags |= CLONE_NEWIPC;        break;

        case 'm': flags |= CLONE_NEWNS;         break;

        case 'n': flags |= CLONE_NEWNET;        break;

        case 'p': flags |= CLONE_NEWPID;        break;

        case 't': flags |= CLONE_NEWTIME;       break;

        case 'u': flags |= CLONE_NEWUTS;        break;

        case 'U': flags |= CLONE_NEWUSER;       break;

        default:  usage(argv[0]);

        }

    }

    if (optind >= argc)

        usage(argv[0]);

    if (unshare(flags) == -1)

        err(EXIT_FAILURE, "unshare");

    execvp(argv[optind], &argv[optind]);

    err(EXIT_FAILURE, "execvp");
}
```

## Véase también

`unshare(1)`, `clone(2)`, `fork(2)`, `kcmp(2)`, `setns(2)`, `vfork(2)`, `namespaces(7)`

`Documentation/userspace-api/unshare.rst` en el árbol de fuentes del núcleo Linux

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
