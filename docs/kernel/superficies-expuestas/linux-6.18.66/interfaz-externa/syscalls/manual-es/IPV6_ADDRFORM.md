# IPV6_ADDRFORM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_ADDRFORM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_ADDRFORM.2const`; SHA-256 `94157e84e5e27ed043bfec4ed3a719aa8b518987c244c2694ec574d0ddc53abf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_ADDRFORM` - convertir un socket `AF_INET6` en un socket de otra familia de direcciones

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_ADDRFORM,
               &(const int){AF_INET}, sizeof(int));
```

## Descripción

Convierte un socket `AF_INET6` en un socket de otra familia de direcciones.

Actualmente solo se admite `AF_INET` para ello.

Solo se permite para sockets IPv6 conectados y vinculados a una dirección IPv4 mapeada en IPv6.

Esto resulta útil para pasar sockets con direcciones IPv4 mapeadas como descriptores de archivo a programas que no saben manejar la API de IPv6.

## Errores

Vea `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
