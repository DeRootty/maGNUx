# mlock(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mlock.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`mlock()`, `mlock2()`, y `mlockall()` bloquear parte o todo el espacio de dirección virtual del proceso invocante a `RAM`, evitando que la memoria sea anotada a la zona de intercambio.

`munlock()` y `munlockall()` realizan la operación transversal, desbloqueando parte o todo el espacio de dirección virtual del proceso invocante, de modo que las páginas del rango de dirección virtual especificado puedan ser intercambiadas de nuevo si es requerido por el administrador de memoria del núcleo.

El bloqueo de memoria y el desbloqueo se realizan en unidades de páginas enteras.

### `mlock()`, `mlock2()`, y `munlock()`

`mlock()` bloquea páginas en el rango de dirección comenzando por `addr` y continuando para `size` bytes. Todas las páginas que contienen una parte del rango de dirección especificado están garantizadas para ser residentes en `RAM` cuando la llamada regrese con éxito; las páginas están garantizadas para permanecer en `RAM` hasta que se desbloquee más tarde.

`mlock2()` también bloquea páginas en el rango especificado comenzando a `addr` y continuando para `size` bytes. Sin embargo, el estado de las páginas contenidas en ese rango después de que la llamada regrese dependerá con éxito del valor en el argumento `flags`.

El argumento `flags` puede ser 0 o la siguiente constante:

`MLOCK_ONFAULT`

: Cierre páginas que actualmente son residentes y marcan todo el rango para que las páginas no residentes restantes estén cerradas cuando son pobladas por una falla de página.

Si `flags` es 0, `mlock2()` se comporta exactamente igual que `mlock()`.

`munlock()` desbloquea páginas en el rango de dirección comenzando a `addr` y continuando para `size` bytes. Después de esta llamada, todas las páginas que contienen una parte del rango de memoria especificado pueden ser trasladadas a espacio de intercambio externo de nuevo por el núcleo.

### `mlockall()` y `munlockall()`

`mlockall()` bloquea todas las páginas mapeadas en el espacio de dirección del proceso invocante. Esto incluye las páginas del segmento de código, datos y pila, así como bibliotecas compartidas, datos del núcleo del espacio de usuario, memoria compartida y archivos de memoria. Todas las páginas mapeados están garantizados para ser residentes en `RAM` cuando la llamada regrese con éxito; las páginas están garantizadas para permanecer en `RAM` hasta que más tarde desbloquee.

El argumento `flags` se construye como el bitwise OR de una o más de las siguientes constantes:

`MCL_CURRENT`

: Cierre todas las páginas que se mapean actualmente en el espacio de dirección del proceso.

`MCL_FUTURE`

: Cierre todas las páginas que se mapee en el espacio de dirección del proceso en el futuro. Éstas podrían ser, por ejemplo, nuevas páginas requeridas por un montón y pila crecientes, así como nuevos archivos de memoria o regiones de memoria compartidas.

`MCL_ONFAULT` (desde Linux 4.4)

: Usados junto con `MCL_CURRENT`, `MCL_FUTURE`, o ambos. Marcar todo el corriente (con `MCL_CURRENT`) o futuro (con `MCL_FUTURE`) asignaciones para bloquear páginas cuando se defecten. Cuando se utilizan con `MCL_CURRENT`, todas las páginas presentes están bloqueadas, pero `mlockall()` no fallará en las páginas no presentes. Cuando se utilizan con `MCL_FUTURE`, todas las asignaciones futuras serán marcadas para bloquear páginas cuando se defecten, pero no serán creadas, `MCL_ONFAULT` debe ser utilizado con `MCL_CURRENT` o `MCL_FUTURE` o ambos.

Si se ha especificado `MCL_FUTURE`, entonces una llamada posterior del sistema (por ejemplo, `mmap(2)`, `sbrk(2)`, `malloc(3)`), puede fallar si causaría que el número de bytes bloqueados supere el máximo permitido (ver abajo). En las mismas circunstancias, el crecimiento de la pila puede también fallar: el núcleo negará la expansión de la pila y entregará una señal `SIGSEGV` al proceso.

`munlockall()` desbloquea todas las páginas mapeadas en el espacio de dirección del proceso invocante.

## Valor de retorno

En caso de éxito, estos sistemas llaman a devolver 0. En caso de error, -1 es devuelto, `errno` se establece para indicar el error, y no se hacen cambios en ninguna bloqueo en el espacio de dirección del proceso.

## Errores

`EAGAIN`

: (`mlock()`, `mlock2()` y `munlock()`) No se pudo bloquear una parte o la totalidad del rango de direcciones especificado.

`EINVAL`

