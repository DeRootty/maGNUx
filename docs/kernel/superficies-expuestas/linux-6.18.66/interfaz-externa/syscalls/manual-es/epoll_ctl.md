# epoll_ctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/epoll_ctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/epoll_ctl.2`; SHA-256 `70ded9e2303bc1df155f881c5cea1178816d320b32f0de3189bb4a3f7fc1bd06`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

epoll_ctl - interfaz de control para un descriptor de archivos epoll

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

Esta llamada al sistema se utiliza para añadir, modificar o eliminar entradas en la lista de interés de la instancia `epoll(7)` a la que se refiere el descriptor de ficheros `epfd`. Pide que la operación `op` se realice para el descriptor de ficheros de destino, `fd`.

Valores válidos para el argumento `op` son:

`EPOLL_CTL_ADD`

: Añada una entrada a la lista de interés del descriptor de archivos epoll, `epfd`. La entrada incluye el descriptor de ficheros, `fd`, una referencia a la descripción correspondiente del archivo abierto (ver `epoll(7)` y `open(2)`), y los ajustes especificados en `event`.

`EPOLL_CTL_MOD`

: Cambia la configuración asociada a `fd` en la lista de interés a los nuevos ajustes especificados en `event`.

`EPOLL_CTL_DEL`

: Eliminar (registrar) el descriptor de ficheros de destino `fd` de la lista de interés. El argumento `event` es ignorado y puede ser `NULL` (pero ver `BUGS` abajo).

El argumento `event` describe el objeto vinculado al descriptor de archivos `fd`. El `struct epoll_event` se describe en `epoll_event(3type)`.

El miembro `data` de la estructura `epoll_event` especifica datos que el núcleo debe guardar y luego regresar (via `epoll_wait(2)`) cuando este descriptor de archivo se prepara.

El `events` miembro de la estructura `epoll_event` es una máscara de bit compuesta por ORing juntos cero o más tipos de eventos, devueltos por `epoll_wait(2)`, y indicadores de entrada, que afectan su comportamiento, pero no son devueltos.

`EPOLLIN`

: El archivo asociado está disponible para operaciones `read(2)`.

`EPOLLOUT`

: El archivo asociado está disponible para operaciones `write(2)`.

`EPOLLRDHUP` (desde Linux 2.6.17)

: Stream socket conexión cerrada por pares, o cerrar la escritura de la mitad de conexión. (Esta indicador es especialmente útil para escribir código simple para detectar apagado por pares cuando se utiliza el monitoreo de bordes.)

`EPOLLPRI`

: Hay una condición excepcional en el descriptor de archivos. Vea la discusión de `POLLPRI` en `poll(2)`.

`EPOLLERR`

: La condición de error ocurrió en el descriptor de archivos asociado. Este evento también se reporta para el final de escritura de una tubería cuando el final de lectura ha sido cerrado.

: `epoll_wait(2)` siempre informará para este evento; no es necesario ponerlo en `events` cuando llame a `epoll_ctl()`.

`EPOLLHUP`

: Colgar ocurrió en el descriptor de archivos asociado.

: `epoll_wait(2)` siempre esperará a este evento; no es necesario ponerlo en `events` cuando llame a `epoll_ctl()`.

: Tenga en cuenta que cuando se lee desde un canal como una tubería o un flujo socket, este evento simplemente indica que el par cerró su final del canal. Posteriormente se lee del canal devolverá 0 (fin del archivo) sólo después de que se hayan consumido todos los datos pendientes en el canal.

Y los indicadores de entrada disponibles son:

`EPOLLET`

: Pide notificación de bordes describidor de archivos asociado. El comportamiento predeterminado de `epoll` está activado a nivel. Vea `epoll(7)` para información más detallada sobre la notificación de bloqueo de bordes y de nivel.

`EPOLLONESHOT` (desde Linux 2.6.2)

: Pide una notificación de una instantánea para el descriptor de archivos asociado. Esto significa que después de un evento notificado para el descriptor de archivos por `epoll_wait(2)`, el descriptor de archivos está deshabilitado en la lista de intereses y no se notificarán otros eventos por la interfaz `epoll`. El usuario debe llamar a `epoll_ctl()` con `EPOLL_CTL_MOD` para rearmar el descriptor de archivo con una nueva máscara de evento.

`EPOLLWAKEUP` (desde Linux 3.5)

: Si `EPOLLONESHOT` y `EPOLLET` son claros y el proceso tiene la capacidad `CAP_BLOCK_SUSPEND`, asegúrese de que el sistema no entra "suspendiente" o "hibernado" mientras este evento está pendiente o siendo procesado. El evento se considera como "procesado" desde el momento en que se devuelve por una llamada a `epoll_wait(2)` hasta la siguiente llamada a `epoll_wait(2)` en el mismo descriptor de archivo `epoll(7)`, el cierre del evento `EPOLL_CTL_DEL`, o el desminado de `EPOLLWAKEUP` para el descriptor de archivos de eventos con `EPOLL_CTL_MOD`. Vea también `BUGS`.

`EPOLLEXCLUSIVE` (desde Linux 4.5)

: Establece un modo exclusivo de despertar para el epoll descriptor de archivo que se está adjuntando al descriptor de archivo de destino, `fd`. Cuando ocurre un evento de despertar y se produce epoll descriptores de archivo se adjuntan al mismo archivo de destino `EPOLLEXCLUSIVE`, uno o más de la epoll descriptores de archivos recibirán un evento con `epoll_wait(2)`. El defecto en este escenario (cuando `EPOLLEXCLUSIVE` no está establecido) es para todos epoll descriptores de archivos para recibir un evento. `EPOLLEXCLUSIVE` es útil para evitar problemas de rebaño en ciertos escenarios.

