# bind(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/bind.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-034.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2005-2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project; Copyright 1983, The Regents of the University of California.. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/bind.2`; SHA-256 `abeb928055d935a0913d14cd196f644cced1804482ccf5f703144754de4e7f01`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`bind` — asignar un nombre a un socket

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

Al crear un socket mediante `socket(2)`, este pertenece a un espacio de nombres (una familia de direcciones), pero aún carece de dirección. `bind()` asigna la dirección especificada por `addr` al socket identificado por el descriptor de archivo `sockfd`. El argumento `addrlen` indica el tamaño en bytes de la estructura de dirección a la que apunta `addr`. Tradicionalmente se llama a esta operación «asignar un nombre a un socket».

Normalmente hay que asignar una dirección local con `bind()` antes de que un socket `SOCK_STREAM` pueda recibir conexiones (véase `accept(2)`).

Las reglas de asignación de nombres dependen de la familia de direcciones. Las páginas de la sección 7 del manual detallan cada caso.

| Familia | Página |
| --- | --- |
| `AF_INET` | `ip(7)` |
| `AF_INET6` | `ipv6(7)` |
| `AF_UNIX` | `unix(7)` |
| `AF_APPLETALK` | `ddp(7)` |
| `AF_PACKET` | `packet(7)` |
| `AF_X25` | `x25(7)` |
| `AF_NETLINK` | `netlink(7)` |

La estructura concreta que se pasa mediante `addr` depende de la familia de direcciones. La estructura `sockaddr` tiene aproximadamente la siguiente forma.

```
struct sockaddr {

    sa_family_t sa_family;

    char        sa_data[14];
}
```

Esta estructura sirve únicamente para convertir el tipo del puntero a la estructura que se pasa en `addr` y evitar advertencias del compilador. Véanse los ejemplos.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EACCES`. La dirección está protegida y el usuario no es el superusuario.
- `EADDRINUSE`. La dirección indicada ya está en uso.
- `EADDRINUSE` (sockets del dominio de Internet). Se indicó el puerto cero en la estructura de dirección del socket. Al intentar asignar un puerto efímero se comprobó que todos los puertos del intervalo estaban ocupados. Véase la explicación de `/proc/sys/net/ipv4/ip_local_port_range` en `ip(7)`.
- `EBADF`. `sockfd` no es un descriptor de archivo válido.
- `EINVAL`. El socket ya tiene una dirección asignada.
- `EINVAL`. `addrlen` es incorrecto o `addr` no es una dirección válida para el dominio de este socket.
- `ENOTSOCK`. El descriptor `sockfd` no designa un socket.
- `EADDRNOTAVAIL`. Se solicitó una interfaz inexistente o una dirección que no era local.

Los siguientes errores son específicos de los sockets del dominio UNIX (`AF_UNIX`).

- `EACCES`. Se denegó el permiso de búsqueda en un componente del prefijo de la ruta. Véase también `path_resolution(7)`.
- `EFAULT`. `addr` apunta fuera del espacio de direcciones accesible para el usuario.
- `ELOOP`. Se encontraron demasiados enlaces simbólicos al resolver `addr`.
- `ENAMETOOLONG`. La ruta indicada por `addr` es demasiado larga.
- `ENOENT`. No existe un componente del prefijo de directorios de la ruta del socket.
- `ENOMEM`. No había suficiente memoria disponible en el núcleo.
- `ENOTDIR`. Un componente del prefijo de la ruta no es un directorio.
- `EROFS`. El inodo del socket quedaría en un sistema de archivos de solo lectura.

Los módulos de los protocolos subyacentes pueden generar otros errores.

## Versiones

Para los sockets `AF_UNIX`, los programas portables deben asegurarse de que `addr.sun_path` sea una cadena terminada en un carácter nulo.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001, SVr4, 4.2BSD.

## Fallos

No se describen las opciones de proxy transparente.

## Ejemplos

En `getaddrinfo(3)` se muestra un ejemplo de uso de `bind()` con sockets del dominio de Internet.

El siguiente ejemplo muestra cómo asignar una dirección a un socket de flujo del dominio UNIX (`AF_UNIX`) y aceptar conexiones.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
