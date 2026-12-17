# ip_mreq_source(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ip_mreq_source.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/ip_mreq_source.2type`; SHA-256 `b7bd7a63af6046af074f06f0a18b527ffadbd0bc48f4228eee055d4df9bf18eb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ip_mreq_source` - fuente de solicitud de multicast IP

## Biblioteca

Biblioteca C estándar (`libc`)

## Sinopsis

```
#include <netinet/in.h>
```

```
struct ip_mreq_source {

    struct in_addr  imr_multiaddr;   /* IP multicast group address */

    struct in_addr  imr_interface;   /* IP address of local interface */

    struct in_addr  imr_sourceaddr;  /* IP address of multicast source */
};
```

## Descripción

La estructura `ip_mreq_source` es similar a la estructura `ip_mreqn(2type)`.

`.imr_multiaddr`

: La dirección del grupo multicast la solicitud quiere unirse o salir.

`.imr_interface`

: La dirección de la interfaz local con la que el sistema debe unirse o dejar el grupo multicast.

`.imr_sourceaddr`

: La dirección de la fuente de la aplicación quiere recibir datos de.

## Historia

Linux 2.4.22, Linux 2.5.68.

## Véase también

`IP_ADD_SOURCE_MEMBERSHIP(2const)`, `IP_BLOCK_SOURCE(2const)`, `IP_DROP_SOURCE_MEMBERSHIP(2const)`, `IP_UNBLOCK_SOURCE(2const)`, `ip(7)`.
