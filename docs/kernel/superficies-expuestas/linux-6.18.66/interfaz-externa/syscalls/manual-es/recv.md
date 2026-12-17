# recv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/recv.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/recv.2`; SHA-256 `84ce49863514a05a9ef076b50bb1f2fefb878c7757e4688c21b458a41ab9593f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`recv, recvfrom, recvmsg` - recibir un mensaje de socket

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

Las llamadas `recv()`, `recvfrom()` y `recvmsg()` sirven para recibir mensajes de un socket. Pueden recibir datos en sockets tanto no orientados a conexión como orientados a conexión. Esta página describe primero las características comunes de las tres llamadas al sistema y después las diferencias entre ellas.

La única diferencia entre `recv()` y `read(2)` es la presencia de `flags`. Con `flags` igual a cero, `recv()` suele ser equivalente a `read(2)` (pero véase NOTAS). Además, la llamada siguiente

```
recv(sockfd, buf, size, flags);
```

equivale a

```
recvfrom(sockfd, buf, size, flags, NULL, NULL);
```

Las tres llamadas devuelven el tamaño del mensaje al final de su éxito. Si un mensaje es demasiado largo para adaptarse al búfer suministrado, los bytes de exceso pueden ser descartados dependiendo del tipo de socket el mensaje es recibido.

Si no hay mensajes disponibles en la socket, las llamadas de recepción esperan un mensaje para llegar, a menos que la socket no sea bloqueada (ver `fcntl(2)`), en cuyo caso se devuelve el valor -1 y `errno` se establece a `EAGAIN` o `EWOULDBLOCK`. Las llamadas de recepción normalmente devuelven los datos disponibles, hasta la cantidad solicitada, en lugar de esperar la recepción del importe total solicitado.

Una solicitud puede utilizar `select(2)`, `poll(2)`, o `epoll(7)` para determinar cuándo más datos llegan a socket.

### El argumento de los indicadores

El argumento `flags` se forma mediante ORing uno o más de los siguientes valores:

`MSG_CMSG_CLOEXEC` (`recvmsg()` solamente; desde Linux 2.6.23)

: Establece el indicador de acceso directo para el descriptor de archivos recibido a través de un descriptor de archivos de dominio `UNIX` utilizando la operación `SCM_RIGHTS` (descrita en `unix(7)`). Esta indicador es útil por las mismas razones que el indicador `O_CLOEXEC` de `open(2)`.

`MSG_DONTWAIT` (desde Linux 2.2)

