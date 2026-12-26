# semctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/semctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-086](auditoria-semantica/cotejo-directo-086.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/semctl.2`; SHA-256 `1fc9b67da35b88c6575c85ca9dd15b37b35ee666a716899fc4bc6fa18ade0434`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`semctl` — operaciones de control de semáforos de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <sys/sem.h>
```

```
int semctl(int semid, int semnum, int op, ...);
```

## Descripción

`semctl()` realiza la operación de control especificada por `op` sobre el conjunto de semáforos de System V identificado por `semid`, o sobre el semáforo de índice `semnum` de dicho conjunto. (Los semáforos de un conjunto se numeran a partir de 0).

Esta función tiene tres o cuatro argumentos, dependiendo de `op`. Cuando tiene cuatro, el cuarto es de tipo `union semun`. El *programa invocante* debe definir esta unión del siguiente modo:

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

: Es una estructura `ipc_perm` (véase más abajo) que especifica los permisos de acceso al conjunto de semáforos.

`sem_otime`

: Hora de la última llamada al sistema `semop(2)`.

`sem_ctime`

: Hora de creación del conjunto de semáforos o de la última operación `IPCSET`, `SETVAL` o `SETALL` de `semctl()`. (El original escribe `IPCSET`; en la lista de operaciones se usa `IPC_SET`).

`sem_nsems`

: Número de semáforos del conjunto. Cada semáforo del conjunto se referencia mediante un entero no negativo que va desde `0` hasta `sem_nsems-1`.

La estructura `ipc_perm` se define como sigue (los campos destacados en el original, `uid`, `gid` y `mode`, se pueden establecer mediante `IPC_SET`):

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

Los 9 bits menos significativos del campo `mode` de la estructura `ipc_perm` definen los permisos de acceso al segmento de memoria compartida. (El original dice «segmento de memoria compartida» en este párrafo de la página de semáforos). Los bits de permiso son los siguientes:

| Bits | Permiso |
| --- | --- |
| 0400 | Lectura por el usuario |
| 0200 | Escritura por el usuario |
| 0040 | Lectura por el grupo |
| 0020 | Escritura por el grupo |
| 0004 | Lectura por otros |
| 0002 | Escritura por otros |

A efectos prácticos, «escritura» significa «modificación» en un conjunto de semáforos. El sistema no utiliza los bits 0100, 0010 ni 0001 (los bits de ejecución).

Los valores válidos de `op` son los siguientes:

`IPC_STAT`

: Copia la información de la estructura de datos del núcleo asociada a `semid` a la estructura `semid_ds` a la que apunta `arg.buf`. Se ignora el argumento `semnum`. El proceso invocante debe tener permiso de lectura sobre el conjunto de semáforos.

`IPC_SET`

: Escribe los valores de algunos miembros de la estructura `semid_ds` a la que apunta `arg.buf` en la estructura de datos del núcleo asociada a este conjunto de semáforos; actualiza también su miembro `sem_ctime`.

: Se actualizan los siguientes miembros de la estructura: `sem_perm.uid`, `sem_perm.gid` y los 9 bits menos significativos de `sem_perm.mode`.

: El UID efectivo del proceso invocante debe coincidir con el del propietario (`sem_perm.uid`) o con el del creador (`sem_perm.cuid`) del conjunto de semáforos, o bien el invocante debe ser privilegiado. Se ignora el argumento `semnum`.

`IPC_RMID`

: Elimina inmediatamente el conjunto de semáforos y despierta a todos los procesos bloqueados en llamadas a `semop(2)` sobre dicho conjunto (que retornan un error con `errno` establecido a `EIDRM`). El identificador de usuario efectivo del proceso invocante debe coincidir con el del creador o del propietario del conjunto de semáforos, o bien el invocante debe ser privilegiado. Se ignora el argumento `semnum`.

`IPC_INFO` (específico de Linux)

: Devuelve información sobre los límites y parámetros de semáforos de todo el sistema en la estructura a la que apunta `arg.__buf`. Esta estructura es de tipo `seminfo`, definido en `<sys/sem.h>` si está definida la macro de prueba de características `_GNU_SOURCE`:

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

: Los parámetros `semmsl`, `semmns`, `semopm` y `semmni` pueden modificarse mediante `/proc/sys/kernel/sem`; véase `proc(5)` para más detalles.

`SEM_INFO` (específico de Linux)

: Devuelve una estructura `seminfo` que contiene la misma información que `IPC_INFO`, salvo que los siguientes campos contienen información sobre los recursos del sistema consumidos por los semáforos: el campo `semusz` devuelve el número de conjuntos de semáforos que existen actualmente en el sistema; y el campo `semaem` devuelve el número total de semáforos de todos los conjuntos de semáforos del sistema.

`SEM_STAT` (específico de Linux)

: Devuelve una estructura `semid_ds` como en `IPC_STAT`. Sin embargo, el argumento `semid` no es un identificador de semáforo, sino un índice en la matriz interna del núcleo que mantiene información sobre todos los conjuntos de semáforos del sistema.

`SEM_STAT_ANY` (específico de Linux, desde Linux 4.17)

: Devuelve una estructura `semid_ds` como en `SEM_STAT`. Sin embargo, no se comprueba `sem_perm.mode` para verificar el permiso de lectura sobre `semid`, por lo que cualquier usuario puede emplear esta operación (del mismo modo que cualquier usuario puede leer `/proc/sysvipc/sem` para obtener la misma información).

`GETALL`

: Devuelve `semval` (es decir, el valor actual) de todos los semáforos del conjunto en `arg.array`. Se ignora el argumento `semnum`. El proceso invocante debe tener permiso de lectura sobre el conjunto de semáforos.

`GETNCNT`

: Devuelve el valor de `semncnt` del semáforo de índice `semnum` del conjunto (es decir, el número de procesos que esperan a que aumente el valor del semáforo). El proceso invocante debe tener permiso de lectura sobre el conjunto de semáforos.

`GETPID`

: Devuelve el valor de `sempid` del semáforo de índice `semnum` del conjunto. Es el PID del proceso que realizó la última operación sobre ese semáforo (pero véase VERSIONES). El proceso invocante debe tener permiso de lectura sobre el conjunto de semáforos.

`GETVAL`

: Devuelve `semval` (es decir, el valor del semáforo) del semáforo de índice `semnum` del conjunto. El proceso invocante debe tener permiso de lectura sobre el conjunto de semáforos.

`GETZCNT`

: Devuelve el valor de `semzcnt` del semáforo de índice `semnum` del conjunto (es decir, el número de procesos que esperan a que el valor del semáforo sea 0). El proceso invocante debe tener permiso de lectura sobre el conjunto de semáforos.

`SETALL`

: Establece los valores `semval` de todos los semáforos del conjunto mediante `arg.array` y actualiza también el miembro `sem_ctime` de la estructura `semid_ds` asociada al conjunto. Se borran, en todos los procesos, las entradas de deshacer (véase `semop(2)`) correspondientes a los semáforos modificados. Si los cambios en los valores de los semáforos permiten que las llamadas a `semop(2)` bloqueadas en otros procesos prosigan, se despierta a esos procesos. Se ignora el argumento `semnum`. El proceso invocante debe tener permiso de modificación (escritura) sobre el conjunto de semáforos.

`SETVAL`

: Establece el valor del semáforo (`semval`) de índice `semnum` del conjunto al valor de `arg.val` y actualiza también el miembro `sem_ctime` de la estructura `semid_ds` asociada al conjunto. Se borran, en todos los procesos, las entradas de deshacer correspondientes a los semáforos modificados. Si los cambios en los valores de los semáforos permiten que las llamadas a `semop(2)` bloqueadas en otros procesos prosigan, se despierta a esos procesos. El proceso invocante debe tener permiso de modificación sobre el conjunto de semáforos.

## Valor de retorno

En caso de éxito, `semctl()` devuelve un valor no negativo que depende de `op`, como sigue:

`GETNCNT`

: El valor de `semncnt`.

`GETPID`

: El valor de `sempid`.

`GETVAL`

: El valor de `semval`.

`GETZCNT`

: El valor de `semzcnt`.

`IPC_INFO`

: El índice de la entrada utilizada de mayor índice en la matriz interna del núcleo que registra información sobre todos los conjuntos de semáforos. (Esta información se puede utilizar con operaciones repetidas `SEM_STAT` o `SEM_STAT_ANY` para obtener información sobre todos los conjuntos de semáforos del sistema).

`SEM_INFO`

: Como para `IPC_INFO`.

`SEM_STAT`

: El identificador del conjunto de semáforos cuyo índice se proporcionó en `semid`.

`SEM_STAT_ANY`

: Como para `SEM_STAT`.

Para todos los demás valores de `op`, devuelve 0 en caso de éxito.

En caso de fallo, `semctl()` devuelve -1 y establece `errno` para indicar el error.

## Errores

`EACCES`

: El argumento `op` tiene uno de los valores `GETALL`, `GETPID`, `GETVAL`, `GETNCNT`, `GETZCNT`, `IPC_STAT`, `SEM_STAT`, `SEM_STAT_ANY`, `SETALL` o `SETVAL`, y el proceso invocante carece de los permisos requeridos sobre el conjunto de semáforos y de la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres IPC. (Se conserva la enumeración del original, incluida la operación `SEM_STAT_ANY`, cuya descripción anterior no exige comprobar el permiso de lectura).

`EFAULT`

: No se puede acceder a la dirección a la que apunta `arg.buf` o `arg.array`.

`EIDRM`

: Se eliminó el conjunto de semáforos.

`EINVAL`

: Valor no válido para `op` o `semid`. O bien, en una operación `SEM_STAT`, el valor del índice especificado en `semid` se refiere a una posición de la matriz que no se utiliza actualmente.

`EPERM`

: El argumento `op` tiene el valor `IPC_SET` o `IPC_RMID`, pero el identificador de usuario efectivo del proceso invocante no es el del creador (registrado en `sem_perm.cuid`) ni el del propietario (registrado en `sem_perm.uid`) del conjunto de semáforos, y el proceso carece de la capacidad `CAP_SYS_ADMIN`.

`ERANGE`

: El argumento `op` tiene el valor `SETALL` o `SETVAL` y el valor que se pretende asignar a `semval` (para algún semáforo del conjunto) es menor que 0 o mayor que el límite de la implementación `SEMVMX`.

## Versiones

POSIX.1 especifica que el campo `sem_nsems` de la estructura `semid_ds` es de tipo `unsigned short`, y así se define en la mayoría de los demás sistemas. También se definía así en Linux 2.2 y anteriores, pero desde Linux 2.4 el campo es de tipo `unsigned long`.

### El valor de sempid

POSIX.1 define `sempid` como el «ID del proceso de la última operación» sobre un semáforo, e indica explícitamente que dicho valor se establece mediante una llamada a `semop(2)` que termina con éxito, lo que implica que ninguna otra interfaz afecta al valor de `sempid`.

Aunque algunas implementaciones se ajustan al comportamiento especificado en POSIX.1, otras no. (Probablemente la responsabilidad recaiga aquí en POSIX.1, en la medida en que posiblemente no recogió toda la variedad de comportamientos de las implementaciones existentes). Otras implementaciones también actualizan `sempid` para las demás operaciones que modifican el valor de un semáforo: las operaciones `SETVAL` y `SETALL`, así como los ajustes de semáforos efectuados al terminar un proceso como consecuencia del uso del indicador `SEM_UNDO` (véase `semop(2)`).

Linux también actualiza `sempid` en las operaciones `SETVAL` y en los ajustes de semáforos. Sin embargo, de forma un tanto incoherente, hasta Linux 4.5 inclusive, el núcleo no actualizaba `sempid` en las operaciones `SETALL`. Esto se corrigió en Linux 4.6.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001, SVr4.

En Linux 2.2, varios campos de `struct semid_ds` eran de tipo `short` y pasaron a ser de tipo `long` en Linux 2.4. Para aprovechar este cambio debería bastar con recompilar con glibc-2.1.91 o posterior. (El núcleo distingue las llamadas antiguas de las nuevas mediante un indicador `IPC_64` en `op`).

En algunas versiones anteriores de glibc, la unión `semun` se definía en `<sys/sem.h>`, pero POSIX.1 exige que el invocante defina esta unión. En las versiones de glibc en que esta unión *no* se define, se define la macro `_SEM_SEMUN_UNDEFINED` en `<sys/sem.h>`.

## Notas

El programa `ipcs(1)` utiliza las operaciones `IPC_INFO`, `SEM_STAT` y `SEM_INFO` para proporcionar información sobre los recursos asignados. En el futuro podrían modificarse o trasladarse a una interfaz del sistema de archivos `/proc`.

El siguiente límite del sistema relativo a los conjuntos de semáforos afecta a una llamada a `semctl()`:

`SEMVMX`

: Valor máximo de `semval`: depende de la implementación (32767).

Para una mayor portabilidad, es preferible invocar siempre `semctl()` con cuatro argumentos.

## Ejemplos

Véase `shmop(2)`.

## Véase también

`ipc(2)`, `semget(2)`, `semop(2)`, `capabilities(7)`, `sem_overview(7)`, `sysvipc(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
