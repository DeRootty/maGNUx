# epoll_ctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/epoll_ctl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-051.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/epoll_ctl.2`; SHA-256 `70ded9e2303bc1df155f881c5cea1178816d320b32f0de3189bb4a3f7fc1bd06`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`epoll_ctl` - interfaz de control de un descriptor de archivo `epoll`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/epoll.h>
```

```
int epoll_ctl(int epfd, int op, int fd,
              struct epoll_event *_Nullable event);
```

## Descripción

Esta llamada al sistema añade, modifica o elimina entradas de la lista de interés de la instancia de `epoll(7)` identificada por el descriptor de archivo `epfd`. Solicita que se realice la operación `op` sobre el descriptor de destino `fd`.

| Valor de `op` | Operación |
|---|---|
| `EPOLL_CTL_ADD` | Añade una entrada a la lista de interés de `epfd`. La entrada contiene `fd`, una referencia a la correspondiente descripción de archivo abierto (véanse `epoll(7)` y `open(2)`) y los ajustes especificados en `event`. |
| `EPOLL_CTL_MOD` | Sustituye la configuración de `fd` en la lista de interés por la indicada en `event`. |
| `EPOLL_CTL_DEL` | Da de baja el descriptor de destino `fd` de la lista de interés. Se ignora `event`, que puede ser `NULL` (véase **Fallos**). |

El argumento `event` describe el objeto asociado al descriptor `fd`. La estructura `struct epoll_event` se describe en `epoll_event(3type)`.

El miembro `data` de `epoll_event` especifica los datos que el núcleo debe guardar y devolver mediante `epoll_wait(2)` cuando el descriptor esté listo.

El miembro `events` de `epoll_event` es una máscara formada mediante el OR bit a bit de cero o más tipos de eventos e indicadores de entrada. `epoll_wait(2)` devuelve los tipos de eventos. Los indicadores de entrada modifican su comportamiento y no se devuelven.

**Tipos de eventos**

| Evento | Significado |
|---|---|
| `EPOLLIN` | El archivo asociado está disponible para operaciones de lectura con `read(2)`. |
| `EPOLLOUT` | El archivo asociado está disponible para operaciones de escritura con `write(2)`. |
| `EPOLLRDHUP` (desde Linux 2.6.17) | El otro extremo de un socket de flujo cerró la conexión o cerró su lado de escritura. Este indicador simplifica especialmente la detección del cierre del otro extremo cuando se emplean notificaciones por flanco. |
| `EPOLLPRI` | Hay una condición excepcional en el descriptor. Véase la explicación de `POLLPRI` en `poll(2)`. |
| `EPOLLERR` | Se produjo un error en el descriptor asociado. También se notifica en el extremo de escritura de una tubería cuando se ha cerrado el extremo de lectura. `epoll_wait(2)` siempre informa de este evento cuando se produce, incluso si se omite de `events` al llamar a `epoll_ctl()`. |
| `EPOLLHUP` | Se produjo una desconexión en el descriptor asociado. `epoll_wait(2)` siempre espera este evento, aunque se omita de `events` al llamar a `epoll_ctl()`. |

Al leer de una tubería o de un socket de flujo, `EPOLLHUP` solo indica que el interlocutor cerró su extremo del canal. Las lecturas posteriores devolverán 0 (fin de archivo) únicamente cuando se hayan consumido todos los datos pendientes del canal.

**Indicadores de entrada**

**`EPOLLET`** solicita notificaciones por flanco para el descriptor asociado. Por omisión, `epoll` utiliza notificaciones por nivel. Véase `epoll(7)` para más detalles sobre ambos mecanismos.

**`EPOLLONESHOT`** (desde Linux 2.6.2) solicita una sola notificación para el descriptor. Cuando `epoll_wait(2)` notifica un evento de ese descriptor, este queda deshabilitado en la lista de interés y `epoll` deja de comunicar eventos suyos. Para reactivarlo con una máscara de eventos nueva hay que llamar a `epoll_ctl()` con `EPOLL_CTL_MOD`.

**`EPOLLWAKEUP`** (desde Linux 3.5) impide que el sistema entre en suspensión o hibernación mientras el evento esté pendiente o en procesamiento, siempre que tanto `EPOLLONESHOT` como `EPOLLET` estén desactivados y el proceso tenga la capacidad `CAP_BLOCK_SUSPEND`.

Se considera que el procesamiento comienza cuando `epoll_wait(2)` devuelve el evento y termina en cuanto se da una de las situaciones siguientes.

- Se vuelve a llamar a `epoll_wait(2)` sobre el mismo descriptor de `epoll(7)`.
- Se cierra ese descriptor de `epoll`.
- Se da de baja el descriptor del evento mediante `EPOLL_CTL_DEL`.
- Se desactiva `EPOLLWAKEUP` para el descriptor del evento mediante `EPOLL_CTL_MOD`.

Véase también **Fallos**.

**`EPOLLEXCLUSIVE`** (desde Linux 4.5) establece el modo de despertar exclusivo para el descriptor de `epoll` que se asocia a `fd`. Cuando varios descriptores de `epoll` vigilan el mismo archivo de destino con `EPOLLEXCLUSIVE` y se produce un evento que los despierta, **uno o más** de ellos reciben un evento mediante `epoll_wait(2)`. Por omisión, sin `EPOLLEXCLUSIVE`, todos reciben el evento. El modo exclusivo permite evitar en ciertos casos que se despierten muchos procesos a la vez para atender el mismo evento.

Si el mismo descriptor figura en varias instancias de `epoll`, unas con `EPOLLEXCLUSIVE` y otras sin él, reciben el evento todas las que omitieron `EPOLLEXCLUSIVE` y al menos una de las que lo especificaron.

Se pueden combinar con `EPOLLEXCLUSIVE` los valores `EPOLLIN`, `EPOLLOUT`, `EPOLLWAKEUP` y `EPOLLET`. También se admiten `EPOLLHUP` y `EPOLLERR`, aunque siempre se notifican si se producen, figuren o no en `events`. Especificar otros valores en `events` produce el error `EINVAL`.

`EPOLLEXCLUSIVE` solo puede usarse con `EPOLL_CTL_ADD`. Si se usa con `EPOLL_CTL_MOD` se produce un error. Además, una vez activado `EPOLLEXCLUSIVE` mediante `epoll_ctl()`, cualquier `EPOLL_CTL_MOD` posterior sobre el mismo par `epfd`, `fd` produce un error. También falla `epoll_ctl()` si se especifica `EPOLLEXCLUSIVE` en `events` y el descriptor de destino `fd` identifica a su vez una instancia de `epoll`. En todos estos casos el error es `EINVAL`.

## Valor de retorno

En caso de éxito, `epoll_ctl()` devuelve cero. En caso de error, devuelve `-1` y asigna a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `EBADF` | `epfd` o `fd` no es un descriptor de archivo válido. |
| `EEXIST` | Se solicitó `EPOLL_CTL_ADD` y `fd` ya está registrado en esta instancia de `epoll`. |
| `EINVAL` | `epfd` no es un descriptor de `epoll`, `fd` es igual a `epfd` o la interfaz no admite la operación `op` solicitada. |
| `EINVAL` | En `events` se especificó un tipo de evento no válido junto con `EPOLLEXCLUSIVE`. |
| `EINVAL` | Se solicitó `EPOLL_CTL_MOD` y `events` incluía `EPOLLEXCLUSIVE`. |
| `EINVAL` | Se solicitó `EPOLL_CTL_MOD` y ya se había aplicado `EPOLLEXCLUSIVE` a este par `epfd`, `fd`. |
| `EINVAL` | Se especificó `EPOLLEXCLUSIVE` en `event` y `fd` identifica una instancia de `epoll`. |
| `ELOOP` | `fd` identifica una instancia de `epoll` y la operación `EPOLL_CTL_ADD` crearía un ciclo entre instancias que se vigilan mutuamente o una profundidad de anidamiento superior a 5. |
| `ENOENT` | Se solicitó `EPOLL_CTL_MOD` o `EPOLL_CTL_DEL` y `fd` no está registrado en esta instancia de `epoll`. |
| `ENOMEM` | No había memoria suficiente para realizar la operación de control `op`. |
| `ENOSPC` | Al intentar registrar un nuevo descriptor en una instancia de `epoll` mediante `EPOLL_CTL_ADD` se alcanzó el límite de `/proc/sys/fs/epoll/max_user_watches`. Véase `epoll(7)`. |
| `EPERM` | El archivo de destino identificado por `fd` no admite `epoll`. Puede ocurrir, por ejemplo, con un archivo ordinario o un directorio. |

## Estándares

Linux.

## Historia

Linux 2.6, glibc 2.3.2.

## Notas

La interfaz `epoll` admite todos los descriptores de archivo compatibles con `poll(2)`.

## Fallos

Antes de Linux 2.6.9, `EPOLL_CTL_DEL` exigía un puntero no nulo en `event`, aunque ignoraba el argumento. Desde Linux 2.6.9 se puede pasar `NULL` en `event` con `EPOLL_CTL_DEL`. Las aplicaciones que deban funcionar en núcleos anteriores a Linux 2.6.9 deberían pasar un puntero no nulo.

Si se indica `EPOLLWAKEUP` en `flags` y quien llama carece de `CAP_BLOCK_SUSPEND`, el núcleo **ignora el indicador sin avisar**. Este comportamiento es necesario porque la implementación original no comprobaba la validez de `flags`. Al introducir `EPOLLWAKEUP`, se añadió una comprobación que hacía fallar la llamada si faltaba `CAP_BLOCK_SUSPEND`. Esto dejó sin funcionar al menos una aplicación de espacio de usuario que por casualidad activaba ese bit sin utilizarlo. Una aplicación robusta debería cerciorarse de que dispone de `CAP_BLOCK_SUSPEND` cuando vaya a usar `EPOLLWAKEUP`.

## Véase también

`epoll_create(2)`, `epoll_wait(2)`, `ioctl_eventpoll(2)`, `poll(2)`, `epoll(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
