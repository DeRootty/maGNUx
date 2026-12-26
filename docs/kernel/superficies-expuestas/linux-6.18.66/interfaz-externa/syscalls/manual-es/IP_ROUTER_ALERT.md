# IP_ROUTER_ALERT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_ROUTER_ALERT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_ROUTER_ALERT.2const`; SHA-256 `4578e2a3e503db8a780b93662b883053ddce1e8d9d019c1f83219bd8c357968b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_ROUTER_ALERT` - entregar todos los paquetes que se van a reenviar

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

Entrega a este socket todos los paquetes que se van a reenviar y que tienen activada la opción IP Router Alert.

Válida solo para sockets raw.

Esto resulta útil, por ejemplo, para los demonios `RSVP` en espacio de usuario.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.2.

## Advertencias

El kernel no reenvía los paquetes interceptados; es responsabilidad del usuario volver a enviarlos.

Se ignora la vinculación del socket; estos paquetes se filtran solo por protocolo.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
