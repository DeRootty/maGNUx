# getrlimit(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getrlimit.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2002-2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getrlimit.2`; SHA-256 `750761e8315e53e5489f37ad0f11703359b063c9b08ea35f26218223a46aa586`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 5.

## Nombre

`getrlimit, setrlimit, prlimit` - límites de recursos de acceso/configuración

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`prlimit()`:

```


    _GNU_SOURCE
```

## Descripción

El sistema `getrlimit()` y `setrlimit()` llama a obtener y establecer límites de recursos. Cada recurso tiene un límite suave y duro asociado, según la estructura `rlimit`.

El límite suave es el valor que el núcleo impone para el recurso correspondiente. El límite duro actúa como un techo para el límite suave: un proceso no privatizado puede establecer sólo su límite suave a un valor en el rango de 0 hasta el límite duro, y (irreversiblemente) bajar su límite duro. Un proceso privilegiado (bajo Linux: uno con la capacidad `CAP_SYS_RESOURCE` en el espacio de nombre inicial del usuario) puede hacer cambios arbitrarios a cualquier valor límite.

El valor `RLIM_INFINITY` no indica límite sobre un recurso (tanto en la estructura devuelta por `getrlimit()` como en la estructura pasada a `setrlimit()`).

El argumento `resource` debe ser uno de:

`RLIMIT_AS`

: Este es el tamaño máximo de la memoria virtual del proceso (espacio de dirección). El límite se especifica en bytes, y se redondea hasta el tamaño de la página del sistema. Este límite afecta a llamadas a `brk(2)`, `mmap(2)` y `mremap(2)`, que fallan con el error `ENOMEM` sobre superar este límite. Además, la expansión automática de la pila falla (y genera un `SIGSEGV` que mata el proceso si no se ha hecho ninguna pila alterna a través de `sigaltstack(2)`). Dado que el valor es un `long`, en máquinas con 32-bit `long`, este límite es a la mayoría 2 GiB, o este recurso es ilimitado.

`RLIMIT_CORE`

: Este es el tamaño máximo de un archivo `core` (ver `core(5)`) en bytes que el proceso puede deshacer. Cuando 0 no se crean archivos de volcado de núcleo. Cuando nozero, los vertederos más grandes se truncan a este tamaño.

`RLIMIT_CPU`

: Este es un límite, en segundos, en la cantidad de `CPU` tiempo que el proceso puede consumir. Cuando el proceso alcanza el límite suave, se envía un `SIGXCPU` señal. La acción predeterminada de esta señal es para terminar el proceso. Sin embargo, la señal puede ser capturada, y el manejador puede devolver el control al programa principal. Si el proceso continúa consumiendo `CPU` tiempo, será enviado `SIGXCPU` una vez por segundo hasta que se llegue al límite difícil, en cuyo momento se envía `SIGKILL`. (Este último punto describe el comportamiento de Linux. Las implementaciones varían en cómo tratan los procesos que continúan consumiendo `CPU` tiempo después de alcanzar el límite suave. Las aplicaciones portátiles que necesitan capturar esta señal deben realizar una terminación ordenada al recibir primero `SIGXCPU`.)

`RLIMIT_DATA`

: Este es el tamaño máximo del segmento de datos del proceso (datos inicializados, datos no inicializados y montones). El límite se especifica en bytes y se redondea al tamaño de la página del sistema. Este límite afecta a las llamadas a `brk(2)`, `sbrk(2)`, y (desde Linux 4.7) `mmap(2)`, que no con el error `ENOMEM` al encontrar el límite suave de este recurso.

`RLIMIT_FSIZE`

: Este es el tamaño máximo de los bytes de archivos que el proceso puede crear. Intentos de extender un archivo más allá de este límite resultado en la entrega de una señal `SIGXFSZ`. Por defecto, esta señal termina un proceso, pero un proceso puede capturar esta señal en su lugar, en cuyo caso la llamada al sistema pertinente (por ejemplo, `write(2)`, `truncate(2)`) falla con el error `EFBIG`.

