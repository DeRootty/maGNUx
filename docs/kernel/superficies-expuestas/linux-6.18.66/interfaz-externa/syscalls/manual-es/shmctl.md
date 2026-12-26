# shmctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shmctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-090](auditoria-semantica/cotejo-directo-090.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1993, Luigi P. Bai <lpb@softint.com>; Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/shmctl.2`; SHA-256 `3c1e7f0e4f953a807cc320368e3be74a76755309d05772b89515db2f82f36a64`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`shmctl` — control de memoria compartida de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <sys/shm.h>
```

```
int shmctl(int shmid, int op, struct shmid_ds *buf);
```

## Descripción

`shmctl()` realiza la operación de control especificada por `op` sobre el segmento de memoria compartida de System V cuyo identificador se proporciona en `shmid`.

El argumento `buf` es un puntero a una estructura `shmid_ds`, definida en `<sys/shm.h>` como sigue:

```
struct shmid_ds {

    struct ipc_perm shm_perm;    /* Ownership and permissions */

    size_t          shm_segsz;   /* Size of segment (bytes) */

    time_t          shm_atime;   /* Last attach time */

    time_t          shm_dtime;   /* Last detach time */

    time_t          shm_ctime;   /* Creation time/time of last

                                    modification via shmctl() */

    pid_t           shm_cpid;    /* PID of creator */

    pid_t           shm_lpid;    /* PID of last shmat(2)/shmdt(2) */

    shmatt_t        shm_nattch;  /* # of current attaches */

    ...
};
```

Los campos de la estructura `shmid_ds` son los siguientes:

`shm_perm`

: Es una estructura `ipc_perm` (véase más abajo) que especifica los permisos de acceso al segmento de memoria compartida.

`shm_segsz`

: Tamaño en bytes del segmento de memoria compartida.

`shm_atime`

: Hora de la última llamada al sistema `shmat(2)` que adjuntó este segmento.

`shm_dtime`

: Hora de la última llamada al sistema `shmdt(2)` que separó este segmento.

`shm_ctime`

: Hora de creación del segmento o de la última operación `IPC_SET` de `shmctl()`.

`shm_cpid`

: ID del proceso que creó el segmento de memoria compartida.

`shm_lpid`

: ID del último proceso que ejecutó una llamada al sistema `shmat(2)` o `shmdt(2)` sobre este segmento.

`shm_nattch`

: Número de procesos que tienen adjuntado este segmento.

La estructura `ipc_perm` se define como sigue (los campos destacados en el original, `uid`, `gid` y los permisos de `mode`, se pueden establecer mediante `IPC_SET`):

```
struct ipc_perm {

    key_t          __key;    /* Key supplied to shmget(2) */

    uid_t          uid;      /* Effective UID of owner */

    gid_t          gid;      /* Effective GID of owner */

    uid_t          cuid;     /* Effective UID of creator */

    gid_t          cgid;     /* Effective GID of creator */

    unsigned short mode;     /* Permissions + SHM_DEST and

                                SHM_LOCKED flags */

