# IP_MULTICAST_TTL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_MULTICAST_TTL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_MULTICAST_TTL.2const`; SHA-256 `5651904b5b4d4d9255bd1bfdb161dff841b128c8d6f0959575831745919b758f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_MULTICAST_TTL` - tiempo a día de los paquetes de multicast salientes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_TTL,
               const int *ttl, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_TTL,
               int *ttl, sizeof(int));
```

## Descripción

Establecer o leer el valor de tiempo a vida de paquetes multicast salientes para este socket.

El valor predeterminado es 1 lo que significa que los paquetes multicast no salen de la red local a menos que el programa de usuario lo solicite explícitamente.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 1.2.

## Advertencias

Es muy importante para los paquetes multicast para establecer el más pequeño `TTL` posible.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
