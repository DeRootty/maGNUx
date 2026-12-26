# msgop(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msgop.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-073.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msgop.2`; SHA-256 `5ffa78a074c46a7ad03cd0213cf0eb717627a51f3ae676bdcddde77ceae92daf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`msgrcv`, `msgsnd` — operaciones sobre colas de mensajes de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/msg.h>
```

```
ssize_t msgrcv(size_t msgsz;
               int msqid, void msgp[msgsz], size_t msgsz, long msgtyp,
               int msgflg);
```

```
int msgsnd(size_t msgsz;
               int msqid, const void msgp[msgsz], size_t msgsz,
               int msgflg);
```

## Descripción

Las llamadas al sistema `msgsnd()` y `msgrcv()` permiten enviar mensajes a una cola de mensajes de System V y recibirlos de ella, respectivamente. El proceso llamante necesita permiso de escritura sobre la cola para enviar un mensaje y permiso de lectura para recibirlo.

`msgp` apunta a una estructura que define el llamante y que tiene la siguiente forma general.

```
struct msgbuf {

    long mtype;       /* message type, must be > 0 */

    char mtext[1];    /* message data */
};
```

El campo `mtext` es una matriz u otra estructura cuyo tamaño se indica en `msgsz`, un entero no negativo. Se permiten mensajes de longitud cero, es decir, sin campo `mtext`. El campo `mtype` debe contener un entero estrictamente positivo. El proceso receptor puede utilizarlo para seleccionar mensajes (véase `msgrcv()` más adelante).

### `msgsnd()`

`msgsnd()` añade al final de la cola identificada por `msqid` una copia del mensaje al que apunta `msgp`.

Si hay espacio suficiente en la cola, `msgsnd()` tiene éxito de inmediato. El campo `msg_qbytes` de la estructura de datos asociada a la cola determina su capacidad. Al crear la cola, este campo se inicializa a `MSGMNB` bytes. El límite se puede modificar con `msgctl(2)`.

Se considera que la cola está llena si se cumple cualquiera de estas condiciones.

- Al añadir el mensaje, el número total de bytes de la cola superaría el máximo indicado por `msg_qbytes`.
- Al añadir el mensaje, el número total de mensajes de la cola superaría el valor de `msg_qbytes`. Esta comprobación evita que se introduzca un número ilimitado de mensajes de longitud cero. Aunque no contienen datos, consumen memoria bloqueada del núcleo.

Si falta espacio, `msgsnd()` se bloquea por omisión hasta que haya espacio disponible. Si `msgflg` incluye `IPC_NOWAIT`, la llamada falla de inmediato con `EAGAIN`.

Una llamada a `msgsnd()` que está bloqueada también puede fallar en los siguientes casos.

- Si se elimina la cola, `errno` toma el valor `EIDRM`.
- Si el proceso captura una señal, `errno` toma el valor `EINTR`. Véase `signal(7)`. Cuando un manejador de señales interrumpe `msgsnd()`, la llamada nunca se reinicia automáticamente, con independencia de cómo se haya configurado `SA_RESTART` al instalar el manejador.

Tras un envío correcto, la estructura de datos de la cola registra en `msg_lspid` el identificador del proceso llamante, incrementa `msg_qnum` en 1 y asigna a `msg_stime` la hora actual.

### `msgrcv()`

`msgrcv()` retira un mensaje de la cola indicada por `msqid` y lo coloca en el búfer al que apunta `msgp`.

`msgsz` especifica el tamaño máximo en bytes del miembro `mtext` de la estructura a la que apunta `msgp`. Si el texto del mensaje supera ese tamaño, la presencia de `MSG_NOERROR` en `msgflg` determina el resultado.

- Con `MSG_NOERROR`, se trunca el texto del mensaje y se pierde la parte descartada.
- Sin `MSG_NOERROR`, el mensaje permanece en la cola. La llamada falla, devuelve `-1` y establece `errno` en `E2BIG`.

Salvo que `msgflg` incluya `MSG_COPY` (véase más adelante), `msgtyp` indica el tipo de mensaje solicitado.

| Valor de `msgtyp` | Mensaje seleccionado |
|---|---|
| `msgtyp == 0` | El primero de la cola. |
| `msgtyp > 0` | El primero de tipo `msgtyp`. Si `msgflg` incluye `MSG_EXCEPT`, se lee el primero cuyo tipo sea distinto de `msgtyp`. |
| `msgtyp < 0` | Se elige el tipo más bajo de entre los que no superen el valor absoluto de `msgtyp` y se lee el primer mensaje de ese tipo. |

`msgflg` es una máscara de bits que se construye combinando cero o más de los siguientes indicadores mediante la operación OR bit a bit (`|`).

**`IPC_NOWAIT`**

Si la cola no contiene ningún mensaje del tipo solicitado, la llamada vuelve de inmediato con un error y establece `errno` en `ENOMSG`.

**`MSG_COPY` (desde Linux 3.8)**

Obtiene una copia del mensaje situado en la posición ordinal que indica `msgtyp` sin retirarlo de la cola. Las posiciones se numeran a partir de 0.

Este indicador debe combinarse con `IPC_NOWAIT`. Si no hay un mensaje en la posición indicada, la llamada falla de inmediato con `ENOMSG`. No se pueden especificar a la vez `MSG_COPY` y `MSG_EXCEPT` en `msgflg`, pues dan interpretaciones incompatibles a `msgtyp`.

`MSG_COPY` se añadió para implementar el mecanismo de creación de puntos de control y restauración del núcleo. Solo está disponible si el núcleo se compiló con la opción `CONFIG_CHECKPOINT_RESTORE`.

**`MSG_EXCEPT`**

Con `msgtyp` mayor que 0, permite leer el primer mensaje de la cola cuyo tipo sea distinto de `msgtyp`.

**`MSG_NOERROR`**

Trunca el texto del mensaje si supera los `msgsz` bytes.

Si no hay ningún mensaje del tipo solicitado y `msgflg` no incluye `IPC_NOWAIT`, el proceso llamante queda bloqueado hasta que se dé alguna de estas circunstancias.

- Se añade a la cola un mensaje del tipo solicitado.
- Se elimina la cola del sistema. La llamada falla y establece `errno` en `EIDRM`.
- El proceso captura una señal. La llamada falla y establece `errno` en `EINTR`. Cuando un manejador de señales interrumpe `msgrcv()`, la llamada nunca se reinicia automáticamente, con independencia de cómo se haya configurado `SA_RESTART` al instalar el manejador.

Tras una recepción correcta, la estructura de datos de la cola registra en `msg_lrpid` el identificador del proceso llamante, decrementa `msg_qnum` en 1 y asigna a `msg_rtime` la hora actual.

> **Nota de cotejo.** El original describe aquí la recepción que retira un mensaje. La ruta de `MSG_COPY` en Linux 6.18.66 devuelve una copia sin actualizar esos campos. Véase el [contraste con el código del núcleo](auditoria-semantica/cotejo-directo-073.md#selección-y-copia-de-mensajes).

## Valor de retorno

En caso de éxito, `msgsnd()` devuelve 0 y `msgrcv()` devuelve el número de bytes que se han copiado efectivamente en `mtext`. En caso de error, ambas funciones devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

**Errores de `msgsnd()`**

| Error | Causa |
|---|---|
| `EACCES` | El proceso llamante carece de permiso de escritura sobre la cola y de la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que rige su espacio de nombres IPC. |
| `EAGAIN` | El límite `msg_qbytes` impide enviar el mensaje y `msgflg` incluye `IPC_NOWAIT`. |
| `EFAULT` | La dirección a la que apunta `msgp` es inaccesible. |
| `EIDRM` | Se eliminó la cola de mensajes. |
| `EINTR` | El proceso capturó una señal mientras esperaba a que hubiera espacio en la cola llena. |
| `EINVAL` | El valor de `msqid` no es válido, `mtype` no es positivo o `msgsz` está fuera del intervalo permitido (es menor que 0 o mayor que el valor del sistema `MSGMAX`). |
| `ENOMEM` | El sistema no tiene memoria suficiente para copiar el mensaje al que apunta `msgp`. |

**Errores de `msgrcv()`**

| Error | Causa |
|---|---|
| `E2BIG` | El texto del mensaje supera los `msgsz` bytes y `msgflg` no incluye `MSG_NOERROR`. |
| `EACCES` | El proceso llamante carece de permiso de lectura sobre la cola y de la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que rige su espacio de nombres IPC. |
| `EFAULT` | La dirección a la que apunta `msgp` es inaccesible. |
| `EIDRM` | Se eliminó la cola mientras el proceso esperaba recibir un mensaje. |
| `EINTR` | El proceso capturó una señal mientras esperaba recibir un mensaje. Véase `signal(7)`. |
| `EINVAL` | El valor de `msqid` no era válido o `msgsz` era menor que 0. |
| `EINVAL` (desde Linux 3.14) | `msgflg` incluía `MSG_COPY` sin `IPC_NOWAIT`. |
| `EINVAL` (desde Linux 3.14) | `msgflg` incluía a la vez `MSG_COPY` y `MSG_EXCEPT`. |
| `ENOMSG` | `msgflg` incluía `IPC_NOWAIT` y la cola no contenía mensajes del tipo solicitado. |
| `ENOMSG` | `msgflg` incluía `IPC_NOWAIT` y `MSG_COPY` y la cola contenía menos de `msgtyp` mensajes. |
| `ENOSYS` (desde Linux 3.8) | `msgflg` incluía `MSG_COPY` e `IPC_NOWAIT` y el núcleo se configuró sin `CONFIG_CHECKPOINT_RESTORE`. |

> **Nota de cotejo.** La segunda entrada de `ENOMSG` conserva la desigualdad del original. Como la numeración empieza en cero, con `N` mensajes tampoco existe la posición `N`. Véase el [informe del lote](auditoria-semantica/cotejo-directo-073.md#selección-y-copia-de-mensajes).

## Estándares

POSIX.1-2024 XSI.

Los indicadores `MSG_EXCEPT` y `MSG_COPY` son específicos de Linux. Para obtener sus definiciones se puede definir la macro de selección de características `_GNU_SOURCE`.

## Historia

SVr4, SUSv1, POSIX.1-2001 XSI.

En glibc 2.0 y 2.1, el argumento `msgp` se declara como `struct msgbuf *`. A partir de glibc 2.2 se declara como `void *`, tal como exigen SUSv2 y SUSv3.

## Notas

Los siguientes límites de los recursos de las colas de mensajes afectan a `msgsnd()`.

- **`MSGMAX`** es el tamaño máximo del texto de un mensaje, en bytes. El valor predeterminado es de 8192 bytes. En Linux se puede consultar y modificar mediante `/proc/sys/kernel/msgmax`.
- **`MSGMNB`** es el número máximo de bytes que puede contener una cola de mensajes. El valor predeterminado es de 16384 bytes. En Linux se puede consultar y modificar mediante `/proc/sys/kernel/msgmnb`. Un proceso privilegiado (en Linux, con la capacidad `CAP_SYS_RESOURCE`) puede aumentar la capacidad de una cola por encima de `MSGMNB` mediante la operación `IPC_SET` de `msgctl(2)`.

La implementación no impone límites intrínsecos para el conjunto del sistema sobre el número de cabeceras de mensaje (`MSGTQL`) ni sobre el número de bytes de la reserva de memoria para mensajes (`MSGPOOL`).

## Fallos

En Linux 3.13 y versiones anteriores, si se llamaba a `msgrcv()` con `MSG_COPY` pero sin `IPC_NOWAIT` y la cola contenía menos de `msgtyp` mensajes, la llamada se bloqueaba hasta que se escribía el siguiente mensaje en la cola. En ese momento devolvía una copia de ese mensaje, con independencia de que ocupara o no la posición ordinal `msgtyp`. Este fallo se corrigió en Linux 3.14.

Especificar simultáneamente `MSG_COPY` y `MSG_EXCEPT` en `msgflg` es un error lógico, pues estos indicadores dan interpretaciones diferentes a `msgtyp`. En Linux 3.13 y versiones anteriores, `msgrcv()` no detectaba el error. El fallo se corrigió en Linux 3.14.

> **Nota de cotejo.** Solo en este último párrafo el original escribe `MSC_EXCEPT`. Se ha empleado `MSG_EXCEPT`, el nombre utilizado en la descripción, en los errores y en el código del núcleo.

## Ejemplos

El siguiente programa ilustra el uso de `msgsnd()` y `msgrcv()`. Primero se ejecuta con la opción `-s` para enviar un mensaje y luego con `-r` para recibirlo. Esta sesión de intérprete de órdenes muestra un ejemplo de ejecución.

```
$ ./a.out -s
sent: a message at Wed Mar  4 16:25:45 2015
```

```
$ ./a.out -r
message received: a message at Wed Mar  4 16:25:45 2015
```

### Código fuente del programa

```
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ipc.h>
#include <sys/msg.h>
#include <time.h>
#include <unistd.h>
struct msgbuf {

