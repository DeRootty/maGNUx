# IPV6_MULTICAST_IF(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_MULTICAST_IF.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_MULTICAST_IF.2const`; SHA-256 `d029d24052f7796e15a82e742f67702271dfbfbb7eb860806213f62ade14d477`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_MULTICAST_IF` - dispositivo local para un socket multicast

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_IF,
               const int *ifindex, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_IF,
               int *ifindex, sizeof(int));
```

Nota de cotejo: la sinopsis de la fuente presenta el tamaño del argumento final de `getsockopt()` como `sizeof(...)`. Se conserva su forma literal; la firma general de [`getsockopt(2)`](getsockopt.md) recibe un puntero `socklen_t *restrict optlen`, no un tamaño por valor.

## Descripción

Establece el dispositivo para los paquetes multicast salientes del socket.

Solo se permite para sockets `SOCK_DGRAM` y `SOCK_RAW`.

El argumento es un puntero a un entero que contiene un índice de interfaz (véase `netdevice(7)`).

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Historia

`IPV6_MULTICAST_IF`

: `POSIX.1`-2001.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
