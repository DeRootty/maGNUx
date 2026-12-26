# IP_PASSSEC(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_PASSSEC.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_PASSSEC.2const`; SHA-256 `b7feb2cd4543ce30487a23dec9616c98a18087710dddbbfc3f20f07169fe04df`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_PASSSEC` - recibir el contexto de seguridad del socket par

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

Nota de cotejo: la sinopsis de la fuente presenta el tamaño del argumento final de `getsockopt()` como `sizeof(...)`. Se conserva su forma literal; la firma general de [`getsockopt(2)`](getsockopt.md) recibe un puntero `socklen_t *restrict optlen`, no un tamaño por valor.

## Descripción

Si se configura IPsec etiquetado (`IPSEC`) o NetLabel en los hosts emisor y receptor, esta opción habilita la recepción del contexto de seguridad del socket par en un mensaje auxiliar de tipo `SCM_SECURITY`, obtenido mediante `recvmsg(2)`.

Esta opción solo se admite para sockets `UDP`; para sockets `TCP` o `SCTP`, véase `SO_PEERSEC(2const)`.

El contexto de seguridad devuelto en el mensaje auxiliar `SCM_SECURITY` tiene el mismo formato que el descrito en `SO_PEERSEC(2const)`.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.17.

## Advertencias

La reutilización del tipo de mensaje `SCM_SECURITY` para la opción de socket `IP_PASSSEC` fue probablemente un error, ya que otros mensajes de control IP utilizan su propio esquema de numeración en el espacio de nombres IP y suelen utilizar el valor de la opción de socket como tipo de mensaje. Actualmente no hay conflicto, pues la opción IP con el mismo valor que `SCM_SECURITY` es `IP_HDRINCL(2const)` y esta nunca se utiliza como tipo de mensaje de control.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
