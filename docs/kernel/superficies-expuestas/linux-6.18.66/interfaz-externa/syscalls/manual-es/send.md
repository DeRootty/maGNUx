# send(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/send.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/send.2`; SHA-256 `e94809fae5e60c5cf288b232ab3f76c64b1beb920b5fd55d444ea74e270ec508`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`send, sendto, sendmsg` - enviar un mensaje a socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
ssize_t send(size_t size;
               int sockfd, const void buf[size], size_t size, int flags);
ssize_t sendto(size_t size;
               int sockfd, const void buf[size], size_t size, int flags,
               const struct sockaddr *dest_addr, socklen_t addrlen);
ssize_t sendmsg(int sockfd, const struct msghdr *msg, int flags);
```

## Descripción

El sistema llama a `send()`, `sendto()` y `sendmsg()` se utilizan para transmitir un mensaje a otro socket.

La llamada `send()` sólo se puede utilizar cuando la socket está en un estado `connected` (para que el destinatario indicado sea conocido). La única diferencia entre `send()` y `write(2)` es la presencia de `flags`. Con un argumento cero `flags`, `send()` es equivalente a `write(2)`. También, la siguiente llamada

```
send(sockfd, buf, size, flags);
```

equivale a

```
sendto(sockfd, buf, size, flags, NULL, 0);
```

El argumento `sockfd` es el descriptor de ficheros del envío socket.

Si `sendto()` se utiliza en un modo de conexión (`SOCK_STREAM`, `SOCK_SEQPACKET`) socket, los argumentos `dest_addr` y `addrlen` son ignorados (y el error `EISCONN` puede ser devuelto cuando no `NULL` y 0), y el error `ENOTCONN` es devuelto cuando el socket no estaba conectado, de lo contrario, la dirección del objetivo es dada por `dest_addr` con `addrlen` especificando su tamaño. Para `sendmsg()`, la dirección del objetivo es dada por `msg.msg_name`, con `msg.msg_namelen` especificando su tamaño.

Para `send()` y `sendto()`, el mensaje se encuentra en `buf` y tiene tamaño `size`. Para `sendmsg()`, el mensaje se señala por los elementos de la matriz `msg.msg_iov`. La llamada `sendmsg()` también permite el envío de datos auxiliares (también conocido como información de control).

Si el mensaje es demasiado largo para pasar atópicamente a través del protocolo subyacente, el error `EMSGSIZE` es devuelto, y el mensaje no se transmite.

No hay indicación de que no se haya entregado es implícita en un `send()`. Los errores detectados localmente se indican por un valor de retorno de -1.

Cuando el mensaje no cabe en el buffer de envío de la socket, `send()` normalmente bloquea, a menos que la socket se haya colocado en modo I/O de bloqueo. En modo de no bloqueo fallaría con el error `EAGAIN` o `EWOULDBLOCK` en este caso. La llamada `select(2)` puede ser utilizada para determinar cuándo es posible enviar más datos.

### El argumento de los indicadores

El argumento `flags` es el bitwise OR de cero o más de las siguientes indicadores.

`MSG_CONFIRM` (desde Linux 2.3.15)

: Diga la capa de enlace que el progreso hacia delante ocurrió: usted consiguió una respuesta exitosa del otro lado. Si la capa de enlace no consigue esto, se reprobe regularmente al vecino (por ejemplo, a través de unicast `ARP`). Válido sólo en `SOCK_DGRAM` y `SOCK_RAW` sockets y actualmente implementado sólo para IPv4 y IPv6. Ver `arp(7)` para detalles.

`MSG_DONTROUTE`

: No utilice una puerta de entrada para enviar el paquete, enviar a los anfitriones sólo en redes conectadas directamente. Esto se utiliza generalmente sólo por programas de diagnóstico o de enrutamiento. Esto se define sólo para las familias de protocolo que ruta; paquete sockets no.

`MSG_DONTWAIT` (desde Linux 2.2)

: Habilita la operación no bloqueante; si la operación fuese a bloquearse, se devuelve `EAGAIN` o `EWOULDBLOCK`. Su comportamiento es parecido a establecer `O_NONBLOCK` (mediante la operación `F_SETFL` de `fcntl(2)`), pero `MSG_DONTWAIT` es una opción por llamada, mientras que `O_NONBLOCK` es un ajuste de la descripción de archivo abierto (véase `open(2))) que afecta a todos los hilos del proceso invocante y también a otros procesos que tengan descriptores referidos a esa misma descripción de archivo abierto.

