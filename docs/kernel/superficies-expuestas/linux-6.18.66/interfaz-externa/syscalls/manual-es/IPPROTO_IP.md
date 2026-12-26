# IPPROTO_IP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPPROTO_IP.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-029.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPPROTO_IP.2const`; SHA-256 `66a6544b6826ce44b8dc9d4adf47f311c18d083bfeb785b6e6d3c1b937c1cbed`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPPROTO_IP` — opciones de socket del protocolo IPv4 en Linux

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, int opt,
               const void val[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IP, int opt,
               void val[size], size_t size);
```

## Descripción

IP admite opciones de socket específicas del protocolo. Se configuran con `setsockopt(2)` y se consultan con `getsockopt(2)`. El nivel que identifica las opciones de IP es `IPPROTO_IP`.

Se admiten las siguientes opciones de socket.

- `IP_ADD_MEMBERSHIP(2const)`
- `IP_ADD_SOURCE_MEMBERSHIP(2const)`
- `IP_BIND_ADDRESS_NO_PORT(2const)`
- `IP_BLOCK_SOURCE(2const)`
- `IP_DROP_MEMBERSHIP(2const)`
- `IP_DROP_SOURCE_MEMBERSHIP(2const)`
- `IP_FREEBIND(2const)`
- `IP_HDRINCL(2const)`
- `IP_LOCAL_PORT_RANGE(2const)`
- `IP_MSFILTER(2const)`
- `IP_MTU(2const)`
- `IP_MTU_DISCOVER(2const)`
- `IP_MULTICAST_ALL(2const)`
- `IP_MULTICAST_IF(2const)`
- `IP_MULTICAST_LOOP(2const)`
- `IP_MULTICAST_TTL(2const)`
- `IP_NODEFRAG(2const)`
- `IP_OPTIONS(2const)`
- `IP_PASSSEC(2const)`
- `IP_PKTINFO(2const)`
- `IP_RECVERR(2const)`
- `IP_RECVOPTS(2const)`
- `IP_RECVORIGDSTADDR(2const)`
- `IP_RECVTOS(2const)`
- `IP_RECVTTL(2const)`
- `IP_RETOPTS(2const)`
- `IP_ROUTER_ALERT(2const)`
- `IP_TOS(2const)`
- `IP_TRANSPARENT(2const)`
- `IP_TTL(2const)`
- `IP_UNBLOCK_SOURCE(2const)`

## Errores

Véanse `setsockopt(2)` e `ip(7)`.

- `ENOPROTOOPT`. El valor de `opt` no es válido.

## Historia

`IPPROTO_IP` figura en POSIX.1-2001.

## Véase también

`setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