    long mtype;

    char mtext[80];
};
static void
usage(char *prog_name, char *msg)
{

    if (msg != NULL)

        fputs(msg, stderr);

    fprintf(stderr, "Usage: %s [options]\n", prog_name);

    fprintf(stderr, "Options are:\n");

    fprintf(stderr, "-s        send message using msgsnd()\n");

    fprintf(stderr, "-r        read message using msgrcv()\n");

    fprintf(stderr, "-t        message type (default is 1)\n");

    fprintf(stderr, "-k        message queue key (default is 1234)\n");

    exit(EXIT_FAILURE);
}
static void
send_msg(int qid, int msgtype)
{

    time_t         t;

    struct msgbuf  msg;

    msg.mtype = msgtype;

    time(&t);

    snprintf(msg.mtext, sizeof(msg.mtext), "a message at %s",

             ctime(&t));

    if (msgsnd(qid, &msg, sizeof(msg.mtext),

               IPC_NOWAIT) == -1)

    {

        perror("msgsnd error");

        exit(EXIT_FAILURE);

    }

    printf("sent: %s\n", msg.mtext);
}
static void
get_msg(int qid, int msgtype)
{

    struct msgbuf msg;

    if (msgrcv(qid, &msg, sizeof(msg.mtext), msgtype,

               MSG_NOERROR | IPC_NOWAIT) == -1) {

        if (errno != ENOMSG) {

            perror("msgrcv");

            exit(EXIT_FAILURE);

        }

        printf("No message available for msgrcv()\n");

    } else {

        printf("message received: %s\n", msg.mtext);

    }
}
int
main(int argc, char *argv[])
{

    int  qid, opt;

    int  mode = 0;               /* 1 = send, 2 = receive */

    int  msgtype = 1;

    int  msgkey = 1234;

    while ((opt = getopt(argc, argv, "srt:k:")) != -1) {

        switch (opt) {

        case 's':

            mode = 1;

            break;

        case 'r':

            mode = 2;

            break;

        case 't':

            msgtype = atoi(optarg);

            if (msgtype <= 0)

                usage(argv[0], "-t option must be greater than 0\n");

            break;

        case 'k':

            msgkey = atoi(optarg);

            break;

        default:

            usage(argv[0], "Unrecognized option\n");

        }

    }

    if (mode == 0)

        usage(argv[0], "must use either -s or -r option\n");

    qid = msgget(msgkey, IPC_CREAT | 0666);

    if (qid == -1) {

        perror("msgget");

        exit(EXIT_FAILURE);

    }

    if (mode == 2)

        get_msg(qid, msgtype);

    else

        send_msg(qid, msgtype);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`msgctl(2)`, `msgget(2)`, `capabilities(7)`, `mq_overview(7)`, `sysvipc(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
