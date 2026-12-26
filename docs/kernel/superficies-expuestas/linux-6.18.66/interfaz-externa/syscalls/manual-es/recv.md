# recv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/recv.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-080.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/recv.2`; SHA-256 `84ce49863514a05a9ef076b50bb1f2fefb878c7757e4688c21b458a41ab9593f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`recv, recvfrom, recvmsg` - recibir un mensaje de un socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
ssize_t recv(size_t size;
                 int sockfd, void buf[size], size_t size,
                 int flags);
ssize_t recvfrom(size_t size;
                 int sockfd, void buf[restrict size], size_t size,
                 int flags,
                 struct sockaddr *_Nullable restrict src_addr,
                 socklen_t *_Nullable restrict addrlen);
ssize_t recvmsg(int sockfd, struct msghdr *msg, int flags);
```

## Descripción

Las llamadas `recv()`, `recvfrom()` y `recvmsg()` se utilizan para recibir mensajes de un socket. Pueden utilizarse para recibir datos tanto en sockets sin conexión como en sockets orientados a conexión. Esta página describe primero las características comunes de las tres llamadas al sistema y, después, las diferencias entre ellas.

La única diferencia entre `recv()` y `read(2)` es la presencia de `flags`. Con el argumento `flags` igual a cero, `recv()` es generalmente equivalente a `read(2)` (pero véase «Notas»). Además, la siguiente llamada

```
recv(sockfd, buf, size, flags);
```

equivale a

```
recvfrom(sockfd, buf, size, flags, NULL, NULL);
```

Las tres llamadas devuelven el tamaño del mensaje cuando finalizan correctamente. Si un mensaje es demasiado largo para caber en el búfer suministrado, los bytes sobrantes pueden descartarse dependiendo del tipo de socket del que se recibe el mensaje.

Si no hay mensajes disponibles en el socket, las llamadas de recepción esperan a que llegue un mensaje, salvo que el socket sea no bloqueante (véase `fcntl(2)`), en cuyo caso se devuelve -1 y se establece `errno` en `EAGAIN` o `EWOULDBLOCK`. Normalmente las llamadas de recepción devuelven los datos que haya disponibles, hasta la cantidad solicitada, en lugar de esperar a recibir toda la cantidad solicitada.

Una aplicación puede utilizar `select(2)`, `poll(2)` o `epoll(7)` para determinar cuándo llegan más datos a un socket.

### El argumento flags

El argumento `flags` se forma combinando mediante OR bit a bit uno o más de los siguientes valores:

`MSG_CMSG_CLOEXEC` (solo `recvmsg()`; desde Linux 2.6.23)

: Establece el indicador de cierre durante exec (close-on-exec) para el descriptor de archivo recibido a través de un descriptor de archivo del dominio UNIX mediante la operación `SCM_RIGHTS` (descrita en `unix(7)`). Este indicador es útil por los mismos motivos que el indicador `O_CLOEXEC` de `open(2)`.

`MSG_DONTWAIT` (desde Linux 2.2)

: Habilita la operación no bloqueante; si la operación hubiera de bloquearse, la llamada falla con `EAGAIN` o `EWOULDBLOCK`. Esto proporciona un comportamiento similar al de establecer el indicador `O_NONBLOCK` (mediante la operación `F_SETFL` de `fcntl(2)`), pero se diferencia en que `MSG_DONTWAIT` es una opción por llamada, mientras que `O_NONBLOCK` es un ajuste de la descripción de archivo abierto (véase `open(2)`), que afectará a todos los hilos del proceso invocante, así como a otros procesos que posean descriptores de archivo referidos a esa misma descripción de archivo abierto.

`MSG_ERRQUEUE` (desde Linux 2.2)

: Este indicador especifica que se deben recibir los errores encolados de la cola de errores del socket. El error se transmite en un mensaje auxiliar cuyo tipo depende del protocolo (para IPv4, `IP_RECVERR`). El usuario debe suministrar un búfer de tamaño suficiente. Véanse `cmsg(3)` e `ip(7)` para más información. La carga útil del paquete original que causó el error se transmite como datos normales a través de `msg_iovec`. La dirección de destino original del datagrama que causó el error se suministra mediante `msg_name`.

: El error se suministra en una estructura `sock_extended_err`:

```
#define SO_EE_ORIGIN_NONE    0
#define SO_EE_ORIGIN_LOCAL   1
#define SO_EE_ORIGIN_ICMP    2
#define SO_EE_ORIGIN_ICMP6   3
struct sock_extended_err
{

    uint32_t ee_errno;   /* Error number */

    uint8_t  ee_origin;  /* Where the error originated */

    uint8_t  ee_type;    /* Type */

    uint8_t  ee_code;    /* Code */

    uint8_t  ee_pad;     /* Padding */

    uint32_t ee_info;    /* Additional information */

    uint32_t ee_data;    /* Other data */

    /* More data may follow */
};
struct sockaddr *SO_EE_OFFENDER(struct sock_extended_err *);
    