`MSG_EOR` (desde Linux 2.2)

: Termina un registro (cuando se admite esta noción, como sockets de tipo `SOCK_SEQPACKET`).

`MSG_MORE` (desde Linux 2.4.4)

: El callador tiene más datos para enviar. Esta indicador se utiliza con `TCP` sockets para obtener el mismo efecto que la opción `TCP_CORK` socket (ver `tcp(7)`), con la diferencia de que esta indicador puede ser establecida en una base de reserva.

: Desde Linux 2.6, esta indicador también es compatible con `UDP` sockets, e informa al kernel para empaquetar todos los datos enviados en llamadas con esta indicador establecida en un único datagram que se transmite sólo cuando se realiza una llamada que no especifica esta indicador. (Ver también la opción `UDP_CORK` socket descrita en `udp(7)`.)

`MSG_NOSIGNAL` (desde Linux 2.2)

: No genere una señal `SIGPIPE` si el par en un socket orientado a la corriente ha cerrado la conexión. El error `EPIPE` sigue siendo devuelto. Esto proporciona un comportamiento similar al usar `sigaction(2)` para ignorar `SIGPIPE`, pero, mientras que `MSG_NOSIGNAL` es una característica de llamada per-call, ignorando `SIGPIPE` establece un atributo de proceso que afecta a todos los hilos en el proceso.

`MSG_OOB`

: Envía datos `out-of-band` a sockets que soportan esta noción (por ejemplo, de tipo `SOCK_STREAM`); el protocolo subyacente también debe apoyar los datos `out-of-band`.

`MSG_FASTOPEN` (desde Linux 3.7)

: Attempts `TCP` Fast Open (`RFC7413`) y envía datos en la `SYN` como una combinación de `connect(2)` y `write(2)`, realizando una operación implícita `connect(2)`. Se bloquea hasta que los datos se amortiguan y el apretón de manos se ha completado. Para un no bloqueo socket, devuelve el número de bytes buffered y enviado en el paquete `SYN`. Si la cookie no está disponible localmente, devuelve `EINPROGRESS` y envía una `SYN` con una solicitud de cookies rápidas de Open automáticamente. El callador necesita volver a escribir los datos cuando se conecta el socket. En errores, establece el mismo `errno` como `connect(2)` si el apretón de manos falla. Esta indicador requiere habilitar `TCP` Fast Open cliente soporte en sysctl `net.ipv4.tcp_fastopen`.

: Consulte `TCP_FASTOPEN_CONNECT` socket opción en `tcp(7)` para un enfoque alternativo.

### `sendmsg()`

La definición de la estructura `msghdr` empleada por `sendmsg()` es la siguiente:

```
struct msghdr {

    void         *msg_name;       /* Optional address */

    socklen_t     msg_namelen;    /* Size of address */

    struct iovec *msg_iov;        /* Scatter/gather array */

    size_t        msg_iovlen;     /* # elements in msg_iov */

    void         *msg_control;    /* Ancillary data, see below */

    size_t        msg_controllen; /* Ancillary data buffer size */

    int           msg_flags;      /* Flags (unused) */
};
```

El campo `msg_name` se utiliza en un socket sin conexión para especificar la dirección de destino para un datagram. Se apunta a un buffer que contiene la dirección; el campo `msg_namelen` debe ser fijado al tamaño de la dirección. Para un socket conectado, estos campos deben ser especificados como `NULL` y 0, respectivamente.

Los campos `msg_iov` y `msg_iovlen` especifican los lugares de distribución de la recolección, como `writev(2)`.

Puede enviar información de control (datos auxiliares) utilizando los miembros `msg_control` y `msg_controllen`. El tamaño máximo de la amortiguación de control que el núcleo puede procesar es limitado por socket por el valor en `/proc/sys/net/core/optmem_max`; véase `socket(7)`. Para más información sobre el uso de datos auxiliares en varios dominios socket, consulte `unix(7)` y `ip(7)`.

El campo `msg_flags` es ignorado.

## Valor de retorno

