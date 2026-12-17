# bind(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/bind.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2005-2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project; Copyright 1983, The Regents of the University of California.. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/bind.2`; SHA-256 `abeb928055d935a0913d14cd196f644cced1804482ccf5f703144754de4e7f01`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`bind` - a un nombre a socket

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/socket.h>
```

```
int bind(int sockfd, const struct sockaddr *addr,
         socklen_t addrlen);
```

## Descripción

Cuando un socket se crea con `socket(2)`, existe en un espacio de nombres (familia de dirección) pero no tiene dirección asignada a él. `bind()` asigna la dirección especificada por `addr` al socket a que se refiere el descriptor del archivo `sockfd`. `addrlen` especifica el tamaño, en bytes, de la estructura de dirección apuntada por `addr`. Tradicionalmente, esta operación se llama “asignar un nombre a un socket”.

Normalmente es necesario asignar una dirección local utilizando `bind()` antes de que un `SOCK_STREAM` socket reciba conexiones (ver `accept(2)`).

Las reglas utilizadas en la unión de nombres varían entre las familias de direcciones. Consultar las entradas manuales en la Sección 7 para información detallada. `AF_INET`, ver `ip(7)`; para `AF_INET6`, ver `ipv6(7)`; para `AF_UNIX`, ver `unix(7)`; para `AF_APPLETALK`, ver `ddp(7)`; para `AF_PACKET`, ver `packet(7)`; para `AF_X25`, ver `x25(7)`; y `AF_NETLINK`, ver `netlink(7)`.

La estructura real aprobada para el argumento `addr` dependerá de la familia de dirección. La estructura `sockaddr` se define como algo como:

```
struct sockaddr {

    sa_family_t sa_family;

    char        sa_data[14];
}
```

El único propósito de esta estructura es el de fundar el puntero de la estructura que pasó `addr` para evitar advertencias de compilador. `EXAMPLES` abajo.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: La dirección está protegida, y el usuario no es el superusuario.

`EADDRINUSE`

: La dirección dada ya está en uso.

`EADDRINUSE`

: (Internet domain sockets) El número de puerto se especificó como cero en la estructura de dirección socket, pero, al intentar atar a un puerto efímero, se determinó que todos los números de puerto en la gama de puertos efímeros están actualmente en uso. Ver la discusión de `/proc/sys/net/ipv4/ip_local_port_range` `ip(7)`.

`EBADF`

: `sockfd` no es un descriptor de archivos válido.

`EINVAL`

: El socket ya está destinado a una dirección.

`EINVAL`

: `addrlen` está equivocado, o `addr` no es una dirección válida para este dominio socket.

`ENOTSOCK`

: El descriptor de archivos `sockfd` no se refiere a socket.

`EADDRNOTAVAIL`

: Se solicitó una interfaz inexistente o la dirección solicitada no era local.

Los siguientes errores son específicos a `UNIX` domain (`AF_UNIX`) sockets:

`EACCES`

: El permiso de búsqueda se niega en un componente del prefijo del camino. (Ver también `path_resolution(7)`.)

`EFAULT`

: `addr` puntos fuera del espacio de dirección accesible del usuario.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `addr`.

`ENAMETOOLONG`

: `addr` es demasiado largo.

`ENOENT`

: Un componente en el directorio prefijo del nombre de ruta socket no existe.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOTDIR`

: Un componente del prefijo de ruta no es un directorio.

`EROFS`

: El inodo socket residía en un sistema de archivos solo lectura.

Otros errores pueden ser generados por los módulos de protocolo subyacentes.

## Versiones

Los programas portátiles deben garantizar que `addr.sun_path` es una cadena de texto nula para `AF_UNIX` sockets.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.2BSD.

## Fallos

Las opciones de proxy transparentes no se describen.

## Ejemplos

Un ejemplo del uso de `bind()` con dominio de Internet sockets se puede encontrar en `getaddrinfo(3)`.

El siguiente ejemplo muestra cómo atar un stream socket en el dominio `UNIX` (`AF_UNIX`) y aceptar conexiones:

```
#include <err.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>
#define MY_SOCK_PATH "/somepath"
#define LISTEN_BACKLOG 50
int
main(void)
{

    int                 sfd, cfd;

    socklen_t           peer_addr_size;

    struct sockaddr_un  my_addr, peer_addr;

    sfd = socket(AF_UNIX, SOCK_STREAM, 0);

    if (sfd == -1)

        err(EXIT_FAILURE, "socket");

    memset(&my_addr, 0, sizeof(my_addr));

    my_addr.sun_family = AF_UNIX;

    strncpy(my_addr.sun_path, MY_SOCK_PATH,

            sizeof(my_addr.sun_path) - 1);

    if (bind(sfd, (struct sockaddr *) &my_addr,

             sizeof(my_addr)) == -1)

        err(EXIT_FAILURE, "bind");

    if (listen(sfd, LISTEN_BACKLOG) == -1)

        err(EXIT_FAILURE, "listen");

    /* Now we can accept incoming connections one

       at a time using accept(2).  */

    peer_addr_size = sizeof(peer_addr);

    cfd = accept(sfd, (struct sockaddr *) &peer_addr,

                 &peer_addr_size);

    if (cfd == -1)

        err(EXIT_FAILURE, "accept");

    /* Code to deal with incoming connection(s)...  */

    if (close(sfd) == -1)

        err(EXIT_FAILURE, "close");

    if (unlink(MY_SOCK_PATH) == -1)

        err(EXIT_FAILURE, "unlink");
}
```

## Véase también

`accept(2)`, `connect(2)`, `getsockname(2)`, `listen(2)`, `socket(2)`, `getaddrinfo(3)`, `getifaddrs(3)`, `ip(7)`, `ipv6(7)`, `path_resolution(7)`, `socket(7)`, `unix(7)`
