# sched_setaffinity(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setaffinity.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-031.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2002, Robert Love <rlove@rlove.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_setaffinity.2`; SHA-256 `227a8d31110d7aa726fb659694155d555354693e305ab475dd3627cd4442288e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`sched_setaffinity`, `sched_getaffinity` — establecer y consultar la máscara de afinidad de CPU de un hilo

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

La máscara de afinidad de CPU de un hilo determina en qué CPU puede ejecutarse. En un sistema multiprocesador, ajustar la máscara puede mejorar el rendimiento. Por ejemplo, para que un hilo alcance su máxima velocidad de ejecución se le puede dedicar una CPU. Para ello se incluye únicamente esa CPU en la máscara del hilo y se excluye de las de todos los demás. Limitar la ejecución a una sola CPU también evita el coste de invalidar la caché cuando el hilo deja de ejecutarse en una CPU y se reanuda en otra.

La estructura `cpu_set_t` a la que apunta `mask` representa la máscara de afinidad como un conjunto de CPU. `CPU_SET(3)` describe las macros que permiten manipular esos conjuntos.

`sched_setaffinity()` asigna la máscara indicada por `mask` al hilo identificado por `pid`. Si `pid` vale 0, se selecciona el hilo que llama. El argumento `cpusetsize` indica la longitud en bytes de los datos a los que apunta `mask`. Habitualmente se utiliza `sizeof(cpu_set_t)`.

Si el hilo identificado por `pid` se está ejecutando en una CPU ajena al conjunto indicado por `mask`, se lo traslada a una de las CPU de ese conjunto.

`sched_getaffinity()` escribe la máscara de afinidad del hilo identificado por `pid` en la estructura `cpu_set_t` a la que apunta `mask`. El argumento `cpusetsize` especifica el tamaño en bytes de la máscara. Si `pid` vale 0, se obtiene la máscara del hilo que llama.

## Valor de retorno

En caso de éxito, las funciones `sched_setaffinity()` y `sched_getaffinity()` de glibc devuelven 0. La llamada al sistema subyacente a `sched_getaffinity()` devuelve un valor distinto, como se explica en «Diferencias entre la biblioteca de C y el núcleo». En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. Se proporcionó una dirección de memoria no válida.
- `EINVAL`. Ninguna CPU de `mask` está a la vez físicamente presente en el sistema y permitida para el hilo según las restricciones de los grupos de control `cpuset` o del mecanismo descrito en `cpuset(7)`.
- `EINVAL` (en `sched_getaffinity()` y, antes de Linux 2.6.9, también en `sched_setaffinity()`). `cpusetsize` es menor que el tamaño de la máscara de afinidad del núcleo.
- `EPERM` (`sched_setaffinity()`). El hilo que llama carece de los privilegios necesarios. Su identificador de usuario efectivo debe coincidir con el real o el efectivo del hilo identificado por `pid`, o bien debe tener la capacidad `CAP_SYS_NICE` en el espacio de nombres de usuario de ese hilo.
- `ESRCH`. No se encontró el hilo identificado por `pid`.

## Estándares

Linux.

## Historia

Linux 2.5.8, glibc 2.3.

En un principio, las interfaces de glibc incluían el argumento `cpusetsize` de tipo `unsigned int`. Se eliminó en glibc 2.3.3 y se recuperó en glibc 2.3.4 con el tipo `size_t`.

## Notas

Tras llamar a `sched_setaffinity()`, el conjunto efectivo de CPU es la intersección del conjunto indicado en `mask` y el de las CPU presentes en el sistema. El mecanismo descrito en `cpuset(7)` puede restringirlo aún más. El núcleo aplica estas restricciones sin avisar.

Para averiguar cuántas CPU hay disponibles se puede consultar `/proc/cpuinfo`, obtener los valores de `_SC_NPROCESSORS_CONF` y `_SC_NPROCESSORS_ONLN` mediante `sysconf(3)` o examinar los directorios de CPU bajo `/sys/devices/system/cpu/`.

`sched(7)` describe la planificación en Linux.