    unsigned short __seq;    /* Sequence number */
};
```

Los 9 bits menos significativos del campo `mode` de la estructura `ipc_perm` definen los permisos de acceso al segmento de memoria compartida. Los bits de permiso son los siguientes:

| Bits | Permiso |
| --- | --- |
| 0400 | Lectura por el usuario |
| 0200 | Escritura por el usuario |
| 0040 | Lectura por el grupo |
| 0020 | Escritura por el grupo |
| 0004 | Lectura por otros |
| 0002 | Escritura por otros |

El sistema no utiliza los bits 0100, 0010 ni 0001 (los bits de ejecución). (No es necesario tener permiso de ejecución sobre un segmento para efectuar una llamada a `shmat(2)` con el indicador `SHM_EXEC`).

Los valores válidos de `op` son los siguientes:

`IPC_STAT`

: Copia la información de la estructura de datos del núcleo asociada con `shmid` a la estructura `shmid_ds` a la que apunta `buf`. El invocante debe tener permiso de lectura sobre el segmento de memoria compartida.

`IPC_SET`

: Escribe los valores de algunos miembros de la estructura `shmid_ds` a la que apunta `buf` en la estructura de datos del núcleo asociada a este segmento de memoria compartida; actualiza también su miembro `shm_ctime`.

: Se actualizan los campos siguientes: `shm_perm.uid`, `shm_perm.gid` y los 9 bits menos significativos de `shm_perm.mode`.

: El UID efectivo del proceso invocante debe coincidir con el del propietario (`shm_perm.uid`) o con el del creador (`shm_perm.cuid`) del segmento de memoria compartida, o bien el invocante debe ser privilegiado.

`IPC_RMID`

: Marca el segmento para su destrucción. El segmento no se destruirá realmente hasta después de que el último proceso lo separe (es decir, cuando el miembro `shm_nattch` de la estructura `shmid_ds` asociada sea cero). El invocante debe ser el propietario o el creador del segmento, o bien ser privilegiado. Se ignora el argumento `buf`.

: Si un segmento se ha marcado para su destrucción, estará establecido el indicador (no estándar) `SHM_DEST` del campo `shm_perm.mode` en la estructura de datos asociada que se recupera mediante `IPC_STAT`.

: El invocante *debe* asegurarse de que el segmento se destruya finalmente; de lo contrario, sus páginas que se hayan cargado mediante fallos de página permanecerán en memoria o en el espacio de intercambio (swap).

: Véase también la descripción de `/proc/sys/kernel/shm_rmid_forced` en `proc(5)`.

`IPC_INFO` (específico de Linux)

: Devuelve información sobre los límites y parámetros de memoria compartida de todo el sistema en la estructura a la que apunta `buf`. Esta estructura es de tipo `shminfo` (por lo que se requiere una conversión explícita de tipo), definido en `<sys/shm.h>` si está definida la macro de prueba de características `_GNU_SOURCE`:

```
struct shminfo {

    unsigned long shmmax; /* Maximum segment size */

    unsigned long shmmin; /* Minimum segment size;

                             always 1 */

    unsigned long shmmni; /* Maximum number of segments */

    unsigned long shmseg; /* Maximum number of segments

                             that a process can attach;

                             unused within kernel */

    unsigned long shmall; /* Maximum number of pages of

                             shared memory, system-wide */
};
    
```

: Los parámetros `shmmni`, `shmmax` y `shmall` se pueden modificar mediante los archivos de `/proc` del mismo nombre; véase `proc(5)` para más detalles.

`SHM_INFO` (específico de Linux)

: Devuelve una estructura `shm_info` cuyos campos contienen información sobre los recursos del sistema consumidos por la memoria compartida. Esta estructura se define en `<sys/shm.h>` si está definida la macro de prueba de características `_GNU_SOURCE`:

```
struct shm_info {

    int           used_ids; /* # of currently existing

                               segments */

    unsigned long shm_tot;  /* Total number of shared

                               memory pages */

    unsigned long shm_rss;  /* # of resident shared

                               memory pages */

    unsigned long shm_swp;  /* # of swapped shared

                               memory pages */

    unsigned long swap_attempts;

                            /* Unused since Linux 2.4 */

    unsigned long swap_successes;

                            /* Unused since Linux 2.4 */
};
    
