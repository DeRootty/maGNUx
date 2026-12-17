# unshare(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/unshare.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Janak Desai <janak@us.ibm.com>; Copyright 2006-2012, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/unshare.2`; SHA-256 `7521193342c844e3549779aad58045f31706775ca018672fff3ed763f6874781`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`unshare` - disociar partes del contexto de ejecución del proceso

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

`unshare()` permite un proceso (o hilo) para disociar partes de su contexto de ejecución que actualmente se están compartiendo con otros procesos (o hilos). Parte del contexto de ejecución, como el espacio de nombres de montaje, se comparte implícitamente cuando se crea un nuevo proceso utilizando `fork(2)` o `vfork(2)`, mientras que otras partes, como la memoria virtual, pueden compartirse mediante solicitud explícita al crear un proceso o un hilo utilizando `clone(2)`.

El uso principal de `unshare()` es permitir un proceso para controlar su contexto de ejecución compartido sin crear un nuevo proceso.

El argumento `flags` es una máscara de bits que especifica qué partes del contexto de ejecución deben ser inamovibles. Este argumento se especifica mediante ORing juntos cero o más de las siguientes constantes:

`CLONE_FILES`

: Invierte el efecto de el indicador `clone(2)` `CLONE_FILES`. Descompone la tabla descriptor de archivos, de modo que el proceso invocante ya no comparte su archivo descriptores con ningún otro proceso.

`CLONE_FS`

: Invierte el efecto de el indicador `clone(2)` `CLONE_FS`. Atributos de sistema de archivos Unshare, para que el proceso invocante ya no comparta su directorio raíz (`chroot(2)`), directorio actual (`chdir(2)`), o umask (`umask(2)`) atributos con cualquier otro proceso.

`CLONE_NEWCGROUP` (desde Linux 4.6)

: Este indicador tiene el mismo efecto que `CLONE_NEWCGROUP` de `clone(2)`: deja de compartir el espacio de nombres cgroup. Su uso requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_NEWIPC` (desde Linux 2.6.19)

: Esta indicador tiene el mismo efecto que el indicador `clone(2)` `CLONE_NEWIPC`. Descompone el espacio `IPC` namespace, de modo que el proceso invocante tenga una copia privada del espacio `IPC` que no se comparte con ningún otro proceso. La especificación de esta indicador implica automáticamente `CLONE_SYSVSEM` también. El uso de `CLONE_NEWIPC` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_NEWNET` (desde Linux 2.6.24)

