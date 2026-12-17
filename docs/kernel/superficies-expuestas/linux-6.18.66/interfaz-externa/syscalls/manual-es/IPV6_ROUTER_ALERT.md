# IPV6_ROUTER_ALERT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_ROUTER_ALERT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_ROUTER_ALERT.2const`; SHA-256 `0cf3448e4acdb360d92e48c76f93f294150e86e534b704f199d1280a99d24d7f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_ROUTER_ALERT` - pasar paquetes con reenvío que contienen un router alerta hop-by-hop a este socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_ROUTER_ALERT,
               const int *val, sizeof(int));
```

## Descripción

Pase paquetes reenviados que contienen una opción de alerta de router hop-by-hop a esta socket.

Se permite sólo para `SOCK_RAW` sockets.

Los paquetes de tapped no son enviados por el núcleo, es responsabilidad del usuario enviarlos de nuevo.

Un entero positivo indica un valor de opción de alerta de router para interceptar. Los paquetes que llevan una opción de alerta de router con un campo de valor que contiene este entero serán entregados a socket. Un entero negativo desactiva la entrega de paquetes con opciones de alerta de router a este socket.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `cmsg(3)`, `ipv6(7)`
