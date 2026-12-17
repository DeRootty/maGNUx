# socket(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/socket.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/socket.2`; SHA-256 `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 5.

## Nombre

socket - crear un punto final para la comunicación

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int socket(int domain, int type, int protocol);
```

## Descripción

`socket()` crea un punto final para la comunicación y devuelve un descriptor de archivos que se refiere a ese punto final. El descriptor de archivo devuelto por una llamada exitosa será el descriptor de archivos más bajo número no está abierto actualmente para el proceso.

El argumento `domain` especifica un dominio de comunicación; esto selecciona la familia de protocolo que se utilizará para la comunicación. Estas familias se definen en `<sys/socket.h>`. Los formatos actualmente comprendidos por el kernel de Linux incluyen:

|  |  |  |
| --- | --- | --- |
| Nombre | Propósito | Página |
| `AF_UNIX` | Comunicación local | unix (7) |
| `AF_LOCAL` | Sinónimo de `AF_UNIX` |  |
| `AF_INET` | Protocolos de Internet IPv4 | ip (7) |
| `AF_AX25` | Protocolo Amateur radio AX.25 | . ax25 (4) |
| `AF_IPX` | `IPX` - Protocolos de Novell |
| `AF_APPLETALK` | AppleTalk | ddp (7) |
| `AF_X25` | `ITU`-T X.25 / `ISO`/`IEC` 8208 protocolo | x25 (7) |
| `AF_INET6` | Protocolos de Internet IPv6 | ipv6 (7) |
| `AF_DECnet` | Protocolo de DECet sockets |
| `AF_KEY` | Protocolo de gestión clave, desarrollado originalmente para su uso con IPsec |
| `AF_NETLINK` | dispositivo de interfaz de usuario de kernel | netlink (7) |
| `AF_PACKET` | Interfaz de paquete de bajo nivel | paquete (7) |
| `AF_RDS` | . Protocolo sobre los programas de datos fiables (`RDS`) | . rds (7) rds-rdma (7) |
| `AF_PPPOX` | Genérico `PPP` capa de transporte, para la instalación de túneles L2 (`L2TP` y PPPoE) |
| `AF_LLC` | . Control de enlaces lógicos (`IEEE` 802.2 `LLC`) protocolo |
| `AF_IB` | . Dirigir a los nativos InfiniBand |
| `AF_MPLS` | . Interruptor de etiquetas multiprotocolos |
| `AF_CAN` | . Controller Area Network automotriz bus protocol |
| `AF_TIPC` | . `TIPC`, protocolo "cluster domain sockets" |
| `AF_BLUETOOTH` | . Protocolo de bajo nivel de Bluetooth socket |
| `AF_ALG` | . Interfaz al cripto del núcleo `API` |
| `AF_VSOCK` | . `VSOCK` (originally "VMWare VSockets") protocolo para la comunicación hipervisor-invitado | vsock (7) |
| `AF_KCM` | . `KCM` (interfase de conexión de canal) |
| `AF_XDP` | . `XDP` (carril de datos de impresión) interfaz |

En `address_families(7)` se pueden encontrar más detalles de las familias de direcciones mencionadas, así como información sobre varias otras familias de direcciones.

El socket tiene el indicado `type`, que especifica la semántica de comunicación. Los tipos actualmente definidos son:

`SOCK_STREAM`

: Proporciona secuencias secuenciadas, fiables, de dos vías, flujos de byte basados en la conexión. Se puede apoyar un mecanismo de transmisión de datos fuera de banda.

`SOCK_DGRAM`

: Admite los datagramas (menajes sin conexión, sin fiabilidad de una longitud máxima fija).

`SOCK_SEQPACKET`

: Proporciona una ruta de transmisión de datos secuenciada, fiable y de dos vías para datagramas de longitud máxima fija; un consumidor debe leer un paquete completo con cada llamada al sistema de entrada.

`SOCK_RAW`

: Proporciona acceso a protocolos de red cruda.

`SOCK_RDM`

: Proporciona una capa de datagrama confiable que no garantiza el orden.

`SOCK_PACKET`

: Obsoleto y no debe ser utilizado en nuevos programas; ver `packet(7)`.

Algunos tipos socket pueden no ser implementados por todas las familias de protocolo.

Desde Linux 2.6.27, el argumento `type` sirve un segundo propósito: además de especificar un tipo socket, puede incluir el bitwise OR de cualquiera de los siguientes valores, para modificar el comportamiento de `socket()`:

`SOCK_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (ver `open(2)`) a la que se refiere el nuevo descriptor de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`SOCK_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

El `protocol` especifica un protocolo particular que se utilizará con el socket. Normalmente sólo existe un protocolo único para apoyar a un socket tipo dentro de una familia de protocolo determinada, en cuyo caso `protocol` puede especificarse como 0. Sin embargo, es posible que existan muchos protocolos, en cuyo caso se debe especificar un protocolo particular de esta manera. El número de protocolo a utilizar es específico para el “dominio de comunicación” en el que se debe realizar la comunicación; véase `protocols(5)`. Vea `getprotoent(3)` sobre cómo mapear cadenas de nombre de protocolo a números de protocolo.

Los sockets de tipo `SOCK_STREAM` son flujos de bytes bidireccionales simultáneos (full-duplex). No conservan los límites de los registros. Un socket de flujo debe estar conectado antes de poder enviar o recibir datos. Se establece la conexión con otro socket mediante `connect(2)`. Una vez conectado, pueden transferirse datos utilizando `read(2)` y `write(2)` o alguna variante de las llamadas `send(2)` y `recv(2)`. Al finalizar la sesión puede realizarse un `close(2)`. También se pueden transmitir datos fuera de banda como se describe en `send(2)` y recibirlos como se describe en `recv(2)`.

Los protocolos de comunicaciones que implementan `SOCK_STREAM` asegurarse de que los datos no se pierdan o se duplican. Si un pedazo de datos para los que el protocolo de par tiene espacio de amortiguación no se puede transmitir con éxito dentro de un tiempo razonable, entonces la conexión se considera muerta. `SO_KEEPALIVE` está habilitado en socket el protocolo verifica de una manera específica protocolo si el otro extremo sigue vivo. `SIGPIPE` señal se eleva si un proceso envía o recibe en una corriente rota; Esto causa procesos ingenuos, que no manejan la señal, para salir. `SOCK_SEQPACKET` sockets emplean las mismas llamadas al sistema que `SOCK_STREAM` sockets. La única diferencia es que `read(2)` llamadas devolverán sólo la cantidad de datos solicitados, y cualquier dato que permanezca en el paquete de llegada será descartado. También se conservan todos los límites de mensajes en los datagramas entrantes.

`SOCK_DGRAM` y `SOCK_RAW` sockets permiten el envío de datagramas a corresponsales nombrados en `sendto(2)`llamadas. Los datosgramas son recibidos generalmente con `recvfrom(2)`, que devuelve el siguiente datagram junto con la dirección de su remitente.

`SOCK_PACKET` es un tipo obsoleto socket para recibir paquetes crudos directamente desde el controlador del dispositivo. Usa `packet(7)` en lugar.

An `fcntl(2)` `F_SETOWN` operación se puede utilizar para especificar un grupo de proceso o proceso para recibir un `SIGURG` señal cuando los datos fuera de banda llegan o `SIGPIPE` señal cuando una `SOCK_STREAM` Esta operación también puede utilizarse para establecer el grupo de proceso o proceso que recibe la notificación I/O y asincrónica de eventos I/O a través de la I/O `SIGIO`. Uso `F_SETOWN` equivale a un `ioctl(2)` llamada con la `FIOSETOWN` o `SIOCSPGRP` argumento.

Cuando la red indica una condición de error al módulo de protocolo (por ejemplo, usando un mensaje `ICMP` para IP) se establece el indicador de error pendiente para socket. La siguiente operación en este socket devolverá el código de error del error pendiente. Para algunos protocolos, es posible habilitar una cola de error per-socket para recuperar información detallada sobre el error; vea `IP_RECVERR` en `ip(7)`.

La operación de sockets es controlada por socket level `options`. Estas opciones se definen en `<sys/socket.h>`. Las funciones `setsockopt(2)` y `getsockopt(2)` se utilizan para configurar y obtener opciones.

## Valor de retorno

En caso de éxito, se devuelve un descriptor de archivos para el nuevo socket. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega la autorización para crear un socket del tipo y/o protocolo especificado.

`EAFNOSUPPORT`

: La aplicación no apoya a la familia de dirección especificada.

`EINVAL`

: Protocolo desconocido, o familia de protocolo no disponible.

`EINVAL`

: Banderas inválidas en `type`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOBUFS` o `ENOMEM`

