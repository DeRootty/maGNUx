# accept(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/accept.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/accept.2`; SHA-256 `3d139d1c47692d99278f7d206001bb6da4d0b9b5814a32be3dc143f10eaf8f42`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`accept, accept4` - aceptar una conexión a socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int accept(int sockfd, struct sockaddr *_Nullable restrict addr,
           socklen_t *_Nullable restrict addrlen);
```

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sys/socket.h>
```

```
int accept4(int sockfd, struct sockaddr *_Nullable restrict addr,
           socklen_t *_Nullable restrict addrlen, int flags);
```

## Descripción

El `accept()` llamada al sistema se utiliza con conexión socket tipos (tipos)`SOCK_STREAM`, `SOCK_SEQPACKET`). Extrae la primera solicitud de conexión sobre la cola de conexiones pendientes para la escucha socket, `sockfd`, crea un nuevo conectado socket, y devuelve un nuevo descriptor de archivos que se refiere a eso socket. El nuevo creado socket no está en el estado de escucha. socket `sockfd` no se ve afectada por esta llamada.

El argumento `sockfd` es un socket que se ha creado con `socket(2)`, atado a una dirección local con `bind(2)`, y está escuchando conexiones después de un `listen(2)`.

El argumento `addr` es un puntero a un `sockaddr` estructura. Esta estructura está llena de la dirección del par socket, como se conoce en la capa de comunicaciones. El formato exacto de la dirección devuelto `addr` está determinado por el socket's dirección familia (ver `socket(2)` y las respectivas páginas de los hombres del protocolo). `addr` es `NULL`, nada se llena; en este caso, `addrlen` no se utiliza, y también debe ser `NULL`.

El argumento `addrlen` es un argumento de valor-result: el callador debe inicializarlo para contener el tamaño (en bytes) de la estructura apuntada por `addr`; a su regreso contendrá el tamaño real de la dirección pares.

La dirección devuelta se trunca si el búfer proporcionado es demasiado pequeño; en este caso, `addrlen` devolverá un valor mayor que el que se proporcionó a la llamada.

Si no hay conexiones pendientes en la cola, y el socket no está marcado como un bloqueo, `accept()` bloquea el callador hasta que se presente una conexión. Si el socket es marcado sin bloqueo y no hay conexiones pendientes están presentes en la cola, `accept()` falla con el error `EAGAIN` o `EWOULDBLOCK`.

Para ser notificado de las conexiones entrantes en una socket, puedes usar `select(2)`, `poll(2)`, o `epoll(7)`. Se entregará un evento legible cuando se trate de una nueva conexión y podrá llamar `accept()` para conseguir un socket para esa conexión. Alternativamente, puede establecer el socket para entregar `SIGIO` cuando la actividad ocurre en un socket; véase `socket(7)` para detalles.

Si `flags` es 0, entonces `accept4()` es el mismo que `accept()`. Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para obtener diferentes comportamientos:

`SOCK_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (ver `open(2)`) a la que se refiere el nuevo descriptor de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`SOCK_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

## Valor de retorno

En caso de éxito, estos sistemas llaman a devolver un descriptor de archivos para el aceptado socket (un entero no negativo). En caso de error, -1 es devuelto, `errno` se establece para indicar el error, y `addrlen` se deja sin cambios.

### Manejo de errores

Linux `accept()` (y `accept4()`) pasa errores de red ya en espera en el nuevo socket como código de error de `accept()`. Este comportamiento difiere de otros `BSD` socket implementaciones. Para una operación fiable la aplicación debe detectar los errores de red definidos para el protocolo después de `accept()` y tratarlos como `EAGAIN` por reintentar. En el caso de `TCP`/IP, estos son `ENETDOWN`, `EPROTO`, `ENOPROTOOPT`, `EHOSTDOWN`, `ENONET`, `EHOSTUNREACH`, `EOPNOTSUPP`, y `ENETUNREACH`.

