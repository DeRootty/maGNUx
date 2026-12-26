# IP_MULTICAST_IF(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_MULTICAST_IF.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_MULTICAST_IF.2const`; SHA-256 `3aefe1b2eaf9fa742a1d7e59320dcde524106abb0582933979ee8f5183ce2efc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_MULTICAST_IF` - dispositivo local para un socket multicast

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_IF,
               const void val[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_IF,
               struct in_addr *val, sizeof(struct in_addr));
```

Nota de cotejo: la sinopsis de la fuente presenta el tamaño del argumento final de `getsockopt()` como `sizeof(...)`. Se conserva su forma literal; la firma general de [`getsockopt(2)`](getsockopt.md) recibe un puntero `socklen_t *restrict optlen`, no un tamaño por valor.

## Descripción

Establecer el dispositivo local para un socket multicast.

El argumento de `setsockopt(2)` es una estructura `ip_mreqn(2type)` o, desde Linux 3.5, una estructura `ip_mreq(2type)`, o bien una estructura `in_addr(2type)`. (El kernel determina qué estructura se ha pasado a partir del tamaño indicado en `size`.)

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 1.2.

## Véase también

`IPPROTO_IP(2const)`, `in_addr(2type)`, `ip_mreqn(2type)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
