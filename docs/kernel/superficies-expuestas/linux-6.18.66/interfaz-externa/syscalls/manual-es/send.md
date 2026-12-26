# send(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/send.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-088](auditoria-semantica/cotejo-directo-088.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/send.2`; SHA-256 `e94809fae5e60c5cf288b232ab3f76c64b1beb920b5fd55d444ea74e270ec508`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`send`, `sendto`, `sendmsg` — enviar un mensaje a través de un socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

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

Las llamadas al sistema `send()`, `sendto()` y `sendmsg()` se utilizan para transmitir un mensaje a otro socket.

La llamada `send()` solo puede utilizarse cuando el socket se encuentra en estado *conectado* (de modo que se conoce el destinatario previsto). La única diferencia entre `send()` y `write(2)` es la presencia del argumento `flags`. Con un valor de cero para `flags`, `send()` es equivalente a `write(2)`. Asimismo, la llamada siguiente

```
send(sockfd, buf, size, flags);
```

es equivalente a

```
sendto(sockfd, buf, size, flags, NULL, 0);
```

El argumento `sockfd` es el descriptor de archivo del socket emisor.

Si se utiliza `sendto()` en un socket orientado a conexión (`SOCK_STREAM`, `SOCK_SEQPACKET`), se ignoran los argumentos `dest_addr` y `addrlen` (y puede devolverse el error `EISCONN` cuando no son NULL y 0, respectivamente); se devuelve el error `ENOTCONN` cuando el socket no estaba realmente conectado. En los demás casos, la dirección de destino se proporciona mediante `dest_addr`, y `addrlen` especifica su tamaño. Para `sendmsg()`, la dirección de destino se proporciona mediante `msg.msg_name`, y `msg.msg_namelen` especifica su tamaño.

Para `send()` y `sendto()`, el mensaje se encuentra en `buf` y tiene tamaño `size`. Para `sendmsg()`, los elementos de la matriz `msg.msg_iov` apuntan al mensaje. La llamada `sendmsg()` permite también enviar datos auxiliares (conocidos igualmente como información de control).

Si el mensaje es demasiado largo para pasar de forma atómica a través del protocolo subyacente, se devuelve el error `EMSGSIZE` y no se transmite el mensaje.

Una llamada a `send()` no lleva implícita ninguna indicación de fallo de entrega. Los errores detectados localmente se indican mediante un valor de retorno de -1.

Cuando el mensaje no cabe en el búfer de envío del socket, `send()` normalmente se bloquea, salvo que el socket se haya configurado en modo de E/S no bloqueante. En ese caso, en modo no bloqueante fallaría con el error `EAGAIN` o `EWOULDBLOCK`. Se puede utilizar la llamada `select(2)` para determinar cuándo es posible enviar más datos.

### El argumento flags

El argumento `flags` es la operación OR bit a bit de cero o más de los siguientes indicadores.

`MSG_CONFIRM` (desde Linux 2.3.15)

: Indica a la capa de enlace que se ha progresado en la comunicación: se ha recibido una respuesta satisfactoria del otro extremo. Si la capa de enlace no recibe esta indicación, volverá a sondear periódicamente al vecino (por ejemplo, mediante ARP de unidifusión). Solo es válido en sockets `SOCK_DGRAM` y `SOCK_RAW`, y actualmente solo está implementado para IPv4 e IPv6. Véase `arp(7)` para más detalles.

`MSG_DONTROUTE`

: No utiliza una puerta de enlace para enviar el paquete; solo lo envía a equipos de redes directamente conectadas. Normalmente únicamente lo utilizan los programas de diagnóstico o de encaminamiento. Solo está definido para las familias de protocolos que realizan encaminamiento; los sockets de paquetes no lo realizan.

`MSG_DONTWAIT` (desde Linux 2.2)

: Habilita el funcionamiento no bloqueante; si la operación fuese a bloquearse, se devuelve `EAGAIN` o `EWOULDBLOCK`. Ofrece un comportamiento similar al establecimiento del indicador `O_NONBLOCK` (mediante la operación `F_SETFL` de `fcntl(2)`), pero difiere en que `MSG_DONTWAIT` es una opción por llamada, mientras que `O_NONBLOCK` es un atributo de la descripción de archivo abierto (véase `open(2)`), que afectará a todos los hilos del proceso invocante, así como a otros procesos que posean descriptores de archivo referidos a la misma descripción de archivo abierto.

