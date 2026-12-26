# IPV6_V6ONLY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_V6ONLY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_V6ONLY.2const`; SHA-256 `6a2890effaa79de6df2b8173a34247c23adc8efb0b62a686039862f79890185e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_V6ONLY` - restringir a IPv6 solamente

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_V6ONLY,
               const int *enable, sizeof(int));
```

## Descripción

Si este indicador se establece en verdadero (distinto de cero), el socket queda restringido al envío y recepción de paquetes IPv6. En ese caso, una aplicación IPv4 y otra IPv6 pueden vincularse simultáneamente al mismo puerto.

Si este indicador se establece en falso (cero), el socket puede utilizarse para enviar y recibir paquetes hacia y desde una dirección IPv6 o una dirección IPv4 mapeada en IPv6.

El valor predeterminado de este indicador lo define el contenido del archivo `/proc/sys/net/ipv6/bindv6only`. El valor predeterminado de ese archivo es 0 (falso).

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Historia

`POSIX.1`-2001, Linux 2.4.21, Linux 2.6.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
