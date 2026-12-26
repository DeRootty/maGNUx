# mq_send(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mq_send.3) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-021.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`mq_timedsend()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

`mq_send()` añade el mensaje al que apunta `msg_ptr` a la cola identificada por el descriptor `mqdes`. El argumento `msg_len` especifica la longitud de ese mensaje, que debe ser menor o igual que el atributo `mq_msgsize` de la cola. Se admiten mensajes de longitud cero.

El entero no negativo `msg_prio` indica la prioridad del mensaje. Los mensajes se insertan por orden decreciente de prioridad. A igualdad de prioridad, los nuevos se colocan detrás de los anteriores. Véase `mq_overview(7)` para conocer el intervalo de prioridades.

Si la cola está llena (el número de mensajes es igual al atributo `mq_maxmsg` de la cola), de manera predeterminada `mq_send()` se bloquea hasta que haya espacio suficiente para encolar el mensaje o hasta que un manejador de señales interrumpa la llamada. Si la descripción de la cola de mensajes tiene activado `O_NONBLOCK`, la llamada falla inmediatamente con `EAGAIN`.

`mq_timedsend()` funciona igual que `mq_send()` con una salvedad. Si la cola está llena y la descripción de la cola tiene desactivado `O_NONBLOCK`, `abs_timeout` apunta a una estructura `timespec(3)` que fija el límite de la espera. Es un instante absoluto expresado en segundos y nanosegundos desde el inicio de la época Unix, 1970-01-01 00:00:00 +0000 (UTC).

Si la cola está llena y el plazo ya ha vencido al efectuar la llamada, `mq_timedsend()` retorna inmediatamente.

## Valor de retorno

En caso de éxito, `mq_send()` y `mq_timedsend()` devuelven cero. En caso de error devuelven -1 y establecen `errno` para indicar el error.

## Errores

- `EAGAIN`. La cola estaba llena y la descripción de la cola a la que se refiere `mqdes` tenía activado `O_NONBLOCK`.
- `EBADF`. El descriptor indicado en `mqdes` no era válido o no se había abierto para escritura.
- `EINTR`. Un manejador de señales interrumpió la llamada (véase `signal(7)`).
- `EINVAL`. La llamada se habría bloqueado y `abs_timeout` no era válido porque `tv_sec` era negativo, o porque `tv_nsec` era negativo o superior a 1 000 000 000.
- `EMSGSIZE`. `msg_len` era mayor que el atributo `mq_msgsize` de la cola de mensajes.
- `ETIMEDOUT`. El plazo venció antes de que pudiera transferirse un mensaje.

## Atributos

Véase `attributes(7)` para una explicación de los términos de este apartado.

| Interfaz | Atributo | Valor |
|---|---|---|
| `mq_send()`, `mq_timedsend()` | Seguridad entre hilos | MT-Safe |

## Versiones

En Linux, `mq_timedsend()` es una llamada al sistema y `mq_send()` es una función de biblioteca implementada sobre esa llamada.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001.

## Véase también

`mq_close(3)`, `mq_getattr(3)`, `mq_notify(3)`, `mq_open(3)`, `mq_receive(3)`, `mq_unlink(3)`, `timespec(3)`, `mq_overview(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
