# IP_FREEBIND(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_FREEBIND.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_FREEBIND.2const`; SHA-256 `f91153c658e24f1a27988cc01f55c0f7184fb1069da2f0584cd6f9f9da8206ae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_FREEBIND` - vincularse a una dirección IP no local o inexistente

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_FREEBIND,
               const int *enable, sizeof(int));
```

## Descripción

Si se habilita, esta opción booleana permite vincularse a una dirección IP no local o que no existe (todavía).

Esto permite escuchar en un socket sin exigir que la interfaz de red subyacente esté activa o que la dirección IP dinámica especificada esté disponible al intentar la aplicación vincularse a ella.

Esta opción es el equivalente por socket de la interfaz `/proc/sys/net/ipv4/ip_nonlocal_bind`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.4.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `proc_sys_net_ipv4(5)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