`RLIMIT_LOCKS` (Linux 2.4.0 a Linux 2.4.24)

: Este es un límite en el número combinado de bloqueos `flock(2)` y `fcntl(2)` arrendamientos que este proceso puede establecer.

`RLIMIT_MEMLOCK`

: Este es el número máximo de bytes de memoria que pueden ser encerrados `RAM`. Este límite está en efecto redondeado al múltiplo más cercano del tamaño de la página del sistema. `mlock(2)`, `mlockall(2)`, y el `mmap(2)` `MAP_LOCKED` operación. Desde Linux 2.6.9, también afecta a `shmctl(2)` `SHM_LOCK` operación, donde establece un máximo en los bytes totales en segmentos de memoria compartidos (ver `shmget(2)`) que puede ser bloqueado por el verdadero ID de usuario del proceso invocante. Las bloqueos `shmctl(2)` `SHM_LOCK` se contabilizan por separado de las bloqueos de memoria por proceso establecidas por `mlock(2)`, `mlockall(2)` y `mmap(2)` `MAP_LOCKED`; un proceso puede bloquear bytes hasta este límite en cada una de estas dos categorías.

: Antes de Linux 2.6.9, este límite controlaba la cantidad de memoria que podría ser bloqueada por un proceso privilegiado. Desde Linux 2.6.9, no se colocan límites en la cantidad de memoria que un proceso privilegiado puede bloquear, y este límite en cambio rige la cantidad de memoria que un proceso no privilegiado puede bloquear.

`RLIMIT_MSGQUEUE` (desde Linux 2.6.8)

: Este es un límite en el número de bytes que se pueden asignar para `POSIX` las colas de mensajes para el verdadero ID de usuario del proceso invocante. Este límite se aplica para `mq_open(3)`. Cada cola de mensaje que el usuario crea conteos (hasta que se elimina) contra este límite de acuerdo a la fórmula:

: Desde Linux 3.5:

```
bytes = attr.mq_maxmsg * sizeof(struct msg_msg) +

        MIN(attr.mq_maxmsg, MQ_PRIO_MAX) *

              sizeof(struct posix_msg_tree_node)+

                        /* For overhead */

        attr.mq_maxmsg * attr.mq_msgsize;

                        /* For message data */
    
```

: Linux 3.4 y anterior:

```
bytes = attr.mq_maxmsg * sizeof(struct msg_msg *) +

                        /* For overhead */

        attr.mq_maxmsg * attr.mq_msgsize;

                        /* For message data */
    
```

: donde `attr` es la estructura `mq_attr` especificada como el cuarto argumento a `mq_open(3)`, y las estructuras `msg_msg` y `posix_msg_tree_node` son estructuras internas del núcleo.

: La adición "sobrecabeza" en la fórmula explica los bytes generales requeridos por la implementación y garantiza que el usuario no puede crear un número ilimitado de mensajes de cero longitud (como mensajes sin embargo cada uno consume una memoria del sistema para la contabilidad superior).

`RLIMIT_NICE` (desde Linux 2.6.12, pero véase `BUGS` abajo)

: Esto especifica un techo al que el valor agradable del proceso puede ser elevado utilizando `setpriority(2)` o `nice(2)`. El techo real para el valor agradable se calcula como `20 - rlim_cur`. El rango útil para este límite es por lo tanto desde 1 (correspondiendo a un buen valor de 19) a 40 (correspondiendo a un buen significado de -20). Esta opción inusual de rango fue necesaria porque los números negativos no se especifican Por ejemplo, `RLIM_INFINITY` suele ser el mismo que -1. Para más detalles sobre el valor agradable, consulte `sched(7)`.

`RLIMIT_NOFILE`

: Esto especifica un valor uno mayor que el número máximo descriptor de archivos que puede ser abierto por este proceso. Intentos (`open(2)`, `pipe(2)`, `dup(2)`, etc.) para superar este límite de rendimiento el error `EMFILE`. (Históricamente, este límite fue nombrado `RLIMIT_OFILE` en `BSD`.)

