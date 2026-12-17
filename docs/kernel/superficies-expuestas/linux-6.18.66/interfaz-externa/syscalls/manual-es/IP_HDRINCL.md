# IP_HDRINCL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_HDRINCL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_HDRINCL.2const`; SHA-256 `a3b8bd2e4b6e7013ed7a82310b3d18b334628822c5ed8575c5c5059f2b7e2d63`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IPPROTO_IP` - incluir un encabezado IP suministrado por el usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_HDRINCL,
               const int *enable, sizeof(int));
```

## Descripción

Si está habilitado, el usuario suministra un encabezado IP delante de los datos del usuario.

Válido sólo para `SOCK_RAW` sockets; véase `raw(7)` para más información.

Cuando esta indicador está habilitada, se ignoran los valores establecidos por `IP_OPTIONS(2const)`, `IP_TTL(2const)` y `IP_TOS(2const)`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.0.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
