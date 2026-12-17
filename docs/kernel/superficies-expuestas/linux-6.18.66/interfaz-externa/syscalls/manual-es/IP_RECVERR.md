# IP_RECVERR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RECVERR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RECVERR.2const`; SHA-256 `4609b6b831cb531c16991df1a9ee3a68a6b9947f9bffe48bb70181d23d795ac7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`IP_RECVERR` - Mensaje de error fiable ampliado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <netinet/in.h>  /* Definition of IP* constants */
#include <sys/socket.h>
```

```
int setsockopt(int sockfd, IPPROTO_IP, IP_RECVERR,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_RECVERR,
               int *enabled, sizeof(int));
```

```
struct sock_extended_err {

    uint32_t  ee_errno;   /* error number */

    uint8_t   ee_origin;  /* where the error originated */

    uint8_t   ee_type;    /* type */

    uint8_t   ee_code;    /* code */

    uint8_t   ee_pad;

    uint32_t  ee_info;    /* additional information */

    uint32_t  ee_data;    /* other data */

    /* More data may follow */
};
```

```
#define SO_EE_ORIGIN_NONE    0
#define SO_EE_ORIGIN_LOCAL   1
#define SO_EE_ORIGIN_ICMP    2
#define SO_EE_ORIGIN_ICMP6   3
```

```
struct sockaddr *SO_EE_OFFENDER(struct sock_extended_err *);
```

## Descripción

Permite un mensaje de error confiable ampliado (por defecto: discapacitados).

Cuando se activa en un datagram socket, todos los errores generados se apagarán en un per-socket cola de error. Cuando el usuario recibe un error de un socket operación, los errores pueden ser recibidos llamando `recvmsg(2)` con el `MSG_ERRQUEUE` El juego de indicadores. `sock_extended_err` estructura que describa el error se pasará en un mensaje auxiliar con el tipo `IP_RECVERR` y el nivel `IPPROTO_IP`. Esto es útil para el manejo de errores confiables en sin conexión sockets. La porción de datos recibida de la cola de error contiene el paquete de error.

El mensaje de control `IP_RECVERR` contiene una estructura `sock_extended_err`.

`.ee_errno`

: contiene el número `errno` del error apagado.

`.ee_origin`

: es el código de origen de donde se originó el error.

Los otros campos son específicos para protocolos.

El macro `SO_EE_OFFENDER()` devuelve un puntero a la dirección del objeto de red donde el error se originó desde un puntero dado al mensaje auxiliar. Si esta dirección no se conoce, el `.sa_family` miembro de la `sockaddr` contiene `AF_UNSPEC` y los otros campos de la `sockaddr` no están definidos.

IP utiliza la estructura `sock_extended_err` como sigue:

•

: `.ee_origin` se establece a `SO_EE_ORIGIN_ICMP` para errores recibidos como paquete `ICMP`, o `SO_EE_ORIGIN_LOCAL` para errores generados localmente. Los valores desconocidos deben ser ignorados.

•

: `.ee_type` y `.ee_code` se establecen desde el tipo y los campos de código del encabezado `ICMP`.

•

: `.ee_info` contiene el descubierto `MTU` para errores `EMSGSIZE`.

•

: El mensaje también contiene el `sockaddr_in` del nodo causado que el error, que se puede acceder con el macro `SO_EE_OFFENDER()`.

El campo `.sin_family` de la dirección `SO_EE_OFFENDER()` es `AF_UNSPEC` cuando se desconoce la fuente. Cuando el error se originó desde la red, todas las opciones IP (`IP_OPTIONS(2const)`, `IP_TTL(2const)`, etc.) activadas en el socket y contenidas en el paquete de error se transmiten como mensajes de control. La carga útil del paquete que causa el error se devuelve como carga normal.

`TCP` no tiene cola de error; `MSG_ERRQUEUE` no está permitido en `SOCK_STREAM` sockets. `IP_RECVERR` es válido para `TCP`, pero todos los errores son devueltos por socket función de retorno o `SO_ERROR` solamente.

Para crudo sockets, `IP_RECVERR` permite pasar todos los errores recibidos `ICMP` a la aplicación, de lo contrario los errores se reportan solamente en conectado sockets

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.2.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`