: La socket no puede crearse hasta que se liberen suficientes recursos.

`EPROTONOSUPPORT`

: El tipo de protocolo o el protocolo especificado no se admite dentro de este dominio.

Otros errores pueden ser generados por los módulos de protocolo subyacentes.

## Versiones

`POSIX.1`-2024 especifica `SOCK_CLOFORK`, pero Linux no lo soporta.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.2BSD.

Es generalmente portátil a / desde sistemas no-`BSD` que apoyan clones de la capa `BSD` socket (incluyendo variantes del sistema V).

Las constantes de manifiesto utilizadas bajo 4.x `BSD` para familias de protocolo son `PF_UNIX`, `PF_INET`, etc., mientras que `AF_UNIX`, `AF_INET`, etc. son usadas para familias de direcciones. Sin embargo, ya la página `BSD` hombre promete: "La familia de protocolo generalmente es la misma que la familia de dirección", y los estándares posteriores utilizan AF_* en todas partes.

`SOCK_NONBLOCK`

`SOCK_CLOEXEC`

: `POSIX.1`-2024.

## Ejemplos

Un ejemplo del uso de `socket()` se muestra en `getaddrinfo(3)`.

## Véase también

`accept(2)`, `bind(2)`, `close(2)`, `connect(2)`, `fcntl(2)`, `getpeername(2)`, `getsockname(2)`, `getsockopt(2)`, `ioctl(2)`, `listen(2)`, `read(2)`, `recv(2)`, `select(2)`, `send(2)`, `shutdown(2)`, `socketpair(2)`, `write(2)`, `getprotoent(3)`, `address_families(7)`, `ip(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`

“Un Tutorial de Comunicación Interprocesal 4.3BSD” y “`BSD` Interprocess Communication Tutorial”, reimprimido en `UNIX Programmer's Supplementary Documents Volume 1.`