: Desde Linux 4.5, este límite también define el número máximo de descriptores de archivos que un proceso no privatizado (uno sin la capacidad `CAP_SYS_RESOURCE`) puede tener "en vuelo" a otros procesos, al pasar a través `UNIX` dominio sockets. Este límite se aplica a la llamada al sistema `sendmsg(2)`. Para más detalles, consulte `unix(7)`.

`RLIMIT_NPROC`

: Este es un límite en el número de proceso extant (o, más precisamente en Linux, hilos) para el verdadero ID de usuario del proceso invocante. Mientras el número actual de procesos que pertenecen al ID de usuario real de este proceso sea mayor o igual a este límite, `fork(2)` falla con el error `EAGAIN`.

: El límite `RLIMIT_NPROC` no se aplica para procesos que tengan la capacidad `CAP_SYS_ADMIN` o `CAP_SYS_RESOURCE`, o que funcionen con el ID de usuario real 0.

`RLIMIT_RSS`

: Se trata de un límite (en bytes) en el conjunto residente del proceso (el número de páginas virtuales residentes en `RAM`). Este límite tiene efecto sólo en Linux 2.4.x, x ■ 30, y sólo afecta llamadas a `madvise(2)` especificando `MADV_WILLNEED`.

`RLIMIT_RTPRIO` (desde Linux 2.6.12, pero véase `BUGS`)

: Esto especifica un techo sobre la prioridad en tiempo real que puede establecerse para este proceso utilizando `sched_setscheduler(2)` y `sched_setparam(2)`.

: Para más detalles sobre políticas de programación en tiempo real, consulte `sched(7)`

`RLIMIT_RTTIME` (desde Linux 2.6.25)

: Este es un límite (en microsegundos) sobre la cantidad de `CPU` tiempo que un proceso programado bajo una política de programación en tiempo real puede consumir sin hacer una llamada al sistema de bloqueo. A propósito de este límite, cada vez que un proceso hace una llamada al sistema de bloqueo, el conteo de su consumo `CPU` el tiempo se restablece a cero. `CPU` tiempo de cuenta no se restablece si el proceso continúa tratando de utilizar el `CPU` pero está predefinido, su rebanada de tiempo expira, o llama `sched_yield(2)`.

: Al llegar al límite suave, el proceso se envía una señal `SIGXCPU`. Si el proceso atrapa o ignora esta señal y continúa consumiendo `CPU` tiempo, entonces `SIGXCPU` se generará una vez cada segundo hasta que se llegue al límite duro, en cuyo punto se envía el proceso una señal `SIGKILL`.

: El uso previsto de este límite es detener un proceso de tiempo real de fuga de bloquear el sistema.

: Para más detalles sobre políticas de programación en tiempo real, consulte `sched(7)`

`RLIMIT_SIGPENDING` (desde Linux 2.6.8)

: Este es un límite en el número de señales que pueden ser consultadas para el ID de usuario real del proceso invocante. Tanto las señales estándar como en tiempo real se cuentan con el propósito de comprobar este límite. Sin embargo, el límite se aplica sólo para `sigqueue(3)`; siempre es posible utilizar `kill(2)` para colar una instancia de cualquiera de las señales que no están ya solicitadas al proceso.

`RLIMIT_STACK`

: Este es el tamaño máximo de la pila de proceso, en bytes. Al llegar a este límite, se genera una señal `SIGSEGV`. Para manejar esta señal, un proceso debe emplear una pila de señal alternativa (`sigaltstack(2)`).

: Desde Linux 2.6.23, este límite también determina la cantidad de espacio utilizado para los argumentos de línea de comandos y variables de entorno del proceso; para más detalles, véase `execve(2)`.

### `prlimit()`

La llamada al sistema `prlimit()` específica para Linux combina y extiende la funcionalidad de `setrlimit()` y `getrlimit()`. Se puede utilizar tanto para establecer como para obtener los límites de recursos de un proceso arbitrario.

El argumento `resource` tiene el mismo significado que para `setrlimit()` y `getrlimit()`.

