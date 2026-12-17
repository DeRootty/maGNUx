# IP_TOS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_TOS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_TOS.2const`; SHA-256 `7e18422c5fc4c0a9aadd86820a4b7b8d265e8fc6b8df3232d4d004f42345136a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_TOS` - tipo de servicio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_TOS,
               const int *tos, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_TOS,
               int *tos, sizeof(int));
```

## Descripción

Establecer o recibir el campo Tipo-Of-Service (`TOS`) que se envía con cada paquete IP originado por este socket. Se utiliza para priorizar paquetes en la red.

Hay algunas indicadores estándar `TOS` definidas:

`IPTOS_LOWDELAY`

: para minimizar los retrasos en el tráfico interactivo,

`IPTOS_THROUGHPUT`

: para optimizar el rendimiento,

`IPTOS_RELIABILITY`

: para optimizar la confiabilidad,

`IPTOS_MINCOST`

: debe ser utilizado para "datos de artillería" donde la transmisión lenta no importa.

Como máximo puede especificarse uno de estos valores TOS. Los demás bits son inválidos y deben ponerse a cero.

Linux envía primero a `IPTOS_LOWDELAY` datagrams por defecto, pero el comportamiento exacto depende de la disciplina de cola configurada.

Algunos niveles de alta prioridad pueden requerir privilegios de superusuario (la capacidad `CAP_NET_ADMIN`).

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 1.0.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
