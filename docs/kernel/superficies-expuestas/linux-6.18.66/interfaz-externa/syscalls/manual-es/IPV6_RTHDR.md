# IPV6_RTHDR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_RTHDR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_RTHDR.2const`; SHA-256 `9ef9073ba3f7ffc1fc5186f92fada5d4425ea98aafb3196936cf41fe95994d73`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_RTHDR, IPV6_AUTHHDR, IPV6_DSTOPTS, IPV6_HOPOPTS, IPV6_FLOWINFO, IPV6_HOPLIMIT` - establecer la entrega de mensajes de control para los datagramas entrantes que contienen encabezados de extensión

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

Establecer la entrega de mensajes de control para los datagramas entrantes que contienen encabezados de extensión del paquete recibido.

`IPV6_RTHDR`

: entrega el encabezado de enrutamiento.

`IPV6_AUTHHDR`

: entrega el encabezado de autenticación.

`IPV6_DSTOPTS`

: ofrece las opciones de destino.

`IPV6_HOPOPTS`

: ofrece las opciones de hop.

`IPV6_FLOWINFO`

: entrega un entero que contiene el ID de flujo.

`IPV6_HOPLIMIT`

: entrega un entero que contiene el recuento de la manguera del paquete.

Los mensajes de control tienen el mismo tipo que la opción socket.

Todas estas opciones de encabezado también se pueden configurar para los paquetes de salida poniendo el mensaje de control apropiado en el búfer de control de `sendmsg(2)`.

Se permite solamente para `SOCK_DGRAM` o `SOCK_RAW` sockets.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `cmsg(3)`, `ipv6(7)`
