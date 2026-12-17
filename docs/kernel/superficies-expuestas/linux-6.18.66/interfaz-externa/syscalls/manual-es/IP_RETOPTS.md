# IP_RETOPTS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RETOPTS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RETOPTS.2const`; SHA-256 `bd0ae592d73025c86f7d09ad68dd7bf4756e7a865a0b5c455e6a376598fdad89`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_RETOPTS` - recibir la mayoría de las opciones IP entrantes en el mensaje de control

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_RETOPTS,
               const int *enabled, sizeof(int));
```

## Descripción

Identical a `IP_RECVOPTS(2const)`, pero devuelve opciones sin procesar crudas con opciones de registro de tiempos y rutas no rellenas para este tubo.

No se admite para `SOCK_STREAM` sockets.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.2.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