: Si el mismo descriptor de archivos está en múltiples instancias epoll, algunos con el indicador `EPOLLEXCLUSIVE`, y otros sin, entonces los eventos se proporcionarán a todos epoll instancias que no especificaron `EPOLLEXCLUSIVE`, y al menos uno de los casos epoll que especificaron `EPOLLEXCLUSIVE`.

: Los siguientes valores pueden especificarse conjuntamente con `EPOLLEXCLUSIVE`: `EPOLLIN`, `EPOLLOUT`, `EPOLLWAKEUP`, y `EPOLLET`. `EPOLLHUP` y `EPOLLERR` puede ser especificado, pero esto no es necesario: como es habitual, estos eventos siempre se reportan si ocurren, independientemente de si se especifican en `events`. Intentos de especificar otros valores `events` rendimiento del error `EINVAL`.

: `EPOLLEXCLUSIVE` puede ser utilizado sólo en un `EPOLL_CTL_ADD` operación; intentos de emplearla con `EPOLL_CTL_MOD` si se produce un error. `EPOLLEXCLUSIVE` se ha establecido utilizando `epoll_ctl()`, entonces un posterior `EPOLL_CTL_MOD` en el mismo `epfd`, `fd` par produce un error. `epoll_ctl()` que especifica `EPOLLEXCLUSIVE` in in ingles `events` y especifica el descriptor de archivo de destino `fd` como un epoll la instancia fallará igualmente. El error en todos estos casos es `EINVAL`.

## Valor de retorno

Al tener éxito, `epoll_ctl()` devuelve cero. Cuando se produce un error, `epoll_ctl()` devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `epfd` o `fd` no es un descriptor de archivos válido.

`EEXIST`

: `op` fue `EPOLL_CTL_ADD`, y el descriptor de archivos suministrado `fd` ya está registrado con esta instancia epoll.

`EINVAL`

: `epfd` no es un descriptor de archivos `epoll`, o `fd` es el mismo `epfd`, o la operación solicitada `op` no es compatible con esta interfaz.

`EINVAL`

: Se especificó un tipo de evento inválido junto con `EPOLLEXCLUSIVE` en `events`.

`EINVAL`

: `op` fue `EPOLL_CTL_MOD` y `events` incluido `EPOLLEXCLUSIVE`.

`EINVAL`

: `op` fue `EPOLL_CTL_MOD` y el indicador `EPOLLEXCLUSIVE` se ha aplicado previamente a este `epfd`, `fd` par.

`EINVAL`

: `EPOLLEXCLUSIVE` fue especificado en `event` y `fd` se refiere a una instancia epoll.

`ELOOP`

: `fd` se refiere a una instancia epoll y esta operación `EPOLL_CTL_ADD` daría lugar a un bucle circular de epoll instancias monitoreando uno al otro o una profundidad de anidación de epoll instancias mayores que 5.

`ENOENT`

: `op` fue `EPOLL_CTL_MOD` o `EPOLL_CTL_DEL`, y `fd` no está registrado con esta instancia epoll.

`ENOMEM`

: No había suficiente memoria para manejar la operación de control `op` solicitada.

`ENOSPC`

: El límite impuesto por `/proc/sys/fs/epoll/max_user_watches` fue encontrado mientras intentaba registrar (`EPOLL_CTL_ADD`) un nuevo descriptor de archivos en una instancia epoll. Véase `epoll(7)` para más detalles.

`EPERM`

: El archivo de destino `fd` no admite `epoll`. Este error puede ocurrir si `fd` se refiere, por ejemplo, a un archivo regular o a un directorio.

## Estándares

Linux.

## Historia

Linux 2.6, glibc 2.3.2.

## Notas

La interfaz `epoll` admite todos los descriptores de archivos que soportan `poll(2)`.

## Fallos

Antes de Linux 2.6.9, la operación `EPOLL_CTL_DEL` requiere un puntero no nulo en `event`, aunque este argumento sea ignorado. Ya que Linux 2.6.9, `event` puede ser especificado como `NULL` cuando usa `EPOLL_CTL_DEL`. Aplicaciones que necesitan ser portátiles a los kernels antes de Linux 2.6.9 deben especificar un puntero no nulo en `event`.

Si `EPOLLWAKEUP` se especifica en `flags`, pero el callador no tiene la capacidad `CAP_BLOCK_SUSPEND`, entonces el indicador `EPOLLWAKEUP` es ignorada silenciosamente. Este comportamiento desafortunado es necesario porque no se realizaron comprobaciones de validez en el argumento `flags` en la implementación original, y la adición de `EPOLLWAKEUP` con un cheque que causó que la llamada fallara si el usuario no tenía la capacidad `CAP_BLOCK_SUSPEND` causó una ruptura en el espacio mínimo. Por lo tanto, una aplicación robusta debe comprobar doblemente que tiene la capacidad `CAP_BLOCK_SUSPEND` si intenta utilizar el indicador `EPOLLWAKEUP`.

## Véase también

`epoll_create(2)`, `epoll_wait(2)`, `ioctl_eventpoll(2)`, `poll(2)`, `epoll(7)`