: (`mlock()`, `mlock2()`, y `munlock()`) El resultado de la adición `addr`+`size` fue inferior a `addr` (por ejemplo, la adición puede haber dado lugar a un desbordamiento).

`EINVAL`

: (`mlock2()`) Unknown `flags` fueron especificados.

`EINVAL`

: (`mlockall()`) Unknown `flags` fueron especificados o `MCL_ONFAULT` fue especificado sin `MCL_FUTURE` o `MCL_CURRENT`.

`EINVAL`

: (No en Linux) `addr` no era un múltiplo del tamaño de la página.

`ENOMEM`

: (`mlock()`, `mlock2()`, y `munlock()`) Algunos de los rangos de direcciones especificados no corresponden a las páginas mapeadas en el espacio de dirección del proceso.

`ENOMEM`

: (`mlock()`, `mlock2()`, y `munlock()`) La bloqueo o desbloqueo de una región daría lugar al número total de asignaciones con atributos distintos (por ejemplo, bloqueados contra desbloqueados) que superan el máximo permitido. (Por ejemplo, el desbloqueo de un rango en medio de un mapeo actualmente bloqueado daría lugar a tres asignaciones: dos cartografías bloqueadas a cada extremo y una cartografía des abiertas en el centro).

`ENOMEM`

: (Linux 2.6.9 y más tarde) el callador tenía un límite de recursos blando no cero `RLIMIT_MEMLOCK`, pero trató de bloquear más memoria que el límite permitido. Este límite no se aplica si el proceso es privilegiado (`CAP_IPC_LOCK`).

`ENOMEM`

: (Linux 2.4 y antes) el proceso invocante trató de bloquear más de la mitad de `RAM`.

`EPERM`

: El callador no tiene privilegio, pero necesita privilegio (`CAP_IPC_LOCK`) para realizar la operación solicitada.

`EPERM`

: (`munlockall()`) (Linux 2.6.8 y anterior) El callador no fue privilegiado (`CAP_IPC_LOCK`).

## Versiones

### Linux

Bajo Linux, `mlock()`, `mlock2()`, y `munlock()` redondean automáticamente `addr` hacia el límite de página más cercano. Sin embargo, la especificación `POSIX.1` de `mlock()` y `munlock()` permite una implementación para exigir que `addr` esté alineada la página, por lo que las aplicaciones portátiles deben asegurar esto.

El `VmLck` campo del campo Linux-specifico `/proc/`pid`/status` archivo muestra cuántos kilobytes de memoria el proceso con ID `PID` ha bloqueado el uso `mlock()`, `mlock2()`, `mlockall()`, y `mmap(2)` `MAP_LOCKED`.

## Estándares

`mlock()`

`munlock()`

`mlockall()`

`munlockall()`

: `POSIX.1`-2024.

`mlock2()`

: Linux.

En `POSIX` sistemas en los que se encuentran `mlock()` y `munlock()`, `_POSIX_MEMLOCK_RANGE` se define en `<unistd.h>` y el número de bytes en una página se puede determinar desde la constante `PAGESIZE` (si se define) en `<limits.h>` o llamando a `sysconf(_SC_PAGESIZE)`.

En los sistemas `POSIX` en los que se encuentran `mlockall()` y `munlockall()`, `_POSIX_MEMLOCK` se define en `<unistd.h>` a un valor mayor que 0. (Ver también `sysconf(3)`.)

## Historia

`mlock()`

`munlock()`

`mlockall()`

`munlockall()`

: SVr4, `POSIX.1`1996.

`mlock2()`

: Linux 4.4, glibc 2.27.

## Notas

El bloqueo de memoria tiene dos aplicaciones principales: algoritmos en tiempo real y procesamiento de datos de alta seguridad. Las aplicaciones en tiempo real requieren tiempo determinista, y, como programación, paging es una causa importante de retrasos inesperados de ejecución de programas. Las aplicaciones en tiempo real también cambiarán a un programador en tiempo real con `sched_setscheduler(2)`. El software de seguridad criptográfica a menudo maneja bytes críticos como contraseñas o claves secretas como estructuras de datos. Como resultado de la paging, estos secretos podrían ser transferidos a un medio de tienda de swap persistente, donde podrían ser accesibles al enemigo mucho después de que el software de seguridad haya borrado los secretos en `RAM` y terminado. (Pero tenga en cuenta que el modo de suspensión en los ordenadores portátiles y algunos ordenadores de escritorio guardará una copia de `RAM` del sistema al disco, independientemente de las bloqueos de memoria.)

