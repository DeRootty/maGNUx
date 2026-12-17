# IP_RECVOPTS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RECVOPTS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RECVOPTS.2const`; SHA-256 `dc18374207acdf0db01f7f317200bfd6edfaf0c49b5a64eb1225b728da24799b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_RECVOPTS` - recibir todas las opciones IP entrantes en el mensaje de control

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_RECVOPTS,
               const int *enable, sizeof(int));
```

## Descripción

Pase todas las opciones IP entrantes al usuario en un mensaje de control `IP_OPTIONS(2const)`.

El encabezado de enrutamiento y otras opciones ya están llenas para el anfitrión local.

No se admite para `SOCK_STREAM` sockets.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.2.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