La máscara de afinidad se ajusta de forma independiente para cada hilo de un grupo. Se puede pasar en `pid` el valor devuelto por `gettid(2)`. El valor 0 selecciona el hilo que llama y el devuelto por `getpid(2)` selecciona el hilo principal del grupo. Si se utiliza la API de hilos POSIX, conviene emplear `pthread_setaffinity_np(3)` en lugar de `sched_setaffinity()`.

La opción de arranque `isolcpus` permite aislar una o más CPU durante el arranque para que no se planifiquen procesos en ellas. Según el manual, después solo se pueden asignar procesos a las CPU aisladas mediante `sched_setaffinity()` o el mecanismo de `cpuset(7)`. El manual remite al archivo `Documentation/admin-guide/kernel-parameters.txt` del código fuente del núcleo y señala que se prefiere `isolcpus` a ajustar manualmente la afinidad de todos los procesos del sistema.

Un proceso hijo creado con `fork(2)` hereda la máscara de afinidad de CPU de su padre. La máscara se conserva al ejecutar `execve(2)`.

### Diferencias entre la biblioteca de C y el núcleo

Esta página describe la interfaz de glibc. En las llamadas directas al sistema, `mask` es de tipo `unsigned long *` porque los conjuntos de CPU se implementan como máscaras de bits.

En caso de éxito, la llamada directa `sched_getaffinity()` devuelve el número de bytes copiados al búfer `mask`. Es el menor de dos valores, `cpusetsize` y el tamaño en bytes de `cpumask_t`, el tipo que el núcleo utiliza internamente para representar la máscara del conjunto de CPU.

### Sistemas con máscaras de afinidad grandes

Las llamadas al sistema subyacentes representan las máscaras mediante `unsigned long *` y no imponen un límite a su tamaño. En cambio, el tipo `cpu_set_t` de glibc ocupa 128 bytes y el mayor número de CPU que permite representar es 1023. Si la máscara del núcleo supera los 1024 bits, una llamada como la siguiente falla con `EINVAL`.

```
sched_getaffinity(pid, sizeof(cpu_set_t), &mask);
```

La llamada subyacente devuelve ese error cuando `cpusetsize` es menor que el tamaño de la máscara del núcleo. Según la topología del sistema, el número de bits de esa máscara puede superar ampliamente el número de CPU activas.

En estos sistemas hay que reservar dinámicamente la memoria de `mask` (véase `CPU_ALLOC(3)`). Para determinar el tamaño necesario se realizan llamadas a `sched_getaffinity()` con máscaras cada vez mayores hasta que la llamada deje de fallar con `EINVAL`.

`CPU_ALLOC(3)` puede reservar un conjunto algo mayor de lo solicitado porque las máscaras se asignan en unidades de `sizeof(long)`. El núcleo ve los bits adicionales y `sched_getaffinity()` puede activar bits más allá del tamaño solicitado. Al recorrer el conjunto devuelto hay que contar los bits activos y detenerse al alcanzar la cifra devuelta por `CPU_COUNT(3)`. Limitar el recorrido al número de bits solicitado podría dejar fuera algunos bits activos.

## Ejemplos

El programa crea un proceso hijo. El padre y el hijo se asignan cada uno a la CPU indicada y ejecutan bucles idénticos que consumen tiempo de CPU. Antes de terminar, el padre espera a que termine el hijo. El programa recibe tres argumentos en la línea de órdenes, en este orden, el número de CPU del padre, el del hijo y el número de iteraciones que ejecutará cada proceso.

Como muestran las ejecuciones del ejemplo, el tiempo transcurrido y el tiempo de CPU dependen del comportamiento de la caché dentro del núcleo del procesador y de si ambos procesos usan la misma CPU.

Primero se comprueba con `lscpu(1)` que el sistema x86 del ejemplo tiene dos núcleos con dos CPU lógicas cada uno.

```
$ lscpu | egrep -i 'core.*:|socket';
Thread(s) per core:    2
Core(s) per socket:    2
Socket(s):             1
```

Después se mide la duración en tres casos sucesivos. Los procesos se ejecutan en la misma CPU, en CPU distintas del mismo núcleo y en CPU de núcleos distintos.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
