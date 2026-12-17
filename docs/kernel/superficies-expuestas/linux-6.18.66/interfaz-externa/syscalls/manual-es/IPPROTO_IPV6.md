# IPPROTO_IPV6(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPPROTO_IPV6.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPPROTO_IPV6.2const`; SHA-256 `551c92d24722d14a34664a21bbfec861a19e76de5a9f70cbb6fa814f31da14ec`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPPROTO_IPV6` - protocolo IPv6 Linux socket opciones

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, int opt,
               const void val[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IPV6, int opt,
               void val[size], size_t size);
```

## Descripción

IPv6 admite algunas opciones de protocolo específico socket que se pueden configurar con `setsockopt(2)` y leer con `getsockopt(2)`. El nivel de opción socket para IPv6 es `IPPROTO_IPV6`. Una indicador de entero booleano es cero cuando es falsa, de lo contrario es verdad.

Se admiten las siguientes opciones socket.

`IPV6_ADDRFORM(2const)`

`IPV6_ADD_MEMBERSHIP(2const)`

`IPV6_DROP_MEMBERSHIP(2const)`

`IPV6_MTU(2const)`

`IPV6_MTU_DISCOVER(2const)`

`IPV6_MULTICAST_HOPS(2const)`

`IPV6_MULTICAST_IF(2const)`

`IPV6_MULTICAST_LOOP(2const)`

`IPV6_RECVPKTINFO(2const)`

`IPV6_RTHDR(2const)`

`IPV6_AUTHHDR(2const)`

`IPV6_DSTOPTS(2const)`

`IPV6_HOPOPTS(2const)`

`IPV6_FLOWINFO(2const)`

`IPV6_HOPLIMIT(2const)`

`IPV6_RECVERR(2const)`

`IPV6_ROUTER_ALERT(2const)`

`IPV6_UNICAST_HOPS(2const)`

`IPV6_V6ONLY(2const)`

## Errores

Vea `setsockopt(2)`. Ver `ipv6(7)`.

`ENOPROTOOPT`

: `opt` es inválido.

## Historia

`IPPROTO_IPV6`

: `POSIX.1`-2001.

## Véase también

`setsockopt(2)`, `cmsg(3)`, `ipv6(7)`
