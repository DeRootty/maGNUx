# getpeername(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getpeername.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getpeername.2`; SHA-256 `af27de4c3088c0cf79993707c4631c3524e93e0ae2b29165808f7610d78640d7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getpeername` - obtener el nombre de par conectado socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int getpeername(int sockfd, struct sockaddr *restrict addr,
                socklen_t *restrict addrlen);
```

## Descripción

`getpeername()` devuelve la dirección del par conectado a socket `sockfd`, en el búfer apuntado por `addr`. El argumento `addrlen` debe ser inicializado para indicar la cantidad de espacio apuntado por `addr`. A cambio contiene el tamaño real del nombre devuelto (en bytes). El nombre es truncado si el búfer proporcionado es demasiado pequeño.

La dirección devuelta se trunca si el búfer proporcionado es demasiado pequeño; en este caso, `addrlen` devolverá un valor mayor que el que se proporcionó a la llamada.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: El argumento `sockfd` no es un descriptor de archivos válido.

`EFAULT`

: El argumento `addr` apunta a la memoria no en una parte válida del espacio de dirección de proceso.

`EINVAL`

: `addrlen` es inválido (por ejemplo, es negativo).

`ENOBUFS`

: En el sistema se disponía de recursos insuficientes para realizar la operación.

`ENOTCONN`

: El socket no está conectado.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.4BSD (primero aparecido en 4.2BSD).

## Notas

Para stream sockets, una vez realizada a `connect(2)`, ya sea socket puede llamar a `getpeername()` para obtener la dirección del par socket. Por otro lado, datagram sockets son sin conexión. Llamando a `connect(2)` en un datagram socket simplemente establece la dirección de par para salir de datagrams enviados con `write(2)` o `recv(2)`. El que llama `connect(2)` puede usar `getpeername()` para obtener la dirección de pares que se estableció anteriormente para socket. Sin embargo, el par socket no es consciente de esta información, y llamar `getpeername()` sobre el par socket no devolverá ninguna información útil (a menos que a `connect(2)` También se realizó la llamada en el par. Tenga en cuenta que el receptor de un datagrama puede obtener la dirección del remitente cuando se utiliza `recvfrom(2)`.

## Véase también

`accept(2)`, `bind(2)`, `getsockname(2)`, `ip(7)`, `socket(7)`, `unix(7)`
