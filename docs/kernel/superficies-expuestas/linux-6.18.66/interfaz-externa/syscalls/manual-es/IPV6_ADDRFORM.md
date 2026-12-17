# IPV6_ADDRFORM(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IPV6_ADDRFORM.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IPV6_ADDRFORM.2const`; SHA-256 `94157e84e5e27ed043bfec4ed3a719aa8b518987c244c2694ec574d0ddc53abf`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 6; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPV6_ADDRFORM` - convertir un `AF_INET6` socket en un socket de una familia de dirección diferente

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

Convierta un `AF_INET6` socket en un socket de una familia de dirección diferente.

Sólo `AF_INET` está actualmente soportado para eso.

Se permite sólo para IPv6 sockets que están conectados y vinculados a una dirección v4-mapped-on-v6.

Esto es útil para pasar v4-mapped sockets como descriptores de archivos a programas que no saben cómo tratar con el IPv6 `API`.

## Errores

Vea `setsockopt(2)`. Ver `ipv6(7)`.

## Véase también

`IPPROTO_IPV6(2const)`, `setsockopt(2)`, `ipv6(7)`
