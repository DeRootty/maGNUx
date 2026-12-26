# SO_PEERSEC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/SO_PEERSEC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/SO_PEERSEC.2const`; SHA-256 `1f49cc3d279c533ef567f508aa68a3429a38b9e64cf45b379bb9d570474279f7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`SO_PEERSEC` - obtener el contexto de seguridad del socket del otro extremo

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

Si IPsec etiquetado o NetLabel está configurado tanto en el equipo emisor como en el receptor, esta opción de socket de solo lectura devuelve el contexto de seguridad del socket del otro extremo conectado a este socket. Por defecto, coincide con el contexto de seguridad del proceso que creó el socket del otro extremo, salvo que lo cambie la política o un proceso con los permisos requeridos.

El argumento de `getsockopt(2)` es un puntero a un búfer de la longitud especificada en bytes al que se copiará la cadena del contexto de seguridad. Si el búfer es más corto que la cadena, `getsockopt(2)` devuelve -1, establece `errno` en `ERANGE` y devuelve la longitud necesaria mediante `size`. Conviene asignar inicialmente al menos `NAME_MAX` bytes al búfer, aunque no hay garantía de que sea suficiente. Puede ser necesario redimensionarlo a la longitud devuelta y reintentar.

La cadena del contexto de seguridad puede incluir un carácter nulo final en la longitud devuelta, pero no se garantiza: el contexto «foo» puede representarse como `{'f','o','o'}` de longitud 3 o `{'f','o','o','\0'}` de longitud 4; ambas representaciones se consideran intercambiables. La cadena es imprimible, no contiene caracteres nulos salvo un posible terminador y utiliza una codificación no especificada (en particular, no se garantiza ASCII ni UTF-8).

### `AF_UNIX`

Esta opción se admite en la familia de direcciones `AF_UNIX` desde Linux 2.6.2 para sockets de flujo conectados, y desde Linux 4.18 también para pares de sockets de flujo y de datagramas creados con `socketpair(2)`.

### `AF_INET`

Para sockets `AF_INET` se requiere configurar IPsec etiquetado o NetLabel tanto en los equipos emisores como en los receptores.

Esta opción se admite en la familia `AF_INET` desde Linux 2.6.17 para sockets TCP, y desde Linux 4.17 para sockets SCTP.

En SELinux, NetLabel transmite por la red únicamente la parte MLS del contexto de seguridad del otro extremo; a las partes restantes les asigna por defecto los valores definidos por la política para el identificador de seguridad inicial (SID) de netmsg. Sin embargo, puede configurarse NetLabel para transmitir contextos de seguridad completos mediante la interfaz de bucle local (loopback). IPsec etiquetado siempre transmite contextos de seguridad completos al establecer la asociación de seguridad (SA) y los consulta para cada paquete en función de dicha asociación.

## Errores

Vea `SOL_SOCKET(2const)`. Ver `setsockopt(2)`. Ver `socket(7)`.

`ERANGE`

: El tamaño del búfer (`size`) es insuficiente.

## Historia

Linux 2.6.2.

## Véase también

`SOL_SOCKET(2const)`, `setsockopt(2)`, `socket(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