En caso de éxito, estas llamadas devuelven el número de bytes enviados. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Estos son algunos errores estándar generados por la capa socket. Pueden generarse errores adicionales y devolverse de los módulos de protocolo subyacentes; vea sus respectivas páginas manuales.

`EACCES`

: (Para `UNIX` dominio sockets, que se identifican por nombre de ruta) Se niega el permiso de escritura en el archivo socket destino, o el permiso de búsqueda se niega para uno de los directorios el prefijo de ruta. (Ver `path_resolution(7)`.)

: (Para `UDP` sockets) Se intentó enviar a una dirección de red/broadcast como si fuera una dirección unicast.

`EAGAIN` o `EWOULDBLOCK`

: El socket es marcado sin bloqueo y la operación solicitada bloquearía. `POSIX.1`-2001 permite que se devuelva el error para este caso, y no requiere que estas constantes tengan el mismo valor, por lo que una aplicación portátil debe comprobar para ambas posibilidades.

`EAGAIN`

: (Datos de dominio de Internet sockets) El socket a que se refiere `sockfd` no había sido previamente atado a una dirección y, al intentar atarla a un puerto efímero, se determinó que todos los números de puerto en la gama de puertos efímeros están actualmente en uso. Ver la discusión de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.

`EALREADY`

: Otro Abierto rápido está en progreso.

`EBADF`

: `sockfd` no es un descriptor de archivos abierto válido.

`ECONNRESET`

: Reinicio de conexión por par.

`EDESTADDRREQ`

: El socket no es movimiento de conexión, y no se establece ninguna dirección de pares.

`EFAULT`

: Se especificó una dirección de espacio de usuario inválida para un argumento.

`EINTR`

: Se produjo una señal antes de que se transmitieran los datos; véase `signal(7)`.

`EINVAL`

: Un argumento inválido.

`EISCONN`

: El movimiento de conexión socket ya estaba conectado pero se especificó un destinatario. (Ahora bien, este error se devuelve, o se ignora la especificación del destinatario).

`EMSGSIZE`

: El tipo socket requiere que el mensaje sea enviado atómico, y el tamaño del mensaje que se enviará lo hizo imposible.

`ENOBUFS`

: La cola de salida para una interfaz de red estaba llena. Esto generalmente indica que la interfaz ha dejado de enviar, pero puede ser causada por la congestión transitoria. (Normalmente, esto no ocurre en Linux. Los paquetes se desploman silenciosamente cuando una cola de dispositivo se desborda.)

`ENOMEM`

: No hay memoria disponible.

`ENOTCONN`

: El socket no está conectado, y no se ha dado ningún objetivo.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

`EOPNOTSUPP`

: Un poco en el argumento `flags` es inapropiado para el tipo socket.

`EPIPE`

: El extremo local se ha cerrado en una conexión orientada socket. En este caso, el proceso también recibirá un `SIGPIPE` a menos que se establezca `MSG_NOSIGNAL`.

## Versiones

Según `POSIX.1`-2001, el campo `msg_controllen` de la estructura `msghdr` debería ser de tipo `socklen_t` y el campo `msg_iovlen` de tipo `int`, pero actualmente glibc define ambos como `size_t`.

## Estándares

`POSIX.1`-2024.

`MSG_CONFIRM` es una extensión Linux.

## Historia

4.4BSD, SVr4, `POSIX.1`-2001. (primero aparecido en 4.2BSD).

`POSIX.1`-2001 describe solamente los indicadores `MSG_OOB` y `MSG_EOR`. `POSIX.1`-2008 añade una especificación de `MSG_NOSIGNAL`.

## Notas

Consulte `sendmmsg(2)` para obtener información sobre una llamada de sistema específica de Linux que puede ser utilizada para transmitir múltiples datagramas en una sola llamada.

## Fallos

Linux puede devolver `EPIPE` en lugar de `ENOTCONN`.

## Ejemplos

Un ejemplo del uso de `sendto()` se muestra en `getaddrinfo(3)`.

## Véase también

`fcntl(2)`, `getsockopt(2)`, `recv(2)`, `select(2)`, `sendfile(2)`, `sendmmsg(2)`, `shutdown(2)`, `socket(2)`, `write(2)`, `cmsg(3)`, `ip(7)`, `ipv6(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`
