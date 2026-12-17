# IP_TRANSPARENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_TRANSPARENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_TRANSPARENT.2const`; SHA-256 `05c33ea24c55dceebc517634ada43c79afd142e2b2f8e74fe413dd299fb23dd5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_TRANSPARENT` - proxy transparente

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_TRANSPARENT,
               const int *enable, sizeof(int));
```

## Descripción

La configuración de esta opción booleana permite un proxy transparente en este socket.

Esta opción socket permite que la aplicación de llamada se adhiera a una dirección IP no local y funcione tanto como cliente y servidor con la dirección extranjera como punto final local.

Esto requiere que se establezca la ruta de la ruta de forma que los paquetes que van a la dirección extranjera se enruguen a través de la caja TProxy (es decir, el sistema que acoge la aplicación que emplea la opción `IP_TRANSPARENT` socket).

Para habilitar esta opción socket requiere privilegios de superusuario (la capacidad `CAP_NET_ADMIN` o `CAP_NET_RAW`).

La redirección TProxy con el objetivo iptables `TPROXY` también requiere que esta opción se establezca en el redireccionado socket.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.24.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
