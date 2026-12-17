# semctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/semctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/semctl.2`; SHA-256 `1fc9b67da35b88c6575c85ca9dd15b37b35ee666a716899fc4bc6fa18ade0434`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`semctl` - Operaciones de control de semaforos del sistema V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/sem.h>
```

```
int semctl(int semid, int semnum, int op, ...);
```

## Descripción

`semctl()` realiza la operación de control especificada por `op` en el conjunto de semaforo del Sistema V identificado por `semid`, o en el semaforo `semnum`-th de ese conjunto. (Los semaforos en un conjunto se numeran a partir de 0.)

Esta función tiene tres o cuatro argumentos, dependiendo de `op`. Cuando hay cuatro, el cuarto tiene el tipo de semun sindical. El programa de llamadas debe definir este sindicato de la siguiente manera:

```
union semun {

    int              val;    /* Value for SETVAL */

    struct semid_ds *buf;    /* Buffer for IPC_STAT, IPC_SET */

    unsigned short  *array;  /* Array for GETALL, SETALL */

    struct seminfo  *__buf;  /* Buffer for IPC_INFO

                                (Linux-specific) */
};
```

La estructura de datos `semid_ds` se define en `<sys/sem.h>` como sigue:

```
struct semid_ds {

    struct ipc_perm sem_perm;  /* Ownership and permissions */

    time_t          sem_otime; /* Last semop time */

    time_t          sem_ctime; /* Creation time/time of last

                                  modification via semctl() */

    unsigned long   sem_nsems; /* # of semaphores in set */
};
```

Los campos de la estructura `semid_ds` son los siguientes:

`sem_perm`

: Esta es una estructura `ipc_perm` (ver abajo) que especifica los permisos de acceso en el conjunto de semáforos.

`sem_otime`

: Hora de última llamada al sistema `semop(2)`.

`sem_ctime`

: Tiempo de creación de conjunto de semaforas o tiempo de última `semctl()` `IPCSET`, `SETVAL`, o `SETALL` operación.

`sem_nsems`

: Número de semaforas en el set. Cada semaforo del conjunto es referenciado por un entero no negativo que va desde `0` hasta `sem_nsems-1`.

La estructura `ipc_perm` se define como sigue (los campos destacados se establecen utilizando `IPC_SET`):

```
struct ipc_perm {

    key_t          __key; /* Key supplied to semget(2) */

    uid_t          uid;   /* Effective UID of owner */

    gid_t          gid;   /* Effective GID of owner */

    uid_t          cuid;  /* Effective UID of creator */

    gid_t          cgid;  /* Effective GID of creator */

    unsigned short mode;  /* Permissions */

    unsigned short __seq; /* Sequence number */
};
```

Los bits 9 menos significativos del campo `mode` de la estructura `ipc_perm` definen los permisos de acceso para el segmento de memoria compartida. Los bits de permiso son los siguientes:

|  |  |
| --- | --- |
| 0400 | Lea por usuario |
| 0200 | Escriba por usuario |
| 0040 | Leer por grupo |
| 0020 | Escribir por grupo |
| 0004 | Leer por otros |
| 0002 | Escribir por otros |

En efecto, "escribir" significa "alter" para un conjunto de semaforas. Bits 0100, 0010, y 0001 (los bits de ejecución) no son utilizados por el sistema.

Valores válidos para `op` son:

`IPC_STAT`

: Copiar información de la estructura de datos del núcleo asociada a `semid` en la estructura `semid_ds` señalada por `arg.buf`. Se ignora el argumento `semnum`. El proceso invocante debe haber leído el permiso en el conjunto de semaforas.

`IPC_SET`

: Escriba los valores de algunos miembros de la estructura `semid_ds` apuntada por `arg.buf` a la estructura de datos del núcleo asociada con este conjunto de semaforas, actualizando también su `sem_ctime` miembro.

: Los siguientes miembros de la estructura se actualizan: `sem_perm.uid`, `sem_perm.gid`, y (los bits menos significativos 9) `sem_perm.mode`.

: El efectivo `UID` del proceso de convocatoria debe corresponder al propietario (`sem_perm.uid`) o creador (`sem_perm.cuid`) del conjunto de semaforas, o el callador debe ser privilegiado. El argumento `semnum` es ignorado.

`IPC_RMID`

: Retirar inmediatamente el conjunto de semaforas, despertando todos los procesos bloqueados en `semop(2)` llamadas al conjunto (con un error de retorno y `errno` establecido `EIDRM`). El ID de usuario eficaz del proceso invocante debe coincidir con el creador o propietario del conjunto de semaforas, o el callador debe ser privilegiado. `semnum` es ignorado.

`IPC_INFO` (Linux-specific)

: Información de retorno sobre límites y parámetros de semaforo a nivel de todo el sistema en la estructura apuntada por `arg.__buf`. Esta estructura es de tipo `seminfo`, definida en `<sys/sem.h>` si se define la macro de prueba de características `_GNU_SOURCE`:

:

```
struct seminfo {