`MSG_EOR` (desde Linux 2.2)

: Termina un registro (cuando esta noción está admitida, como en los sockets de tipo `SOCK_SEQPACKET`).

`MSG_MORE` (desde Linux 2.4.4)

: El invocante tiene más datos que enviar. Este indicador se utiliza con sockets TCP para obtener el mismo efecto que la opción de socket `TCP_CORK` (véase `tcp(7)`), con la diferencia de que puede establecerse por llamada.

: Desde Linux 2.6, este indicador también está admitido en sockets UDP e indica al núcleo que agrupe todos los datos enviados en llamadas que lo establezcan en un único datagrama, que solo se transmite cuando se realiza una llamada que no especifica dicho indicador. (Véase también la opción de socket `UDP_CORK` descrita en `udp(7)`).

`MSG_NOSIGNAL` (desde Linux 2.2)

: No genera una señal `SIGPIPE` si el otro extremo de un socket orientado a flujo ha cerrado la conexión. Se sigue devolviendo el error `EPIPE`. Proporciona un comportamiento similar al uso de `sigaction(2)` para ignorar `SIGPIPE`, pero mientras que `MSG_NOSIGNAL` es una característica por llamada, ignorar `SIGPIPE` establece un atributo del proceso que afecta a todos sus hilos.

`MSG_OOB`

: Envía datos *fuera de banda* en sockets que admiten esta noción (por ejemplo, de tipo `SOCK_STREAM`); el protocolo subyacente también debe admitir datos *fuera de banda*.

`MSG_FASTOPEN` (desde Linux 3.7)

: Intenta utilizar TCP Fast Open (RFC7413) y envía datos en el SYN, como una combinación de `connect(2)` y `write(2)`, mediante una operación implícita de `connect(2)`. Se bloquea hasta que los datos se almacenan en el búfer y se completa el establecimiento de la conexión (handshake). Para un socket no bloqueante, devuelve el número de bytes almacenados en el búfer y enviados en el paquete SYN. Si la cookie no está disponible localmente, devuelve `EINPROGRESS` y envía automáticamente un SYN con una solicitud de cookie Fast Open. El invocante tiene que escribir de nuevo los datos cuando se conecte el socket. En caso de error, establece el mismo `errno` que `connect(2)` si falla el establecimiento de la conexión. Este indicador requiere habilitar el soporte de cliente de TCP Fast Open en el parámetro sysctl `net.ipv4.tcp_fastopen`.

: Para un enfoque alternativo, véase la opción de socket `TCP_FASTOPEN_CONNECT` en `tcp(7)`.

### sendmsg()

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

El campo `msg_name` se utiliza en un socket no conectado para especificar la dirección de destino de un datagrama. Apunta a un búfer que contiene la dirección; el campo `msg_namelen` debe establecerse al tamaño de la dirección. En un socket conectado, estos campos deben especificarse como NULL y 0, respectivamente.

Los campos `msg_iov` y `msg_iovlen` especifican las ubicaciones de E/S dispersa y reunida (scatter/gather), como en `writev(2)`.

Se puede enviar información de control (datos auxiliares) mediante los miembros `msg_control` y `msg_controllen`. El tamaño máximo del búfer de control que puede procesar el núcleo está limitado, por socket, por el valor de `/proc/sys/net/core/optmem_max`; véase `socket(7)`. Para más información sobre el uso de datos auxiliares en distintos dominios de sockets, véanse `unix(7)` e `ip(7)`.

Se ignora el campo `msg_flags`.

## Valor de retorno

En caso de éxito, estas llamadas devuelven el número de bytes enviados. En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Estos son algunos de los errores estándar generados por la capa de sockets. Los módulos de protocolo subyacentes pueden generar y devolver errores adicionales; véanse sus respectivas páginas de manual.

`EACCES`