```

: `ee_errno` contiene el número `errno` del error encolado. `ee_origin` es el código de origen que indica de dónde procede el error. Los demás campos son específicos del protocolo. Dado un puntero al mensaje auxiliar, la macro `SO_EE_OFFENDER` devuelve un puntero a la dirección del objeto de red en el que se originó el error. Si no se conoce esta dirección, el miembro `sa_family` de `sockaddr` contiene `AF_UNSPEC` y los demás campos de `sockaddr` están indefinidos. La carga útil del paquete que causó el error se transmite como datos normales.

: Para los errores locales, no se transmite ninguna dirección (esto puede comprobarse con el miembro `cmsg_len` de `cmsghdr`). En la recepción de errores se establece el indicador `MSG_ERRQUEUE` en la estructura `msghdr`. Tras la entrega de un error, el error pendiente del socket se regenera a partir del siguiente error encolado y se entregará en la siguiente operación del socket.

`MSG_OOB`

: Este indicador solicita la recepción de datos fuera de banda que no se recibirían en el flujo normal de datos. Algunos protocolos colocan los datos urgentes al principio de la cola normal de datos, por lo que este indicador no puede utilizarse con dichos protocolos.

`MSG_PEEK`

: Este indicador hace que la operación de recepción devuelva datos del principio de la cola de recepción sin eliminarlos de la cola. Por tanto, una llamada de recepción posterior devolverá los mismos datos.

`MSG_TRUNC` (desde Linux 2.2)

: Para sockets crudos (`AF_PACKET`), de datagramas de Internet (desde Linux 2.4.27/2.6.8), netlink (desde Linux 2.6.22) y de datagramas UNIX, así como de paquetes secuenciados (desde Linux 3.4): devuelve el tamaño real del paquete o datagrama, incluso cuando sea mayor que el búfer pasado.

: Para su uso con sockets de flujo de Internet, véase `tcp(7)`.

`MSG_WAITALL` (desde Linux 2.2)

: Este indicador solicita que la operación se bloquee hasta que se satisfaga la solicitud completa. Sin embargo, la llamada puede devolver menos datos de los solicitados si se captura una señal, se produce un error o una desconexión, o los siguientes datos que se van a recibir son de un tipo distinto al de los datos devueltos. Este indicador no tiene efecto en los sockets de datagramas.

### `recvfrom()`

`recvfrom()` deposita el mensaje recibido en el búfer `buf`. El invocante debe especificar el tamaño del búfer en `size`.

Si `src_addr` no es NULL y el protocolo subyacente proporciona la dirección de origen del mensaje, esa dirección de origen se deposita en el búfer al que apunta `src_addr`. En este caso, `addrlen` es un argumento de entrada y salida (value-result). Antes de la llamada, debe inicializarse con el tamaño del búfer asociado a `src_addr`. Al retornar, `addrlen` se actualiza para contener el tamaño real de la dirección de origen. La dirección devuelta se trunca si el búfer suministrado es demasiado pequeño; en ese caso, `addrlen` devolverá un valor mayor que el suministrado a la llamada.

Si al invocante no le interesa la dirección de origen, `src_addr` y `addrlen` deben especificarse como NULL.

### `recv()`

Normalmente la llamada `recv()` se utiliza únicamente en un socket conectado (véase `connect(2)`). Es equivalente a la llamada:

```
recvfrom(fd, buf, size, flags, NULL, NULL);
```

### `recvmsg()`

La llamada `recvmsg()` utiliza una estructura `msghdr` para minimizar el número de argumentos suministrados directamente. Esta estructura se define del siguiente modo en `<sys/socket.h>`:

```
struct msghdr {

    void         *msg_name;       /* Optional address */

    socklen_t     msg_namelen;    /* Size of address */

    struct iovec *msg_iov;        /* Scatter/gather array */

    size_t        msg_iovlen;     /* # elements in msg_iov */

    void         *msg_control;    /* Ancillary data, see below */

    size_t        msg_controllen; /* Ancillary data buffer size */

    int           msg_flags;      /* Flags on received message */
};
```

El campo `msg_name` apunta a un búfer reservado por el invocante, que se utiliza para devolver la dirección de origen si el socket no está conectado. El invocante debe establecer `msg_namelen` al tamaño de este búfer antes de la llamada; al retornar de una llamada exitosa, `msg_namelen` contendrá el tamaño de la dirección devuelta. Si la aplicación no necesita conocer la dirección de origen, `msg_name` puede especificarse como NULL.

Los campos `msg_iov` y `msg_iovlen` describen las ubicaciones de dispersión y agrupación (scatter-gather), como se explica en `readv(2)`.

El campo `msg_control`, cuyo tamaño es `msg_controllen`, apunta a un búfer para otros mensajes relativos al control del protocolo o diversos datos auxiliares. Cuando se llama a `recvmsg()`, `msg_controllen` debe contener el tamaño del búfer disponible en `msg_control`; al retornar de una llamada exitosa, contendrá el tamaño de la secuencia de mensajes de control.

Los mensajes tienen la siguiente forma:

```
struct cmsghdr {

