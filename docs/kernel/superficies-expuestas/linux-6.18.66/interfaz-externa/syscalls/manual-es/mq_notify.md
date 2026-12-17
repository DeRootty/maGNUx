# mq_notify(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_notify.3) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_notify.3`; SHA-256 `26261b5d68b0b4fac459ea87e6ce2ec93943b04054d8c5698232e207de75b377`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mq_notify` - registrarse para la notificación cuando se dispone de un mensaje

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <mqueue.h>
#include <signal.h>           /* Definition of SIGEV_* constants */
```

```
int mq_notify(mqd_t mqdes, const struct sigevent *sevp);
```

## Descripción

`mq_notify()` permite que el proceso invocante se registre o no se registre para la entrega de una notificación asincrónica cuando un nuevo mensaje llega a la cola de mensajes vacía a la que se refiere el descriptor de la cola del mensaje `mqdes`.

El argumento `sevp` es un puntero a una estructura `sigevent`. Para la definición y detalles generales de esta estructura, véase `sigevent(3type)`.

Si `sevp` es un puntero no nulo, entonces `mq_notify()` registra el proceso invocante para recibir notificación de mensajes. El campo `sigev_notify` de la estructura `sigevent` a la que `sevp` puntos especifica cómo se debe realizar la notificación. Este campo tiene uno de los siguientes valores:

`SIGEV_NONE`

: Una notificación "null": el proceso invocante se registra como el objetivo de notificación, pero cuando llega un mensaje, no se envía notificación.

`SIGEV_SIGNAL`

: Notificar el proceso enviando la señal especificada en `sigev_signo`. Ver `sigevent(3type)` para detalles generales. El campo `si_code` de la estructura `siginfo_t` se establecerá a `SI_MESGQ`. Además, `si_pid` se establecerá a `PID` del proceso que envió el mensaje, y `si_uid` se establecerá en el ID de usuario real del proceso de envío.

`SIGEV_THREAD`

: Al enviar mensajes, invoque `sigev_notify_function` como si fuera la función inicial de un nuevo hilo. Ver `sigevent(3type)` para más detalles.

Sólo un proceso puede ser registrado para recibir notificación de una cola de mensaje.

Si `sevp` es `NULL`, y el proceso invocante está actualmente registrado para recibir notificaciones para esta cola de mensajes, entonces se retira el registro; otro proceso puede luego registrarse para recibir una notificación de mensaje para esta cola.

La notificación de mensajes sólo ocurre cuando llega un nuevo mensaje y la cola estaba previamente vacía. Si la cola no estaba vacía en el momento en que se llamó `mq_notify()`, entonces se realizará una notificación sólo después de que se vacia la cola y llega un nuevo mensaje.

Si otro proceso o hilo está esperando para leer un mensaje de una cola vacía utilizando `mq_receive(3)`, entonces se ignora cualquier registro de notificación de mensajes: el mensaje se entrega al proceso o el hilo llamando a `mq_receive(3)`, y el registro de notificación de mensajes permanece en vigor.

La notificación se produce una vez: después de que se envía una notificación, se retira el registro de notificación y se puede registrar otro proceso para la notificación de mensajes. Si el proceso notificado desea recibir la siguiente notificación, puede utilizar `mq_notify()` para solicitar una notificación adicional. Esto debe hacerse antes de vaciar todos los mensajes no leídos de la cola. (La colocación de la cola en modo de no bloqueo es útil para vaciar la cola de mensajes sin bloquear una vez que esté vacía.)

## Valor de retorno

En el éxito `mq_notify()` devuelve 0; en error, -1 es devuelto, con `errno` set para indicar el error.

## Errores

`EBADF`

: El descriptor de cola de mensaje especificado en `mqdes` es inválido.

`EBUSY`

: Otro proceso ya se ha registrado para recibir notificación para esta cola de mensajes.

`EINVAL`

: `sevp->sigev_notify` no es uno de los valores permitidos; o `sevp->sigev_notify` es `SIGEV_SIGNAL` y `sevp->sigev_signo` no es un número de señal válido.

`ENOMEM`

: Recuerdo insuficiente.

`POSIX.1`-2008 dice que una implementación puede generar un error `EINVAL` si `sevp` es `NULL`, y el callador no está registrado actualmente para recibir notificaciones para la cola `mqdes`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `mq_notify` () | Seguridad de los panes | MT-Safe |

## Versiones

### Diferencias de biblioteca/canal C

En la implementación glibc, la función `mq_notify()` se implementa en la parte superior de la llamada al sistema del mismo nombre. Cuando `sevp` es `NULL`, o especifica un mecanismo de notificación distinto a `SIGEV_THREAD`, la función de biblioteca invoca directamente la llamada al sistema. Para `SIGEV_THREAD`, gran parte de la implementación reside dentro de la biblioteca, en lugar del núcleo. (Esto es necesariamente así, ya que el hilo que implica el manejo de la notificación es uno que debe ser gestionado por la biblioteca C `POSIX` aplicación de hilos.) La implementación implica el uso de una versión cruda `netlink(7)` socket y crea un nuevo hilo para cada notificación que se entrega al proceso.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Ejemplos

El siguiente programa registra una solicitud de notificación para la cola de mensaje llamada en su argumento de línea de comandos. La notificación se realiza mediante la creación de un hilo. El hilo ejecuta una función que lee un mensaje de la cola y luego termina el proceso.

### Código fuente del programa

```
#include <err.h>
#include <mqueue.h>
#include <pthread.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
static void                     /* Thread start function */
tfunc(union sigval sv)
{

    struct mq_attr attr;

    ssize_t nr;

    void *buf;

    mqd_t mqdes = *((mqd_t *) sv.sival_ptr);

    /* Determine max. msg size; allocate buffer to receive msg */

    if (mq_getattr(mqdes, &attr) == -1)

        err(EXIT_FAILURE, "mq_getattr");

    buf = malloc(attr.mq_msgsize);

    if (buf == NULL)

        err(EXIT_FAILURE, "malloc");

    nr = mq_receive(mqdes, buf, attr.mq_msgsize, NULL);

    if (nr == -1)

        err(EXIT_FAILURE, "mq_receive");

    printf("Read %zd bytes from MQ\n", nr);

    free(buf);

    exit(EXIT_SUCCESS);         /* Terminate the process */
}
int
main(int argc, char *argv[])
{

    mqd_t mqdes;

    struct sigevent sev;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s <mq-name>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    mqdes = mq_open(argv[1], O_RDONLY);

    if (mqdes == (mqd_t) -1)

        err(EXIT_FAILURE, "mq_open");

    sev.sigev_notify = SIGEV_THREAD;

    sev.sigev_notify_function = tfunc;

    sev.sigev_notify_attributes = NULL;

    sev.sigev_value.sival_ptr = &mqdes;   /* Arg. to thread func.  */

    if (mq_notify(mqdes, &sev) == -1)

        err(EXIT_FAILURE, "mq_notify");

    pause();    /* Process will be terminated by thread function */
}
```

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_open(3)`, `mq_receive(3)`, `mq_send(3)`, `mq_unlink(3)`, `mq_overview(7)`, `sigevent(3type)`