Si el argumento `new_limit` no es `NULL`, entonces la estructura `rlimit` a la que apunta se utiliza para establecer nuevos valores para los límites suaves y duros para `resource`. Si el argumento `old_limit` no es `NULL`, entonces una exitosa llamada a `prlimit()` coloca los límites anteriores suaves y duros para `resource` en la estructura `rlimit` apuntada por `old_limit`.

El argumento `pid` especifica el ID del proceso en el que se debe operar la llamada. Si `pid` es 0, entonces la llamada se aplica al proceso invocante. Para configurar o obtener los recursos de un proceso distinto a él, el callador debe tener la capacidad `CAP_SYS_RESOURCE` en el espacio de nombres de usuario del proceso cuyos límites de recursos se están cambiando, o el grupo de ID real, efectivo y guardado del proceso de identificación real debe coincidir con el ID de usuario real debe coincidir con el ID de grupo real del callador.

## Valor de retorno

En caso de éxito, estos sistemas llaman a devolver 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Un argumento puntero apunta a una ubicación fuera del espacio de dirección accesible.

`EINVAL`

: El valor especificado en `resource` no es válido; o, para `setrlimit()` o `prlimit()`: `rlim->rlim_cur` era mayor que `rlim->rlim_max`.

`EPERM`

: Un proceso no privilegiado trató de elevar el límite difícil; la capacidad `CAP_SYS_RESOURCE` es necesaria para hacerlo.

`EPERM`

: El callador trató de aumentar el límite duro `RLIMIT_NOFILE` por encima del máximo definido por `/proc/sys/fs/nr_open` (ver `proc(5)`)

`EPERM`

: (`prlimit()`) El proceso de convocatoria no tuvo permiso para establecer límites para el proceso especificado por `pid`.

`ESRCH`

: No se pudo encontrar un proceso con la identificación especificada en `pid`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| getrlimit (), setrlimit (), prlimit () | Seguridad de los panes | MT-Safe |

## Estándares

`getrlimit()`

`setrlimit()`

: `POSIX.1`-2024.

`prlimit()`

: Linux.

`RLIMIT_MEMLOCK` y `RLIMIT_NPROC` derivan de `BSD` y no se especifican en `POSIX.1`; están presentes en los BSD y Linux, pero en pocas otras implementaciones. `RLIMIT_RSS` deriva de `BSD` y no se especifica en `POSIX.1`; no obstante, está presente en la mayoría de implementaciones. `RLIMIT_MSGQUEUE`, `RLIMIT_NICE`, `RLIMIT_RTPRIO`, `RLIMIT_RTTIME`, y `RLIMIT_SIGPENDING` son Linux-specific

## Historia

`getrlimit()`

`setrlimit()`

: 4.3BSD, SVr4, SUSv1, `POSIX.1`-2001 `XSI`, `POSIX.1`-2024.

`prlimit()`

: Linux 2.6.36, glibc 2.13.

## Notas

Un proceso de niño creado a través de `fork(2)` hereda los límites de recursos de sus padres. Los límites de recursos se conservan a través de `execve(2)`.

Los límites de recursos son atributos de procesamiento per cápita que son compartidos por todos los hilos en un proceso.

La reducción del límite suave para un recurso por debajo del consumo actual del proceso de ese recurso tendrá éxito (pero evitará que el proceso siga aumentando su consumo del recurso).

Se pueden establecer los límites de recursos de la cáscara utilizando el comando integrado `ulimit` (`limit` en `csh(1)`). Los límites de recursos de la cáscara son heredados por los procesos que crea para ejecutar comandos.

Desde Linux 2.6.24, los límites de recursos de cualquier proceso pueden ser inspeccionados a través de `/proc/`pid`/limits`; véase `proc(5)`.

Los sistemas antiguos proporcionaron una función `vlimit()` con un propósito similar a `setrlimit()`. Para compatibilidad atrasada, glibc también proporciona `vlimit()`. Todas las nuevas aplicaciones deben ser escritas usando `setrlimit()`.

### C biblioteca/borrecimiento `ABI` diferencias

