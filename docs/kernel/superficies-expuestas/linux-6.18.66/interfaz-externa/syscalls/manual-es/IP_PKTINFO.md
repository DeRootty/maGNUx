# IP_PKTINFO(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_PKTINFO.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_PKTINFO.2const`; SHA-256 `0180f1d83b7f82e9a369f3332de10ce11a55700c68cd0551d16cc5b9265a24f5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_PKTINFO` - información sobre el paquete entrante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_PKTINFO,
               const int *enable, sizeof(int));
```

## Descripción

Pase un mensaje a distancia `IP_PKTINFO` que contiene una estructura `in_pktinfo(2type)` que proporciona información sobre el paquete entrante. Esto funciona sólo para datagram orientado sockets.

El argumento es un indicador que le dice a socket si el mensaje `IP_PKTINFO` debe ser aprobado o no.

El mensaje en sí puede ser enviado/retrievado sólo como un mensaje de control con un paquete utilizando `recvmsg(2)` o `sendmsg(2)`.

No se admite para `SOCK_STREAM` sockets.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Versiones

Algunas implementaciones `BSD` sockets proporcionan `IP_RCVDSTADDR` y `IP_RECVIF` socket opciones para obtener la dirección de destino y la interfaz de los datagramas recibidos. Linux tiene el más general `IP_PKTINFO` para la misma tarea.

## Estándares

Linux.

## Historia

Linux 2.2.

## Véase también

`in_pktinfo(2const)`, `IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
