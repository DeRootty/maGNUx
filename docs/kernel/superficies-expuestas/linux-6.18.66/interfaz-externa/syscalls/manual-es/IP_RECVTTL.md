# IP_RECVTTL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RECVTTL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RECVTTL.2const`; SHA-256 `62a9e17362ad641e096a92397f5fc4b10f31b954a461c78887add971c15a3f27`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_RECVTTL` - activar `IP_TTL` mensaje de control

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, int opt,
               const int *enable, sizeof(int));
```

## Descripción

Cuando se establece esta indicador, pase un mensaje de control `IP_TTL(2const)` con el campo de tiempo a vida del paquete recibido como un entero 32 bit.

No se admite para `SOCK_STREAM` sockets.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Versiones

Algunas implementaciones `BSD` sockets también proporcionan una opción `IP_RECVTTL`, pero un mensaje auxiliar con el tipo `IP_RECVTTL` se transmite con el paquete entrante. Esto es diferente a la opción `IP_TTL(2const)` usada en Linux.

## Historia

Linux 2.2.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
