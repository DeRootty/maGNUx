# shmctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shmctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Luigi P. Bai <lpb@softint.com>; Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/shmctl.2`; SHA-256 `3c1e7f0e4f953a807cc320368e3be74a76755309d05772b89515db2f82f36a64`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`shmctl` - Sistema V control de memoria compartido

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/shm.h>
```

```
int shmctl(int shmid, int op, struct shmid_ds *buf);
```

## Descripción

`shmctl()` realiza la operación de control especificada por `op` en el segmento de memoria compartido del Sistema V cuyo identificador se da en `shmid`.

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

: Esta es una estructura `ipc_perm` (ver abajo) que especifica los permisos de acceso en el segmento de memoria compartido.

`shm_segsz`

: Tamaño en bytes del segmento de memoria compartido.

`shm_atime`

: Hora de la última llamada al sistema `shmat(2)` que adjunta este segmento.

`shm_dtime`

: Hora del último `shmdt(2)` sistema llamada que desprendió segmento tgis.

`shm_ctime`

: Tiempo de creación de segmento o tiempo de la última `shmctl()` `IPC_SET` operación.

`shm_cpid`

: ID del proceso que creó el segmento de memoria compartido.

`shm_lpid`

: ID del último proceso que ejecutó una llamada al sistema `shmat(2)` o `shmdt(2)` en este segmento.

`shm_nattch`

: Número de procesos que tienen este segmento adjunto.

La estructura `ipc_perm` se define como sigue (los campos destacados se establecen utilizando `IPC_SET`):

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

Los bits 9 menos significativos del campo `mode` de la estructura `ipc_perm` definen los permisos de acceso para el segmento de memoria compartida. Los bits de permiso son los siguientes:

|  |  |
| --- | --- |
| 0400 | Lea por usuario |
| 0200 | Escriba por usuario |
| 0040 | Leer por grupo |
| 0020 | Escribir por grupo |
| 0004 | Leer por otros |
| 0002 | Escribir por otros |

Bits 0100, 0010, y 0001 (los bits de ejecución) son desactivados por el sistema. (No es necesario tener permiso de ejecución en un segmento para realizar una llamada `shmat(2)` con el indicador `SHM_EXEC`.)

Valores válidos para `op` son:

`IPC_STAT`

: Copiar información de la estructura de datos del núcleo asociada a `shmid` en la estructura `shmid_ds` señalada por `buf`. El callador debe tener permiso de lectura en el segmento de memoria compartido.

`IPC_SET`

: Escriba los valores de algunos miembros de la estructura `shmid_ds` apuntada por `buf` a la estructura de datos del núcleo asociada a este segmento de memoria compartida, actualizando también su `shm_ctime` miembro.

: Los siguientes campos se actualizan: `shm_perm.uid`, `shm_perm.gid`, y (los bits menos significativos 9) `shm_perm.mode`.

: El efectivo `UID` del proceso de convocatoria debe corresponder al propietario (`shm_perm.uid`) o creador (`shm_perm.cuid`) del segmento de memoria compartido, o el destinatario debe ser privilegiado.

`IPC_RMID`

: Marcar el segmento a ser destruido. El segmento en realidad será destruido sólo después de que el último proceso lo desprenda (es decir, cuando el `shm_nattch` miembro de la estructura asociada `shmid_ds` es cero). El callador debe ser el propietario o creador del segmento, o ser privilegiado. El argumento `buf` es ignorado.

: Si un segmento ha sido marcado para la destrucción, se establecerá el indicador (no estándar) `SHM_DEST` del campo `shm_perm.mode` en la estructura de datos asociada recuperada por `IPC_STAT`.

: El llamante debe asegurarse de que un segmento sea destruido eventualmente; de lo contrario sus páginas que fueron culpadas permanecerán en memoria o swap.

: Vea también la descripción de `/proc/sys/kernel/shm_rmid_forced` en `proc(5)`.

`IPC_INFO` (Linux-specific)

: Información de retorno sobre los límites de memoria compartidos y parámetros de todo el sistema en la estructura señalada por `buf`. Esta estructura es de tipo `shminfo` (por lo tanto, se requiere un reparto), definida en `<sys/shm.h>` si se define el macro de prueba de función `_GNU_SOURCE`:

:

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

: La configuración `shmmni`, `shmmax` y `shmall` se puede cambiar a través de archivos `/proc` del mismo nombre; véase `proc(5)` para más detalles.

`SHM_INFO` (Linux-specific)

: Regrese una estructura `shm_info` cuyos campos contienen información sobre los recursos del sistema consumidos por la memoria compartida. Esta estructura se define en `<sys/shm.h>` si se define la macro de prueba de características `_GNU_SOURCE`:

:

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

`SHM_STAT` (Linux-specific)

: Devuelve una estructura `shmid_ds` como para `IPC_STAT`. Sin embargo, el argumento `shmid` no es un identificador de segmentos, sino un índice en la matriz interna del kernel que mantiene información sobre todos los segmentos de memoria compartidos en el sistema.

`SHM_STAT_ANY` (Linux-specific, desde Linux 4.17)

: Devuelve una estructura `shmid_ds` como para `SHM_STAT`. Sin embargo, `shm_perm.mode` no se registra para acceder a la lectura para `shmid`, lo que significa que cualquier usuario puede emplear esta operación (como cualquier usuario puede leer `/proc/sysvipc/shm` para obtener la misma información).

El callador puede prevenir o permitir el intercambio de un segmento de memoria compartido con los siguientes valores `op`:

`SHM_LOCK` (Linux-specific)

: Prevenir el intercambio del segmento de memoria compartido. El callador debe defectuar en cualquier página que se requiera que esté presente después de habilitar el bloqueo. Si un segmento ha sido bloqueado, entonces se establecerá el indicador (no estándar) `SHM_LOCKED` del campo `shm_perm.mode` en la estructura de datos asociada recuperada por `IPC_STAT`.

`SHM_UNLOCK` (Linux-specific)

: Desbloquear el segmento, permitiendo que se cambie.

Antes de Linux 2.6.10, sólo un proceso privilegiado podría emplear `SHM_LOCK` y `SHM_UNLOCK`. Desde Linux 2.6.10, un proceso no privatizado puede emplear estas operaciones si su eficaz `UID` coincide con el propietario o creador `UID` del segmento, y (para `SHM_LOCK`) la cantidad de memoria que se bloquea cae dentro del límite de recursos `RLIMIT_MEMLOCK` (ver `setrlimit(2)`).

## Valor de retorno

Un éxito `IPC_INFO` o `SHM_INFO` operación devuelve el índice de la entrada más alta utilizada en la información de registro de matriz interna del kernel sobre todos los segmentos de memoria compartidos. (Esta información se puede utilizar con repetidos `SHM_STAT` o `SHM_STAT_ANY` operaciones para obtener información sobre todos los segmentos de memoria compartidos en el sistema.) `SHM_STAT` operación devuelve el identificador del segmento de memoria compartido cuyo índice se dio en `shmid`. Otras operaciones de regreso 0 sobre el éxito.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: `IPC_STAT` o `SHM_STAT` es solicitado y `shm_perm.mode` no permite el acceso de lectura para `shmid`, y el proceso invocante no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su `IPC` espacio de nombres.

`EFAULT`

: El argumento `op` tiene valor `IPC_SET` o `IPC_STAT` pero la dirección señalada por `buf` no es accesible.

`EIDRM`

: `shmid` apunta a un identificador eliminado.

`EINVAL`

: `shmid` no es un identificador válido, o `op` no es una operación válida. O: para una operación `SHM_STAT` o `SHM_STAT_ANY`, el valor índice especificado en `shmid` se refiere a una ranura de array que actualmente no se utiliza.

`ENOMEM`

: (Desde Linux 2.6.9), `SHM_LOCK` fue especificado y el tamaño del segmento a bloque significaría que los bytes totales en segmentos de memoria compartidos cerrados superarían el límite para el ID de usuario real del proceso invocante. Este límite se define por el límite de recursos blando `RLIMIT_MEMLOCK` (ver `setrlimit(2)`).

`EOVERFLOW`

: `IPC_STAT` es intentado, y el valor `GID` o `UID` es demasiado grande para ser almacenado en la estructura apuntada por `buf`.

`EPERM`

: `IPC_SET` o `IPC_RMID` es intento, y el ID de usuario eficaz del proceso invocante no es el del creador (fundado en `shm_perm.cuid`), o el propietario (fundado en `shm_perm.uid`), y el proceso no fue privilegiado (Linux: no tenía la capacidad `CAP_SYS_ADMIN`).

: O (antes de Linux 2.6.9), `SHM_LOCK` o `SHM_UNLOCK` fue especificado, pero el proceso no fue privilegiado (Linux: no tenía la capacidad `CAP_IPC_LOCK`). (Desde Linux 2.6.9, este error también puede ocurrir si el `RLIMIT_MEMLOCK` es 0 y el callador no es privilegiado.)

## Versiones

Linux permite un proceso para adjuntar (`shmat(2)`) un segmento de memoria compartido que ya ha sido marcado para la eliminación utilizando `shmctl(IPC_RMID)`. Esta característica no está disponible en otras implementaciones `UNIX`; aplicaciones portátiles deben evitar confiar en él.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`2001, SVr4.

Varios campos en a `struct shmid_ds` fueron escritos como `short` bajo Linux 2.2 y se han convertido en `long` bajo Linux 2.4. Para aprovechar esto, una recompilación bajo glibc-2.1.91 o posterior debe bastar. (El núcleo distingue las llamadas antiguas y nuevas de un indicador `IPC_64` en `op`.)

## Notas

Las operaciones `IPC_INFO`, `SHM_STAT` y `SHM_INFO` son utilizadas por el programa `ipcs(1)` para proporcionar información sobre recursos asignados. En el futuro, pueden modificarse o trasladarse a una interfaz de sistema de archivos `/proc`.

## Véase también

`mlock(2)`, `setrlimit(2)`, `shmget(2)`, `shmop(2)`, `capabilities(7)`, `sysvipc(7)`
