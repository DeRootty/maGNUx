# IPV6_MTU_DISCOVER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_MTU_DISCOVER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_MTU_DISCOVER.2const`; SHA-256 `cb75c3af03dc3e7852d5ecf5e2b8381822fa6e340afffd80958e0d76a3ffdd2c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_MTU_DISCOVER` - ruta de máxima transferencia de tamaño de unidad descubrimiento

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MTU_DISCOVER,
               const int *val, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MTU_DISCOVER,
               int *val, sizeof(int));
```

## Descripción

Establecer o recibir el Patio `MTU` Discovery para un socket.

Vea `IP_MTU_DISCOVER(2const)`.

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`
