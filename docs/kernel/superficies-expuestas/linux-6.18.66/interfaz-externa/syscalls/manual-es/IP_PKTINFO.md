# IP_PKTINFO(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_PKTINFO.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_PKTINFO.2const`; SHA-256 `0180f1d83b7f82e9a369f3332de10ce11a55700c68cd0551d16cc5b9265a24f5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_PKTINFO` - información sobre el paquete entrante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_PKTINFO,
               const int *enable, sizeof(int));
```

## Descripción

Entrega un mensaje auxiliar `IP_PKTINFO` que contiene una estructura `in_pktinfo(2type)` con información sobre el paquete entrante. Solo funciona con sockets orientados a datagramas.

El argumento es un indicador que determina si el socket debe entregar o no el mensaje `IP_PKTINFO`.

El mensaje mismo solo puede enviarse u obtenerse como mensaje de control junto con un paquete mediante `recvmsg(2)` o `sendmsg(2)`.

No se admite en sockets `SOCK_STREAM`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Versiones

Algunas implementaciones de sockets de `BSD` ofrecen las opciones de socket `IP_RCVDSTADDR` e `IP_RECVIF` para obtener la dirección de destino y la interfaz de los datagramas recibidos. Linux dispone de la opción más general `IP_PKTINFO` para la misma tarea.

## Estándares

Linux.

## Historia

Linux 2.2.

## Véase también

`in_pktinfo(2const)`, `IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`.

Nota de cotejo: el original remite a `in_pktinfo(2type)` en Descripción, pero a `in_pktinfo(2const)` en Véase también. Se conserva esta discrepancia; la página catalogada de la estructura es [`in_pktinfo`](in_pktinfo.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