Procesos en tiempo real que están utilizando `mlockall()` Para evitar retrasos en fallas de página debe reservar suficientes páginas bloqueadas antes de entrar en la sección crítica de tiempo, de modo que ninguna falla de página puede ser causada por llamadas de función. Esto se puede lograr llamando una función que asigna una variable automática suficientemente grande (un array) y escribe a la memoria ocupada por este array para tocar estas páginas de pila. De esta manera, suficientes páginas serán mapeados para la pila y se pueden bloquear en `RAM`. El dummy escribe asegura que ni siquiera se puedan producir errores de página de copia en escritura en la sección crítica.

Las bloqueos de memoria no son heredadas por un niño creado a través de `fork(2)` y se eliminan automáticamente (desbloquean) durante una `execve(2)` o cuando el proceso termina. Los ajustes `mlockall()` `MCL_FUTURE` y `MCL_FUTURE | MCL_ONFAULT` no son heredados por un niño creado a través de `fork(2)` y se limpian durante una `execve(2)`.

Tenga en cuenta que `fork(2)` preparará el espacio de dirección para una operación de copia-en-escritura. La consecuencia es que cualquier acceso de escritura que siga causará una falla de página que a su vez puede causar altas demoras para un proceso en tiempo real. Por lo tanto, es crucial no invocar `fork(2)` después de una operación `mlockall()` o `mlock()`, ni siquiera desde un hilo que se ejecuta a baja prioridad dentro de un proceso que también tiene un hilo corriendo a alta prioridad.

El bloqueo de memoria en un rango de dirección se elimina automáticamente si el rango de dirección se desmapa vía `munmap(2)`.

Las bloqueos de memoria no apilan, es decir, páginas que han sido bloqueadas varias veces por llamadas a `mlock()`, `mlock2()`, o `mlockall()` serán desbloqueadas por una sola llamada a `munlock()` para el rango correspondiente o por `munlockall()`. Páginas que se mapean a varias ubicaciones o por varios procesos permanecen encerrados en `RAM` mientras estén bloqueadas al menos en una ubicación o por lo menos un proceso.

Si una llamada a `mlockall()` que utiliza el indicador `MCL_FUTURE` es seguida por otra llamada que no especifica esta indicador, los cambios realizados por la llamada `MCL_FUTURE` se perderán.

La indicador `mlock2()` `MLOCK_ONFAULT` y el indicador `mlockall()` `MCL_ONFAULT` permiten un bloqueo de memoria eficiente para aplicaciones que tratan de grandes asignaciones donde sólo se toca una porción (pequeña) de páginas en la asignación. En tales casos, bloquear todas las páginas en una asignación incurriría en una penalización significativa para el bloqueo de memoria.

### Límites y permisos

En Linux 2.6.8 y antes, un proceso debe ser privilegiado (`CAP_IPC_LOCK`) para bloquear la memoria y el límite de recursos blando `RLIMIT_MEMLOCK` define un límite en cuanto a la memoria que el proceso puede bloquear.

Desde Linux 2.6.9, no hay límites en la cantidad de memoria que un proceso privilegiado puede bloquear y el límite de recursos blando `RLIMIT_MEMLOCK` define en cambio un límite en cuanto a la memoria un proceso no privilegiado puede bloquear.

## Fallos

En Linux 4.8 y antes, un error en la contabilidad del núcleo de memoria bloqueada para procesos no privilegiados (es decir, sin `CAP_IPC_LOCK`) significaba que si la región especificada por `addr` y `size` superaba una bloqueo existente, entonces los bytes ya bloqueados en la región superpuesta se contabilizaban dos veces al comprobar contra el límite. Tal doble contabilidad podría calcular incorrectamente un valor de "memoria total bloqueada" para el proceso que superó el límite `RLIMIT_MEMLOCK`, con el resultado de que `mlock()` y `mlock2()` fallarían en solicitudes que deberían haber tenido éxito. Este fallo fue fijado en Linux 4.9.

En Linux 2.4 serie de núcleos hasta e incluyendo Linux 2.4.17, un error causó que el indicador `mlockall()` `MCL_FUTURE` fuera heredada a través de `fork(2)`. Esto fue rectificado en Linux 2.4.18.

Desde Linux 2.6.9, si un proceso privilegiado llama a `mlockall(MCL_FUTURE)` y luego deja privilegios (perde la capacidad `CAP_IPC_LOCK` por ejemplo, estableciendo su efectiva `UID` a un valor no cero), entonces posteriores asignaciones de memoria (por ejemplo, `mmap(2)`, `brk(2)`) fallarán si se encuentra el límite de recursos `RLIMIT_MEMLOCK`.

## Véase también

`mincore(2)`, `mmap(2)`, `setrlimit(2)`, `shmctl(2)`, `sysconf(3)`, `proc(5)`, `capabilities(7)`
