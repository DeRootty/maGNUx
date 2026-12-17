# connect(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/connect.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project; Copyright 1983, The Regents of the University of California.. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/connect.2`; SHA-256 `e7d84d39d3e0ff5bd779e3e86431f3110023cf8bce118a6915e3055ad7704c07`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`connect` - iniciar una conexión a socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int connect(int sockfd, const struct sockaddr *addr,
            socklen_t addrlen);
```

## Descripción

La llamada al sistema `connect()` conecta el socket a que se refiere el descriptor de fichero `sockfd` a la dirección especificada por `addr`. El argumento `addrlen` especifica el tamaño de `addr`. El formato de la dirección en `addr` se determina por el espacio de dirección de socket `sockfd`; véase `socket(2)` para más detalles.

Si el socket `sockfd` es de tipo `SOCK_DGRAM`, entonces `addr` es la dirección a la que se envían los datagramas por defecto, y la única dirección de la que se reciben los datagramas. Si el socket es de tipo `SOCK_STREAM` o `SOCK_SEQPACKET`, esta llamada intenta hacer una conexión a la socket que está vinculada a la dirección especificada por `addr`.

Algunos protocolo sockets (p. ej., `UNIX` stream sockets) pueden `connect()` con éxito sólo una vez.

Algunos protocolo sockets (por ejemplo, datagram sockets en los dominios `UNIX` e Internet) pueden usar `connect()` varias veces para cambiar su asociación.

Algunos protocolo sockets (p. ej., `TCP` sockets así como datagram sockets en los dominios `UNIX` e Internet) pueden disolver la asociación conectando a una dirección con el `sa_family` miembro de `sockaddr` set a `AF_UNSPEC`; posteriormente, el socket puede conectarse a otra dirección. (`AF_UNSPEC` es compatible desde Linux 2.2.)

## Valor de retorno

Si la conexión o el vínculo tiene éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los siguientes son los errores generales socket solamente. Puede haber otros códigos de error específicos de dominio.

`EACCES`

: Para `UNIX` dominio sockets, que se identifican por nombre de ruta: Se niega el permiso de escritura en el archivo socket, o se deniega el permiso de búsqueda para uno de los directorios en el prefijo de ruta. (Ver también `path_resolution(7)`.)

`EACCES`

`EPERM`

: El usuario intentó conectarse a una dirección de radio sin tener habilitada el indicador de transmisión socket o la solicitud de conexión falló debido a una regla de cortafuegos local.

`EACCES`

: También puede ser devuelto si una política SELinux niega una conexión (por ejemplo, si hay una política que dice que un `HTTP` proxy sólo puede conectarse a puertos asociados con servidores `HTTP`, y el proxy intenta conectarse a un puerto diferente).

`EADDRINUSE`

: La dirección local ya está en uso.

`EADDRNOTAVAIL`

: (Internet domain sockets) El socket referido por `sockfd` no había sido previamente atado a una dirección y, al intentar atarla a un puerto efímero, se determinó que todos los números de puerto en la gama de puertos efímeros están actualmente en uso. Ver la discusión de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.

`EAFNOSUPPORT`

: La dirección aprobada no tenía la familia de dirección correcta en su campo `sa_family`.

`EAGAIN`

: Para no bloquear `UNIX` dominio sockets, el socket no es de bloqueo, y la conexión no puede completarse inmediatamente. Para otras familias socket, no hay suficientes entradas en el caché de enrutamiento.

`EALREADY`

: El socket no es bloqueador y un intento de conexión anterior aún no ha sido completado.

`EBADF`

: `sockfd` no es un descriptor de archivos abierto válido.

`ECONNREFUSED`

: A `connect()` en un flujo socket no encontró a nadie escuchando en la dirección remota.

`EFAULT`

: La dirección socket está fuera del espacio de dirección del usuario.

`EINPROGRESS`

: El socket está en modo no bloqueante y no es posible completar la conexión inmediatamente. (Los sockets de dominio UNIX devuelven en su lugar el error `EAGAIN`.) Es posible utilizar `select(2)` o `poll(2)` para esperar a que finalice la conexión, seleccionando el socket para escritura. Después de que `select(2)` indique que se puede escribir, utilice `getsockopt(2)` para leer la opción `SO_ERROR` en el nivel `SOL_SOCKET` y determinar si `connect()` terminó correctamente (`SO_ERROR` es cero) o falló (`SO_ERROR` es uno de los códigos de error habituales aquí enumerados, que explica la causa del fallo).

`EINTR`

: La llamada al sistema fue interrumpida por una señal que fue capturada; véase `signal(7)`.

`EISCONN`

: El socket ya está conectado.

`ENETUNREACH`

: La red es inalcanzable.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

`EPROTOTYPE`

: El tipo socket no admite el protocolo de comunicaciones solicitado. Este error puede ocurrir, por ejemplo, en un intento de conectar un datagram `UNIX` de dominio socket a un stream socket.

`ETIMEDOUT`

: Timeout al intentar la conexión. El servidor puede estar demasiado ocupado para aceptar nuevas conexiones. Tenga en cuenta que para IP sockets el tiempo de salida puede ser muy largo cuando los sincookies están habilitados en el servidor.

## Versiones

Los programas portátiles deben garantizar que `addr.sun_path` es una cadena de texto nula para `AF_UNIX` sockets.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.2BSD.

## Notas

Si `connect()` falla, considere el estado de la socket como no especificado. Aplicaciones portátiles deben cerrar la socket y crear una nueva para la reconexión.

## Ejemplos

Un ejemplo del uso de `connect()` se muestra en `getaddrinfo(3)`.

## Véase también

`accept(2)`, `bind(2)`, `getsockname(2)`, `listen(2)`, `socket(2)`, `path_resolution(7)`, `selinux(8)`
