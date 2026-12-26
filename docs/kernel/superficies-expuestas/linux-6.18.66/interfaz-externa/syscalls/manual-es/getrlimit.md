# getrlimit(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getrlimit.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-057.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2002-2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getrlimit.2`; SHA-256 `750761e8315e53e5489f37ad0f11703359b063c9b08ea35f26218223a46aa586`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 5.

## Nombre

`getrlimit, setrlimit, prlimit` - consultar y establecer límites de recursos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/resource.h>
```

```
int getrlimit(int resource, struct rlimit *rlim);
int setrlimit(int resource, const struct rlimit *rlim);
```

```
int prlimit(pid_t pid, int resource,
            const struct rlimit *_Nullable new_limit,
            struct rlimit *_Nullable old_limit);
```

```

```

```
struct rlimit {
    rlim_t  rlim_cur;  /* Soft limit */
    rlim_t  rlim_max;  /* Hard limit (ceiling for rlim_cur) */
};
```

```
typedef /* ... */  rlim_t;  /* Unsigned integer type */
```

Macro de prueba de características que requiere glibc para `prlimit()` (véase `feature_test_macros(7)`).

```


    _GNU_SOURCE
```

## Descripción

Las llamadas al sistema `getrlimit()` y `setrlimit()` permiten consultar y establecer, respectivamente, los límites de recursos. Cada recurso tiene un límite blando y otro duro, definidos en la estructura `rlimit`.

El límite blando (`rlim_cur`) es el que aplica el núcleo. El límite duro (`rlim_max`) fija el máximo que puede alcanzar el blando. Un proceso sin privilegios puede ajustar el límite blando entre cero y el límite duro, ambos incluidos. También puede reducir el límite duro, pero no puede volver a elevarlo por sí mismo. Un proceso privilegiado puede modificar libremente ambos límites. En Linux, para ello debe tener la capacidad `CAP_SYS_RESOURCE` en el espacio de nombres de usuario inicial.

`RLIM_INFINITY` indica que el recurso no está limitado. Tiene el mismo significado en la estructura que devuelve `getrlimit()` y en la que se pasa a `setrlimit()`.

El argumento `resource` debe tomar uno de los valores siguientes.

`RLIMIT_AS`

: Tamaño máximo de la memoria virtual del proceso (su espacio de direcciones), en bytes. El límite se redondea hacia abajo a un múltiplo del tamaño de página del sistema. Las llamadas `brk(2)`, `mmap(2)` y `mremap(2)` fallan con `ENOMEM` si se supera el límite. También falla la expansión automática de la pila y se genera una señal `SIGSEGV` que termina el proceso si no se ha dispuesto una pila alternativa mediante `sigaltstack(2)`. Como el valor es de tipo `long`, en máquinas con `long` de 32 bits el límite es de 2 GiB como máximo o el recurso queda sin límite.

`RLIMIT_CORE`

: Tamaño máximo en bytes de los archivos de volcado de memoria que puede generar el proceso (véase `core(5)`). Con un valor de `0` no se crean archivos de volcado. Si el valor es distinto de cero, los volcados mayores se truncan a ese tamaño.

`RLIMIT_CPU`

: Tiempo máximo de CPU que puede consumir el proceso, en segundos. Al alcanzar el límite blando, el proceso recibe `SIGXCPU`. Por defecto, la señal termina el proceso, pero este puede capturarla y devolver el control al programa principal desde el manejador. En Linux, si el proceso sigue consumiendo tiempo de CPU, recibe `SIGXCPU` una vez por segundo hasta alcanzar el límite duro, momento en que recibe `SIGKILL`. Otras implementaciones pueden actuar de forma distinta tras alcanzar el límite blando. Las aplicaciones portables que necesiten capturar la señal deben terminar de forma ordenada la primera vez que reciban `SIGXCPU`.

`RLIMIT_DATA`

: Tamaño máximo del segmento de datos del proceso, que comprende los datos inicializados, los datos sin inicializar y el área de memoria dinámica (*heap*). Se expresa en bytes y se redondea hacia abajo a un múltiplo del tamaño de página del sistema. Al alcanzar el límite blando, las llamadas `brk(2)`, `sbrk(2)` y, desde Linux 4.7, `mmap(2)` fallan con `ENOMEM`.

`RLIMIT_FSIZE`

: Tamaño máximo en bytes de los archivos que puede crear el proceso. Si intenta ampliar un archivo más allá del límite, recibe `SIGXFSZ`. Por defecto, la señal termina el proceso. Si este la captura, la llamada correspondiente, por ejemplo `write(2)` o `truncate(2)`, falla con `EFBIG`.

`RLIMIT_LOCKS` (de Linux 2.4.0 a Linux 2.4.24)

: Límite de la suma de los bloqueos de `flock(2)` y los arrendamientos de archivos de `fcntl(2)` que puede establecer el proceso.

`RLIMIT_MEMLOCK`

: Número máximo de bytes de memoria que se pueden fijar en RAM. En la práctica, el límite se redondea hacia abajo a un múltiplo del tamaño de página del sistema. Afecta a `mlock(2)`, `mlockall(2)` y `mmap(2)` con `MAP_LOCKED`.

: Desde Linux 2.6.9 también se aplica a la operación `SHM_LOCK` de `shmctl(2)`. En este caso limita el total de bytes en segmentos de memoria compartida (véase `shmget(2)`) que se pueden fijar con el identificador de usuario real del proceso invocante. El núcleo contabiliza por separado las fijaciones mediante `SHM_LOCK` y las que realiza cada proceso con `mlock(2)`, `mlockall(2)` y `mmap(2)` con `MAP_LOCKED`. El proceso puede alcanzar el límite en cada categoría por separado.

: Antes de Linux 2.6.9, este límite regulaba cuánta memoria podía fijar un proceso privilegiado. Desde Linux 2.6.9, los procesos privilegiados pueden fijar memoria sin límite y esta restricción se aplica a los procesos sin privilegios.

`RLIMIT_MSGQUEUE` (desde Linux 2.6.8)

: Número máximo de bytes que pueden reservarse para colas de mensajes POSIX con el identificador de usuario real del proceso invocante. Se aplica en `mq_open(3)`. Cada cola que crea el usuario cuenta para el límite hasta que se elimina. El cálculo depende de la versión del núcleo.

: Desde Linux 3.5 se usa la fórmula siguiente.

```
bytes = attr.mq_maxmsg * sizeof(struct msg_msg) +

        MIN(attr.mq_maxmsg, MQ_PRIO_MAX) *

              sizeof(struct posix_msg_tree_node)+

                        /* For overhead */

        attr.mq_maxmsg * attr.mq_msgsize;

                        /* For message data */
    