: Esta indicador tiene el mismo efecto que el indicador `clone(2)` `CLONE_NEWNET`. Descompone el espacio de nombres de red, de modo que el proceso invocante se traslade a un nuevo espacio de nombres de red que no se comparte con ningún proceso ya existente. El uso de `CLONE_NEWNET` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_NEWNS`

: Esta indicador tiene el mismo efecto que el indicador `clone(2)` `CLONE_NEWNS`. Descompone el espacio de nombres de montaje, de modo que el proceso invocante tenga una copia privada de su espacio de nombres que no se comparte con ningún otro proceso. La especificación de esta indicador implica automáticamente `CLONE_FS` también. El uso de `CLONE_NEWNS` requiere la capacidad `CAP_SYS_ADMIN`. Para más información, consulte `mount_namespaces(7)`.

`CLONE_NEWPID` (desde Linux 3.8)

: Esta indicador tiene el mismo efecto que el `clone(2)` `CLONE_NEWPID` indicador. `PID` espacio de nombres, para que el proceso invocante tenga un nuevo `PID` namespace para sus hijos que no se comparte con ningún proceso ya existente. El proceso invocante no se mueve en el nuevo espacio de nombres. El primer niño creado por el proceso invocante tendrá el ID de proceso 1 y asumirá el papel de `init(1)` en el nuevo espacio de nombres. `CLONE_NEWPID` implica automáticamente `CLONE_THREAD` también. El uso de `CLONE_NEWPID` requiere la capacidad `CAP_SYS_ADMIN`. Para más información, consulte `pid_namespaces(7)`.

`CLONE_NEWTIME` (desde Linux 5.6)

: Descomponer el espacio de nombres de tiempo, de modo que el proceso de convocatoria tenga un nuevo espacio de nombres de tiempo para sus hijos que no se comparte con ningún proceso ya existente. El proceso invocante no se mueve en el nuevo espacio de nombres. El uso de `CLONE_NEWTIME` requiere la capacidad `CAP_SYS_ADMIN`. Para más información, consulte `time_namespaces(7)`.

`CLONE_NEWUSER` (desde Linux 3.8)

: Esta indicador tiene el mismo efecto que el indicador `clone(2)` `CLONE_NEWUSER`. Descompone el espacio de nombres de usuario, de modo que el proceso invocante se traslade a un nuevo espacio de nombres de usuario que no se comparte con ningún proceso ya existente. Como con el proceso de niño creado por `clone(2)` con el indicador `CLONE_NEWUSER`, el callador obtiene un conjunto completo de capacidades en el nuevo espacio de nombres.

: `CLONE_NEWUSER` requiere que el proceso invocante no se enganche; especificar `CLONE_NEWUSER` implica automáticamente `CLONE_THREAD`. Puesto que Linux 3.9, `CLONE_NEWUSER` también implica automáticamente `CLONE_FS`. `CLONE_NEWUSER` requiere que el ID de usuario y el ID de grupo del proceso invocante se mapee a ID de usuario y ID de grupo en el espacio de nombres de usuario del proceso invocante al momento de la llamada.

: Para más información sobre los espacios de nombres de usuario, consulte `user_namespaces(7)`.

`CLONE_NEWUTS` (desde Linux 2.6.19)

: Esta indicador tiene el mismo efecto que la `clone(2)` `CLONE_NEWUTS` flag. Descompone el `UTS` `IPC` namespace, de modo que el proceso invocante tenga una copia privada del espacio `UTS` que no se comparte con ningún otro proceso. El uso de `CLONE_NEWUTS` requiere la capacidad `CAP_SYS_ADMIN`.

`CLONE_SYSVSEM` (desde Linux 2.6.26)

: Esta indicador revierte el efecto de los valores `clone(2)` `CLONE_SYSVSEM` flag. Unshare System V semaphore adjustment (`semadj`) para que el proceso de convocatoria tenga una nueva lista vacía `semadj` que no se comparte con ningún otro proceso. Si este es el último proceso que tiene una referencia a la actual lista `semadj` del proceso, entonces los ajustes en esa lista se aplican a los semaphores correspondientes, como se describe en `semop(2)`.

Además, `CLONE_THREAD`, `CLONE_SIGHAND` y `CLONE_VM` pueden especificarse en `flags` si el invocante es monohilo (es decir, no comparte su espacio de direcciones con otro proceso o hilo). En este caso, esos indicadores no tienen efecto. (Nótese también que especificar `CLONE_THREAD` implica automáticamente `CLONE_VM`, y especificar `CLONE_VM` implica automáticamente `CLONE_SIGHAND`.) Si el proceso es multihilo, el uso de estos indicadores provoca un error.

Si `flags` se especifica como cero, entonces `unshare()` es un no-op; no se hacen cambios en el contexto de ejecución del proceso invocante.

## Valor de retorno

En caso de éxito, se devuelve cero. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Se especificó un bit inválido en `flags`.

`EINVAL`

: `CLONE_THREAD`, `CLONE_SIGHAND`, o `CLONE_VM` fue especificado en `flags`, y el callador es multitreaded.

`EINVAL`

: `CLONE_NEWIPC` se especificó en `flags`, pero el núcleo no fue configurado con las opciones `CONFIG_SYSVIPC` y `CONFIG_IPC_NS`.

`EINVAL`

: `CLONE_NEWNET` se especificó en `flags`, pero el núcleo no fue configurado con la opción `CONFIG_NET_NS`.

`EINVAL`

: `CLONE_NEWPID` se especificó en `flags`, pero el núcleo no fue configurado con la opción `CONFIG_PID_NS`.

`EINVAL`

: `CLONE_NEWUSER` se especificó en `flags`, pero el núcleo no fue configurado con la opción `CONFIG_USER_NS`.

`EINVAL`

: `CLONE_NEWUTS` se especificó en `flags`, pero el núcleo no fue configurado con la opción `CONFIG_UTS_NS`.

`EINVAL`

: `CLONE_NEWPID` fue especificado en `flags`, pero el proceso ha llamado previamente `unshare()` con el indicador `CLONE_NEWPID`.

`ENOMEM`

: No puede asignar suficiente memoria para copiar partes del contexto de llamada que necesitan ser inamovibles.

`ENOSPC` (desde Linux 3.7)

: `CLONE_NEWPID` se especificó en indicadores, pero el límite en la profundidad de anidación de `PID` espacios de nombres habría sido superado; véase `pid_namespaces(7)`.

`ENOSPC` (desde Linux 4.9; de antemano `EUSERS`)

: `CLONE_NEWUSER` se especificó en `flags`, y la llamada causaría que el límite en el número de espacios de nombres de usuario anidados se excediera. `user_namespaces(7)`.

: Desde Linux 3.11 a Linux 4.8, el error diagnosticado en este caso fue `EUSERS`.

`ENOSPC` (desde Linux 4.9)

: Uno de los valores en `flags` especifica la creación de un nuevo espacio de nombres de usuario, pero hacerlo habría causado que se excediera el límite definido por el archivo correspondiente en `/proc/sys/user`. Para más detalles, véase `namespaces(7)`.

`EPERM`

: El proceso de convocatoria no tenía los privilegios necesarios para esta operación.

`EPERM`

: `CLONE_NEWUSER` se especificó en `flags`, pero ya sea el ID de usuario eficaz o el ID de grupo efectivo del callador no tiene una asignación en el espacio de nombres de los padres (ver `user_namespaces(7)`).

`EPERM` (desde Linux 3.9)

: `CLONE_NEWUSER` fue especificado en `flags` y el callador está en un entorno chroot (es decir, el directorio raíz del callador no coincide con el directorio raíz del montura namespace en el que reside).

`EUSERS` (desde Linux 3.11 a Linux 4.8)

: `CLONE_NEWUSER` se especificó en `flags`, y el límite en el número de espacios de nombres de usuario anidados sería superado. Ver la discusión del error `ENOSPC` arriba.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Notas

No todos los atributos de proceso que se pueden compartir cuando se crea un nuevo proceso utilizando `clone(2)` se pueden sin compartir utilizando `unshare()`. En particular, como en kernel 3.8, `unshare()` no implementa indicadores que revierten los efectos de `CLONE_SIGHAND`, `CLONE_THREAD`, o `CLONE_VM`. Tal funcionalidad se puede añadir en el futuro, si es necesario.

Crear todo tipo de espacio de nombres, excepto los espacios de nombres de usuario, requiere la capacidad `CAP_SYS_ADMIN`. Sin embargo, ya que crear un espacio de nombres de usuario confiere automáticamente un conjunto completo de capacidades, creando tanto un espacio de nombres de usuario como cualquier otro tipo de espacio de nombres en la misma llamada `unshare()` no requiere la capacidad `CAP_SYS_ADMIN` en el espacio de nombres original.

## Ejemplos

El programa que aparece a continuación proporciona una sencilla implementación del comando `unshare(1)`, que descompone uno o más espacios de nombres y ejecuta el comando suministrado en sus argumentos de línea de comandos. Aquí hay un ejemplo del uso de este programa, ejecutando una concha en un nuevo espacio de nombres de montaje, y verificando que la concha original y la nueva concha están en espacios de montaje separados:

```
$ readlink /proc/$$/ns/mnt;
mnt:[4026531840]
$ sudo ./unshare -m /bin/bash;
# readlink /proc/$$/ns/mnt;
mnt:[4026532325]
```

La diferencia de salida de los dos comandos `readlink(1)` muestra que los dos shells están en diferentes espacios de montaje.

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

`Documentation/userspace-api/unshare.rst` en el árbol fuente del núcleo Linux
