# SO_PEERSEC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/SO_PEERSEC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/SO_PEERSEC.2const`; SHA-256 `1f49cc3d279c533ef567f508aa68a3429a38b9e64cf45b379bb9d570474279f7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`SO_PEERSEC` - conseguir el contexto de seguridad de un par de pares

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int getsockopt(int sockfd, SOL_SOCKET, SO_PEERSEC,
               void buf[size], size_t size);
```

## Descripción

Si se etiqueta `IPSEC` o NetLabel está configurado tanto en los hosts de envío y recepción, esta opción sólo de lectura socket devuelve el contexto de seguridad del par socket conectado a este socket. Por defecto, este será el mismo contexto de seguridad del proceso que creó el par socket a menos que se haya sobrecargado por la política o por un proceso con los permisos requeridos.

El argumento a favor `getsockopt(2)` es un puntero a un búfer de la longitud especificada en bytes en los que se copiará la cadena de contexto de seguridad. Si la longitud del búfer es menor que la longitud de la cadena de contexto de seguridad, entonces `getsockopt(2)` de retornos -1, conjuntos `errno` a `ERANGE`, y devuelve la longitud requerida a través de `size`. El destinatario debe asignar al menos `NAME_MAX` bytes para el búfer inicialmente, aunque esto no está garantizado para ser suficiente. Reactivar el búfer a la longitud devuelta y retratar puede ser necesario.

La cadena de contexto de seguridad puede incluir un carácter nulo final en la longitud devuelta, pero no está garantizado para hacerlo: un contexto de seguridad "foo" podría ser representado como {'f','o'} de longitud 3 o {'f','o','o','o','\0'} de longitud 4, que se consideran intercambiables. La cadena es imprimible, no contiene caracteres nulos no-terminantes, y está en una codificación no especificada (en particular, no está garantizado ser `ASCII` o `UTF`-8).

### `AF_UNIX`

El uso de esta opción para sockets en la familia `AF_UNIX` dirección es compatible ya que Linux 2.6.2 para stream conectado sockets, y desde Linux 4.18 también para streaming y datagram socket pares creados usando `socketpair(2)`.

### `AF_INET`

Para `AF_INET` sockets, etiquetado `IPSEC` o NetLabel necesita ser configurado tanto en los hosts de envío como en los de recepción.

El uso de esta opción para sockets en la familia `AF_INET` dirección es compatible desde Linux 2.6.17 para `TCP` sockets, y desde Linux 4.17 para `SCTP` sockets.

Para SELinux, NetLabel transmite sólo la porción `MLS` del contexto de seguridad del par a través del cable, predeterminando el resto del contexto de seguridad a los valores definidos en la política para el identificador de seguridad inicial netmsg (`SID`). Sin embargo, NetLabel puede configurarse para pasar contextos de seguridad completos sobre el torno de seguridad. Labeled `IPSEC` siempre pasa contextos de seguridad completos como parte de establecer la asociación de seguridad.

## Errores

Vea `SOL_SOCKET(2const)`. Ver `setsockopt(2)`. Ver `socket(7)`.

`ERANGE`

: El búfer `size` no es suficiente.

## Historia

Linux 2.6.2.

## Véase también

`SOL_SOCKET(2const)`, `setsockopt(2)`, `socket(7)`
