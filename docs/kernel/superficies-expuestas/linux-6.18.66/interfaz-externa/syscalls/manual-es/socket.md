# socket(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/socket.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-096). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-096.md).

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/socket.2`; SHA-256 `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 5.

## Nombre

`socket` — crear un extremo de comunicación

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

`socket()` crea un extremo de comunicación y devuelve un descriptor de archivo que hace referencia a dicho extremo. El descriptor de archivo devuelto por una llamada satisfactoria será el de menor número entre los que no estén abiertos en ese momento para el proceso.

El argumento `domain` especifica un dominio de comunicación; con ello se selecciona la familia de protocolos que se utilizará para la comunicación. Estas familias se definen en `<sys/socket.h>`. Entre los formatos que reconoce actualmente el núcleo de Linux se incluyen:

| Nombre | Finalidad | Página del manual |
| --- | --- | --- |
| `AF_UNIX` | Comunicación local | `unix(7)` |
| `AF_LOCAL` | Sinónimo de `AF_UNIX` | |
| `AF_INET` | Protocolos de Internet IPv4 | `ip(7)` |
| `AF_AX25` | Protocolo AX.25 de radioaficionados | `ax25(4)` |
| `AF_IPX` | IPX — protocolos de Novell | |
| `AF_APPLETALK` | AppleTalk | `ddp(7)` |
| `AF_X25` | Protocolo ITU-T X.25 / ISO/IEC 8208 | `x25(7)` |
| `AF_INET6` | Protocolos de Internet IPv6 | `ipv6(7)` |
| `AF_DECnet` | Sockets del protocolo DECet | |
| `AF_KEY` | Protocolo de gestión de claves, desarrollado originalmente para su uso con IPsec | |
| `AF_NETLINK` | Dispositivo de interfaz de usuario del núcleo | `netlink(7)` |
| `AF_PACKET` | Interfaz de paquetes de bajo nivel | `packet(7)` |
| `AF_RDS` | Protocolo Reliable Datagram Sockets (RDS) | `rds(7)`, `rds-rdma(7)` |
| `AF_PPPOX` | Capa de transporte PPP genérica para establecer túneles L2 (L2TP y PPPoE) | |
| `AF_LLC` | Protocolo de control de enlace lógico (IEEE 802.2 LLC) | |
| `AF_IB` | Direccionamiento nativo de InfiniBand | |
| `AF_MPLS` | Conmutación de etiquetas multiprotocolo | |
| `AF_CAN` | Protocolo de bus de automoción Controller Area Network | |
| `AF_TIPC` | TIPC, protocolo de sockets de dominio de clúster (cluster domain sockets) | |
| `AF_BLUETOOTH` | Protocolo de sockets Bluetooth de bajo nivel | |
| `AF_ALG` | Interfaz con la API criptográfica del núcleo | |
| `AF_VSOCK` | Protocolo VSOCK (originalmente «VMWare VSockets») para la comunicación entre hipervisor e invitado | `vsock(7)` |
| `AF_KCM` | Interfaz KCM (multiplexor de conexiones del núcleo) | |
| `AF_XDP` | Interfaz XDP (express data path) | |

En `address_families(7)` se encuentran más detalles acerca de las familias de direcciones anteriores, así como información sobre otras familias de direcciones.

El socket tiene el tipo indicado por `type`, que especifica la semántica de la comunicación. Los tipos definidos actualmente son los siguientes:

`SOCK_STREAM`

: Proporciona flujos de bytes ordenados, fiables, bidireccionales y orientados a conexión. Puede admitirse un mecanismo de transmisión de datos fuera de banda.

`SOCK_DGRAM`

: Admite datagramas (mensajes sin conexión, no fiables y de longitud máxima fija).

`SOCK_SEQPACKET`

: Proporciona una vía de transmisión de datos ordenada, fiable, bidireccional y orientada a conexión para datagramas de longitud máxima fija; el consumidor debe leer un paquete completo con cada llamada al sistema de entrada.

`SOCK_RAW`

: Proporciona acceso directo a los protocolos de red (raw).

`SOCK_RDM`

: Proporciona una capa de datagramas fiable que no garantiza el orden.

`SOCK_PACKET`

: Obsoleto; no debe utilizarse en programas nuevos. Véase `packet(7)`.

Algunos tipos de socket pueden no estar implementados por todas las familias de protocolos.

Desde Linux 2.6.27, el argumento `type` tiene una segunda finalidad: además de especificar un tipo de socket, puede incluir, mediante una operación OR bit a bit, cualquiera de los valores siguientes para modificar el comportamiento de `socket()`:

`SOCK_NONBLOCK`

: Establece el indicador de estado del archivo `O_NONBLOCK` en la descripción de archivo abierto (véase `open(2)`) a la que hace referencia el nuevo descriptor de archivo. El uso de este indicador ahorra llamadas adicionales a `fcntl(2)` para obtener el mismo resultado.

`SOCK_CLOEXEC`

: Establece el indicador de cierre al ejecutar un nuevo programa (`FD_CLOEXEC`) en el nuevo descriptor de archivo. Véase la descripción del indicador `O_CLOEXEC` en `open(2)` para conocer las razones por las que puede resultar útil.

El argumento `protocol` especifica un protocolo concreto que se utilizará con el socket. Normalmente existe un único protocolo que admite un determinado tipo de socket dentro de una familia de protocolos dada, en cuyo caso `protocol` puede especificarse como 0. Sin embargo, pueden existir varios protocolos, en cuyo caso deberá especificarse de esta forma un protocolo concreto. El número de protocolo que se debe utilizar es específico del «dominio de comunicación» en el que tendrá lugar la comunicación; véase `protocols(5)`. Véase `getprotoent(3)` para saber cómo asociar cadenas con nombres de protocolos a números de protocolo.

