# ipc(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ipc.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ipc.2`; SHA-256 `4eeed75cd7928381733bd828321ca686acd71d4b24622658029e8a2098761d9a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ipc` - Sistema V `IPC` llamadas al sistema

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/ipc.h>        /* Definition of needed constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_ipc, unsigned int call, int first,
            unsigned long second, unsigned long third, void *ptr,
            long fifth);
```

`Note`: glibc no proporciona envoltura para `ipc()`, necesitando el uso de `syscall(2)`.

## Descripción

`ipc()` es un punto de entrada común del kernel para el Sistema V `IPC` pide mensajes, semaphores y memoria compartida. `call` determina qué función `IPC` para invocar; los otros argumentos se pasan a través de la llamada apropiada.

Los programas de usuario-espacio deben llamar a las funciones apropiadas por sus nombres habituales. Sólo los implementadores de biblioteca estándar y los hackers del núcleo necesitan saber acerca de `ipc()`.

## Versiones

En algunas arquitecturas —por ejemplo x86-64 y `ARM`— no hay llamada al sistema `ipc()`; en cambio, `msgctl(2)`, `semctl(2)`, `shmctl(2)`, y así sucesivamente se implementan como llamadas separadas del sistema.

## Estándares

Linux.

## Véase también

`msgctl(2)`, `msgget(2)`, `msgrcv(2)`, `msgsnd(2)`, `semctl(2)`, `semget(2)`, `semop(2)`, `semtimedop(2)`, `shmat(2)`, `shmctl(2)`, `shmdt(2)`, `shmget(2)`, `sysvipc(7)`
