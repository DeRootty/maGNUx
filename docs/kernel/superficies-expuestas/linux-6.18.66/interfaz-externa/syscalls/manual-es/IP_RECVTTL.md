# IP_RECVTTL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RECVTTL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RECVTTL.2const`; SHA-256 `62a9e17362ad641e096a92397f5fc4b10f31b954a461c78887add971c15a3f27`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_RECVTTL` - habilitar el mensaje de control `IP_TTL`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, int opt,
               const int *enable, sizeof(int));
```

## Descripción

Cuando este indicador está habilitado, se entrega un mensaje de control `IP_TTL(2const)` con el campo de tiempo de vida del paquete recibido como un entero de 32 bits.

No se admite en sockets `SOCK_STREAM`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Versiones

Algunas implementaciones de sockets de `BSD` también proporcionan una opción `IP_RECVTTL`, pero junto al paquete entrante se entrega un mensaje auxiliar de tipo `IP_RECVTTL`. Esto difiere de la opción `IP_TTL(2const)` utilizada en Linux.

## Historia

Linux 2.2.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
