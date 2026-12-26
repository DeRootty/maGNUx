# IPV6_ADD_MEMBERSHIP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_ADD_MEMBERSHIP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_ADD_MEMBERSHIP.2const`; SHA-256 `39d7d3d61c1d7896ac93872bafb5d1e56543b4ebb4cc14004c050f71f1a2f871`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_ADD_MEMBERSHIP, IPV6_DROP_MEMBERSHIP` - unirse a un grupo multicast o abandonarlo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_ADD_MEMBERSHIP,
               const struct ipv6_mreq *val, sizeof(struct ipv6_mreq));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_DROP_MEMBERSHIP,
               const struct ipv6_mreq *val, sizeof(struct ipv6_mreq));
```

## Descripción

Unirse a un grupo multicast o abandonarlo.

Véase `IP_ADD_MULTICAST(2const)` y `IP_DROP_MULTICAST(2const)`.

Nota de cotejo: estas dos denominaciones de remisión aparecen en la fuente fijada, pero no figuran como páginas del catálogo. Las páginas [`IP_ADD_MEMBERSHIP`](IP_ADD_MEMBERSHIP.md) y [`IP_DROP_MEMBERSHIP`](IP_DROP_MEMBERSHIP.md) sí están catalogadas; no se ha modificado la remisión original.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
