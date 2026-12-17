# msgop(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msgop.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msgop.2`; SHA-256 `5ffa78a074c46a7ad03cd0213cf0eb717627a51f3ae676bdcddde77ceae92daf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`msgrcv, msgsnd` - Operaciones de cola de mensajes del Sistema V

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

Las llamadas `msgsnd()` y `msgrcv()` se utilizan para enviar mensajes y recibir mensajes desde una cola de mensajes del Sistema V. El proceso invocante debe tener permiso de escritura en la cola del mensaje para enviar un mensaje, y leer el permiso para recibir un mensaje.

El argumento `msgp` es un puntero a una estructura definida por el callador de la siguiente forma general:

```
struct msgbuf {

    long mtype;       /* message type, must be > 0 */

    char mtext[1];    /* message data */
};
```

El campo `mtext` es un array (o otra estructura) cuyo tamaño es especificado por `msgsz`, un valor entero no negativo. Se permite mensajes de longitud cero (es decir, no `mtext` campo) El campo `mtype` debe tener un valor entero estrictamente positivo. Este valor se puede utilizar por el proceso de recepción para la selección de mensajes (ver la descripción de `msgrcv()` abajo).

### `msgsnd()`

La llamada al sistema `msgsnd()` anexa una copia del mensaje apuntado por `msgp` a la cola de mensajes cuyo identificador es especificado por `msqid`.

Si hay espacio suficiente en la cola, `msgsnd()` tiene éxito inmediatamente. La capacidad de cola se rige por el campo `msg_qbytes` en la estructura de datos asociada para la cola de mensajes. Durante la creación de la cola este campo se inicializa a `MSGMNB` bytes, pero este límite se puede modificar utilizando `msgctl(2)`. Se considera que la cola de mensaje está llena si cualquiera de las siguientes condiciones es verdad:

•

: Añadiendo un nuevo mensaje a la cola, el número total de bytes en la cola superaría el tamaño máximo de la cola (el campo `msg_qbytes`).

•

: Agregar otro mensaje a la cola haría que el número total de mensajes en la cola superase el tamaño máximo de la cola (el campo `msg_qbytes`). Este cheque es necesario para evitar que se coloque un número ilimitado de mensajes de cero longitud en la cola. Aunque tales mensajes no contienen datos, sin embargo consumen (cerrado) memoria del núcleo.

Si el espacio insuficiente está disponible en la cola, entonces el comportamiento predeterminado de `msgsnd()` es bloquear hasta que el espacio esté disponible. Si `IPC_NOWAIT` se especifica en `msgflg`, entonces la llamada falla con el error `EAGAIN`.

Una llamada bloqueada `msgsnd()` también puede fallar si:

•

: la cola se retira, en cuyo caso la llamada al sistema falla con `errno` set a `EIDRM`; o

•

: se capta una señal, en cuyo caso la llamada al sistema falla con `errno` configurado a `EINTR`; véase `signal(7)`. (`msgsnd()` nunca se reinicia automáticamente después de ser interrumpida por un manipulador de señal, independientemente del ajuste de el indicador `SA_RESTART` al establecer un manipulador de señal.)

Una vez terminado el mensaje, la estructura de datos de la cola de mensajes se actualiza de la siguiente manera:

•

: `msg_lspid` se establece en el proceso de identificación del proceso invocante.

•

: `msg_qnum` es incrementado por 1.

•

: `msg_stime` se establece a la hora actual.

### `msgrcv()`

La llamada al sistema `msgrcv()` elimina un mensaje de la cola especificada por `msqid` y lo coloca en el búfer apuntado por `msgp`.

El argumento `msgsz` especifica el tamaño máximo de bytes para el miembro `mtext` de la estructura apuntada por el argumento `msgp`. Si el texto del mensaje tiene longitud mayor que `msgsz`, entonces el comportamiento depende de si `MSG_NOERROR` se especifica en `msgflg`. Si se especifica `MSG_NOERROR`, entonces el texto del mensaje se trunca (y la parte truncada se perderá); si `MSG_NOERROR` no se especifica, entonces el mensaje no se elimina de la cola y la llamada al sistema no regresa -1 con `errno` con set a `E2BIG`.