    int semmap;  /* Number of entries in semaphore

                    map; unused within kernel */

    int semmni;  /* Maximum number of semaphore sets */

    int semmns;  /* Maximum number of semaphores in all

                    semaphore sets */

    int semmnu;  /* System-wide maximum number of undo

                    structures; unused within kernel */

    int semmsl;  /* Maximum number of semaphores in a

                    set */

    int semopm;  /* Maximum number of operations for

                    semop(2) */

    int semume;  /* Maximum number of undo entries per

                    process; unused within kernel */

    int semusz;  /* Size of struct sem_undo */

    int semvmx;  /* Maximum semaphore value */

    int semaem;  /* Max. value that can be recorded for

                    semaphore adjustment (SEM_UNDO) */
};
    
```

: La `semmsl`, `semmns`, `semopm`, y `semmni` configuración se pueden cambiar a través de `/proc/sys/kernel/sem`; ver `proc(5)` para más detalles.

`SEM_INFO` (Linux-specific)

: Regrese una estructura `seminfo` que contiene la misma información que para `IPC_INFO`, excepto que los siguientes campos se devuelven con información sobre los recursos del sistema consumidos por semaforres: el campo `semusz` devuelve el número de conjuntos de semaforas que existen actualmente en el sistema; y el campo `semaem` devuelve el número total de semaforas en todos los conjuntos de semaforas del sistema.

`SEM_STAT` (Linux-specific)

: Devuelve una estructura `semid_ds` como para `IPC_STAT`. Sin embargo, el argumento `semid` no es un identificador semaforo, sino un índice en la matriz interna del núcleo que mantiene información sobre todos los conjuntos de semaforo en el sistema.

`SEM_STAT_ANY` (Linux-specific, desde Linux 4.17)

: Devuelve una estructura `semid_ds` como para `SEM_STAT`. Sin embargo, `sem_perm.mode` no se registra para acceder a la lectura para `semid`, lo que significa que cualquier usuario puede emplear esta operación (como cualquier usuario puede leer `/proc/sysvipc/sem` para obtener la misma información).

`GETALL`

: Regresar `semval` (es decir, el valor actual) para todos los semaforos del set en `arg.array`. Se ignora el argumento `semnum`. El proceso invocante debe haber leído el permiso en el conjunto de semaforas.

`GETNCNT`

: Devuelve el valor `semncnt` para el semaforo `semnum`-th del conjunto (es decir, el número de procesos que esperan el valor del semaforo para aumentar).El proceso invocante debe haber leído el permiso en el conjunto de semáforos.

`GETPID`

: Devuelve el valor `sempid` para el semaforo `semnum`-th del set. Este es el `PID` del proceso que por última vez realizó una operación en ese semaforo (pero vea `VERSIONS`).El proceso invocante debe haber leído el permiso en el conjunto de semáforos.

`GETVAL`

: Regresar `semval` (es decir, el valor semaforo) para el semaforo `semnum`-th del conjunto. El proceso invocante debe haber leído el permiso en el conjunto de semaforas.

`GETZCNT`

: Devuelve el valor `semzcnt` para el semaforo `semnum`-th del conjunto (es decir, el número de procesos que esperan que el valor semaforo se convierta en 0). El proceso invocante debe haber leído el permiso en el conjunto de semaforas.

`SETALL`

: Establece los valores `semval` de todos los semáforos del conjunto usando `arg.array` y actualiza el miembro `sem_ctime` de la estructura `semid_ds` asociada. Se eliminan las entradas de deshacer (véase `semop(2)`) de los semáforos modificados en todos los procesos. Si los cambios de valor permiten continuar llamadas `semop(2)` bloqueadas en otros procesos, se despierta a esos procesos. Se ignora el argumento `semnum`. El proceso invocante debe poseer permiso de modificación (escritura) sobre el conjunto de semáforos.

`SETVAL`

: Establece el valor del semáforo (`semval`) en `arg.val` para el semáforo de índice `semnum` del conjunto, actualizando asimismo el miembro `sem_ctime` de la estructura `semid_ds` asociada. Se eliminan las entradas de deshacer de los semáforos modificados en todos los procesos. Si los cambios permiten continuar llamadas `semop(2)` bloqueadas en otros procesos, se despierta a esos procesos. El proceso invocante debe tener permiso de modificación sobre el conjunto de semáforos.

## Valor de retorno

En cuanto al éxito, `semctl()` devuelve un valor no negativo dependiendo de `op` como sigue:

`GETNCNT`

: el valor de `semncnt`.

`GETPID`

: el valor de `sempid`.

`GETVAL`

: el valor de `semval`.

`GETZCNT`

: el valor de `semzcnt`.

`IPC_INFO`

: el índice de la entrada más alta utilizada en la matriz interna del núcleo registra información sobre todos los conjuntos de semaforo. (Esta información se puede utilizar con operaciones repetidos `SEM_STAT` o `SEM_STAT_ANY` para obtener información sobre todos los conjuntos de semaforo en el sistema.)

`SEM_INFO`

: en cuanto a `IPC_INFO`.

`SEM_STAT`

: el identificador del conjunto de semaforas cuyo índice se dio en `semid`.

`SEM_STAT_ANY`

: en cuanto a `SEM_STAT`.

Todos los otros valores `op` retornan 0 en el éxito.

Al fallo, `semctl()` devuelve -1 y establece `errno` para indicar el error.

## Errores

`EACCES`

: El argumento `op` tiene uno de los valores `GETALL`, `GETPID`, `GETVAL`, `GETNCNT`, `GETZCNT`, `IPC_STAT`, `SEM_STAT`, `SEM_STAT_ANY`, `SETALL`, o `SETVAL` y el proceso invocante no tiene los permisos requeridos en el conjunto de semaforas y no tiene el `CAP_IPC_OWNER` la capacidad en el espacio de nombres de usuario que gobierna su `IPC` Namespace.

`EFAULT`

: La dirección señalada por `arg.buf` o `arg.array` no es accesible.

`EIDRM`

: El conjunto de semáforos fue eliminado.

`EINVAL`

: Valor inválido para `op` o `semid`. O: para una operación `SEM_STAT`, el valor índice especificado en `semid` se refiere a una ranura de array que actualmente no se utiliza.

`EPERM`

: El argumento `op` tiene el valor `IPC_SET` o `IPC_RMID` pero el ID de usuario eficaz del proceso invocante no es el creador (como se encuentra en `sem_perm.cuid`) o el propietario (como se encuentra en `sem_perm.uid`) del conjunto de semaforas, y el proceso no tiene la capacidad `CAP_SYS_ADMIN`.

`ERANGE`

: El argumento `op` tiene el valor `SETALL` o `SETVAL` y el valor a el que se va a establecer `semval` (para alguna semafora del set) es inferior a 0 o superior al límite de implementación `SEMVMX`.

## Versiones

`POSIX.1` especifica que el campo `sem_nsems` de la estructura `semid_ds` es de tipo `unsigned short`, tal como está definido en la mayoría de los otros sistemas. También se definía así en Linux 2.2 y anteriores, pero desde Linux 2.4 es de tipo `unsigned long`.

### El valor sempid

`POSIX.1` define `sempid` como el "proceso ID de [la] última operación" en un semaforo, y señala explícitamente que este valor se establece por una exitosa llamada `semop(2)`, con la implicación de que ninguna otra interfaz afecta el valor `sempid`.

Mientras que algunas implementaciones se conforman con el comportamiento especificado en `POSIX.1`, otros no. (La culpa aquí probablemente se encuentra con `POSIX.1` en la medida en que probablemente no pudo capturar toda la gama de comportamientos de implementación existentes.) Varias otras implementaciones también actualizan `sempid` para las otras operaciones que actualizan el valor de un semaforo: el `SETVAL` y `SETALL` operaciones, así como los ajustes semaforos realizados en la terminación del proceso como consecuencia del uso del `SEM_UNDO` indicador (véase el anexo) `semop(2)`).

Linux también actualiza `sempid` para operaciones `SETVAL` y ajustes de semaforo. Sin embargo, algo inconsistente, hasta e incluyendo Linux 4.5, el kernel no actualizó `sempid` para operaciones `SETALL`. Esto fue rectificado en Linux 4.6.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`2001, SVr4.

