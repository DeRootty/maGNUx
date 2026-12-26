# IPV6_RTHDR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_RTHDR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_RTHDR.2const`; SHA-256 `9ef9073ba3f7ffc1fc5186f92fada5d4425ea98aafb3196936cf41fe95994d73`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_RTHDR, IPV6_AUTHHDR, IPV6_DSTOPTS, IPV6_HOPOPTS, IPV6_FLOWINFO, IPV6_HOPLIMIT` - configurar la entrega de mensajes de control para datagramas entrantes que contienen cabeceras de extensión

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_RTHDR,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_AUTHHDR,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_DSTOPTS,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_HOPOPTS,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_FLOWINFO,
               const int *enable, sizeof(int));
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_HOPLIMIT,
               const int *enable, sizeof(int));
```

## Descripción

Configura la entrega de mensajes de control para los datagramas entrantes, con las cabeceras de extensión del paquete recibido.

`IPV6_RTHDR`

: entrega la cabecera de encaminamiento.

`IPV6_AUTHHDR`

: entrega la cabecera de autenticación.

`IPV6_DSTOPTS`

: entrega las opciones de destino.

`IPV6_HOPOPTS`

: entrega las opciones de salto.

`IPV6_FLOWINFO`

: entrega un entero que contiene el identificador de flujo.

`IPV6_HOPLIMIT`

: entrega un entero con el número de saltos del paquete.

Los mensajes de control tienen el mismo tipo que la opción del socket.

Todas estas opciones de encabezado también se pueden configurar para los paquetes de salida poniendo el mensaje de control apropiado en el búfer de control de `sendmsg(2)`.

Solo se admite en sockets `SOCK_DGRAM` o `SOCK_RAW`.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `cmsg(3)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
