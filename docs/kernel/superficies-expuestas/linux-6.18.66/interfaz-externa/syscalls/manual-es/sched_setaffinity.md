# sched_setaffinity(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setaffinity.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Robert Love <rlove@rlove.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_setaffinity.2`; SHA-256 `227a8d31110d7aa726fb659694155d555354693e305ab475dd3627cd4442288e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`sched_setaffinity, sched_getaffinity` - set y conseguir un hilo `CPU` máscara de afinidad

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sched.h>
```

```
int sched_setaffinity(pid_t pid, size_t cpusetsize,
                      const cpu_set_t *mask);
int sched_getaffinity(pid_t pid, size_t cpusetsize,
                      cpu_set_t *mask);
```

## Descripción

Un hilo `CPU` máscara de afinidad determina el conjunto de CPU en el que es elegible para ejecutar. En un sistema multiprocesador, establecer el `CPU` máscara de afinidad se puede utilizar para obtener beneficios de rendimiento. Por ejemplo, dedicando uno `CPU` a un hilo particular (es decir, el ajuste de la máscara de afinidad de ese hilo para especificar un solo hilo `CPU`, y establecer la máscara de afinidad de todos los demás hilos para excluir que `CPU`), es posible garantizar la máxima velocidad de ejecución Para ese hilo. Restringir un hilo para ejecutar en un solo `CPU` también evita el coste de rendimiento causado por la invalidación de caché que ocurre cuando un hilo deja de ejecutar en uno `CPU` y luego recomendaces ejecución en un `CPU` diferente.

A `CPU` affinity mask está representada por la estructura `cpu_set_t`, un "`CPU` set", apuntado por `mask`. Un conjunto de macros para manipular `CPU` sets se describe en `CPU_SET(3)`.

`sched_setaffinity()` establece la máscara `CPU` affinity del hilo cuyo ID es `pid` al valor especificado por `mask`. Si `pid` es cero, entonces se utiliza el hilo invocante. El argumento `cpusetsize` es la longitud (en bytes) de los datos apuntados por `mask`. Normalmente este argumento se especificará como `sizeof(cpu_set_t)`.

Si el hilo especificado por `pid` no se ejecuta actualmente en una de las CPU especificadas en `mask`, entonces ese hilo se migra a una de las CPU especificadas en `mask`.

`sched_getaffinity()` escribe la máscara de afinidad del hilo cuyo ID es `pid` en la estructura `cpu_set_t` apuntada por `mask`. El argumento `cpusetsize` especifica el tamaño (en bytes) de `mask`. Si `pid` es cero, entonces la máscara del hilo invocante es devuelta.

## Valor de retorno

En caso de éxito, `sched_setaffinity()` y `sched_getaffinity()` volver 0 (pero ver "C biblioteca/quenel diferencias" a continuación, que señala que el `sched_getaffinity()` subyacente difiere en su valor de retorno). En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Una dirección de memoria suministrada era inválida.

`EINVAL`

: La máscara de bits afinity `mask` no contiene procesadores que actualmente están físicamente en el sistema y permitidos al hilo según cualquier restricción que pueda ser impuesta por `cpuset` cgroups o el mecanismo "cpuset" descrito en `cpuset(7)`.

`EINVAL`

: (`sched_getaffinity()` y, antes de Linux 2.6.9, `sched_setaffinity()`) `cpusetsize` es más pequeño que el tamaño de la máscara de afinidad utilizada por el núcleo.

`EPERM`

: (`sched_setaffinity()`) El hilo invocante no tiene privilegios apropiados. El callador necesita un ID de usuario eficaz igual al ID de usuario real o ID de usuario eficaz del hilo identificado por `pid`, o debe poseer la capacidad `CAP_SYS_NICE` en el espacio de usuario del hilo `pid`.

`ESRCH`

: El hilo cuyo ID es `pid` no se pudo encontrar.

## Estándares

Linux.

## Historia

Linux 2.5.8, glibc 2.3.

Inicialmente, las interfaces glibc incluyeron un argumento `cpusetsize`, escrito como int no firmado. En glibc 2.3.3, se eliminó el argumento `cpusetsize`, pero luego se restauró en glibc 2.3.4, con el tipo `size_t`.

## Notas

Después de una llamada a `sched_setaffinity()`, el conjunto de CPUs en el que el hilo funcionará es la intersección del conjunto especificado en el argumento `mask` y el conjunto de CPU realmente presente en el sistema. El sistema puede restringir aún más el conjunto de CPUs en el que el hilo funciona si se está utilizando el mecanismo "cpuset" descrito en `cpuset(7)`. Estas restricciones en el conjunto real de CPUs en el que el hilo se ejecutarápidamente.

Existen varias maneras de determinar el número de CPU disponibles en el sistema, incluyendo: inspeccionar el contenido de `/proc/cpuinfo`; utilizando `sysconf(3)` para obtener los valores de los parámetros `_SC_NPROCESSORS_CONF` y `_SC_NPROCESSORS_ONLN`; e inspeccionar la lista de directorios `CPU` bajo `/sys/devices/system/cpu/`.

`sched(7)` tiene una descripción del esquema de programación Linux.

La máscara de afinidad es un atributo per-tread que se puede ajustar independientemente para cada uno de los hilos en un grupo de hilos. El valor de retorno de una llamada a `gettid(2)` se puede pasar en el argumento `pid`. Especificar `pid` como 0 establecerá el atributo para el hilo invocante, y pasar el valor de retorno de una llamada a `getpid(2)` establecerá el atributo para el hilo principal del grupo de hilo. (Si utilizas los hilos `POSIX` `API`, utiliza `pthread_setaffinity_np(3)` en lugar de `sched_setaffinity()`).

La opción de arranque `isolcpus` puede utilizarse para aislar una o más CPUs en el momento de arranque, de modo que no se programan procesos en esas CPUs. Después del uso de esta opción de arranque, la única manera de programar procesos en los CPUs aislados es a través de `sched_setaffinity()` o el mecanismo `cpuset(7)`. Para más información, consulte el archivo fuente del kernel `Documentation/admin-guide/kernel-parameters.txt`. Como se señala en ese archivo, `isolcpus` es el mecanismo preferido de aislar CPUs (versusar la alternativa de configurar manualmente la afinidad `CPU` de todos los procesos en el sistema).

Un niño creado a través de `fork(2)` hereda la máscara de afinidad de su padre `CPU`. La máscara de afinidad se conserva a través de un `execve(2)`.

### Diferencias de biblioteca/canal C

Esta página manual describe la interfaz glibc para las llamadas afinidad `CPU`. La interfaz de llamada al sistema real es ligeramente diferente, con la `mask` que se escribe como *unsigned long **, reflejando el hecho de que la implementación subyacente de `CPU` sets es una simple máscara de bits.

En caso de éxito, la llamada sistema `sched_getaffinity()` cruda devuelve el número de bytes colocados copiados en el búfer `mask`; éste será el mínimo de `cpusetsize` y el tamaño (en bytes) del tipo de datos `cpumask_t` que es utilizado internamente por el núcleo para representar la máscara de bit `CPU`.

### Sistemas de manipulación con grandes máscaras `CPU` afinity

El sistema subyacente llama (que representan) `CPU` máscaras como máscaras de bits de tipo *unsigned long **) no imponen restricción sobre el tamaño del `CPU` Sin embargo, la máscara `cpu_set_t` tipo de datos usado por glibc tiene un tamaño fijo 128 bytes, que significa que el máximo `CPU` número que puede ser representado 1023. Si el núcleo `CPU` máscara de afinidad es más grande que 1024, luego llamadas de la forma:

```
sched_getaffinity(pid, sizeof(cpu_set_t), &mask);
```

fallar con el error `EINVAL`, el error producido por el sistema subyacente llamada para el caso donde el tamaño `mask` especificado en `cpusetsize` es menor que el tamaño de la máscara de afinidad utilizada por el núcleo. (Dependiendo del sistema `CPU` topología, la máscara de afinidad del núcleo puede ser sustancialmente mayor que el número de CPU activos en el sistema.)

Al trabajar en sistemas con máscaras de afinidad `CPU` gran kernel, hay que asignar dinámicamente el argumento `mask` (ver `CPU_ALLOC(3)`). Actualmente, la única manera de hacerlo es probiendo el tamaño de la máscara requerida utilizando `sched_getaffinity()` llamadas con tamaños de máscara creciente (hasta que la llamada no falla con el error `EINVAL`).

Tenga en cuenta que `CPU_ALLOC(3)` puede asignar un conjunto `CPU` un poco mayor que solicitado (porque `CPU` se implementan como máscaras de bits asignadas en unidades de `sizeof(long)`). En consecuencia, `sched_getaffinity()` puede establecer bits más allá del tamaño de asignación solicitado, porque el núcleo ve algunos bits adicionales. Por lo tanto, el llamador debe iterar sobre los bits en el conjunto devuelto, contando los que se establecen, y parar al alcanzar el valor de retorno por `CPU_COUNT(3)` (en lugar de iterar sobre el número de bits solicitados para ser asignado).

## Ejemplos

El programa siguiente crea un proceso infantil. El padre y el niño entonces cada uno se asigna a una `CPU` especificada y ejecuta los lazos idénticos que consumen algún tiempo `CPU`. Antes de terminar, el padre espera que el niño termine. El programa toma tres argumentos de línea de comando: el número `CPU` para el padre, el número `CPU` para el niño, y el número de iteraciones de lazo que ambos procesos deben realizar.

Como la muestra se muestra a continuación, la cantidad de tiempo real y `CPU` consumido al ejecutar el programa dependerá de los efectos de caché intracore y de si los procesos están utilizando el mismo `CPU`.

Empleamos por primera vez `lscpu(1)` para determinar que este sistema (x86) tiene dos núcleos, cada uno con dos CPU:

```
$ lscpu | egrep -i 'core.*:|socket';
Thread(s) per core:    2
Core(s) per socket:    2
Socket(s):             1
```

A continuación, tiempo de funcionamiento del programa de ejemplo para tres casos: ambos procesos que se ejecutan en el mismo `CPU`; ambos procesos que se ejecutan en diferentes CPUs en el mismo núcleo; y ambos procesos que se ejecutan en diferentes CPUs en diferentes núcleos.

```
$ time -p ./a.out 0 0 100000000;
real 14.75
user 3.02
sys 11.73
$ time -p ./a.out 0 1 100000000;
real 11.52
user 3.98
sys 19.06
$ time -p ./a.out 0 3 100000000;
real 7.89
user 3.29
sys 12.07
```

### Código fuente del programa

```
#define _GNU_SOURCE
#include <err.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int           parentCPU, childCPU;

    cpu_set_t     set;

    unsigned int  nloops;

    if (argc != 4) {

        fprintf(stderr, "Usage: %s parent-cpu child-cpu num-loops\n",

                argv[0]);

        exit(EXIT_FAILURE);

    }

    parentCPU = atoi(argv[1]);

    childCPU = atoi(argv[2]);

    nloops = atoi(argv[3]);

    CPU_ZERO(&set);

    switch (fork()) {

    case -1:            /* Error */

        err(EXIT_FAILURE, "fork");

    case 0:             /* Child */

        CPU_SET(childCPU, &set);

        if (sched_setaffinity(0, sizeof(set), &set) == -1)

            err(EXIT_FAILURE, "sched_setaffinity");

        for (unsigned int j = 0; j < nloops; j++)

            getppid();

        exit(EXIT_SUCCESS);

    default:            /* Parent */

        CPU_SET(parentCPU, &set);

        if (sched_setaffinity(0, sizeof(set), &set) == -1)

            err(EXIT_FAILURE, "sched_setaffinity");

        for (unsigned int j = 0; j < nloops; j++)

            getppid();

        wait(NULL);     /* Wait for child to terminate */

        exit(EXIT_SUCCESS);

    }
}
```

## Véase también

`lscpu(1)`, `nproc(1)`, `taskset(1)`, `clone(2)`, `getcpu(2)`, `getpriority(2)`, `gettid(2)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getscheduler(2)`, `sched_setscheduler(2)`, `setpriority(2)`, `CPU_SET(3)`, `get_nprocs(3)`, `pthread_setaffinity_np(3)`, `sched_getcpu(3)`, `capabilities(7)`, `cpuset(7)`, `sched(7)`, `numactl(8)`
