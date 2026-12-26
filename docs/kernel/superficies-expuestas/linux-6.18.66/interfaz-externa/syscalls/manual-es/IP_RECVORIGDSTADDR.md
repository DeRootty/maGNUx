# IP_RECVORIGDSTADDR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RECVORIGDSTADDR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RECVORIGDSTADDR.2const`; SHA-256 `27a62c2876a1aec5c66d1838607d1160d99d05e4a3857dc6c3161ade513208e5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_RECVORIGDSTADDR` - recibir el mensaje de control `IP_ORIGDSTADDR`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_RECVORIGDSTADDR,
               const int *enable, sizeof(int));
```

## Descripción

Esta opción booleana habilita el mensaje auxiliar `IP_ORIGDSTADDR` en `recvmsg(2)`, mediante el cual el kernel devuelve la dirección de destino original del datagrama que se está recibiendo.

El mensaje auxiliar contiene una estructura `sockaddr_in(2type)`.

No se admite en sockets `SOCK_STREAM`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.29.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