```

`SHM_STAT` (específico de Linux)

: Devuelve una estructura `shmid_ds` como en `IPC_STAT`. Sin embargo, el argumento `shmid` no es un identificador de segmento, sino un índice en la matriz interna del núcleo que mantiene información sobre todos los segmentos de memoria compartida del sistema.

`SHM_STAT_ANY` (específico de Linux, desde Linux 4.17)

: Devuelve una estructura `shmid_ds` como en `SHM_STAT`. Sin embargo, no se comprueba `shm_perm.mode` para verificar el permiso de lectura sobre `shmid`, por lo que cualquier usuario puede emplear esta operación (del mismo modo que cualquier usuario puede leer `/proc/sysvipc/shm` para obtener la misma información).

El invocante puede impedir o permitir que un segmento de memoria compartida se traslade al espacio de intercambio mediante los valores de `op` siguientes:

`SHM_LOCK` (específico de Linux)

: Impide que el segmento de memoria compartida se traslade al espacio de intercambio. El invocante debe provocar la carga mediante fallo de página de todas las páginas que deban estar presentes una vez habilitado el bloqueo en memoria. Si se ha bloqueado un segmento, estará establecido el indicador (no estándar) `SHM_LOCKED` del campo `shm_perm.mode` en la estructura de datos asociada que se recupera mediante `IPC_STAT`.

`SHM_UNLOCK` (específico de Linux)

: Desbloquea el segmento, permitiendo que se traslade al espacio de intercambio.

Antes de Linux 2.6.10, solo un proceso privilegiado podía utilizar `SHM_LOCK` y `SHM_UNLOCK`. Desde Linux 2.6.10, un proceso no privilegiado puede utilizar estas operaciones si su UID efectivo coincide con el UID del propietario o del creador del segmento y (para `SHM_LOCK`) la cantidad de memoria que se va a bloquear se encuentra dentro del límite de recursos `RLIMIT_MEMLOCK` (véase `setrlimit(2)`).

## Valor de retorno

Una operación `IPC_INFO` o `SHM_INFO` exitosa devuelve el índice de la entrada utilizada de mayor índice en la matriz interna del núcleo que registra información sobre todos los segmentos de memoria compartida. (Esta información se puede utilizar con operaciones repetidas `SHM_STAT` o `SHM_STAT_ANY` para obtener información sobre todos los segmentos de memoria compartida del sistema). Una operación `SHM_STAT` exitosa devuelve el identificador del segmento de memoria compartida cuyo índice se proporcionó en `shmid`. Las demás operaciones devuelven 0 en caso de éxito.

En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: Se solicita `IPC_STAT` o `SHM_STAT`, `shm_perm.mode` no permite el acceso de lectura para `shmid` y el proceso invocante no posee la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres IPC.

`EFAULT`

: El argumento `op` tiene el valor `IPC_SET` o `IPC_STAT`, pero no se puede acceder a la dirección a la que apunta `buf`.

`EIDRM`

: `shmid` hace referencia a un identificador eliminado.

`EINVAL`

: `shmid` no es un identificador válido o `op` no es una operación válida. O bien, en una operación `SHM_STAT` o `SHM_STAT_ANY`, el valor del índice especificado en `shmid` hace referencia a una posición de la matriz que no se utiliza actualmente.

`ENOMEM`

: (Desde Linux 2.6.9) Se especificó `SHM_LOCK` y el tamaño del segmento que se va a bloquear haría que el total de bytes de los segmentos de memoria compartida bloqueados superase el límite correspondiente al ID de usuario real del proceso invocante. Este límite está definido por el límite blando de recursos `RLIMIT_MEMLOCK` (véase `setrlimit(2)`).

`EOVERFLOW`

: Se intenta ejecutar `IPC_STAT` y el valor de GID o UID es demasiado grande para almacenarse en la estructura a la que apunta `buf`.

`EPERM`

: Se intenta ejecutar `IPC_SET` o `IPC_RMID` y el ID de usuario efectivo del proceso invocante no es el del creador (registrado en `shm_perm.cuid`) ni el del propietario (registrado en `shm_perm.uid`), y el proceso no era privilegiado (en Linux: no poseía la capacidad `CAP_SYS_ADMIN`).

: O bien (antes de Linux 2.6.9), se especificó `SHM_LOCK` o `SHM_UNLOCK`, pero el proceso no era privilegiado (en Linux: no poseía la capacidad `CAP_IPC_LOCK`). (Desde Linux 2.6.9, este error también puede producirse si `RLIMIT_MEMLOCK` es 0 y el invocante no es privilegiado).

## Versiones

Linux permite que un proceso adjunte (`shmat(2)`) un segmento de memoria compartida que ya ha sido marcado para su eliminación mediante `shmctl(IPC_RMID)`. Esta característica no está disponible en otras implementaciones UNIX; las aplicaciones portables deben evitar depender de ella.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001, SVr4.

En Linux 2.2, varios campos de `struct shmid_ds` eran de tipo `short` y pasaron a ser de tipo `long` en Linux 2.4. Para aprovechar este cambio debería bastar con recompilar con glibc-2.1.91 o posterior. (El núcleo distingue las llamadas antiguas de las nuevas mediante un indicador `IPC_64` en `op`).

## Notas

El programa `ipcs(1)` utiliza las operaciones `IPC_INFO`, `SHM_STAT` y `SHM_INFO` para proporcionar información sobre los recursos asignados. En el futuro podrían modificarse o trasladarse a una interfaz del sistema de archivos `/proc`.

## Véase también

`mlock(2)`, `setrlimit(2)`, `shmget(2)`, `shmop(2)`, `capabilities(7)`, `sysvipc(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
