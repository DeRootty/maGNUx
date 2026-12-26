# IP_OPTIONS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_OPTIONS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_OPTIONS.2const`; SHA-256 `7b37dc7bf67dd9cc81150604f154ce6982fc5ce7570b94391c64a392dcc7a0c6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`IP_OPTIONS` - opciones para enviar con cada paquete

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_OPTIONS,
               const void buf[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IP, IP_OPTIONS,
               void buf[size], size_t size);
```

Nota de cotejo: la sinopsis de la fuente presenta el argumento final de `getsockopt()` como `size_t size` por valor. Se conserva su forma literal; la firma general de [`getsockopt(2)`](getsockopt.md) recibe un puntero `socklen_t *restrict optlen`.

## Descripción

Establece o consulta las opciones IP que se enviarán con cada paquete de este socket.

Los argumentos son un puntero a un búfer de memoria que contiene las opciones y la longitud del búfer.

La llamada `setsockopt(2)` establece las opciones IP asociadas con un socket. El tamaño máximo de las opciones para IPv4 es de 40 bytes. Véase `RFC` 791 para las opciones permitidas.

Cuando el paquete inicial de solicitud de conexión de un socket `SOCK_STREAM` contiene opciones IP, se establecen automáticamente las opciones IP del paquete inicial, con las cabeceras de encaminamiento invertidas.

No se permite que los paquetes entrantes cambien las opciones después de establecerse la conexión.

El procesamiento de todas las opciones entrantes de encaminamiento en origen está deshabilitado de forma predeterminada y puede habilitarse mediante la interfaz `accept_source_route` de `/proc`. Se siguen procesando otras opciones, como las marcas de tiempo.

En los sockets de datagramas, solo el usuario local puede establecer las opciones IP.

Llamar a `getsockopt(2)` con `IP_OPTIONS` deposita en el búfer proporcionado las opciones IP utilizadas actualmente para el envío.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.0.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
