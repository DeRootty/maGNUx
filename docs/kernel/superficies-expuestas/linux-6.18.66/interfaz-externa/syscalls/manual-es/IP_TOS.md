# IP_TOS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_TOS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_TOS.2const`; SHA-256 `7e18422c5fc4c0a9aadd86820a4b7b8d265e8fc6b8df3232d4d004f42345136a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_TOS` - tipo de servicio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_TOS,
               const int *tos, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_TOS,
               int *tos, sizeof(int));
```

## Descripción

Establece o recupera el campo de tipo de servicio (`TOS`) enviado con cada paquete IP originado por este socket. Se utiliza para priorizar paquetes en la red.

Se definen los siguientes indicadores TOS estándar:

`IPTOS_LOWDELAY`

: para minimizar los retrasos en el tráfico interactivo,

`IPTOS_THROUGHPUT`

: para optimizar la tasa de transferencia,

`IPTOS_RELIABILITY`

: para optimizar la fiabilidad,

`IPTOS_MINCOST`

: debe emplearse para datos de relleno cuando no importe que la transmisión sea lenta.

Como máximo puede especificarse uno de estos valores TOS. Los demás bits son inválidos y deben ponerse a cero.

Por defecto, Linux envía primero los datagramas `IPTOS_LOWDELAY`, aunque el comportamiento exacto depende de la disciplina de colas configurada.

Algunos niveles de alta prioridad pueden requerir privilegios de superusuario (la capacidad `CAP_NET_ADMIN`).

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 1.0.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
