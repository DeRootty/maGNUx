# connect(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/connect.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-035.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project; Copyright 1983, The Regents of the University of California.. Licencias indicadas en el roff: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt) y [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt).

Fuente exacta: `man/man2/connect.2`; SHA-256 `e7d84d39d3e0ff5bd779e3e86431f3110023cf8bce118a6915e3055ad7704c07`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`connect` — iniciar una conexión en un socket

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

La llamada al sistema `connect()` conecta el socket al que se refiere el descriptor de fichero `sockfd` a la dirección especificada por `addr`. El argumento `addrlen` especifica el tamaño de `addr`. El formato de la dirección contenida en `addr` viene determinado por el espacio de direcciones del socket `sockfd`; véase `socket(2)` para más detalles.

Si el socket `sockfd` es de tipo `SOCK_DGRAM`, entonces `addr` es la dirección a la que se envían los datagramas por defecto, y la única dirección de la que se reciben los datagramas. Si el socket es de tipo `SOCK_STREAM` o `SOCK_SEQPACKET`, esta llamada intenta establecer una conexión con el socket que está vinculado a la dirección especificada por `addr`.

Los sockets de algunos protocolos (por ejemplo, los sockets de flujo del dominio UNIX) solo pueden efectuar `connect()` con éxito una vez.

Los sockets de algunos protocolos (por ejemplo, los sockets de datagramas de los dominios UNIX e Internet) pueden utilizar `connect()` varias veces para cambiar su asociación.

Los sockets de algunos protocolos (por ejemplo, sockets TCP y sockets de datagramas de los dominios UNIX e Internet) pueden disolver la asociación conectándose a una dirección cuyo miembro `sa_family` de `sockaddr` tenga el valor `AF_UNSPEC`; a continuación, el socket puede conectarse a otra dirección. (Se admite `AF_UNSPEC` desde Linux 2.2.)

## Valor de retorno

Si la conexión o el vínculo tiene éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

A continuación solo se enumeran los errores generales de sockets. Puede haber otros códigos de error específicos de dominio.

`EACCES`

: Para sockets del dominio UNIX identificados por un nombre de ruta: se deniega el permiso de escritura sobre el fichero del socket o el permiso de búsqueda en alguno de los directorios del prefijo de la ruta. (Ver también `path_resolution(7)`.)

`EACCES`

`EPERM`

: El usuario intentó conectarse a una dirección de difusión sin tener activado el indicador de difusión del socket, o la solicitud de conexión falló debido a una regla del cortafuegos local.

`EACCES`

: También puede ser devuelto si una política SELinux niega una conexión (por ejemplo, si hay una política que dice que un `HTTP` proxy sólo puede conectarse a puertos asociados con servidores `HTTP`, y el proxy intenta conectarse a un puerto diferente).

`EADDRINUSE`

: La dirección local ya está en uso.

`EADDRNOTAVAIL`

: (Sockets del dominio Internet) El socket al que se refiere `sockfd` no estaba vinculado previamente a una dirección y, al intentar vincularlo a un puerto efímero, se comprobó que todos los números de puerto del intervalo de puertos efímeros estaban en uso. Ver la discusión de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.

`EAFNOSUPPORT`

: La dirección pasada no tenía la familia de direcciones correcta en su campo `sa_family`.

`EAGAIN`

: Para sockets no bloqueantes del dominio UNIX, el socket está en modo no bloqueante y no se puede completar la conexión inmediatamente. Para otras familias de sockets, no hay suficientes entradas en la caché de encaminamiento.

`EALREADY`

: El socket está en modo no bloqueante y aún no se ha completado un intento de conexión anterior.

`EBADF`

: `sockfd` no es un descriptor de archivos abierto válido.

`ECONNREFUSED`

: Una llamada a `connect()` en un socket de flujo no encontró a nadie a la escucha en la dirección remota.

`EFAULT`

: La dirección de la estructura del socket está fuera del espacio de direcciones del usuario.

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

: El tipo de socket no admite el protocolo de comunicaciones solicitado. Este error puede ocurrir, por ejemplo, al intentar conectar un socket de datagramas del dominio UNIX a un socket de flujo.

`ETIMEDOUT`

: Se agotó el tiempo de espera al intentar establecer la conexión. El servidor puede estar demasiado ocupado para aceptar nuevas conexiones. Téngase en cuenta que, para los sockets IP, el tiempo de espera puede ser muy largo cuando están habilitadas las SYN cookies en el servidor.

## Versiones

Los programas portables deben asegurarse de que `addr.sun_path` sea una cadena terminada en nulo para los sockets `AF_UNIX`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.2BSD.

## Notas

Si `connect()` falla, considérese que el estado del socket no está especificado. Las aplicaciones portables deberían cerrar el socket y crear uno nuevo para volver a conectarse.

## Ejemplos

Un ejemplo del uso de `connect()` se muestra en `getaddrinfo(3)`.

## Véase también

`accept(2)`, `bind(2)`, `getsockname(2)`, `listen(2)`, `socket(2)`, `path_resolution(7)`, `selinux(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
