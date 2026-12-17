# socketcall(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/socketcall.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/socketcall.2`; SHA-256 `54fe50bd90962c1e66eff7c97e853f950dca9274ab2961efe170e78a18073303`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`socketcall` - socket llamadas al sistema

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/net.h>        /* Definition of SYS_* constants */
#include <sys/syscall.h>      /* Definition of SYS_socketcall */
#include <unistd.h>
```

```
int syscall(SYS_socketcall, int call, unsigned long *args);
```

`Note`: glibc no proporciona envoltura para `socketcall()`, necesitando el uso de `syscall(2)`.

## Descripción

`socketcall()` es un punto de entrada común del núcleo para las llamadas al sistema socket. `call` determina qué función socket para invocar. `args` apunta a un bloque que contiene los argumentos reales, que se pasan a la llamada apropiada.

Los programas de usuario deben llamar a las funciones apropiadas por sus nombres habituales. Sólo los implementadores de biblioteca estándar y los hackers del núcleo necesitan saber acerca de `socketcall()`.

|  |  |
| --- | --- |
| `call` | Página |
| `SYS_SOCKET` | socket (2) |
| `SYS_BIND` | bind (2) |
| `SYS_CONNECT` | (2) |
| `SYS_LISTEN` | escucha (2) |
| `SYS_ACCEPT` | aceptar (2) |
| `SYS_GETSOCKNAME` | getsockname (2) |
| `SYS_GETPEERNAME` | getpeername (2) |
| `SYS_SOCKETPAIR` | socketpair (2) |
| `SYS_SEND` | enviar (2) |
| `SYS_RECV` | recv (2) |
| `SYS_SENDTO` | sendto (2) |
| `SYS_RECVFROM` | recvfrom (2) |
| `SYS_SHUTDOWN` | (2) |
| `SYS_SETSOCKOPT` | setsockopt (2) |
| `SYS_GETSOCKOPT` | getockopt (2) |
| `SYS_SENDMSG` | sendmsg (2) |
| `SYS_RECVMSG` | recvmsg (2) |
| `SYS_ACCEPT4` | accept4 (2) |
| `SYS_RECVMMSG` | recvmmsg (2) |
| `SYS_SENDMMSG` | sendmmsg (2) |

## Versiones

En algunas arquitecturas —por ejemplo, x86-64 y `ARM`— no hay llamada al sistema `socketcall()`; en cambio `socket(2)`, `accept(2)`, `bind(2)`, y así sucesivamente se implementan como llamadas separadas del sistema.

## Estándares

Linux.

En x86-32, `socketcall()` era históricamente el único punto de entrada para el sockets `API`. Sin embargo, comenzando en Linux 4.3, llamadas directas del sistema se proporcionan en x86-32 para el sockets `API`. Esto facilita la creación de `seccomp(2)` filtros que filtran sockets llamadas de sistema (para nuevos binarios de espacio-usuario que se compilan para utilizar los nuevos puntos de entrada) y también proporciona una (muy) pequeña mejora de rendimiento.

## Véase también

`accept(2)`, `bind(2)`, `connect(2)`, `getpeername(2)`, `getsockname(2)`, `getsockopt(2)`, `listen(2)`, `recv(2)`, `recvfrom(2)`, `recvmsg(2)`, `send(2)`, `sendmsg(2)`, `sendto(2)`, `setsockopt(2)`, `shutdown(2)`, `socket(2)`, `socketpair(2)`
