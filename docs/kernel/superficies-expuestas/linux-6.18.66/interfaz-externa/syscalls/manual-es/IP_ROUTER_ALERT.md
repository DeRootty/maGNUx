# IP_ROUTER_ALERT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_ROUTER_ALERT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_ROUTER_ALERT.2const`; SHA-256 `4578e2a3e503db8a780b93662b883053ddce1e8d9d019c1f83219bd8c357968b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_ROUTER_ALERT` - pasar todos a ser reenviados paquetes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_ROUTER_ALERT,
               const int *enable, sizeof(int));
```

## Descripción

Pase todos los paquetes a ser enviados con la opción IP Router Alert configurada a este socket.

Válido sólo para crudo sockets.

Esto es útil, por ejemplo, para el espacio-usuario `RSVP` daemons.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.2.

## Advertencias

Los paquetes de tapped no son enviados por el núcleo; es responsabilidad del usuario enviarlos de nuevo.

Se ignora la unión de bolsillo, estos paquetes se filtran sólo por protocolo.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
