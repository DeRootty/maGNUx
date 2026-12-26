# IP_MSFILTER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_MSFILTER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_MSFILTER.2const`; SHA-256 `a5afafcd127df331927b36fe773397a0ef7e1ca687644542c5791f84963da94e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_MSFILTER` - filtrado de fuentes multicast

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_MSFILTER,
               const struct ip_msfilter *val,
               sizeof(struct ip_msfilter));
```

```
struct ip_msfilter {

    struct in_addr  imsf_multiaddr;  // IP multicast group address

    struct in_addr  imsf_interface;  // IP address of local interface

    uint32_t        imsf_fmode;      // Filter-mode

    uint32_t        imsf_numsrc;     // Number of elements in .imsf_slist

    struct in_addr  imsf_slist[1];   // Array of source addresses
};
```

## Descripción

Esta opción proporciona acceso a la API avanzada de filtrado de estado completo.

Hay dos macros, `MCAST_INCLUDE` y `MCAST_EXCLUDE`, que se pueden utilizar para especificar el modo de filtrado.

Además, existe la macro `IP_MSFILTER_SIZE(n)` para determinar cuánta memoria se necesita para almacenar una estructura `ip_msfilter` con `n` fuentes en la lista de fuentes.

Para una descripción completa del filtrado de fuentes multicast, consulte `RFC` 3376.

## Errores

Véase `IPRROTO_IP(2const)`, `setsockopt(2)` e `ip(7)`.

Nota de cotejo: el original escribe `IPRROTO_IP` en Errores y `IPPROTO_IP` en Véase también. Se conserva la errata de la fuente y se señala el nombre catalogado [`IPPROTO_IP`](IPPROTO_IP.md).

## Estándares

Linux.

## Historia

Linux 2.4.22, Linux 2.5.68.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
