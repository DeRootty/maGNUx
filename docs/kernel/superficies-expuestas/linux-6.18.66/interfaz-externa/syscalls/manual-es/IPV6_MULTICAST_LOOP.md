# IPV6_MULTICAST_LOOP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_MULTICAST_LOOP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_MULTICAST_LOOP.2const`; SHA-256 `9dc3c565b54995646a02ab894cd7e8a5f5ce0a36dfca50d229e100c6bea72286`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_MULTICAST_LOOP` - vuelta atrás envió paquetes multicast a local sockets

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_LOOP,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_LOOP,
               int *enabled, sizeof(int));
```

## Descripción

Controla si el socket ve paquetes multicast que se ha enviado.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Historia

`IPV6_MULTICAST_LOOP`

: `POSIX.1`-2001.

## Véase también

`IP_MULTICAST_LOOP(2const)`, `IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`
