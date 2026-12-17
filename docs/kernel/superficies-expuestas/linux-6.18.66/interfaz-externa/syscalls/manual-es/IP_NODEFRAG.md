# IP_NODEFRAG(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_NODEFRAG.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_NODEFRAG.2const`; SHA-256 `2f803795a3cb08c668a9b59233d2ef75dd4cd54f732c8906d11d5b59c557f4da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_NODEFRAG` - no defragmentar paquetes salientes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_NODEFRAG,
               const int *val, sizeof(int));
```

## Descripción

Si `val` es nonzero, la reasignación de paquetes salientes está deshabilitada en la capa de redfiltro.

Esta opción es válida sólo para `SOCK_RAW` sockets.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.6.36.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