A menos que `MSG_COPY` se especifique en `msgflg` (ver abajo), el argumento `msgtyp` especifica el tipo de mensaje solicitado, como sigue:

•

: Si `msgtyp` es 0, entonces se lee el primer mensaje en la cola.

•

: Si `msgtyp` es mayor que 0, entonces se lee el primer mensaje en la cola del tipo `msgtyp`, a menos que `MSG_EXCEPT` se especifique en `msgflg`, en cuyo caso se leerá el primer mensaje en la cola del tipo no igual a `msgtyp`.

•

: Si `msgtyp` es menos que 0, entonces se leerá el primer mensaje en la cola con el tipo más bajo menos o igual al valor absoluto de `msgtyp`.

El argumento `msgflg` es una máscara de bits construida por ORing juntos cero o más de las siguientes indicadores:

`IPC_NOWAIT`

: Regrese inmediatamente si no hay mensaje del tipo solicitado en la cola. La llamada al sistema falla con `errno` set a `ENOMSG`.

`MSG_COPY` (desde Linux 3.8)

: Nodestructivamente busque una copia del mensaje en la posición ordinal en la cola especificada por `msgtyp` (los mensajes se consideran numerados a partir de 0).

: Esta indicador debe especificarse junto con `IPC_NOWAIT`, con el resultado de que, si no hay mensaje disponible en la posición dada, la llamada falla inmediatamente con el error `ENOMSG`. Debido a que alteran el significado de `msgtyp` en formas ortogonales, `MSG_COPY` y `MSG_EXCEPT` no se pueden especificar ambos en `msgflg`.

: La indicador `MSG_COPY` se agregó para la implementación de la instalación de la restauración del núcleo de control y sólo está disponible si el núcleo fue construido con la opción `CONFIG_CHECKPOINT_RESTORE`.

`MSG_EXCEPT`

: Utilizado con `msgtyp` mayor que 0 para leer el primer mensaje en la cola con el tipo de mensaje que difiere de `msgtyp`.

`MSG_NOERROR`

: Para truncar el texto del mensaje si es más largo que `msgsz` bytes.

Si no hay ningún mensaje del tipo solicitado y `IPC_NOWAIT` no se especifica en `msgflg`, el proceso invocante se bloquea hasta que se produzca una de las siguientes condiciones:

•

: En la cola se coloca un mensaje del tipo deseado.

•

: La cola de mensajes se retira del sistema. En este caso, la llamada al sistema falla con `errno` set a `EIDRM`.

•

: El proceso invocante capta una señal. En este caso, la llamada al sistema falla con `errno` set a `EINTR`. (`msgrcv()` nunca se reinicia automáticamente después de ser interrumpida por un manipulador de señal, independientemente de la configuración de el indicador `SA_RESTART` al establecer un manipulador de señal.)

Una vez terminado el mensaje, la estructura de datos de la cola de mensajes se actualiza de la siguiente manera:

: `msg_lrpid` se establece en el proceso de identificación del proceso invocante.

: `msg_qnum` es decrementado por 1.

: `msg_rtime` se establece a la hora actual.

## Valor de retorno

En caso de éxito, `msgsnd()` devuelve 0 y `msgrcv()` devuelve el número de bytes copiados en el array `mtext`. En el fallo, ambas funciones vuelven -1 y se establece `errno` para indicar el error.

## Errores

`msgsnd()` puede fallar con los siguientes errores:

`EACCES`

: El proceso invocante no tiene permiso de escribir en la cola de mensajes, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su `IPC` namespace.

`EAGAIN`

: El mensaje no se puede enviar debido al límite `msg_qbytes` para la cola y `IPC_NOWAIT` fue especificado en `msgflg`.

`EFAULT`

: La dirección señalada por `msgp` no es accesible.

`EIDRM`

: La cola del mensaje fue eliminada.

`EINTR`

: Dormir en una condición de cola de mensaje completo, el proceso cogió una señal.

`EINVAL`

: Valor inválido `msqid`, o valor no positivo `mtype`, o valor inválido `msgsz` (menos que 0 o mayor que el valor del sistema `MSGMAX`).

`ENOMEM`

: El sistema no tiene suficiente memoria para hacer una copia del mensaje apuntado por `msgp`.

`msgrcv()` puede fallar con los siguientes errores:

`E2BIG`

