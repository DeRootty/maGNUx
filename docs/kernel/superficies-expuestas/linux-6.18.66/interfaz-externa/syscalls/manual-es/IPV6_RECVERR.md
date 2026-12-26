# IPV6_RECVERR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_RECVERR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_RECVERR.2const`; SHA-256 `39c3920f85f8216d6a445e04f201a0ccc61d00963595338889ac1356fee6b581`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_RECVERR` - transmisión ampliada y fiable de mensajes de error

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_RECVERR,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_RECVERR,
               int *enabled, sizeof(int));
```

Nota de cotejo: la sinopsis de la fuente presenta el tamaño del argumento final de `getsockopt()` como `sizeof(...)`. Se conserva su forma literal; la firma general de [`getsockopt(2)`](getsockopt.md) recibe un puntero `socklen_t *restrict optlen`, no un tamaño por valor.

## Descripción

Controlar la recepción de opciones de error asíncronas.

Vea `IP_RECVERR(2const)`.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IP_RECVERR(2const)`, `IPPROTO_IPV6(2const)`, `setsockopt(2)`, `cmsg(3)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