    size_t cmsg_len;    /* Data byte count, including header

                           (type is socklen_t in POSIX) */

    int    cmsg_level;  /* Originating protocol */

    int    cmsg_type;   /* Protocol-specific type */
/* followed by

    unsigned char cmsg_data[]; */
};
```

Solo debe accederse a los datos auxiliares mediante las macros definidas en `cmsg(3)`.

Por ejemplo, Linux utiliza este mecanismo de datos auxiliares para transmitir errores extendidos, opciones IP o descriptores de archivo a través de sockets del dominio UNIX. Para más información sobre el uso de datos auxiliares en distintos dominios de sockets, véanse `unix(7)` e `ip(7)`.

El campo `msg_flags` de la estructura `msghdr` se establece al retornar de `recvmsg()`. Puede contener varios indicadores:

`MSG_EOR`

: Indica el fin de registro; los datos devueltos completaron un registro (se utiliza generalmente con sockets de tipo `SOCK_SEQPACKET`).

`MSG_TRUNC`

: Indica que se descartó la parte final de un datagrama porque este era mayor que el búfer suministrado.

`MSG_CTRUNC`

: Indica que se descartaron algunos datos de control debido a la falta de espacio en el búfer para datos auxiliares.

`MSG_OOB`

: Se devuelve para indicar que se recibieron datos urgentes o fuera de banda.

`MSG_ERRQUEUE`

: Indica que no se recibieron datos, sino un error extendido de la cola de errores del socket.

`MSG_CMSG_CLOEXEC` (desde Linux 2.6.23)

: Indica que `MSG_CMSG_CLOEXEC` se especificó en el argumento `flags` de `recvmsg()`.

## Valor de retorno

Estas llamadas devuelven el número de bytes recibidos, o -1 si se produjo un error. En caso de error, se establece `errno` para indicar el error.

Cuando el otro extremo de un socket de flujo ha realizado un cierre ordenado, el valor de retorno será 0 (el retorno convencional de «fin de archivo»).

Los sockets de datagramas de diversos dominios (p. ej., los dominios UNIX e Internet) permiten datagramas de tamaño cero. Cuando se recibe uno de estos datagramas, el valor de retorno es 0.

También puede devolverse el valor 0 si se solicitaron cero bytes de un socket de flujo.

## Errores

Estos son algunos de los errores estándar que genera la capa de sockets. Los módulos de protocolo subyacentes pueden generar y devolver errores adicionales; véanse sus páginas de manual.

`EAGAIN` o `EWOULDBLOCK`

: El socket está marcado como no bloqueante y la operación de recepción habría de bloquearse, o se había establecido un tiempo de espera de recepción y este expiró antes de recibirse datos. POSIX.1 permite que se devuelva cualquiera de los dos errores en este caso y no exige que estas constantes tengan el mismo valor, por lo que una aplicación portable debe comprobar ambas posibilidades.

`EBADF`

: El argumento `sockfd` es un descriptor de archivo no válido.

`ECONNREFUSED`

: Un equipo remoto rechazó la conexión de red (normalmente porque no está ejecutando el servicio solicitado).

`EFAULT`

: El puntero o los punteros del búfer de recepción apuntan fuera del espacio de direcciones del proceso.

`EINTR`

: La recepción fue interrumpida por la entrega de una señal antes de que hubiera datos disponibles; véase `signal(7)`.

`EINVAL`

: Se ha pasado un argumento no válido.

`ENOMEM`

: No ha sido posible reservar memoria para `recvmsg()`.

`ENOTCONN`

: El socket está asociado a un protocolo orientado a conexión y no se ha conectado (véanse `connect(2)` y `accept(2)`).

`ENOTSOCK`

: El descriptor de archivo `sockfd` no hace referencia a un socket.

## Versiones

Según POSIX.1, el campo `msg_controllen` de la estructura `msghdr` debería ser de tipo `socklen_t` y el campo `msg_iovlen` debería ser de tipo `int`, pero actualmente glibc define ambos como `size_t`.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001, 4.2BSD.

POSIX.1 solo describe los indicadores `MSG_OOB`, `MSG_PEEK` y `MSG_WAITALL`.

## Notas

Si hay un datagrama de tamaño cero pendiente, `read(2)` y `recv()` con el argumento `flags` igual a cero presentan un comportamiento distinto. En esta circunstancia, `read(2)` no tiene efecto (el datagrama sigue pendiente), mientras que `recv()` consume el datagrama pendiente.

Véase `recvmmsg(2)` para obtener información sobre una llamada al sistema específica de Linux que puede utilizarse para recibir varios datagramas en una sola llamada.

## Ejemplos

En `getaddrinfo(3)` se muestra un ejemplo del uso de `recvfrom()`.

## Véase también

`fcntl(2)`, `getsockopt(2)`, `read(2)`, `recvmmsg(2)`, `select(2)`, `shutdown(2)`, `socket(2)`, `cmsg(3)`, `sockatmark(3)`, `ip(7)`, `ipv6(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
