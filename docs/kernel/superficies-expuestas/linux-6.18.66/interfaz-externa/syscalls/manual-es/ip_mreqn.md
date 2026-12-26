# ip_mreqn(2type) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ip_mreqn.2type) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2type/ip_mreqn.2type`; SHA-256 `f613d202e9f96cbda675930a153f4ca5302ed1d1b8a9c11c4490b87ed28998bc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ip_mreqn, ip_mreq` - índice de solicitud multicast IP

## Biblioteca

Biblioteca C estándar (`libc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
```

```
struct ip_mreqn {

    struct in_addr  imr_multiaddr;  /* IP multicast group address */

    struct in_addr  imr_address;    /* IP address of local interface */

    int             imr_ifindex;    /* interface index */
};
```

```
struct ip_mreq {

    struct in_addr  imr_multiaddr;  /* IP multicast group address */

    struct in_addr  imr_address;    /* IP address of local interface */
};
```

## Descripción

`.imr_multiaddr`

: La dirección del grupo multicast al que desea unirse la aplicación o del que desea salir. Debe ser una dirección multicast válida.

`.imr_address`

: La dirección de la interfaz local con la que el sistema debe unirse al grupo multicast; si es igual a `INADDR_ANY`, el sistema elige una interfaz adecuada.

`.imr_ifindex`

: El índice de la interfaz que debe unirse al grupo `.imr_multiaddr` o abandonarlo, o 0 para indicar cualquier interfaz.

## Historia

`ip_mreqn`

: Linux 2.2.

`ip_mreq`

: Linux 1.2.

## Véase también

`IP_ADD_MEMBERSHIP(2const)`, `IP_DROP_MEMBERSHIP(2const)`, `IP_MULTICAST_IF(2const)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
