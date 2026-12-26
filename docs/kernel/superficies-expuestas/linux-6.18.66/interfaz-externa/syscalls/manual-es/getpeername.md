# getpeername(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getpeername.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getpeername.2`; SHA-256 `af27de4c3088c0cf79993707c4631c3524e93e0ae2b29165808f7610d78640d7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getpeername` - obtener el nombre del socket par conectado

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

`getpeername()` devuelve la dirección del par conectado al socket `sockfd`, en el búfer al que apunta `addr`. El argumento `addrlen` debe inicializarse para indicar el espacio disponible en `addr`. Al retornar, contiene el tamaño real del nombre devuelto (en bytes). Se trunca el nombre si el búfer es demasiado pequeño.

La dirección devuelta se trunca si el búfer proporcionado es demasiado pequeño; en este caso, el valor devuelto mediante `addrlen` será superior al suministrado a la llamada.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: El argumento `sockfd` no es un descriptor de archivos válido.

`EFAULT`

: El argumento `addr` apunta a memoria situada fuera de una parte válida del espacio de direcciones del proceso.

`EINVAL`

: `addrlen` es inválido (por ejemplo, es negativo).

`ENOBUFS`

: El sistema no disponía de recursos suficientes para realizar la operación.

`ENOTCONN`

: El socket no está conectado.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no hace referencia a un socket.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.4BSD (primero aparecido en 4.2BSD).

## Notas

En los sockets de flujo, una vez ejecutado `connect(2)`, cualquiera de los dos sockets puede invocar `getpeername()` para obtener la dirección del otro. En cambio, los sockets de datagramas no están orientados a conexión. Invocar `connect(2)` en un socket de datagramas solo establece la dirección del par para datagramas salientes enviados con `write(2)` o `recv(2)`. Quien invoca `connect(2)` puede utilizar `getpeername()` para obtener la dirección del par que estableció anteriormente para ese socket. Sin embargo, el otro socket no conoce esta información y una llamada a `getpeername()` sobre él no devuelve información útil, salvo si también se invocó `connect(2)` en él. El receptor de un datagrama puede obtener la dirección del remitente mediante `recvfrom(2)`.

**Nota de cotejo:** el original menciona `recv(2)` en la frase de datagramas salientes; se conserva esa referencia, que debe contrastarse con el significado de las llamadas de envío y recepción.

## Véase también

`accept(2)`, `bind(2)`, `getsockname(2)`, `ip(7)`, `socket(7)`, `unix(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
