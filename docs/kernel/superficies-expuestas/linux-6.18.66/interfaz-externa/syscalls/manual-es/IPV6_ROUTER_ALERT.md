# IPV6_ROUTER_ALERT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_ROUTER_ALERT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_ROUTER_ALERT.2const`; SHA-256 `0cf3448e4acdb360d92e48c76f93f294150e86e534b704f199d1280a99d24d7f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_ROUTER_ALERT` - entregar a este socket los paquetes reenviados que contienen una alerta de encaminador salto a salto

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

Entrega a este socket los paquetes reenviados que contienen una opción de alerta de encaminador salto a salto (router alert hop-by-hop).

Solo se permite para sockets `SOCK_RAW`.

El kernel no reenvía los paquetes interceptados; es responsabilidad del usuario volver a enviarlos.

Un entero positivo indica qué valor de la opción de alerta de encaminador se debe interceptar. Los paquetes que contienen una opción de alerta de encaminador cuyo campo de valor contiene ese entero se entregarán al socket. Un entero negativo deshabilita la entrega de paquetes con opciones de alerta de encaminador a este socket.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `cmsg(3)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