: (Para sockets de dominio UNIX, identificados mediante un nombre de ruta) Se deniega el permiso de escritura sobre el archivo del socket de destino, o se deniega el permiso de búsqueda en uno de los directorios del prefijo de la ruta. (Véase `path_resolution(7)`).

: (Para sockets UDP) Se intentó enviar a una dirección de red o de difusión como si fuese una dirección de unidifusión.

`EAGAIN` o `EWOULDBLOCK`

: El socket está marcado como no bloqueante y la operación solicitada se bloquearía. POSIX.1-2001 permite devolver cualquiera de los dos errores en este caso y no exige que estas constantes tengan el mismo valor, por lo que una aplicación portable debe comprobar ambas posibilidades.

`EAGAIN`

: (Sockets de datagramas del dominio de Internet) El socket al que se refiere `sockfd` no había sido previamente asociado a una dirección y, al intentar asociarlo a un puerto efímero, se determinó que estaban en uso todos los números de puerto del intervalo de puertos efímeros. Véase la descripción de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.

`EALREADY`

: Ya hay otra operación Fast Open en curso.

`EBADF`

: `sockfd` no es un descriptor válido de archivo abierto.

`ECONNRESET`

: Conexión reiniciada por el otro extremo.

`EDESTADDRREQ`

: El socket no es de tipo orientado a conexión y no se ha establecido una dirección del otro extremo.

`EFAULT`

: Se especificó una dirección no válida del espacio de usuario para un argumento.

`EINTR`

: Se produjo una señal antes de que se transmitiera dato alguno; véase `signal(7)`.

`EINVAL`

: Se pasó un argumento no válido.

`EISCONN`

: El socket de tipo orientado a conexión ya estaba conectado, pero se especificó un destinatario. (Actualmente, se devuelve este error o bien se ignora la especificación del destinatario).

`EMSGSIZE`

: El tipo de socket requiere que se envíe el mensaje de forma atómica y el tamaño del mensaje que se iba a enviar lo hacía imposible.

`ENOBUFS`

: La cola de salida de una interfaz de red estaba llena. Esto indica generalmente que la interfaz ha dejado de enviar, pero puede deberse a una congestión transitoria. (Normalmente esto no ocurre en Linux. Simplemente se descartan paquetes de forma silenciosa cuando se desborda la cola de un dispositivo).

`ENOMEM`

: No hay memoria disponible.

`ENOTCONN`

: El socket no está conectado y no se ha proporcionado un destino.

`ENOTSOCK`

: El descriptor de archivo `sockfd` no hace referencia a un socket.

`EOPNOTSUPP`

: Algún bit del argumento `flags` no es apropiado para el tipo de socket.

`EPIPE`

: Se ha cerrado el extremo local de un socket orientado a conexión. En este caso, el proceso recibirá además una señal `SIGPIPE`, salvo que se establezca `MSG_NOSIGNAL`.

## Versiones

Según POSIX.1-2001, el campo `msg_controllen` de la estructura `msghdr` debería tener el tipo `socklen_t` y el campo `msg_iovlen` debería tener el tipo `int`, pero glibc utiliza actualmente el tipo `size_t` para ambos.

## Estándares

POSIX.1-2024.

`MSG_CONFIRM` es una extensión de Linux.

## Historia

4.4BSD, SVr4, POSIX.1-2001 (apareció por primera vez en 4.2BSD).

POSIX.1-2001 solo describe los indicadores `MSG_OOB` y `MSG_EOR`. POSIX.1-2008 añade una especificación de `MSG_NOSIGNAL`.

## Notas

Véase `sendmmsg(2)` para obtener información sobre una llamada al sistema específica de Linux que se puede utilizar para transmitir varios datagramas en una sola llamada.

## Fallos

Linux puede devolver `EPIPE` en lugar de `ENOTCONN`.

## Ejemplos

Se muestra un ejemplo de uso de `sendto()` en `getaddrinfo(3)`.

## Véase también

`fcntl(2)`, `getsockopt(2)`, `recv(2)`, `select(2)`, `sendfile(2)`, `sendmmsg(2)`, `shutdown(2)`, `socket(2)`, `write(2)`, `cmsg(3)`, `ip(7)`, `ipv6(7)`, `socket(7)`, `tcp(7)`, `udp(7)`, `unix(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
