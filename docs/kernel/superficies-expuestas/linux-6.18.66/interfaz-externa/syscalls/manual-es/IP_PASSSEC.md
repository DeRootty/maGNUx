# IP_PASSSEC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_PASSSEC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_PASSSEC.2const`; SHA-256 `b7feb2cd4543ce30487a23dec9616c98a18087710dddbbfc3f20f07169fe04df`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_PASSSEC` - recibir el contexto de seguridad del par socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_PASSSEC,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_PASSSEC,
               int *enabled, sizeof(int));
```

## Descripción

Si se etiqueta `IPSEC` o NetLabel se configura en los hosts de envío y recepción, esta opción permite recibir el contexto de seguridad del par socket en un mensaje auxiliar de tipo `SCM_SECURITY` recuperado utilizando `recvmsg(2)`.

Esta opción se admite sólo para `UDP` sockets; para `TCP` o `SCTP` sockets, ver `SO_PEERSEC(2const)`.

El contexto de seguridad devuelto en el mensaje acillar `SCM_SECURITY` es del mismo formato que el descrito en `SO_PEERSEC(2const)`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.17.

## Advertencias

La reutilización del tipo de mensaje `SCM_SECURITY` para la opción `IP_PASSSEC` socket fue probablemente un error, ya que otros mensajes de control IP utilizan su propio esquema de numeración en el espacio de nombres IP y a menudo utilizan el valor de opción socket como el tipo de mensaje. Actualmente no hay conflicto ya que la opción IP con el mismo valor que `SCM_SECURITY` es `IP_HDRINCL(2const)` y esto nunca se utiliza para un tipo de mensaje de control.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