Varios campos en a `struct semid_ds` fueron escritos como `short` bajo Linux 2.2 y se han convertido en `long` bajo Linux 2.4. Para aprovechar esto, una recompilación bajo glibc-2.1.91 o posterior debe bastar. (El núcleo distingue las llamadas antiguas y nuevas de un indicador `IPC_64` en `op`.)

En algunas versiones anteriores de glibc, el sindicato `semun` se definió en `<sys/sem.h>`, pero `POSIX.1` requiere que el callador defina este sindicato. En versiones de glibc donde este sindicato no se define, el macro `_SEM_SEMUN_UNDEFINED` se define en `<sys/sem.h>`.

## Notas

Las operaciones `IPC_INFO`, `SEM_STAT` y `SEM_INFO` son utilizadas por el programa `ipcs(1)` para proporcionar información sobre recursos asignados. En el futuro, pueden modificarse o trasladarse a una interfaz de sistema de archivos `/proc`.

El siguiente límite de sistema en conjuntos de semaforas afecta a una llamada `semctl()`:

`SEMVMX`

: Valor máximo para `semval`: dependiente de la implementación (32767).

Para mayor portabilidad, es mejor llamar siempre a `semctl()` con cuatro argumentos.

## Ejemplos

Vea `shmop(2)`.

## Véase también

`ipc(2)`, `semget(2)`, `semop(2)`, `capabilities(7)`, `sem_overview(7)`, `sysvipc(7)`