```

: En Linux 3.4 y versiones anteriores se usaba esta otra.

```
bytes = attr.mq_maxmsg * sizeof(struct msg_msg *) +

                        /* For overhead */

        attr.mq_maxmsg * attr.mq_msgsize;

                        /* For message data */
    
```

: En ambas fórmulas, `attr` es la estructura `mq_attr` que se pasa como cuarto argumento a `mq_open(3)`. Las estructuras `msg_msg` y `posix_msg_tree_node` son internas del núcleo.

: El término de sobrecarga incluye los bytes adicionales que necesita la implementación. Así se impide crear un número ilimitado de mensajes de longitud cero, ya que cada uno consume memoria del sistema para su gestión.

`RLIMIT_NICE` (desde Linux 2.6.12, véase Fallos)

: Limita la prioridad que se puede alcanzar al ajustar el valor `nice` del proceso con `setpriority(2)` o `nice(2)`. El valor `nice` correspondiente al límite se calcula como `20 - rlim_cur`. El intervalo útil de `rlim_cur` va de `1` (valor `nice` de `19`) a `40` (valor `nice` de `-20`). Se eligió esta escala porque los límites de recursos no admiten números negativos, que suelen tener significados especiales. Por ejemplo, `RLIM_INFINITY` suele equivaler a `-1`. Véase `sched(7)`.

`RLIMIT_NOFILE`

: Equivale al número máximo de descriptor de archivo que el proceso puede abrir, más uno. Si se intenta superar este límite mediante `open(2)`, `pipe(2)`, `dup(2)` u otras llamadas, se obtiene `EMFILE`. En BSD se denominaba históricamente `RLIMIT_OFILE`.

: Desde Linux 4.5 también limita el número de descriptores de archivo que un proceso sin la capacidad `CAP_SYS_RESOURCE` puede tener en tránsito hacia otros procesos a través de sockets de dominio UNIX. Esta restricción se aplica a `sendmsg(2)`. Véase `unix(7)`.

`RLIMIT_NPROC`

: Limita el número de procesos existentes asociados al identificador de usuario real del proceso invocante. En Linux se cuentan, más precisamente, los hilos. Mientras la cifra sea igual o superior al límite, `fork(2)` falla con `EAGAIN`.

: `RLIMIT_NPROC` no se aplica a los procesos con la capacidad `CAP_SYS_ADMIN` o `CAP_SYS_RESOURCE`, ni a los que tienen un identificador de usuario real igual a `0`.

`RLIMIT_RSS`

: Límite en bytes del conjunto residente del proceso, formado por las páginas virtuales que residen en RAM. Solo tiene efecto en Linux 2.4.x con `x < 30`, y únicamente para las llamadas a `madvise(2)` que especifican `MADV_WILLNEED`.

`RLIMIT_RTPRIO` (desde Linux 2.6.12, véase Fallos)

: Prioridad máxima de tiempo real que se puede establecer para este proceso mediante `sched_setscheduler(2)` y `sched_setparam(2)`. Para más información sobre las políticas de planificación en tiempo real, véase `sched(7)`.

`RLIMIT_RTTIME` (desde Linux 2.6.25)

: Tiempo máximo de CPU, en microsegundos, que un proceso sujeto a una política de planificación en tiempo real puede consumir sin efectuar una llamada al sistema bloqueante. Cada llamada bloqueante pone a cero el contador de tiempo de CPU consumido. Si el proceso sigue intentando usar la CPU, el contador no se reinicia cuando el planificador lo desaloja, cuando se agota su turno de ejecución ni cuando invoca `sched_yield(2)`.

: Al alcanzar el límite blando, el proceso recibe `SIGXCPU`. Si captura o ignora la señal y sigue consumiendo tiempo de CPU, se genera `SIGXCPU` una vez por segundo hasta que alcanza el límite duro y recibe `SIGKILL`.

: El objetivo es impedir que un proceso de tiempo real fuera de control bloquee el sistema. Véase `sched(7)` para más información sobre la planificación en tiempo real.

`RLIMIT_SIGPENDING` (desde Linux 2.6.8)

: Número máximo de señales que se pueden encolar para el identificador de usuario real del proceso invocante. Se cuentan tanto las señales estándar como las de tiempo real. El límite solo se aplica a `sigqueue(3)`. Con `kill(2)` siempre es posible encolar una instancia de cualquier señal que aún no esté en la cola del proceso.

`RLIMIT_STACK`

: Tamaño máximo de la pila del proceso, en bytes. Al alcanzar el límite se genera `SIGSEGV`. Para manejar la señal, el proceso debe utilizar una pila de señales alternativa (`sigaltstack(2)`).

: Desde Linux 2.6.23, este límite también determina el espacio disponible para los argumentos de la línea de órdenes y las variables de entorno del proceso. Véase `execve(2)`.

### `prlimit()`

La llamada `prlimit()`, específica de Linux, combina y amplía las funciones de `setrlimit()` y `getrlimit()`. Permite consultar y establecer los límites de recursos de un proceso determinado.

El argumento `resource` tiene el mismo significado que en `setrlimit()` y `getrlimit()`.

Si `new_limit` es distinto de `NULL`, la estructura `rlimit` a la que apunta proporciona los nuevos límites blando y duro de `resource`. Si `old_limit` es distinto de `NULL` y la llamada tiene éxito, `prlimit()` guarda en la estructura `rlimit` a la que apunta los dos límites anteriores de ese recurso.

El argumento `pid` identifica al proceso sobre el que se opera. Si vale `0`, la llamada se aplica al propio proceso invocante. Para consultar o modificar los límites de otro proceso, debe cumplirse una de estas dos condiciones.

- El proceso invocante tiene la capacidad `CAP_SYS_RESOURCE` en el espacio de nombres de usuario del proceso de destino.
- Los identificadores de usuario real, efectivo y guardado del proceso de destino coinciden todos con el identificador de usuario real del invocante **y**, a la vez, los identificadores de grupo real, efectivo y guardado del destino coinciden todos con el identificador de grupo real del invocante.

## Valor de retorno

En caso de éxito, estas llamadas devuelven `0`. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`EFAULT`

: Un puntero pasado como argumento apunta fuera del espacio de direcciones accesible.

`EINVAL`

: El valor de `resource` no es válido o, en `setrlimit()` o `prlimit()`, `rlim->rlim_cur` era mayor que `rlim->rlim_max`.

`EPERM`

: Un proceso sin privilegios intentó elevar el límite duro. Para ello se necesita la capacidad `CAP_SYS_RESOURCE`.

`EPERM`

: El proceso invocante intentó elevar el límite duro de `RLIMIT_NOFILE` por encima del máximo definido en `/proc/sys/fs/nr_open` (véase `proc(5)`).

`EPERM`

: En `prlimit()`, el proceso invocante carecía de permiso para establecer los límites del proceso indicado por `pid`.

`ESRCH`

: No se encontró ningún proceso con el identificador indicado por `pid`.

## Atributos

Véase `attributes(7)` para la explicación de los términos de este apartado.

| Interfaz | Atributo | Valor |
| --- | --- | --- |
| `getrlimit()`, `setrlimit()`, `prlimit()` | Seguridad en programas multihilo | `MT-Safe` |

## Estándares

`getrlimit()` y `setrlimit()`

: POSIX.1-2024.

`prlimit()`

: Linux.

`RLIMIT_MEMLOCK` y `RLIMIT_NPROC` proceden de BSD y no figuran en POSIX.1. Están presentes en los sistemas BSD y en Linux, pero en pocas implementaciones más. `RLIMIT_RSS` también procede de BSD y, aunque POSIX.1 no lo especifica, está presente en la mayoría de las implementaciones. `RLIMIT_MSGQUEUE`, `RLIMIT_NICE`, `RLIMIT_RTPRIO`, `RLIMIT_RTTIME` y `RLIMIT_SIGPENDING` son específicos de Linux.

## Historia

`getrlimit()` y `setrlimit()`

: 4.3BSD, SVr4, SUSv1, POSIX.1-2001 XSI, POSIX.1-2024.

`prlimit()`

: Linux 2.6.36, glibc 2.13.

## Notas

Un proceso hijo creado con `fork(2)` hereda los límites de recursos de su padre. Los límites se conservan al ejecutar `execve(2)`.

Los límites son atributos de cada proceso y los comparten todos sus hilos.

Es posible reducir el límite blando de un recurso por debajo del consumo actual del proceso. Esto impide que el proceso siga aumentando el consumo de ese recurso.

Para establecer los límites del intérprete de órdenes se utiliza la orden interna `ulimit` (`limit` en `csh(1)`). Los procesos que crea el intérprete para ejecutar órdenes heredan sus límites.

Desde Linux 2.6.24 se pueden consultar los límites de cualquier proceso en `/proc/pid/limits`. Véase `proc(5)`.

Los sistemas antiguos ofrecían la función `vlimit()`, de finalidad similar a `setrlimit()`. Por compatibilidad, glibc también proporciona `vlimit()`. Las aplicaciones nuevas deben utilizar `setrlimit()`.

### Diferencias entre la ABI de la biblioteca de C y la del núcleo

Desde glibc 2.13, las funciones de biblioteca `getrlimit()` y `setrlimit()` utilizan `prlimit()` en lugar de invocar directamente las llamadas al sistema homónimas. El apartado Fallos explica los motivos.

La función de glibc se denomina `prlimit()` y la llamada al sistema subyacente, `prlimit64()`.

## Fallos

En núcleos Linux antiguos, al alcanzar los límites blando y duro de `RLIMIT_CPU`, las señales `SIGXCPU` y `SIGKILL`, respectivamente, se entregaban con un segundo de CPU de retraso. El problema se corrigió en Linux 2.6.8.

En los núcleos Linux 2.6.x anteriores a Linux 2.6.17, el valor `0` de `RLIMIT_CPU` se interpretaba erróneamente como ausencia de límite, igual que `RLIM_INFINITY`. Desde Linux 2.6.17, según esta edición del manual, el valor `0` surte efecto y se interpreta como un límite de un segundo.

Un fallo del núcleo impedía que `RLIMIT_RTPRIO` funcionara en Linux 2.6.12. Se corrigió en Linux 2.6.13.

En Linux 2.6.12 había un desfase de una unidad entre los intervalos de prioridad de `getpriority(2)` y `RLIMIT_NICE`. Como consecuencia, el valor `nice` correspondiente al límite se calculaba como `19 - rlim_cur`. Se corrigió en Linux 2.6.13.

Desde Linux 2.6.12, si un proceso alcanza el límite blando de `RLIMIT_CPU` y tiene instalado un manejador para `SIGXCPU`, el núcleo invoca el manejador y además incrementa el límite blando en un segundo. Si el proceso sigue consumiendo tiempo de CPU, esto se repite hasta alcanzar el límite duro, momento en que el núcleo termina el proceso. Otras implementaciones no modifican así el límite blando de `RLIMIT_CPU`. Es probable que este comportamiento de Linux no se ajuste a los estándares, por lo que las aplicaciones portables deben evitar depender de él. El límite `RLIMIT_RTTIME`, específico de Linux, se comporta del mismo modo al alcanzar el límite blando.

Los núcleos anteriores a Linux 2.4.22 no notificaban `EINVAL` en `setrlimit()` cuando `rlim->rlim_cur` era mayor que `rlim->rlim_max`.

Por motivos de compatibilidad, Linux no devuelve un error cuando falla el intento de establecer `RLIMIT_CPU`.

### Representación de límites de recursos grandes en plataformas de 32 bits

Las funciones `getrlimit()` y `setrlimit()` de glibc utilizan un tipo `rlim_t` de 64 bits incluso en plataformas de 32 bits. En esas plataformas, las llamadas al sistema homónimas utilizan como `rlim_t` un `unsigned long` de 32 bits. El núcleo Linux también representa los límites de recursos en esas plataformas mediante `unsigned long`.

En algunos casos, 32 bits son insuficientes. El ejemplo más relevante es `RLIMIT_FSIZE`, que determina hasta qué tamaño puede crecer un archivo. Para que resulte útil, el tipo que representa el límite debe tener al menos la misma anchura que el de los desplazamientos de archivo. Si el programa se compila con `_FILE_OFFSET_BITS=64`, debe ser tan ancho como un `off_t` de 64 bits.

Para sortear esta limitación del núcleo, cuando un programa intentaba establecer un límite superior al representable en un `unsigned long` de 32 bits, la función `setrlimit()` de glibc convertía el valor en `RLIM_INFINITY` sin avisar. Así se ignoraba el límite solicitado sin comunicárselo al programa.

Desde glibc 2.13, la biblioteca evita estas limitaciones de las llamadas al sistema `getrlimit()` y `setrlimit()` implementando las dos funciones mediante llamadas a `prlimit()`.

## Ejemplos

El programa siguiente muestra cómo utilizar `prlimit()`.

```
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include <err.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <time.h>
int
main(int argc, char *argv[])
{

    pid_t          pid;

    struct rlimit  old, new;

    struct rlimit  *newp;

    if (!(argc == 2 || argc == 4)) {

        fprintf(stderr, "Usage: %s <pid> [<new-soft-limit> "

                "<new-hard-limit>]\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    pid = atoi(argv[1]);        /* PID of target process */

    newp = NULL;

    if (argc == 4) {

        new.rlim_cur = atoi(argv[2]);

        new.rlim_max = atoi(argv[3]);

        newp = &new;

    }

    /* Set CPU time limit of target process; retrieve and display

       previous limit */

    if (prlimit(pid, RLIMIT_CPU, newp, &old) == -1)

        err(EXIT_FAILURE, "prlimit-1");

    printf("Previous limits: soft=%jd; hard=%jd\n",

           (intmax_t) old.rlim_cur, (intmax_t) old.rlim_max);

    /* Retrieve and display new CPU time limit */

    if (prlimit(pid, RLIMIT_CPU, NULL, &old) == -1)

        err(EXIT_FAILURE, "prlimit-2");

    printf("New limits: soft=%jd; hard=%jd\n",

           (intmax_t) old.rlim_cur, (intmax_t) old.rlim_max);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`prlimit(1)`, `dup(2)`, `fcntl(2)`, `fork(2)`, `getrusage(2)`, `mlock(2)`, `mmap(2)`, `open(2)`, `quotactl(2)`, `sbrk(2)`, `shmctl(2)`, `malloc(3)`, `sigqueue(3)`, `ulimit(3)`, `core(5)`, `capabilities(7)`, `cgroups(7)`, `credentials(7)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
