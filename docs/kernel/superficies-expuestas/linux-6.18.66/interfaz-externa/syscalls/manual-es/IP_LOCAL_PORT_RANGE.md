# IP_LOCAL_PORT_RANGE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_LOCAL_PORT_RANGE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_LOCAL_PORT_RANGE.2const`; SHA-256 `59fa38635bdcb38c4d533f4cdc60e456ffe67091345341e0c5e7f1fa04c4e01f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_LOCAL_PORT_RANGE` - rango de puerto local por defecto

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

## Descripción

Establecer o obtener la gama de puertos local por defecto per-socket.

Esta opción se puede utilizar para acoplar la gama de puertos locales globales, definida por la interfaz `/proc/sys/net/ipv4/ip_local_port_range`, para un socket dado.

La opción requiere un valor `uint32_t` con los bits 16 de alta velocidad fijados en el límite superior de rango, y los bits bajos 16 fijados en el límite de rango inferior. Los límites de rango son inclusivos. Los valores 16-bit deben estar en orden de byte host.

El límite inferior tiene que ser inferior al límite superior cuando ambos límites no son cero. De lo contrario, la opción falla con `EINVAL`.

Si uno de los límites está fuera de la gama de puertos locales globales, o es cero, entonces ese límite no tiene efecto.

Para restablecer el ajuste, pasar cero como tanto la parte superior como la parte inferior.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 6.3.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `proc_sys_net_ipv4(5)`, `ip(7)`