## Errores

`EAGAIN` o `EWOULDBLOCK`

: El socket es marcado sin bloqueo y no hay conexiones que aceptar. `POSIX.1`-2001 y `POSIX.1`-2008 permiten que el error sea devuelto para este caso, y no requieren que estas constantes tengan el mismo valor, por lo que una aplicación portátil debe comprobar para ambas posibilidades.

`EBADF`

: `sockfd` no es un descriptor de archivos abierto.

`ECONNABORTED`

: Se ha abortado una conexión.

`EFAULT`

: El argumento `addr` no está en una parte de la dirección del usuario.

`EINTR`

: La llamada al sistema fue interrumpida por una señal que fue capturada antes de que llegara una conexión válida; véase `signal(7)`.

`EINVAL`

: El calcetín no está escuchando conexiones, o `addrlen` es inválido (por ejemplo, es negativo).

`EINVAL`

: (`accept4()`) valor inválido en `flags`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOBUFS`

`ENOMEM`

: No suficiente memoria gratuita. Esto significa a menudo que la asignación de memoria está limitada por los límites socket buffer, no por la memoria del sistema.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

`EOPNOTSUPP`

: El alusión socket no es de tipo `SOCK_STREAM`.

`EPERM`

: Las reglas de cortafuegos prohíben la conexión.

`EPROTO`

: Error de protocolo.

Además, se pueden devolver errores de red para el nuevo socket y según se define para el protocolo. Varios núcleos de Linux pueden devolver otros errores como `ENOSR`, `ESOCKTNOSUPPORT`, `EPROTONOSUPPORT`, `ETIMEDOUT`. El valor `ERESTARTSYS` puede ser visto durante un trazo.

## Versiones

En Linux, el nuevo socket devuelto por `accept()` no hereda indicadores de estado de archivos como `O_NONBLOCK` y `O_ASYNC` de la escucha socket. Este comportamiento difiere de la canónica `BSD` sockets implementacion. Programas portátiles no deben confiar en la herencia o noherencia de indicadores de estado de archivo y siempre establece explícitamente todas los indicadores requeridas en el socket devuelto de `accept()`.

## Estándares

`POSIX.1`-2024.

## Historia

`accept()`

: `POSIX.1`-2001, SVr4, 4.4BSD (`accept()` apareció por primera vez en 4.2BSD).

`accept4()`

: `POSIX.1`-2024. Linux 2.6.28, glibc 2.10.

## Notas

Puede que no haya una conexión esperando después de una `SIGIO` se entrega o se entrega `select(2)`, `poll(2)`, o `epoll(7)` devolver un evento de legibilidad porque la conexión pudo haber sido eliminada por un error de red asincrónico u otro hilo antes `accept()` se llama. Si esto sucede, entonces la llamada bloqueará la espera de la próxima conexión para llegar. `accept()` nunca bloquea, el pasado socket `sockfd` necesita tener `O_NONBLOCK` juego de indicadores (véase el anexo) `socket(7)`).

Para algunos protocolos que requieren una confirmación explícita, como DECnet, `accept()` se puede pensar como simplemente descifrar la siguiente solicitud de conexión y no implicar confirmación. La confirmación puede ser implícita por una lectura normal o escribir en el nuevo descriptor de archivos, y el rechazo puede ser implícito al cerrar el nuevo socket. Actualmente, sólo DECnet tiene estos semánticos en Linux.

### El tipo `socklen_t`

En la aplicación original `BSD` sockets (y en otros sistemas antiguos) se declaró el tercer argumento de `accept()` como *int **. A `POSIX`.1g borrador estándar quería cambiarlo a *`size_t` **; más tarde `POSIX`s y glibc 2.x tienen *`socklen_t` ** .

## Ejemplos

Vea `bind(2)`.

## Véase también

`bind(2)`, `connect(2)`, `listen(2)`, `select(2)`, `socket(2)`, `socket(7)`
