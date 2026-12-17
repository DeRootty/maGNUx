# IP_MULTICAST_ALL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_MULTICAST_ALL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_MULTICAST_ALL.2const`; SHA-256 `f4920dd8e98f1978eee305950b4b13880197bf9ff1d47545e16da2abdea83507`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_MULTICAST_ALL` - política de entrega de mensajes multicast

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_ALL,
               const int *val, sizeof(int));
```

## Descripción

Esta opción se puede utilizar para modificar la política de entrega de mensajes multicast.

Si se establece a 1 (default), el socket recibirá mensajes de todos los grupos que se han unido globalmente en todo el sistema.

Si se establece a 0, entregará mensajes sólo de los grupos que se han unido explícitamente (por ejemplo, a través de `IP_ADD_MEMBERSHIP(2const)`) en este particular socket.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.6.31.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
