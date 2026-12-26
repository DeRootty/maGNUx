# mq_receive(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_receive.3) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-021.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_receive.3`; SHA-256 `ff063c05ae5be90d3e301430f84341cb95483590c4a9cca620c30ddc3319b28a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mq_receive, mq_timedreceive` - recibir un mensaje de una cola de mensajes

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <mqueue.h>
```

```
ssize_t mq_receive(size_t msg_len;
                   mqd_t mqdes, char msg_ptr[msg_len],
                   size_t msg_len, unsigned int *msg_prio);
```

```
#include <time.h>
#include <mqueue.h>
```

```
ssize_t mq_timedreceive(size_t msg_len;
                   mqd_t mqdes, char *restrict msg_ptr[msg_len],
                   size_t msg_len, unsigned int *restrict msg_prio,
                   const struct timespec *restrict abs_timeout);
```

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`mq_timedreceive()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

`mq_receive()` extrae de la cola identificada por el descriptor `mqdes` el mensaje más antiguo entre los de mayor prioridad y lo coloca en el búfer al que apunta `msg_ptr`. El argumento `msg_len` especifica el tamaño de ese búfer, que debe ser mayor o igual que el atributo `mq_msgsize` de la cola (véase `mq_getattr(3)`). Si `msg_prio` es distinto de `NULL`, la prioridad del mensaje recibido se devuelve en el búfer al que apunta.

Si la cola está vacía, de manera predeterminada `mq_receive()` se bloquea hasta que haya un mensaje disponible o hasta que un manejador de señales interrumpa la llamada. Si la descripción de la cola de mensajes tiene activado `O_NONBLOCK`, la llamada falla inmediatamente con `EAGAIN`.

`mq_timedreceive()` funciona igual que `mq_receive()` con una salvedad. Si la cola está vacía y la descripción de la cola tiene desactivado `O_NONBLOCK`, `abs_timeout` apunta a una estructura `timespec(3)` que fija el límite de la espera. Es un instante absoluto expresado en segundos y nanosegundos desde el inicio de la época Unix, 1970-01-01 00:00:00 +0000 (UTC).

Si no hay ningún mensaje disponible y el plazo ya ha vencido al efectuar la llamada, `mq_timedreceive()` retorna inmediatamente.

## Valor de retorno

En caso de éxito, `mq_receive()` y `mq_timedreceive()` devuelven el número de bytes del mensaje recibido. En caso de error devuelven -1 y establecen `errno` para indicar el error.

## Errores

- `EAGAIN`. La cola estaba vacía y la descripción de la cola a la que se refiere `mqdes` tenía activado `O_NONBLOCK`.
- `EBADF`. El descriptor indicado en `mqdes` no era válido o no se había abierto para lectura.
- `EINTR`. Un manejador de señales interrumpió la llamada (véase `signal(7)`).
- `EINVAL`. La llamada se habría bloqueado y `abs_timeout` no era válido porque `tv_sec` era negativo, o porque `tv_nsec` era negativo o superior a 1 000 000 000.
- `EMSGSIZE`. `msg_len` era menor que el atributo `mq_msgsize` de la cola de mensajes.
- `ETIMEDOUT`. El plazo venció antes de que pudiera transferirse un mensaje.

## Atributos

Véase `attributes(7)` para una explicación de los términos de este apartado.

| Interfaz | Atributo | Valor |
|---|---|---|
| `mq_receive()`, `mq_timedreceive()` | Seguridad entre hilos | MT-Safe |

## Versiones

En Linux, `mq_timedreceive()` es una llamada al sistema y `mq_receive()` es una función de biblioteca implementada sobre esa llamada.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_open(3)`, `mq_send(3)`, `mq_unlink(3)`, `timespec(3)`, `mq_overview(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
