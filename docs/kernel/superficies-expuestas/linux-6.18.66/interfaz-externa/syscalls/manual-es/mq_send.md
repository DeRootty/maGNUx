# mq_send(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_send.3) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/mq_send.3`; SHA-256 `876f270a260f0412b8e474b6759fbdf652625aea67e38bd4a2779c6ffc416bd4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`mq_send, mq_timedsend` - enviar un mensaje a una cola de mensajes

## Biblioteca

Biblioteca en tiempo real (`librt`, `-lrt`)

## Sinopsis

```
#include <mqueue.h>
```

```
int mq_send(size_t msg_len;
              mqd_t mqdes, const char msg_ptr[msg_len],
              size_t msg_len, unsigned int msg_prio);
```

```
#include <time.h>
#include <mqueue.h>
```

```
int mq_timedsend(size_t msg_len;
              mqd_t mqdes, const char msg_ptr[msg_len],
              size_t msg_len, unsigned int msg_prio,
              const struct timespec *abs_timeout);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`mq_timedsend()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

`mq_send()` añade el mensaje apuntado por `msg_ptr` a la cola de mensajes a la que se refiere el descriptor de la cola de mensajes `mqdes`. El argumento `msg_len` especifica la longitud del mensaje apuntado por `msg_ptr`; esta longitud debe ser inferior o igual al atributo `mq_msgsize` de la cola. Se permiten mensajes de cero-longitud.

El argumento `msg_prio` es un entero no negativo que especifica la prioridad de este mensaje. Los mensajes se colocan en la cola para disminuir el orden de prioridad, con nuevos mensajes de la misma prioridad que se colocan después de mensajes antiguos con la misma prioridad. Vea `mq_overview(7)` para obtener detalles sobre el rango para la prioridad del mensaje.

Si la cola del mensaje ya está llena (es decir, el número de mensajes en la cola equivale a la cola de la cola `mq_maxmsg` atributo), entonces, por defecto, `mq_send()` bloques hasta que el espacio suficiente se ponga disponible para permitir que el mensaje sea apagado, o hasta que la llamada sea interrumpida por un manipulador de señal. `O_NONBLOCK` indicador está habilitada para la descripción de la cola del mensaje, entonces la llamada falla inmediatamente con el error `EAGAIN`.

`mq_timedsend()` se comporta igual que `mq_send()`, excepto que si la cola está llena y el indicador `O_NONBLOCK` no está habilitada para la descripción de la cola de mensajes, entonces `abs_timeout` apunta a una estructura que especifica cuánto tiempo la llamada bloqueará. Este valor es un tiempo absoluto en segundos y nanosegundos desde la época, 1970-01-01 00:00:00 +0000 (`UTC`), especificado en un `timespec(3)` estructura.

Si la cola del mensaje está llena, y el tiempo de salida ya ha expirado para el momento de la llamada, `mq_timedsend()` regresa inmediatamente.

## Valor de retorno

En caso de éxito, `mq_send()` y `mq_timedsend()` devolver cero; en error, -1 es devuelto, con `errno` conjunto para indicar el error.

## Errores

`EAGAIN`

: La cola estaba llena, y el indicador `O_NONBLOCK` fue establecida para la descripción de la cola de mensajes a la que se refiere `mqdes`.

`EBADF`

: El descriptor especificado en `mqdes` fue inválido o no abierto para escribir.

`EINTR`

: La llamada fue interrumpida por un manipulador de señal; véase `signal(7)`.

`EINVAL`

: La llamada habría bloqueado, y `abs_timeout` era inválida, ya sea porque `tv_sec` era menos de cero, o porque `tv_nsec` era menos de cero o mayor que 1000 millón.

`EMSGSIZE`

: `msg_len` era mayor que el atributo `mq_msgsize` de la cola de mensajes.

`ETIMEDOUT`

: La llamada se dio a conocer antes de que se pudiera transferir un mensaje.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| `mq_send` (), `mq_timedsend` () | Seguridad de los panes | MT-Safe |

## Versiones

En Linux, `mq_timedsend()` es una llamada al sistema, y `mq_send()` es una función de biblioteca enmarcada en la parte superior de esa llamada al sistema.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_open(3)`, `mq_receive(3)`, `mq_unlink(3)`, `timespec(3)`, `mq_overview(7)`, `time(7)`