: Habilita la operación no bloqueante; si la operación fuese a bloquearse, la llamada falla con `EAGAIN` o `EWOULDBLOCK`. Su comportamiento es parecido a establecer `O_NONBLOCK` (mediante la operación `F_SETFL` de `fcntl(2)`), pero `MSG_DONTWAIT` es una opción por llamada, mientras que `O_NONBLOCK` es un ajuste de la descripción de archivo abierto (véase `open(2))) que afecta a todos los hilos del proceso invocante y también a otros procesos que tengan descriptores referidos a esa misma descripción de archivo abierto.

`MSG_ERRQUEUE` (desde Linux 2.2)

: Esta indicador especifica que los errores provocados deben ser recibidos de los socket error cola. El error se transmite en un mensaje auxiliar con un tipo dependiente del protocolo (para IPv4) `IP_RECVERR`). El usuario debe suministrar un búfer de tamaño suficiente. `cmsg(3)` y `ip(7)` para más información. La carga útil del paquete original que causó el error se transmite como datos normales a través de `msg_iovec`. La dirección de destino original del datagrama que causó el error se suministra a través de `msg_name`.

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

: `ee_errno` contiene el `errno` número del error provocado. `ee_origin` es el código de origen de donde se originó el error. Los otros campos son protocolo específico. `SO_EE_OFFENDER` devuelve un puntero a la dirección del objeto de red donde el error se originó desde un puntero dado al mensaje auxiliar. Si esta dirección no se conoce, el `sa_family` miembro del `sockaddr` contiene `AF_UNSPEC` y los demás campos de `sockaddr` son indefinidos. La carga útil del paquete que causó el error se transmite como datos normales.

: Para errores locales, no se transmite dirección (puede ser revisada con el `cmsg_len` miembro de `cmsghdr`). Para recibir errores, el indicador `MSG_ERRQUEUE` se establece en el `msghdr`. Después de que se haya aprobado un error, el error pendiente socket se regenera en función del siguiente error solicitado y se pasará en la siguiente operación socket.

`MSG_OOB`

: Esta indicador solicita la recepción de datos fuera de banda que no se recibirían en la corriente de datos normal. Algunos protocolos colocan datos acelerados en la cabeza de la cola de datos normal, y por lo tanto esta indicador no puede ser utilizada con tales protocolos.

`MSG_PEEK`

: Esta indicador hace que la operación de recepción devuelva los datos desde el comienzo de la cola de recepción sin eliminar esos datos de la cola. Por lo tanto, una llamada de recepción posterior devolverá los mismos datos.

`MSG_TRUNC` (desde Linux 2.2)

: Para crudo (`AF_PACKET`), datagram de Internet (desde Linux 2.4.27/2.6.8), netlink (desde Linux 2.6.22), y `UNIX` datagram, así como secuenciado-packet (desde Linux 3.4) sockets: devolver el tamaño real del paquete o datagram, incluso cuando era más largo que el buffer pasado.

: Para usar con el flujo de Internet sockets, vea `tcp(7)`.

`MSG_WAITALL` (desde Linux 2.2)

: Esta indicador solicita que el bloque de operación hasta que la solicitud completa esté satisfecha. Sin embargo, la llamada puede devolver menos datos de lo solicitado si se detecta una señal, se produce un error o desconexión, o los próximos datos que se reciban son de un tipo diferente al devuelto. Esta indicador no tiene ningún efecto para datagram sockets.

### `recvfrom()`

`recvfrom()` coloca el mensaje recibido en el buffer `buf`. El callador debe especificar el tamaño del búfer en `size`.

Si `src_addr` no es `NULL`, y el protocolo subyacente proporciona la dirección de origen del mensaje, esa dirección de origen se coloca en el búfer apuntado por `src_addr`. En este caso, `addrlen` es un argumento de referencia de valor. Antes de la llamada, debe ser inicializado al tamaño del búfer asociado con `src_addr`. A su regreso, `addrlen` se actualiza para contener el tamaño real de la dirección de la fuente . en este caso, `addrlen` devolverá un valor mayor que el que se proporcionó a la llamada.

Si el callador no está interesado en la dirección de origen, `src_addr` y `addrlen` debe ser especificado como `NULL`.

### `recv()`

La llamada `recv()` se utiliza normalmente sólo en un `connected` socket (ver `connect(2)`). Es equivalente a la llamada:

```
recvfrom(fd, buf, size, flags, NULL, NULL);
```

### `recvmsg()`

La llamada `recvmsg()` utiliza una estructura `msghdr` para minimizar el número de argumentos directamente suministrados. Esta estructura se define como sigue en `<sys/socket.h>`:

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

El campo `msg_name` apunta a un búfer con todas las llamadas que se utiliza para devolver la dirección de origen si el socket no está conectado. El callador debe establecer `msg_namelen` al tamaño de este búfer antes de esta llamada; al regresar de una llamada exitosa, `msg_namelen` contendrá el tamaño de la dirección devuelta. Si la aplicación no necesita saber la dirección de origen, `msg_name` puede ser especificado como `NULL`.

Los campos `msg_iov` y `msg_iovlen` describen los lugares de distribución de la recolección, como se discutió en `readv(2)`.

El campo `msg_control`, que tiene tamaño `msg_controllen`, apunta a un buffer para otros mensajes relacionados con el control de protocolo o datos auxiliares diversos. Cuando `recvmsg()` se llama, `msg_controllen` debe contener el tamaño del buffer disponible en `msg_control`; al regreso de una llamada exitosa que contendrá el tamaño de la secuencia de mensajes de control.

Los mensajes son de la forma:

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

Los datos auxiliares deben ser accedidos sólo por las macros definidas en `cmsg(3)`.

Como ejemplo, Linux utiliza este mecanismo de datos auxiliares para pasar errores extendidos, opciones IP o descriptores de archivos sobre `UNIX` dominio sockets. Para más información sobre el uso de datos auxiliares en varios dominios socket, consulte `unix(7)` y `ip(7)`.

El campo `msg_flags` en el `msghdr` se establece a la vuelta de `recvmsg()`. Puede contener varias indicadores:

`MSG_EOR`

: indica el final de la grabación; los datos devueltos completaron un registro (generalmente, utilizado con sockets de tipo `SOCK_SEQPACKET`).

`MSG_TRUNC`

: indica que la parte de seguimiento de un datagrama fue descartada porque el datagrama era más grande que el búfer suministrado.

`MSG_CTRUNC`

: indica que algunos datos de control fueron descartados debido a la falta de espacio en el búfer para datos auxiliares.

`MSG_OOB`

: se devuelve para indicar que se recibieron datos acelerados o extraescolares.

`MSG_ERRQUEUE`

: indica que no se recibieron datos, pero un error extendido de la cola de error socket.

`MSG_CMSG_CLOEXEC` (desde Linux 2.6.23)

: indica que `MSG_CMSG_CLOEXEC` fue especificado en el argumento `flags` de `recvmsg()`.

## Valor de retorno

Estas llamadas devuelven el número de bytes recibidos, o -1 si se produjo un error. En caso de error, `errno` se establece para indicar el error.

Cuando un flujo socket par ha realizado una apagada ordenada, el valor de retorno será 0 (el retorno tradicional "fin-of-file").

Datagram sockets en varios dominios (por ejemplo, los dominios `UNIX` e Internet) permiten datagramas de tamaño cero. Cuando se recibe tal datagrama, el valor de retorno es 0.

El valor 0 también puede ser devuelto si el número solicitado de bytes para recibir de un flujo socket fue 0.

## Errores

Estos son algunos errores estándar generados por la capa socket. Pueden generarse errores adicionales y devolverse de los módulos de protocolo subyacentes; vea sus páginas manuales.

`EAGAIN` o `EWOULDBLOCK`

: El socket es marcado sin bloqueo y la operación de recepción bloquea, o se ha fijado un tiempo de recepción y el tiempo de salida expirado antes de que se recibieron los datos. `POSIX.1` permite que el error sea devuelto para este caso, y no requiere que estas constantes tengan el mismo valor, por lo que una aplicación portátil debe comprobar para ambas posibilidades.

`EBADF`

: El argumento `sockfd` es un descriptor de archivos inválido.

`ECONNREFUSED`

: Un host remoto se negó a permitir la conexión de red (típicamente porque no está ejecutando el servicio solicitado).

`EFAULT`

: El puntero(s) de buffer receptor apunta fuera del espacio de dirección del proceso.

`EINTR`

: El recibo fue interrumpido por la entrega de una señal antes de que se dispusiera de datos; véase `signal(7)`.

`EINVAL`

: Un argumento inválido.

`ENOMEM`

: No podía asignar la memoria para `recvmsg()`.

`ENOTCONN`

: El socket está asociado con un protocolo orientado a la conexión y no ha sido conectado (ver `connect(2)` y `accept(2)`).

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

## Versiones

Según `POSIX.1`, el campo `msg_controllen` de la estructura `msghdr` debería ser de tipo `socklen_t` y el campo `msg_iovlen` de tipo `int`, pero actualmente glibc define ambos como `size_t`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.2BSD.

`POSIX.1` describe solamente los indicadores `MSG_OOB`, `MSG_PEEK` y `MSG_WAITALL`.

## Notas

Si un datagram de tamaño cero está pendiente, `read(2)` y `recv()` con un argumento `flags` de cero proporcionan un comportamiento diferente. En esta circunstancia, `read(2)` no tiene ningún efecto (el datagrama permanece pendiente), mientras que `recv()` consume el datagram pendiente.

Consulte `recvmmsg(2)` para obtener información sobre una llamada de sistema específica de Linux que puede ser utilizada para recibir múltiples datagramas en una sola llamada.

## Ejemplos

Un ejemplo del uso de `recvfrom()` se muestra en `getaddrinfo(3)`.

## Véase también

`fcntl(2)`, `getsockopt(2)`, `read(2)`, `recvmmsg(2)`, `select(2)`, `shutdown(2)`, `socket(2)`, `cmsg(3)`, `sockatmark(3)`, `ip(7)`, `ipv6(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`
