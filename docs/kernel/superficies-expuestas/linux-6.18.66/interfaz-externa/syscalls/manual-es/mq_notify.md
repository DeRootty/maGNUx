# mq_notify(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_notify.3) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-028.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_notify.3`; SHA-256 `26261b5d68b0b4fac459ea87e6ce2ec93943b04054d8c5698232e207de75b377`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mq_notify` — registrarse para recibir un aviso cuando haya un mensaje disponible

## Biblioteca

Biblioteca de tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <mqueue.h>
#include <signal.h>           /* Definition of SIGEV_* constants */
```

```
int mq_notify(mqd_t mqdes, const struct sigevent *sevp);
```

## Descripción

`mq_notify()` permite al proceso que llama solicitar o cancelar una notificación asíncrona para cuando llegue un mensaje nuevo a la cola vacía identificada por el descriptor `mqdes`.

El argumento `sevp` es un puntero a una estructura `sigevent`. Véase `sigevent(3type)` para consultar su definición y características generales.

Si `sevp` es un puntero no nulo, `mq_notify()` registra al proceso que llama para que reciba una notificación. El campo `sigev_notify` de la estructura `sigevent` a la que apunta `sevp` indica el mecanismo de notificación mediante uno de los valores siguientes.

- `SIGEV_NONE`. Notificación nula. El proceso queda registrado como destinatario, pero al llegar un mensaje no se envía ningún aviso.
- `SIGEV_SIGNAL`. Se envía al proceso la señal indicada en `sigev_signo`. Véase `sigevent(3type)` para más detalles. En la estructura `siginfo_t`, `si_code` toma el valor `SI_MESGQ`, `si_pid` contiene el PID del proceso que envió el mensaje y `si_uid` contiene el identificador de usuario real de ese proceso.
- `SIGEV_THREAD`. Al entregarse el mensaje, se invoca `sigev_notify_function` como si fuera la función de inicio de un hilo nuevo. Véase `sigevent(3type)`.

Solo un proceso a la vez puede estar registrado para recibir notificaciones de una cola de mensajes.

Si `sevp` es `NULL` y el proceso que llama está registrado para recibir notificaciones de esa cola, se cancela su registro. A partir de entonces puede registrarse otro proceso.

La notificación solo se produce cuando llega un mensaje nuevo y la cola estaba vacía. Si la cola contenía mensajes al llamar a `mq_notify()`, habrá que esperar a que se vacíe y llegue un mensaje nuevo.

Si otro proceso o hilo está esperando en `mq_receive(3)` para leer un mensaje de una cola vacía, el mensaje se entrega directamente a ese proceso o hilo. En ese caso se omite la notificación y el registro sigue vigente.

Cada registro da lugar a una sola notificación. Una vez entregada, se cancela el registro y otro proceso puede registrarse. Para recibir el siguiente aviso, el proceso notificado puede volver a llamar a `mq_notify()`. Debe hacerlo antes de retirar todos los mensajes pendientes de lectura. El modo sin bloqueo permite vaciar la cola sin que la lectura se bloquee cuando ya no queden mensajes.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBADF`. El descriptor de cola de mensajes `mqdes` no es válido.
- `EBUSY`. Otro proceso ya se ha registrado para recibir notificaciones de esta cola.
- `EINVAL`. El valor de `sevp->sigev_notify` no está permitido, o bien es `SIGEV_SIGNAL` y `sevp->sigev_signo` no es un número de señal válido.
- `ENOMEM`. Memoria insuficiente.

POSIX.1-2008 permite que una implementación genere el error `EINVAL` si `sevp` es `NULL` y el proceso que llama no está registrado en ese momento para recibir notificaciones de la cola `mqdes`.

## Atributos

Véase `attributes(7)` para una explicación de los términos empleados en este apartado.

| Interfaz | Atributo | Valor |
| --- | --- | --- |
| `mq_notify()` | Seguridad en programas con varios hilos | MT-Safe |

## Versiones

### Diferencias entre la biblioteca de C y el núcleo

En glibc, la función de biblioteca `mq_notify()` se basa en la llamada al sistema del mismo nombre. Si `sevp` es `NULL` o indica un mecanismo distinto de `SIGEV_THREAD`, la función invoca directamente la llamada al sistema.

Para `SIGEV_THREAD`, gran parte de la implementación reside en la biblioteca, ya que el hilo que atiende la notificación debe gestionarse mediante la implementación de hilos POSIX de la biblioteca de C. Se utiliza un socket de tipo *raw* de `netlink(7)` y se crea un hilo nuevo por cada notificación entregada al proceso.

## Estándares

POSIX.1-2008.

## Historia

POSIX.1-2001.

## Ejemplos

El programa siguiente solicita una notificación para la cola de mensajes cuyo nombre recibe como argumento en la línea de órdenes. La notificación se realiza creando un hilo que ejecuta una función. Esta lee un mensaje de la cola y termina el proceso.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