Los sockets de tipo `SOCK_STREAM` son flujos de bytes bidireccionales simultáneos (full-duplex). No conservan los límites de los registros. Un socket de flujo debe estar en estado conectado antes de poder enviar o recibir datos a través de él. Se establece la conexión con otro socket mediante una llamada a `connect(2)`. Una vez conectado, pueden transferirse datos utilizando las llamadas `read(2)` y `write(2)` o alguna variante de las llamadas `send(2)` y `recv(2)`. Al finalizar la sesión puede realizarse una llamada a `close(2)`. También se pueden transmitir datos fuera de banda como se describe en `send(2)` y recibirlos como se describe en `recv(2)`.

Los protocolos de comunicaciones que implementan `SOCK_STREAM` garantizan que los datos no se pierdan ni se dupliquen. Si un fragmento de datos para el que el protocolo del otro extremo dispone de espacio de búfer no puede transmitirse satisfactoriamente en un tiempo razonable, la conexión se considera perdida. Cuando `SO_KEEPALIVE` está habilitado en el socket, el protocolo comprueba, de forma específica de ese protocolo, si el otro extremo sigue activo. Se genera una señal `SIGPIPE` si un proceso envía o recibe datos a través de un flujo roto; esto provoca la terminación de los procesos desprevenidos que no manejan la señal.

Los sockets `SOCK_SEQPACKET` emplean las mismas llamadas al sistema que los sockets `SOCK_STREAM`. La única diferencia es que las llamadas a `read(2)` devuelven únicamente la cantidad de datos solicitada y se descarta cualquier dato restante del paquete entrante. También se conservan todos los límites de mensajes de los datagramas entrantes.

Los sockets `SOCK_DGRAM` y `SOCK_RAW` permiten enviar datagramas a los destinatarios especificados en las llamadas a `sendto(2)`. Los datagramas suelen recibirse mediante `recvfrom(2)`, que devuelve el siguiente datagrama junto con la dirección de su remitente.

`SOCK_PACKET` es un tipo de socket obsoleto para recibir paquetes sin procesar directamente del controlador del dispositivo. Utilícese `packet(7)` en su lugar.

Una operación `F_SETOWN` de `fcntl(2)` puede utilizarse para especificar un proceso o grupo de procesos que recibirá una señal `SIGURG` cuando lleguen datos fuera de banda, o una señal `SIGPIPE` cuando una conexión `SOCK_STREAM` se interrumpa inesperadamente. Esta operación también puede utilizarse para establecer el proceso o grupo de procesos que recibe la E/S y la notificación asíncrona de los eventos de E/S mediante `SIGIO`. El uso de `F_SETOWN` equivale a una llamada a `ioctl(2)` con el argumento `FIOSETOWN` o `SIOCSPGRP`.

Cuando la red notifica una condición de error al módulo de protocolo (por ejemplo, mediante un mensaje ICMP para IP), se establece el indicador de error pendiente del socket. La siguiente operación sobre ese socket devolverá el código del error pendiente. Para algunos protocolos es posible habilitar una cola de errores por socket, a fin de obtener información detallada acerca del error; véase `IP_RECVERR` en `ip(7)`.

El funcionamiento de los sockets se controla mediante opciones de nivel de socket. Estas opciones se definen en `<sys/socket.h>`. Las funciones `setsockopt(2)` y `getsockopt(2)` se utilizan para establecer y obtener las opciones.

## Valor de retorno

En caso de éxito se devuelve un descriptor de archivo para el nuevo socket. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: Se deniega el permiso para crear un socket del tipo y/o protocolo especificado.

`EAFNOSUPPORT`

: La implementación no admite la familia de direcciones especificada.

`EINVAL`

: Protocolo desconocido o familia de protocolos no disponible.

`EINVAL`

: Indicadores no válidos en `type`.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite del sistema para el número total de archivos abiertos.

`ENOBUFS` o `ENOMEM`

: No hay memoria suficiente disponible. El socket no puede crearse hasta que se liberen suficientes recursos.

`EPROTONOSUPPORT`

: El tipo de protocolo o el protocolo especificado no se admite dentro de este dominio.

Los módulos de protocolo subyacentes pueden generar otros errores.

## Versiones

POSIX.1-2024 especifica `SOCK_CLOFORK`, pero Linux no lo admite.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001, 4.2BSD.

Generalmente es portable a y desde sistemas no BSD que admiten clones de la capa de sockets de BSD (incluidas las variantes de System V).

Las constantes simbólicas utilizadas en 4.x BSD para las familias de protocolos son `PF_UNIX`, `PF_INET`, etc., mientras que `AF_UNIX`, `AF_INET`, etc. se utilizan para las familias de direcciones. Sin embargo, ya la página de manual de BSD afirma que «la familia de protocolos suele ser la misma que la familia de direcciones», y los estándares posteriores utilizan `AF_*` en todos los casos.

`SOCK_NONBLOCK`, `SOCK_CLOEXEC`

: POSIX.1-2024.

## Ejemplos

En `getaddrinfo(3)` se muestra un ejemplo de uso de `socket()`.

## Véase también

`accept(2)`, `bind(2)`, `close(2)`, `connect(2)`, `fcntl(2)`, `getpeername(2)`, `getsockname(2)`, `getsockopt(2)`, `ioctl(2)`, `listen(2)`, `read(2)`, `recv(2)`, `select(2)`, `send(2)`, `shutdown(2)`, `socketpair(2)`, `write(2)`, `getprotoent(3)`, `address_families(7)`, `ip(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`

«An Introductory 4.3BSD Interprocess Communication Tutorial» y «BSD Interprocess Communication Tutorial», reimpresos en *UNIX Programmer's Supplementary Documents Volume 1*.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
