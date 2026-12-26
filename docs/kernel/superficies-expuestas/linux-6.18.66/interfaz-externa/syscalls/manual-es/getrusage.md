# getrusage(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getrusage.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-058.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getrusage.2`; SHA-256 `f048e3b368594258164311f94dbab1e3576c826486f435534f73dafd1198167b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getrusage` - consultar el consumo de recursos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/resource.h>
```

```
int getrusage(int who, struct rusage *usage);
```

## Descripción

`getrusage()` devuelve estadísticas sobre el consumo de recursos. El argumento `who` determina a quién corresponden las estadísticas.

`RUSAGE_SELF`

: Devuelve las estadísticas del proceso invocante. Se suma el consumo de recursos de todos los hilos del proceso.

`RUSAGE_CHILDREN`

: Devuelve las estadísticas de todos los procesos hijos del invocante que ya han terminado y cuyo estado de terminación ha recogido el invocante. También se incluye el consumo de los procesos nietos y de los descendientes de generaciones posteriores si, en cada generación intermedia, los procesos esperaron a sus respectivos hijos y recogieron su estado de terminación.

`RUSAGE_THREAD` (desde Linux 2.6.26)

: Devuelve las estadísticas del hilo invocante. Para que `<sys/resource.h>` defina esta constante, hay que definir la macro de prueba de características `_GNU_SOURCE` antes de incluir cualquier archivo de cabecera.

La llamada guarda las estadísticas en la estructura a la que apunta `usage`. Su definición es la siguiente.

```
struct rusage {

    struct timeval ru_utime; /* user CPU time used */

    struct timeval ru_stime; /* system CPU time used */

    long   ru_maxrss;        /* maximum resident set size */

    long   ru_ixrss;         /* integral shared memory size */

    long   ru_idrss;         /* integral unshared data size */

    long   ru_isrss;         /* integral unshared stack size */

    long   ru_minflt;        /* page reclaims (soft page faults) */

    long   ru_majflt;        /* page faults (hard page faults) */

    long   ru_nswap;         /* swaps */

    long   ru_inblock;       /* block input operations */

    long   ru_oublock;       /* block output operations */

    long   ru_msgsnd;        /* IPC messages sent */

    long   ru_msgrcv;        /* IPC messages received */

    long   ru_nsignals;      /* signals received */

    long   ru_nvcsw;         /* voluntary context switches */

    long   ru_nivcsw;        /* involuntary context switches */
};
```

El núcleo pone a cero los campos para los que no recopila estadísticas. Estos campos se conservan por compatibilidad con otros sistemas y para que Linux pueda admitirlos en el futuro. Los campos se interpretan del siguiente modo.

`ru_utime`

: Tiempo total de CPU consumido en modo de usuario, expresado en segundos y microsegundos mediante una estructura `timeval`.

`ru_stime`

: Tiempo total de CPU consumido en modo núcleo, expresado en segundos y microsegundos mediante una estructura `timeval`.

`ru_maxrss` (desde Linux 2.6.32)

: Tamaño máximo del conjunto residente, en KiB. Con `RUSAGE_CHILDREN` se devuelve el mayor de los máximos individuales de los procesos hijos. Este dato no mide el máximo de memoria residente del árbol de procesos en su conjunto.

`ru_ixrss` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_idrss` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_isrss` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_minflt`

: Número de fallos de página menores, resueltos sin operaciones de entrada o salida. En este caso se evita la entrada o salida al recuperar un marco de página de la lista de páginas pendientes de reasignación.

`ru_majflt`

: Número de fallos de página mayores, cuya resolución requirió operaciones de entrada o salida.

`ru_nswap` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_inblock` (desde Linux 2.6.22)

: Número de veces que el sistema de archivos tuvo que realizar una operación de entrada.

`ru_oublock` (desde Linux 2.6.22)

: Número de veces que el sistema de archivos tuvo que realizar una operación de salida.

`ru_msgsnd` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_msgrcv` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_nsignals` (sin estadísticas)

: Linux no utiliza actualmente este campo.

`ru_nvcsw` (desde Linux 2.6)

: Número de cambios de contexto voluntarios. Se producen cuando un proceso cede el procesador antes de agotar su turno de ejecución, normalmente para esperar a que un recurso esté disponible.

`ru_nivcsw` (desde Linux 2.6)

: Número de cambios de contexto involuntarios. Se producen cuando un proceso de mayor prioridad pasa a estar listo para ejecutarse o cuando el proceso en ejecución agota su turno.

## Valor de retorno

En caso de éxito, `getrusage()` devuelve `0`. En caso de error, devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EFAULT`

: `usage` apunta fuera del espacio de direcciones accesible.

`EINVAL`

: El valor de `who` no es válido.

## Atributos

Véase `attributes(7)` para la explicación de los términos de este apartado.

| Interfaz | Atributo | Valor |
| --- | --- | --- |
| `getrusage()` | Seguridad en programas multihilo | `MT-Safe` |

## Estándares

POSIX.1-2024.

POSIX.1 especifica `getrusage()`, pero solo define los campos `ru_utime` y `ru_stime`.

`RUSAGE_THREAD` es específico de Linux.

## Historia

4.3BSD, SVr4, SUSv1, POSIX.1-2001 XSI.

Antes de Linux 2.6.9, si se configuraba `SIGCHLD` con la disposición `SIG_IGN`, el consumo de recursos de los procesos hijos se incluía automáticamente en las estadísticas devueltas con `RUSAGE_CHILDREN`, pese a que POSIX.1-2001 lo prohíbe expresamente. Esta desviación del estándar se corrigió en Linux 2.6.9.

La definición de la estructura que figura al principio de esta página procede de 4.3BSD Reno.

Los sistemas antiguos ofrecían la función `vtimes()`, de finalidad similar a `getrusage()`. Por compatibilidad con programas anteriores, glibc también proporcionaba `vtimes()`. Las aplicaciones nuevas deben utilizar `getrusage()`.

> **Nota de la revisión.** El original dice «Linux 2.32» y «Linux 2.33» al describir la transición entre versiones de glibc. El [anuncio oficial de glibc 2.33](https://www.sourceware.org/pipermail/libc-alpha/2021-February/122207.html) confirma la retirada de `<sys/vtimes.h>` y de `vtimes()` para programas nuevos. La biblioteca mantuvo el símbolo por compatibilidad con binarios antiguos.

## Notas

Las estadísticas de consumo de recursos se conservan al ejecutar `execve(2)`.

## Véase también

`clock_gettime(2)`, `getrlimit(2)`, `times(2)`, `wait(2)`, `wait4(2)`, `clock(3)`, `proc_pid_stat(5)`, `proc_pid_io(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
