# mlock(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mlock.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y pruebas de residencia en RAM](auditoria-semantica/cotejo-directo-068.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Thomas Kuhn; Copyright 2004, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/mlock.2`; SHA-256 `6e72edb4e7efe7cdda04de608e2458536ffa69954acde03d701bf34d37b94184`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`mlock, mlock2, munlock, mlockall, munlockall` - bloquear y desbloquear la memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
int mlock(size_t size;
          const void addr[size], size_t size);
int mlock2(size_t size;
          const void addr[size], size_t size, unsigned int flags);
int munlock(size_t size;
          const void addr[size], size_t size);
```

```
int mlockall(int flags);
int munlockall(void);
```

## Descripción

`mlock()`, `mlock2()` y `mlockall()` bloquean en RAM la totalidad o una parte del espacio de direcciones virtuales del proceso que llama. Así se impide que esa memoria pase al área de intercambio.

`munlock()` y `munlockall()` realizan la operación inversa. Desbloquean la totalidad o una parte del espacio de direcciones virtuales del proceso para que el gestor de memoria del núcleo pueda volver a trasladar al área de intercambio las páginas del intervalo especificado cuando lo necesite.

El bloqueo y el desbloqueo se realizan por páginas completas.

### `mlock()`, `mlock2()` y `munlock()`

`mlock()` bloquea las páginas del intervalo de `size` bytes que comienza en `addr`. Cuando la llamada termina con éxito, todas las páginas que contienen alguna parte del intervalo residen en RAM y se garantiza que permanecerán en ella hasta que se desbloqueen.

`mlock2()` también bloquea las páginas del intervalo de `size` bytes que comienza en `addr`. El estado de las páginas al terminar la llamada con éxito depende del argumento `flags`.

El argumento `flags` puede valer 0 o tomar el valor de la siguiente constante.

`MLOCK_ONFAULT`

: Bloquea las páginas que ya residen en RAM y marca todo el intervalo para que las demás se bloqueen cuando se carguen al resolver un fallo de página.

Si `flags` vale 0, `mlock2()` se comporta exactamente igual que `mlock()`.

`munlock()` desbloquea las páginas del intervalo de `size` bytes que comienza en `addr`. A partir de ese momento, el núcleo puede volver a trasladar al espacio de intercambio externo todas las páginas que contengan alguna parte del intervalo.

### `mlockall()` y `munlockall()`

`mlockall()` permite bloquear todas las páginas mapeadas en el espacio de direcciones del proceso que llama. Esto incluye las páginas de los segmentos de código, datos y pila, las bibliotecas compartidas, los datos del núcleo en el espacio de usuario, la memoria compartida y los archivos mapeados en memoria. Al bloquear todos los mapeos actuales sin diferir la carga, se garantiza que, al terminar la llamada con éxito, todas las páginas mapeadas residen en RAM y permanecerán en ella hasta que se desbloqueen.

El argumento `flags` se forma combinando una o más de las constantes siguientes mediante una operación OR bit a bit.

`MCL_CURRENT`

: Bloquea todas las páginas que ya están mapeadas en el espacio de direcciones del proceso.

`MCL_FUTURE`

: Bloquea todas las páginas que se mapeen en el futuro en el espacio de direcciones del proceso. Por ejemplo, las que se necesiten al crecer el montículo (heap) o la pila, y las de nuevos archivos mapeados en memoria o nuevas regiones de memoria compartida.

`MCL_ONFAULT` (desde Linux 4.4)

: Debe combinarse con `MCL_CURRENT`, con `MCL_FUTURE` o con ambos. Marca los mapeos actuales, los futuros o ambos para que las páginas se bloqueen cuando se incorporen a la memoria al resolver un fallo de página.

: Con `MCL_CURRENT`, se bloquean todas las páginas presentes y `mlockall()` no provoca fallos de página para cargar las ausentes. Con `MCL_FUTURE`, los nuevos mapeos quedan marcados para bloquear sus páginas cuando se carguen, sin que el bloqueo obligue a cargarlas al crear el mapeo.

Si se ha especificado `MCL_FUTURE`, una llamada posterior, por ejemplo a `mmap(2)`, `sbrk(2)` o `malloc(3)`, puede fallar si el número de bytes bloqueados fuera a superar el máximo permitido (véase «Límites y permisos»). En esas mismas circunstancias también puede fallar el crecimiento de la pila. El núcleo denegará la ampliación y enviará al proceso la señal `SIGSEGV`.

`munlockall()` desbloquea todas las páginas mapeadas en el espacio de direcciones del proceso que llama.

## Valor de retorno

En caso de éxito, estas llamadas al sistema devuelven 0. En caso de error, devuelven -1, establecen `errno` para indicar la causa y dejan intactos los bloqueos del espacio de direcciones del proceso.

## Errores

`EAGAIN`

: Con `mlock()`, `mlock2()` o `munlock()`, no se pudo bloquear una parte o la totalidad del intervalo indicado.

`EINVAL`

: Con `mlock()`, `mlock2()` o `munlock()`, el resultado de `addr + size` fue menor que `addr`, por ejemplo, debido a un desbordamiento de la suma.

`EINVAL`

: En `mlock2()`, se especificaron indicadores desconocidos en `flags`.

`EINVAL`

: En `mlockall()`, se especificaron indicadores desconocidos en `flags` o se indicó `MCL_ONFAULT` sin incluir ni `MCL_FUTURE` ni `MCL_CURRENT`.

`EINVAL`

: En sistemas distintos de Linux que exigen alineación, `addr` no era múltiplo del tamaño de página.

`ENOMEM`

: Con `mlock()`, `mlock2()` o `munlock()`, parte del intervalo indicado no corresponde a páginas mapeadas en el espacio de direcciones del proceso.

`ENOMEM`

: Con `mlock()`, `mlock2()` o `munlock()`, bloquear o desbloquear la región haría que el número total de mapeos con atributos distintos superase el máximo permitido. Por ejemplo, desbloquear un intervalo interior de un mapeo bloqueado daría lugar a tres mapeos, uno bloqueado en cada extremo y otro desbloqueado en el centro.

`ENOMEM`

: Desde Linux 2.6.9, el proceso tenía un límite flexible `RLIMIT_MEMLOCK` distinto de cero e intentó bloquear más memoria de la permitida. Este límite no se aplica a los procesos con la capacidad `CAP_IPC_LOCK`.

`ENOMEM`

: En Linux 2.4 y versiones anteriores, el proceso intentó bloquear más de la mitad de la RAM.

`EPERM`

: El proceso carece de la capacidad `CAP_IPC_LOCK` que requiere la operación solicitada.

`EPERM`

: En Linux 2.6.8 y versiones anteriores, el proceso que llamó a `munlockall()` carecía de la capacidad `CAP_IPC_LOCK`.

## Versiones

### Linux

En Linux, `mlock()`, `mlock2()` y `munlock()` redondean automáticamente `addr` hacia abajo hasta el comienzo de la página que contiene esa dirección. POSIX.1 permite que las implementaciones de `mlock()` y `munlock()` exijan que `addr` esté alineada con el comienzo de una página. Las aplicaciones portables deben asegurarse de ello.

En Linux, el campo `VmLck` de `/proc/<pid>/status` indica cuántos kilobytes de memoria ha bloqueado el proceso con ese PID mediante `mlock()`, `mlock2()`, `mlockall()` o `mmap(2)` con `MAP_LOCKED`.

> **Nota de cotejo.** Con bloqueo diferido, `VmLck` puede contabilizar páginas que todavía no residen en RAM. Véase la [comparación con mincore(2)](auditoria-semantica/cotejo-directo-068.md).

## Estándares

`mlock()`

`munlock()`

`mlockall()`

`munlockall()`

: POSIX.1-2024.

`mlock2()`

: Linux.

En los sistemas POSIX que disponen de `mlock()` y `munlock()`, la cabecera `<unistd.h>` define `_POSIX_MEMLOCK_RANGE`. El tamaño de página en bytes se puede obtener de la constante `PAGESIZE` de `<limits.h>`, si está definida, o mediante `sysconf(_SC_PAGESIZE)`.

En los sistemas POSIX que disponen de `mlockall()` y `munlockall()`, la cabecera `<unistd.h>` define `_POSIX_MEMLOCK` con un valor mayor que 0. Véase también `sysconf(3)`.

## Historia

`mlock()`

`munlock()`

`mlockall()`

`munlockall()`

: SVr4, POSIX.1-1996.

`mlock2()`

: Linux 4.4, glibc 2.27.

## Notas

Las dos aplicaciones principales del bloqueo de memoria son los algoritmos en tiempo real y el tratamiento de datos que requieren un alto grado de seguridad. Las aplicaciones en tiempo real necesitan tiempos de ejecución deterministas. La paginación, al igual que la planificación de tareas, es una causa importante de retrasos imprevistos. Estas aplicaciones suelen seleccionar también un planificador de tiempo real mediante `sched_setscheduler(2)`.

Los programas de seguridad criptográfica suelen almacenar en estructuras de datos información sensible, como contraseñas o claves secretas. La paginación podría trasladar estos datos a un medio de intercambio persistente, donde un atacante podría acceder a ellos mucho después de que el programa los hubiera borrado de la RAM y hubiera terminado. Conviene recordar que la suspensión a disco de los portátiles y de algunos equipos de sobremesa guarda en disco una copia de la RAM del sistema, incluso si hay bloqueos de memoria.

Los procesos en tiempo real que usan `mlockall()` para evitar retrasos por fallos de página deben reservar suficientes páginas de pila bloqueadas antes de entrar en la sección con requisitos temporales críticos. Así se evita que las llamadas a funciones provoquen fallos de página. Para ello se puede llamar a una función que reserve una variable automática suficientemente grande, por ejemplo un vector, y escriba en la memoria que ocupa para acceder a las páginas de la pila. De ese modo se mapean suficientes páginas de pila y se pueden bloquear en RAM. Estas escrituras preparatorias evitan incluso los fallos de página por copia en escritura en la sección crítica.

El hijo creado por `fork(2)` no hereda los bloqueos de memoria. Estos se eliminan automáticamente durante `execve(2)` o al terminar el proceso. El hijo tampoco hereda las opciones `MCL_FUTURE` y `MCL_FUTURE | MCL_ONFAULT` de `mlockall()`, que también se borran durante `execve(2)`.

`fork(2)` prepara el espacio de direcciones para la copia en escritura. Por ello, una escritura posterior en una página sujeta a copia provocará un fallo de página que puede introducir una latencia elevada en un proceso en tiempo real. Es crucial evitar `fork(2)` después de `mlockall()` o `mlock()` en este contexto, incluso desde un hilo de baja prioridad si en el mismo proceso hay otro hilo de prioridad elevada.

Al desmapear un intervalo de direcciones mediante `munmap(2)`, se elimina automáticamente su bloqueo.

Los bloqueos de memoria no se acumulan. Si se bloquean varias veces las mismas páginas mediante `mlock()`, `mlock2()` o `mlockall()`, basta una sola llamada a `munlock()` sobre el intervalo correspondiente o a `munlockall()` para desbloquearlas. Las páginas mapeadas en varias direcciones o por varios procesos permanecen bloqueadas en RAM mientras al menos una de esas direcciones o uno de esos procesos mantenga el bloqueo.

Si después de llamar a `mlockall()` con `MCL_FUTURE` se vuelve a llamar a `mlockall()` sin ese indicador, se pierden los efectos de `MCL_FUTURE`.

Los indicadores `MLOCK_ONFAULT` de `mlock2()` y `MCL_ONFAULT` de `mlockall()` permiten bloquear memoria de forma eficiente cuando una aplicación solo accede a una pequeña parte de las páginas de un mapeo grande. En esos casos, bloquear de inmediato todas las páginas tendría un coste considerable.

### Límites y permisos

En Linux 2.6.8 y versiones anteriores, el proceso necesitaba la capacidad `CAP_IPC_LOCK` para bloquear memoria. El límite flexible `RLIMIT_MEMLOCK` fijaba la cantidad máxima que podía bloquear.

Desde Linux 2.6.9, los procesos con esa capacidad pueden bloquear memoria sin límite de cantidad. El límite flexible `RLIMIT_MEMLOCK` determina cuánta memoria puede bloquear un proceso sin ese privilegio.

## Fallos

En Linux 4.8 y versiones anteriores, el núcleo contabilizaba incorrectamente la memoria bloqueada de los procesos sin `CAP_IPC_LOCK`. Si la región indicada por `addr` y `size` se solapaba con un bloqueo existente, los bytes ya bloqueados de la zona común se contaban dos veces al comprobar el límite. El total calculado podía superar indebidamente `RLIMIT_MEMLOCK` y hacer que `mlock()` y `mlock2()` rechazaran solicitudes que debían haber prosperado. El fallo se corrigió en Linux 4.9.

En la serie Linux 2.4, hasta la versión 2.4.17 inclusive, un fallo hacía que el hijo heredase a través de `fork(2)` el indicador `MCL_FUTURE` de `mlockall()`. Se corrigió en Linux 2.4.18.

Desde Linux 2.6.9, si un proceso privilegiado llama a `mlockall(MCL_FUTURE)` y después pierde la capacidad `CAP_IPC_LOCK`, por ejemplo al establecer un UID efectivo distinto de cero, las asignaciones de memoria posteriores, como las realizadas con `mmap(2)` o `brk(2)`, fallarán si se alcanza el límite `RLIMIT_MEMLOCK`.

## Véase también

`mincore(2)`, `mmap(2)`, `setrlimit(2)`, `shmctl(2)`, `sysconf(3)`, `proc(5)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
