# IPV6_RECVPKTINFO(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_RECVPKTINFO.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_RECVPKTINFO.2const`; SHA-256 `398b324731982bd8b3de3e64acfc504113e78cf912886055a31799a5d7432187`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_RECVPKTINFO` - configurar la entrega del mensaje de control `IPV6_PKTINFO` con los datagramas entrantes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_RECVPKTINFO,
               const int *enable, sizeof(int));
```

## Descripción

Configurar la entrega del mensaje de control `IPV6_PKTINFO` con los datagramas entrantes. Estos mensajes de control contienen una estructura `struct in6_pktinfo`, conforme a `RFC` 3542.

Solo se permite para sockets `SOCK_DGRAM` o `SOCK_RAW`.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Historia

Linux 2.6.14.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `cmsg(3)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
