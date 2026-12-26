# msgctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msgctl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-073.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2004-2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msgctl.2`; SHA-256 `63eec54f561c4a9ada099b3e38449fdb4f29aa052eb19b0500425c5d0f5baec7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`msgctl` - operaciones de control de mensajes de System V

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

`msgctl()` realiza la operación de control indicada por `op` sobre la cola de mensajes de System V cuyo identificador es `msqid`.

El archivo de cabecera `<sys/msg.h>` define la estructura de datos `msqid_ds` de la siguiente forma.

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

| Campo de `msqid_ds` | Significado |
|---|---|
| `msg_perm` | Estructura `ipc_perm` que especifica los permisos de acceso a la cola (véase más adelante). |
| `msg_stime` | Instante de la última llamada al sistema `msgsnd(2)`. |
| `msg_rtime` | Instante de la última llamada al sistema `msgrcv(2)`. |
| `msg_ctime` | Instante en que se creó la cola o se efectuó la última operación `IPC_SET` mediante `msgctl()`. |
| `msg_cbytes` | Número total de bytes de los mensajes que hay actualmente en la cola. Es una extensión de Linux que POSIX no especifica. |
| `msg_qnum` | Número de mensajes que hay actualmente en la cola. |
| `msg_qbytes` | Número máximo de bytes de texto de mensajes que admite la cola. |
| `msg_lspid` | Identificador del proceso que efectuó la última llamada al sistema `msgsnd(2)`. |
| `msg_lrpid` | Identificador del proceso que efectuó la última llamada al sistema `msgrcv(2)`. |

La estructura `ipc_perm` se define a continuación. Sus campos `uid`, `gid` y `mode` se pueden modificar con `IPC_SET`.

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

Los 9 bits menos significativos de `mode` en `ipc_perm` definen los permisos de acceso a la cola de mensajes.

| Clase | Lectura | Escritura |
|---|---|---|
| Usuario propietario | `0400` | `0200` |
| Grupo | `0040` | `0020` |
| Otros | `0004` | `0002` |

El sistema no utiliza los bits de ejecución `0100`, `0010` y `0001`.

El argumento `op` admite las operaciones siguientes.

**`IPC_STAT`**

Copia la información de la estructura de datos del núcleo asociada a `msqid` en la estructura `msqid_ds` a la que apunta `buf`. El proceso llamante debe tener permiso de lectura sobre la cola.

**`IPC_SET`**

Copia los valores de determinados campos de la estructura `msqid_ds` a la que apunta `buf` en la estructura del núcleo asociada a la cola. También actualiza el campo `msg_ctime` de esta última.

Se actualizan `msg_qbytes`, `msg_perm.uid`, `msg_perm.gid` y los 9 bits menos significativos de `msg_perm.mode`.

El UID efectivo del proceso llamante debe coincidir con el del propietario (`msg_perm.uid`) o el del creador (`msg_perm.cuid`) de la cola, salvo que el proceso tenga los privilegios necesarios. Elevar `msg_qbytes` por encima del parámetro del sistema `MSGMNB` requiere un privilegio específico, que en Linux es la capacidad `CAP_SYS_RESOURCE`.

**`IPC_RMID`**

Elimina la cola de inmediato y despierta a todos los procesos que esperan para leer o escribir. Las llamadas en espera devuelven un error con `errno` igual a `EIDRM`. El proceso que solicita la eliminación debe tener los privilegios adecuados o un UID efectivo igual al del creador o al del propietario de la cola. En esta operación se ignora el tercer argumento de `msgctl()`.

**`IPC_INFO` (específica de Linux)**

Devuelve los límites y parámetros de las colas de mensajes del sistema en la estructura a la que apunta `buf`. La estructura es de tipo `msginfo`, por lo que se requiere una conversión explícita del tipo del puntero. La cabecera `<sys/msg.h>` define esta estructura si está definida la macro de selección de características `_GNU_SOURCE`.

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

Los valores de `msgmni`, `msgmax` y `msgmnb` se pueden modificar mediante los archivos del mismo nombre en `/proc`. Para más detalles, véase `proc(5)`.

