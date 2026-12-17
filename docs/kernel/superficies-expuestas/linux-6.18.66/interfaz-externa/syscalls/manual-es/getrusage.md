# getrusage(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getrusage.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getrusage.2`; SHA-256 `f048e3b368594258164311f94dbab1e3576c826486f435534f73dafd1198167b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getrusage` - obtener el uso de recursos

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

`getrusage()` devuelve las medidas de uso de recursos para `who`, que pueden ser una de las siguientes:

`RUSAGE_SELF`

: Estadísticas de uso de recursos de retorno para el proceso de convocatoria, que es la suma de recursos utilizados por todos los hilos en el proceso.

`RUSAGE_CHILDREN`

: Las estadísticas de uso de los recursos de retorno para todos los niños del proceso de convocatoria que han terminado y han sido esperadas. Estas estadísticas incluirán los recursos utilizados por los nietos, y los descendientes eliminados, si todos los descendientes que intervienen esperaron a sus hijos terminados.

`RUSAGE_THREAD` (desde Linux 2.6.26)

: Las estadísticas de uso de recursos de retorno para el hilo invocante. La macro de prueba `_GNU_SOURCE` debe definirse (antes de incluir cualquier archivo de cabecera) para obtener la definición de esta constante desde `<sys/resource.h>`.

Los usos de recursos se devuelven en la estructura señalada por `usage`, que tiene el siguiente formulario:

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

No todos los campos se completan; los campos no mantenidos se fijan a cero por el núcleo. (Los campos no mantenidos se proporcionan para la compatibilidad con otros sistemas, y porque pueden un día ser compatibles en Linux.) Los campos se interpretan como sigue:

`ru_utime`

: Esta es la cantidad total de tiempo gastado ejecutando en modo de usuario, expresado en una estructura `timeval` (segundos más microsegundos).

`ru_stime`

: Esta es la cantidad total de tiempo gastado ejecutando en modo kernel, expresado en una estructura `timeval` (segundos más microsegundos).

`ru_maxrss` (desde Linux 2.6.32)

: Este es el tamaño máximo de conjunto residente utilizado (en KiB). Para `RUSAGE_CHILDREN`, este es el tamaño de conjunto residente del niño más grande, no el tamaño máximo de conjunto de la árbol de proceso.

`ru_ixrss` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_idrss` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_isrss` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_minflt`

: El número de fallas de página que se prestan sin ninguna actividad de I/O; aquí, la actividad I/O se evita por “reclamar” un marco de página de la lista de páginas que esperan reasignación.

`ru_majflt`

: El número de fallas de página que se han atendido que requieren actividad I/O.

`ru_nswap` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_inblock` (desde Linux 2.6.22)

: El número de veces que el sistema de archivos tuvo que realizar la entrada.

`ru_oublock` (desde Linux 2.6.22)

: El número de veces que el sistema de archivos tuvo que realizar la salida.

`ru_msgsnd` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_msgrcv` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_nsignals` (no mantenido)

: Este campo no se utiliza actualmente en Linux.

`ru_nvcsw` (desde Linux 2.6)

: El número de veces que un interruptor de contexto resultó debido a un proceso que renuncia voluntariamente al procesador antes de que se completó su rebanada de tiempo (generalmente para esperar disponibilidad de un recurso).

`ru_nivcsw` (desde Linux 2.6)

: El número de veces que un interruptor de contexto dio lugar a que un proceso de prioridad más alto se volviera ejecutable o porque el proceso actual excedía su rebanada de tiempo.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `usage` puntos fuera del espacio de dirección accesible.

`EINVAL`

: `who` es inválido.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| () | Seguridad de los panes | MT-Safe |

## Estándares

`POSIX.1`-2024.

`POSIX.1` especifica `getrusage()`, pero especifica sólo los campos `ru_utime` y `ru_stime`.

`RUSAGE_THREAD` es Linux-specifico.

## Historia

4.3BSD, SVr4, SUSv1, `POSIX.1`-2001 `XSI`.

Antes de Linux 2.6.9, si la disposición de `SIGCHLD` se establece a `SIG_IGN`, los usos de recursos de los procesos infantiles se incluyen automáticamente en el valor de retorno por `RUSAGE_CHILDREN`, aunque `POSIX.1`-2001 prohíbe explícitamente esto. Esta no conformidad se rectifica en Linux 2.6.9 y más tarde.

La definición de estructura que se muestra al inicio de esta página fue tomada de 4.3BSD Reno.

Los sistemas antiguos proporcionaron una función `vtimes()` con un propósito similar a `getrusage()`. Para compatibilidad atrasada, glibc (hasta Linux 2.32) también proporciona `vtimes()`. Todas las nuevas aplicaciones deben ser escritas usando `getrusage()`. (Ya que Linux 2.33, glibc ya no proporciona una aplicación `vtimes()`.)

## Notas

Las métricas de uso de recursos se conservan a través de un `execve(2)`.

## Véase también

`clock_gettime(2)`, `getrlimit(2)`, `times(2)`, `wait(2)`, `wait4(2)`, `clock(3)`, `proc_pid_stat(5)`, `proc_pid_io(5)`