: La longitud de texto del mensaje es mayor que `msgsz` y `MSG_NOERROR` no se especifica en `msgflg`.

`EACCES`

: El proceso invocante no tiene permiso de lectura en la cola de mensajes, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su `IPC` namespace.

`EFAULT`

: La dirección señalada por `msgp` no es accesible.

`EIDRM`

: Mientras el proceso estaba durmiendo para recibir un mensaje, la cola del mensaje fue eliminada.

`EINTR`

: Mientras el proceso estaba durmiendo para recibir un mensaje, el proceso captó una señal; véase `signal(7)`.

`EINVAL`

: `msqid` era inválido, o `msgsz` era menos que 0.

`EINVAL` (desde Linux 3.14)

: `msgflg` especificó `MSG_COPY`, pero no `IPC_NOWAIT`.

`EINVAL` (desde Linux 3.14)

: `msgflg` especificó tanto `MSG_COPY` como `MSG_EXCEPT`.

`ENOMSG`

: `IPC_NOWAIT` fue especificado en `msgflg` y no existía ningún mensaje del tipo solicitado en la cola del mensaje.

`ENOMSG`

: `IPC_NOWAIT` y `MSG_COPY` fueron especificados en `msgflg` y la cola contiene menos de `msgtyp` mensajes.

`ENOSYS` (desde Linux 3.8)

: Tanto `MSG_COPY` como `IPC_NOWAIT` fueron especificados en `msgflg`, y este kernel fue configurado sin `CONFIG_CHECKPOINT_RESTORE`.

## Estándares

`POSIX.1`-2024 `XSI`.

Las indicadores `MSG_EXCEPT` y `MSG_COPY` son específicas para Linux; sus definiciones pueden ser obtenidas definiendo el macro de prueba de características `_GNU_SOURCE`.

## Historia

SVr4, SUSv1, `POSIX.1`2001`XSI`.

El argumento `msgp` se declara como *struct msgbuf ** en glibc 2.0 y 2.1. Se declara como *void ** en glibc 2.2 y más tarde, según lo exija SUSv2 y SUSv3.

## Notas

Los siguientes límites de los recursos de cola de mensajes afectan a la llamada `msgsnd()`:

`MSGMAX`

: Tamaño máximo de un texto de mensaje, en bytes (valor predeterminado: 8192 bytes). En Linux, este límite se puede leer y modificar a través de `/proc/sys/kernel/msgmax`.

`MSGMNB`

: Número máximo de bytes que se pueden realizar en una cola de mensajes (valor predeterminado: 16384 bytes). En Linux, este límite se puede leer y modificar a través de `/proc/sys/kernel/msgmnb`. Un proceso privilegiado (Linux: un proceso con la capacidad `CAP_SYS_RESOURCE`) puede aumentar el tamaño de una cola de mensaje más allá de `MSGMNB` utilizando la operación `msgctl(2)` `IPC_SET`.

La aplicación no tiene límites intrínsecos a nivel de todo el sistema sobre el número de encabezados de mensajes (`MSGTQL`) y el número de bytes en la reserva de mensajes (`MSGPOOL`).

## Fallos

En Linux 3.13 y antes, si `msgrcv()` fue llamado con el `MSG_COPY` indicador, pero sin `IPC_NOWAIT`, y la cola del mensaje contenía menos que `msgtyp` mensajes, entonces la llamada bloquearía hasta que el siguiente mensaje esté escrito a la cola. En ese momento, la llamada devolvería una copia del mensaje, `regardless` de si ese mensaje estaba en la posición ordinal `msgtyp`. Este fallo está fijo en Linux 3.14.

Especificar tanto `MSG_COPY` como `MSC_EXCEPT` en `msgflg` es un error lógico (ya que estas indicadores imponen diferentes interpretaciones en `msgtyp`).En Linux 3.13 y anteriormente, este error no fue diagnosticado por `msgrcv()`. Este error se fija en Linux 3.14.

## Ejemplos

El programa que figura a continuación muestra el uso de `msgsnd()` y `msgrcv()`.

El programa de ejemplo se ejecuta primero con la opción `-s` para enviar un mensaje y luego ejecutar de nuevo con la opción `-r` para recibir un mensaje.

La siguiente sesión de shell muestra una muestra del programa:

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
