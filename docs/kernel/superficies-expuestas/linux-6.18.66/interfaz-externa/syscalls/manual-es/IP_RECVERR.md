# IP_RECVERR(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/IP_RECVERR.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/IP_RECVERR.2const`; SHA-256 `4609b6b831cb531c16991df1a9ee3a68a6b9947f9bffe48bb70181d23d795ac7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`IP_RECVERR` - transmisión fiable ampliada de mensajes de error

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

Activa la transmisión fiable ampliada de mensajes de error (desactivada de forma predeterminada).

Cuando se activa en un socket de datagramas, todos los errores generados se encolan en una cola de errores propia de cada socket. Cuando el usuario recibe un error de una operación sobre un socket, puede recibir los errores llamando a `recvmsg(2)` con el indicador `MSG_ERRQUEUE` activado. La estructura `sock_extended_err` que describe el error se transmite mediante un mensaje auxiliar de tipo `IP_RECVERR` y nivel `IPPROTO_IP`. Esto resulta útil para gestionar errores de forma fiable en sockets no conectados. La parte de datos recibida de la cola de errores contiene el paquete de error.

El mensaje de control `IP_RECVERR` contiene una estructura `sock_extended_err`.

`.ee_errno`

: Contiene el número de error `errno` del error encolado.

`.ee_origin`

: Código que identifica el origen del error.

Los demás campos son específicos del protocolo.

Dado un puntero al mensaje auxiliar, la macro `SO_EE_OFFENDER()` devuelve un puntero a la dirección del objeto de red que originó el error. Si se desconoce dicha dirección, el miembro `.sa_family` de `sockaddr` contiene `AF_UNSPEC` y los demás campos de `sockaddr` no están definidos.

IP utiliza la estructura `sock_extended_err` como sigue:

- `.ee_origin` toma el valor `SO_EE_ORIGIN_ICMP` para los errores recibidos en un paquete ICMP, o `SO_EE_ORIGIN_LOCAL` para los errores generados localmente. Deben ignorarse los valores desconocidos.
- `.ee_type` y `.ee_code` toman los valores de los campos de tipo y código de la cabecera ICMP.
- `.ee_info` contiene la MTU descubierta para los errores `EMSGSIZE`.
- El mensaje también contiene la estructura `sockaddr_in` del nodo que provocó el error, accesible mediante la macro `SO_EE_OFFENDER()`.

El campo `.sin_family` de la dirección que devuelve `SO_EE_OFFENDER()` es `AF_UNSPEC` cuando se desconoce el origen. Cuando el error proviene de la red, todas las opciones IP (`IP_OPTIONS(2const)`, `IP_TTL(2const)`, etc.) habilitadas en el socket y contenidas en el paquete de error se transmiten como mensajes de control. La carga útil del paquete que provocó el error se devuelve como carga útil ordinaria.

TCP no tiene cola de errores; `MSG_ERRQUEUE` no está permitido en sockets `SOCK_STREAM`. `IP_RECVERR` es válido para TCP, pero todos los errores se devuelven únicamente mediante el valor de retorno de las funciones de socket o mediante `SO_ERROR`.

Para los sockets sin procesar (raw sockets), `IP_RECVERR` habilita el envío de todos los errores ICMP recibidos a la aplicación. De otro modo solo se notifican errores en sockets conectados.

## Errores

Vea `IPPROTO_IP(2const)`. Ver `setsockopt(2)`. Ver `ip(7)`.

## Estándares

Linux.

## Historia

Linux 2.2.

## Véase también

`IPPROTO_IP(2const)`, `setsockopt(2)`, `ip(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
