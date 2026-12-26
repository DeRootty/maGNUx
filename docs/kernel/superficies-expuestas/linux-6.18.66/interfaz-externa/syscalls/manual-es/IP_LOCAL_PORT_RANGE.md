# IP_LOCAL_PORT_RANGE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_LOCAL_PORT_RANGE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_LOCAL_PORT_RANGE.2const`; SHA-256 `59fa38635bdcb38c4d533f4cdc60e456ffe67091345341e0c5e7f1fa04c4e01f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_LOCAL_PORT_RANGE` - intervalo predeterminado de puertos locales

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_LOCAL_PORT_RANGE,
               const uint32_t *val, sizeof(uint32_t));
int getsockopt(int sockfd, IPPROTO_IP, IP_LOCAL_PORT_RANGE,
               uint32_t *val, sizeof(uint32_t));
```

Nota de cotejo: la sinopsis de la fuente presenta el tamaño del argumento final de `getsockopt()` como `sizeof(...)`. Se conserva su forma literal; la firma general de [`getsockopt(2)`](getsockopt.md) recibe un puntero `socklen_t *restrict optlen`, no un tamaño por valor.

## Descripción

Establece o consulta el intervalo predeterminado de puertos locales de un socket.

Esta opción permite restringir para un socket dado el intervalo global de puertos locales definido por la interfaz `/proc/sys/net/ipv4/ip_local_port_range`.

La opción recibe un valor `uint32_t` con los 16 bits más significativos establecidos al límite superior del intervalo y los 16 bits menos significativos al límite inferior. Los límites son inclusivos. Los valores de 16 bits deben estar en el orden de bytes del host.

El límite inferior debe ser menor que el superior cuando ambos son distintos de cero. En caso contrario, establecer la opción falla con `EINVAL`.

Si cualquiera de los límites queda fuera del intervalo global de puertos locales o es cero, ese límite no tiene efecto.

Para restablecer la configuración, se pasa cero como límite superior y como límite inferior.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 6.3.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `proc_sys_net_ipv4(5)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
