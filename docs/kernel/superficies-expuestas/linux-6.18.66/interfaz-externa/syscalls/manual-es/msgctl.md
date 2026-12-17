# msgctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msgctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msgctl.2`; SHA-256 `63eec54f561c4a9ada099b3e38449fdb4f29aa052eb19b0500425c5d0f5baec7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`msgctl` - Operaciones de control de mensajes del Sistema V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/msg.h>
```

```
int msgctl(int msqid, int op, struct msqid_ds *buf);
```

## Descripción

`msgctl()` realiza la operación de control especificada por `op` en la cola de mensaje del Sistema V con identificador `msqid`.

La estructura de datos `msqid_ds` se define en `<sys/msg.h>` como sigue:

```
struct msqid_ds {

    struct ipc_perm msg_perm;   /* Ownership and permissions */

    time_t          msg_stime;  /* Time of last msgsnd(2) */

    time_t          msg_rtime;  /* Time of last msgrcv(2) */

    time_t          msg_ctime;  /* Time of creation or last

                                   modification by msgctl() */

    unsigned long   msg_cbytes; /* # of bytes in queue */

    msgqnum_t       msg_qnum;   /* # number of messages in queue */

    msglen_t        msg_qbytes; /* Maximum # of bytes in queue */

    pid_t           msg_lspid;  /* PID of last msgsnd(2) */

    pid_t           msg_lrpid;  /* PID of last msgrcv(2) */
};
```

Los campos de la estructura `msqid_ds` son los siguientes:

`msg_perm`

: Esta es una estructura `ipc_perm` (ver abajo) que especifica los permisos de acceso en la cola del mensaje.

`msg_stime`

: Hora de la última llamada al sistema `msgsnd(2)`.

`msg_rtime`

: Hora de la última llamada al sistema `msgrcv(2)`.

`msg_ctime`

: Tiempo de creación de cola o tiempo de última `msgctl()` `IPC_SET` operación.

`msg_cbytes`

: Número de bytes en todos los mensajes actualmente en la cola del mensaje. Esta es una extensión Linux no estándar que no se especifica en `POSIX`.

`msg_qnum`

: Número de mensajes actualmente en la cola de mensajes.

`msg_qbytes`

: Número máximo de bytes de texto de mensaje permitido en la cola del mensaje.

`msg_lspid`

: ID del proceso que realizó la última llamada al sistema `msgsnd(2)`.

`msg_lrpid`

: ID del proceso que realizó la última llamada al sistema `msgrcv(2)`.

La estructura `ipc_perm` se define como sigue (los campos destacados se establecen utilizando `IPC_SET`):

```
struct ipc_perm {

    key_t          __key;       /* Key supplied to msgget(2) */

    uid_t          uid;         /* Effective UID of owner */

    gid_t          gid;         /* Effective GID of owner */

    uid_t          cuid;        /* Effective UID of creator */

    gid_t          cgid;        /* Effective GID of creator */

    unsigned short mode;        /* Permissions */

    unsigned short __seq;       /* Sequence number */
};
```

Los bits 9 menos significativos del campo `mode` de la estructura `ipc_perm` definen los permisos de acceso para la cola de mensajes. Los bits de permiso son los siguientes:

|  |  |
| --- | --- |
| 0400 | Lea por usuario |
| 0200 | Escriba por usuario |
| 0040 | Leer por grupo |
| 0020 | Escribir por grupo |
| 0004 | Leer por otros |
| 0002 | Escribir por otros |

Bits 0100, 0010, y 0001 (los bits de ejecución) son desactivados por el sistema.

Valores válidos para `op` son:

`IPC_STAT`

: Copiar información de la estructura de datos del núcleo asociada a `msqid` en la estructura `msqid_ds` señalada por `buf`. El callador debe haber leído el permiso en la cola del mensaje.

`IPC_SET`

: Escriba los valores de algunos miembros de la estructura `msqid_ds` apuntada por `buf` a la estructura de datos del núcleo asociada a esta cola de mensajes, actualizando también su `msg_ctime` miembro.

: Los siguientes miembros de la estructura se actualizan: `msg_qbytes`, `msg_perm.uid`, `msg_perm.gid`, y (los menos significativos 9 bits de) `msg_perm.mode`.

: El efectivo `UID` del proceso de convocatoria debe corresponder al propietario (`msg_perm.uid`) o creador (`msg_perm.cuid`) de la cola de mensajes, o el callador debe tener el privilegio.El privilegio apropiado (Linux: la capacidad `CAP_SYS_RESOURCE`) es necesario para elevar el valor `msg_qbytes` más allá del parámetro del sistema `MSGMNB`.

`IPC_RMID`

: Eliminar inmediatamente la cola de mensajes, despertar todos los procesos de lectores de espera y escritores (con un retorno de error y `errno` establecido a `EIDRM`).El proceso invocante debe tener privilegios apropiados o su ID de usuario eficaz debe ser el de su creador o propietario de la cola de mensaje. El tercer argumento a `msgctl()` se ignora en este caso.

`IPC_INFO` (Linux-specific)

: Información de devoluciones sobre los límites y parámetros de cola de mensajes en todo el sistema en la estructura señalada por `buf`. Esta estructura es de tipo `msginfo` (por lo tanto, se requiere un reparto), definida en `<sys/msg.h>` si se define el macro de prueba de características `_GNU_SOURCE`:

:

```
struct msginfo {

