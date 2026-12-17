# IP_OPTIONS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_OPTIONS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

## Descripción

Establecer o obtener las opciones IP para ser enviado con cada paquete de este socket.

Los argumentos son un puntero a un búfer de memoria que contiene las opciones y la longitud del búfer.

La llamada `setsockopt(2)` establece las opciones IP asociadas con un socket. El tamaño máximo de la opción para IPv4 es 40 bytes. Ver `RFC` 791 para las opciones permitidas.

Cuando el paquete de solicitud de conexión inicial para `SOCK_STREAM` socket contiene opciones IP, las opciones IP se establecerán automáticamente a las opciones desde el paquete inicial con los encabezados de enrutamiento revertidos.

Los paquetes entrantes no se permiten cambiar opciones después de que se establezca la conexión.

El procesamiento de todas las opciones de enrutamiento de fuentes entrantes se desactiva por defecto y se puede activar utilizando la interfaz `accept_source_route` `/proc`. Otras opciones como los horarios todavía se manejan.

Para datagram sockets, las opciones IP pueden ser establecidas sólo por el usuario local.

Llamando a `getsockopt(2)` con `IP_OPTIONS` pone las opciones IP actuales utilizadas para enviar al búfer suministrado.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Historia

Linux 2.0.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
