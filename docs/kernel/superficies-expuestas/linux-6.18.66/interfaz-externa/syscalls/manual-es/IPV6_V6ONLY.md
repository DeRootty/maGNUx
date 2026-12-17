# IPV6_V6ONLY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_V6ONLY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Si esta indicador se establece en verdadero (nocero), entonces el socket se limita a enviar y recibir paquetes IPv6 solamente. En este caso, una aplicación IPv4 y IPv6 pueden atar a un solo puerto al mismo tiempo.

Si esta indicador está establecida para falso (cero), entonces el socket puede ser utilizado para enviar y recibir paquetes a y desde una dirección IPv6 o una dirección IPv4 con la dirección IPv6.

El valor predeterminado de esta indicador se define por el contenido del archivo `/proc/sys/net/ipv6/bindv6only`. El valor predeterminado de ese archivo es 0 (falso).

## Errores

Vea `IPPROTO_IPV6(2const)`. Ver `setsockopt(2)`. Ver `ipv6(7)`.

## Historia

`POSIX.1`-2001, Linux 2.4.21, Linux 2.6.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`
