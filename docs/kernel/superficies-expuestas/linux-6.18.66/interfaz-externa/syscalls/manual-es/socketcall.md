# socketcall(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/socketcall.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-035.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/socketcall.2`; SHA-256 `54fe50bd90962c1e66eff7c97e853f950dca9274ab2961efe170e78a18073303`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 1.

## Nombre

`socketcall` — llamadas al sistema de sockets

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

**Nota:** glibc no proporciona un envoltorio para `socketcall()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

`socketcall()` es un punto de entrada común del núcleo para las llamadas al sistema de sockets. `call` determina qué función de socket se invoca. `args` apunta a un bloque que contiene los argumentos efectivos, que se transmiten a la llamada correspondiente.

Los programas de usuario deberían llamar a las funciones correspondientes por sus nombres habituales. Solo quienes implementan bibliotecas estándar y quienes desarrollan el núcleo necesitan conocer `socketcall()`.

| `call` | Página de manual |
| --- | --- |
| `SYS_SOCKET` | socket (2) |
| `SYS_BIND` | bind (2) |
| `SYS_CONNECT` | connect (2) |
| `SYS_LISTEN` | listen (2) |
| `SYS_ACCEPT` | accept (2) |
| `SYS_GETSOCKNAME` | getsockname (2) |
| `SYS_GETPEERNAME` | getpeername (2) |
| `SYS_SOCKETPAIR` | socketpair (2) |
| `SYS_SEND` | send (2) |
| `SYS_RECV` | recv (2) |
| `SYS_SENDTO` | sendto (2) |
| `SYS_RECVFROM` | recvfrom (2) |
| `SYS_SHUTDOWN` | shutdown (2) |
| `SYS_SETSOCKOPT` | setsockopt (2) |
| `SYS_GETSOCKOPT` | getsockopt (2) |
| `SYS_SENDMSG` | sendmsg (2) |
| `SYS_RECVMSG` | recvmsg (2) |
| `SYS_ACCEPT4` | accept4 (2) |
| `SYS_RECVMMSG` | recvmmsg (2) |
| `SYS_SENDMMSG` | sendmmsg (2) |

## Versiones

En algunas arquitecturas —por ejemplo, x86-64 y ARM— no existe la llamada al sistema `socketcall()`; en su lugar, `socket(2)`, `accept(2)`, `bind(2)` y las demás están implementadas como llamadas al sistema independientes.

## Estándares

Linux.

En x86-32, `socketcall()` era históricamente el único punto de entrada de la API de sockets. Sin embargo, a partir de Linux 4.3 se ofrecen llamadas al sistema directas para la API de sockets en x86-32. Esto facilita la creación de filtros `seccomp(2)` que filtran las llamadas al sistema de sockets (para los nuevos binarios de espacio de usuario compilados para utilizar los nuevos puntos de entrada), y también supone una mejora de rendimiento (muy) pequeña.

## Véase también

`accept(2)`, `bind(2)`, `connect(2)`, `getpeername(2)`, `getsockname(2)`, `getsockopt(2)`, `listen(2)`, `recv(2)`, `recvfrom(2)`, `recvmsg(2)`, `send(2)`, `sendmsg(2)`, `sendto(2)`, `setsockopt(2)`, `shutdown(2)`, `socket(2)`, `socketpair(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