    int msgpool; /* Size in kibibytes of buffer pool

                    used to hold message data;

                    unused within kernel */

    int msgmap;  /* Maximum number of entries in message

                    map; unused within kernel */

    int msgmax;  /* Maximum number of bytes that can be

                    written in a single message */

    int msgmnb;  /* Maximum number of bytes that can be

                    written to queue; used to initialize

                    msg_qbytes during queue creation

                    (msgget(2)) */

    int msgmni;  /* Maximum number of message queues */

    int msgssz;  /* Message segment size;

                    unused within kernel */

    int msgtql;  /* Maximum number of messages on all queues

                    in system; unused within kernel */

    unsigned short msgseg;

                 /* Maximum number of segments;

                    unused within kernel */
};
    
```

: La configuración `msgmni`, `msgmax` y `msgmnb` se puede cambiar a través de archivos `/proc` del mismo nombre; véase `proc(5)` para más detalles.

`MSG_INFO` (Linux-specific)

: Regrese una estructura `msginfo` que contiene la misma información que para `IPC_INFO`, excepto que los siguientes campos se devuelven con información sobre los recursos del sistema consumidos por colas de mensajes: el campo `msgpool` devuelve el número de colas de mensajes que existen actualmente en el sistema; el campo `msgmap` devuelve el número total de mensajes en todas las colas del sistema; y el campo `msgtql` devuelve el número total de bytes en todos los mensajes en todos los mensajes.

`MSG_STAT` (Linux-specific)

: Devuelve una estructura `msqid_ds` como para `IPC_STAT`. Sin embargo, el argumento `msqid` no es un identificador de cola, sino un índice en la matriz interna del kernel que mantiene información sobre todas las colas de mensajes en el sistema.

`MSG_STAT_ANY` (Linux-specific, desde Linux 4.17)

: Devuelve una estructura `msqid_ds` como para `MSG_STAT`. Sin embargo, `msg_perm.mode` no se registra para acceder a la lectura para `msqid`, lo que significa que cualquier usuario puede emplear esta operación (como cualquier usuario puede leer `/proc/sysvipc/msg` para obtener la misma información).

## Valor de retorno

En cuanto al éxito, `IPC_STAT`, `IPC_SET`, y `IPC_RMID` Regreso 0. Un éxito `IPC_INFO` o `MSG_INFO` operación devuelve el índice de la entrada más alta utilizada en la matriz interna del kernel registrando información sobre todas las colas de mensajes. (Esta información se puede utilizar con repetidos `MSG_STAT` o `MSG_STAT_ANY` operaciones para obtener información sobre todas las colas en el sistema.) `MSG_STAT` o `MSG_STAT_ANY` operación devuelve el identificador de la cola cuyo índice se dio en `msqid`.

Al fallar, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El argumento `op` es igual a `IPC_STAT` o `MSG_STAT`, pero el proceso de convocatoria no tiene permiso de lectura en la cola de mensajes `msqid`, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres `IPC`.

`EFAULT`

: El argumento `op` tiene el valor `IPC_SET` o `IPC_STAT`, pero la dirección señalada por `buf` no es accesible.

`EIDRM`

: La cola del mensaje fue eliminada.

`EINVAL`

: Valor inválido para `op` o `msqid`. O: para una operación `MSG_STAT`, el valor índice especificado en `msqid` se refiere a una ranura de array que actualmente no se utiliza.

`EPERM`

: El argumento `op` tiene el valor `IPC_SET` o `IPC_RMID`, pero el ID de usuario eficaz del proceso invocante no es el creador (como se encuentra en `msg_perm.cuid`) o el propietario (como se encuentra en `msg_perm.uid`) de la cola de mensajes, y el callador no es privilegiado (Linux: no tiene la capacidad `CAP_SYS_ADMIN`).

`EPERM`

: Se intentó (`IPC_SET`) aumentar `msg_qbytes` más allá del parámetro del sistema `MSGMNB`, pero el callador no es privilegiado (Linux: no tiene la capacidad `CAP_SYS_RESOURCE`).

## Estándares

`POSIX.1`-2024 `XSI`.

## Historia

SVr4, SUSv1, `POSIX.1`2001`XSI`.

Varios campos en la `struct msqid_ds` fueron escritos como `short` bajo Linux 2.2 y se han convertido en `long` bajo Linux 2.4. Para aprovechar esto, una recompilación bajo glibc-2.1.91 o posterior debe bastar. (El núcleo distingue las llamadas antiguas y nuevas de un indicador `IPC_64` en `op`.)

## Notas

Las operaciones `IPC_INFO`, `MSG_STAT` y `MSG_INFO` son utilizadas por el programa `ipcs(1)` para proporcionar información sobre recursos asignados. En el futuro, pueden modificarse o trasladarse a una interfaz de sistema de archivos `/proc`.

## Véase también

`msgget(2)`, `msgrcv(2)`, `msgsnd(2)`, `capabilities(7)`, `mq_overview(7)`, `sysvipc(7)`