Desde glibc 2.13, las funciones glibc `getrlimit()` y `setrlimit()` wrapper ya no invocan las llamadas correspondientes del sistema, sino que emplean `prlimit()`, por las razones descritas en `BUGS`.

El nombre de la función de envoltura glibc es `prlimit()`; la llamada al sistema subyacente es `prlimit64()`.

## Fallos

En núcleos Linux más antiguos, las señales `SIGXCPU` y `SIGKILL` entregadas cuando un proceso encontró los límites suaves y duros `RLIMIT_CPU` fueron entregadas una (`CPU`) segunda más tarde de lo que deberían haber sido. Esto fue fijado en Linux 2.6.8.

En Linux 2.6.x kernels antes de Linux 2.6.17, un límite `RLIMIT_CPU` de 0 es mal tratado como "no límite" (como `RLIM_INFINITY`). Desde Linux 2.6.17, establecer un límite de 0 tiene un efecto, pero en realidad es tratado como un límite de 1 segundo.

Un error de kernel significa que `RLIMIT_RTPRIO` no trabaja en Linux 2.6.12; el problema se fija en Linux 2.6.13.

En Linux 2.6.12, hubo un desajuste entre los rangos prioritarios devueltos por `getpriority(2)` y `RLIMIT_NICE`. Esto tuvo el efecto de que el techo real para el buen valor se calculó como `19 - rlim_cur`. Esto se fijó en Linux 2.6.13.

Desde Linux 2.6.12, si un proceso alcanza su límite suave `RLIMIT_CPU` y tiene un manejador instalado para `SIGXCPU`, entonces, además de invocar el manejador de señal, el núcleo aumenta el límite suave por un segundo. Este comportamiento repite si el proceso continúa consumiendo `CPU` tiempo, hasta que se alcanza el límite duro, en qué punto el proceso es asesinado. Otras implementaciones no cambian el límite `RLIMIT_CPU` de comportamiento suave de esta manera, Las aplicaciones portátiles deben evitar confiar en este comportamiento específico de Linux. El límite `RLIMIT_RTTIME` específico de Linux muestra el mismo comportamiento cuando se encuentra el límite suave.

Los kernels antes de Linux 2.4.22 no diagnosticaron el error `EINVAL` para `setrlimit()` cuando `rlim->rlim_cur` era mayor que `rlim->rlim_max`.

Linux no devuelve un error cuando un intento de establecer `RLIMIT_CPU` ha fallado, por razones de compatibilidad.

### Representación de valores "grandes" límite de recursos en plataformas 32-bit

El glibc `getrlimit()` y `setrlimit()` funciones de envoltura usan un 64-bito `rlim_t` tipo de datos, incluso en 32- plataformas de bits. `rlim_t` tipo de datos usado en el `getrlimit()` y `setrlimit()` llamadas de sistema es un (32-bit) no firmado largo. Además, en Linux, el núcleo representa límites de recursos en 32-bit plataformas como no firmadas largas. Sin embargo, a 32- tipo de datos bit no es lo suficientemente ancho. El límite más pertinente aquí es `RLIMIT_FSIZE`, que especifica el tamaño máximo al que puede crecer un archivo: para ser útil, este límite debe ser representado usando un tipo que es tan ancho como el tipo utilizado para representar los offsets de archivos —es decir, tan ancho como un 64-bit `off_t` (asumiendo un programa compilado con `_FILE_OFFSET_BITS=64`).

Para trabajar en torno a esta limitación del núcleo, si un programa trató de establecer un límite de recursos a un valor mayor de lo que puede ser representado en un 32-bit sin señalización largo, entonces la función glibc `setrlimit()` wrapper convirtió silenciosamente el valor límite a `RLIM_INFINITY`. En otras palabras, el ajuste de límite de recursos solicitado fue ignorado silenciosamente.

Desde glibc 2.13, glibc funciona alrededor de las limitaciones de las llamadas `getrlimit()` y `setrlimit()`s implementando `setrlimit()` y `getrlimit()` como funciones de envoltura que llaman `prlimit()`.

## Ejemplos

El programa que figura a continuación muestra el uso de `prlimit()`.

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
