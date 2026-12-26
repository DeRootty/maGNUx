# IP_TRANSPARENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_TRANSPARENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_TRANSPARENT.2const`; SHA-256 `05c33ea24c55dceebc517634ada43c79afd142e2b2f8e74fe413dd299fb23dd5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_TRANSPARENT` - proxy transparente

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_TRANSPARENT,
               const int *enable, sizeof(int));
```

## Descripción

Activar esta opción booleana habilita el funcionamiento de proxy transparente en este socket.

Esta opción de socket permite que la aplicación llamante se vincule a una dirección IP no local y funcione como cliente y como servidor con la dirección ajena como extremo local.

Esto requiere configurar el encaminamiento de modo que los paquetes destinados a la dirección ajena se encaminen a través del equipo TProxy (es decir, el sistema que aloja la aplicación que utiliza la opción de socket `IP_TRANSPARENT`).

Habilitar esta opción de socket requiere privilegios de superusuario (la capacidad `CAP_NET_ADMIN` o `CAP_NET_RAW`).

La redirección TProxy con el objetivo `TPROXY` de iptables también requiere activar esta opción en el socket redirigido.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.24.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