**`MSG_INFO` (específica de Linux)**

Devuelve una estructura `msginfo` con la misma información que `IPC_INFO`, excepto en tres campos que indican los recursos consumidos por las colas del sistema.

| Campo | Valor devuelto con `MSG_INFO` |
|---|---|
| `msgpool` | Número de colas de mensajes que existen en el sistema. |
| `msgmap` | Número total de mensajes de todas las colas del sistema. |
| `msgtql` | Número total de bytes de todos los mensajes de todas las colas del sistema. |

**`MSG_STAT` (específica de Linux)**

Devuelve una estructura `msqid_ds` como `IPC_STAT`. En este caso, `msqid` designa un índice dentro de la tabla interna en la que el núcleo mantiene información sobre todas las colas del sistema. Aquí no se pasa un identificador de cola.

**`MSG_STAT_ANY` (específica de Linux, desde Linux 4.17)**

Devuelve una estructura `msqid_ds` como `MSG_STAT`. Omite la comprobación de `msg_perm.mode` para determinar si se permite el acceso de lectura a la cola indicada por `msqid`. Por ello, cualquier usuario puede emplear esta operación, del mismo modo que puede leer `/proc/sysvipc/msg` para obtener la misma información.

## Valor de retorno

En caso de éxito, el resultado depende de la operación.

| Operación | Resultado |
|---|---|
| `IPC_STAT`, `IPC_SET`, `IPC_RMID` | `0`. |
| `IPC_INFO`, `MSG_INFO` | El índice más alto en uso en la tabla interna de colas del núcleo. Permite consultar todas las colas mediante sucesivas operaciones `MSG_STAT` o `MSG_STAT_ANY`. |
| `MSG_STAT`, `MSG_STAT_ANY` | El identificador de la cola cuyo índice se pasó en `msqid`. |

En caso de error, `msgctl()` devuelve `-1` y establece `errno` para indicar la causa.

## Errores

| Error | Causa |
|---|---|
| `EACCES` | `op` es `IPC_STAT` o `MSG_STAT`. El proceso llamante carece de permiso de lectura sobre la cola indicada por `msqid` y de la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que rige su espacio de nombres IPC. |
| `EFAULT` | `op` es `IPC_SET` o `IPC_STAT` y la dirección a la que apunta `buf` es inaccesible. |
| `EIDRM` | Se eliminó la cola de mensajes. |
| `EINVAL` | El valor de `op` o de `msqid` no es válido. En una operación `MSG_STAT` también puede ocurrir que el índice indicado por `msqid` corresponda a una posición de la tabla que no está en uso. |
| `EPERM` | `op` es `IPC_SET` o `IPC_RMID`. El UID efectivo del proceso llamante no coincide ni con el del creador (`msg_perm.cuid`) ni con el del propietario (`msg_perm.uid`) de la cola y el proceso carece de los privilegios necesarios (en Linux, de la capacidad `CAP_SYS_ADMIN`). |
| `EPERM` | Se intentó elevar `msg_qbytes` por encima de `MSGMNB` mediante `IPC_SET` sin los privilegios necesarios (en Linux, sin la capacidad `CAP_SYS_RESOURCE`). |

## Estándares

POSIX.1-2024 XSI.

## Historia

SVr4, SUSv1, POSIX.1-2001 XSI.

Varios campos de `struct msqid_ds` que en Linux 2.2 eran de tipo `short` pasaron a ser de tipo `long` en Linux 2.4. Para aprovechar este cambio debería bastar con volver a compilar con glibc 2.1.91 o posterior. El núcleo distingue las llamadas antiguas de las nuevas mediante el indicador `IPC_64` de `op`.

## Notas

El programa `ipcs(1)` utiliza las operaciones `IPC_INFO`, `MSG_STAT` y `MSG_INFO` para ofrecer información sobre los recursos asignados. En el futuro podrían modificarse o trasladarse a una interfaz del sistema de archivos `/proc`.

## Véase también

`msgget(2)`, `msgrcv(2)`, `msgsnd(2)`, `capabilities(7)`, `mq_overview(7)`, `sysvipc(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
