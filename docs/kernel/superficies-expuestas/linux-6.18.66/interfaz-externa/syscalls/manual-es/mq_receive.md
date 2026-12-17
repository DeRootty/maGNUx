# mq_receive(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_receive.3) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_receive.3`; SHA-256 `ff063c05ae5be90d3e301430f84341cb95483590c4a9cca620c30ddc3319b28a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mq_receive, mq_timedreceive` - recibir un mensaje de una cola de mensaje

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`mq_timedreceive()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

`mq_receive()` elimina el mensaje más antiguo con la máxima prioridad de la cola de mensajes a la que se refiere el descriptor de la cola de mensajes `mqdes`, y lo coloca en el búfer apuntado por `msg_ptr`. El argumento `msg_len` especifica el tamaño del búfer apuntado por `msg_ptr`; esto debe ser mayor o igual al atributo `mq_msgsize` de la cola (ver `mq_getattr(3)`). Si `msg_prio` no es `NULL`, entonces el búfer al que apunta se utiliza para devolver la prioridad asociada con el mensaje recibido.

Si la cola está vacía, entonces, por defecto, `mq_receive()` bloques hasta que se ponga a disposición un mensaje, o la llamada es interrumpida por un manipulador de señal. Si el indicador `O_NONBLOCK` está habilitada para la descripción de la cola del mensaje, entonces la llamada falla inmediatamente con el error `EAGAIN`.

`mq_timedreceive()` se comporta igual que `mq_receive()`, excepto que si la cola está vacía y el indicador `O_NONBLOCK` no está habilitada para la descripción de la cola de mensajes, entonces `abs_timeout` apunta a una estructura que especifica cuánto tiempo la llamada bloqueará. Este valor es un tiempo absoluto en segundos y nanosegundos desde la época, 1970-01-01 00:00:00 +0000 (`UTC`), especificado en un `timespec(3)` estructura.

Si no hay mensaje disponible, y el tiempo de salida ya ha expirado para el momento de la llamada, `mq_timedreceive()` regresa inmediatamente.

## Valor de retorno

En caso de éxito, `mq_receive()` y `mq_timedreceive()` devuelven el número de bytes en el mensaje recibido; en error, -1 es devuelto, con `errno` conjunto para indicar el error.

## Errores

`EAGAIN`

: La cola estaba vacía, y el indicador `O_NONBLOCK` fue establecida para la descripción de la cola de mensajes a la que se refiere `mqdes`.

`EBADF`

: El descriptor especificado en `mqdes` fue inválido o no abierto para la lectura.

`EINTR`

: La llamada fue interrumpida por un manipulador de señal; véase `signal(7)`.

`EINVAL`

: La llamada habría bloqueado, y `abs_timeout` era inválida, ya sea porque `tv_sec` era menos de cero, o porque `tv_nsec` era menos de cero o mayor que 1000 millón.

`EMSGSIZE`

: `msg_len` era menos que el atributo `mq_msgsize` de la cola de mensajes.

`ETIMEDOUT`

: La llamada se dio a conocer antes de que se pudiera transferir un mensaje.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `mq_receive` (), `mq_timedreceive` () | Seguridad de los panes | MT-Safe |

## Versiones

En Linux, `mq_timedreceive()` es una llamada al sistema, y `mq_receive()` es una función de biblioteca enmarcada en la parte superior de esa llamada al sistema.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_open(3)`, `mq_send(3)`, `mq_unlink(3)`, `timespec(3)`, `mq_overview(7)`, `time(7)`
