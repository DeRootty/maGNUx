# IP_BLOCK_SOURCE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_BLOCK_SOURCE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_BLOCK_SOURCE.2const`; SHA-256 `a5b336ba9040ee7515aee8b33d3d805d46c35a6d0e1e652dcd5f734a15d90661`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_BLOCK_SOURCE` - dejar de recibir datos multicast de una fuente específica en un grupo dado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_BLOCK_SOURCE,
               const struct ip_mreq_source *val,
               sizeof(struct ip_mreq_source));
```

## Descripción

Dejar de recibir datos multicast de una fuente específica en un grupo determinado.

Esta operación solo es válida después de que la aplicación se haya suscrito al grupo multicast mediante `IP_ADD_MEMBERSHIP(2const)` o `IP_ADD_SOURCE_MEMBERSHIP(2const)`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.4.22, Linux 2.5.68.

## Véase también

`IPPROTO_IP(2const)`, `ip_mreq_source(2type)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
