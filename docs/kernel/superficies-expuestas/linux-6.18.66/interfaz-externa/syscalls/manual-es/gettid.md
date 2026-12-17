# gettid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/gettid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Abhijit Menon-Sen <ams@wiw.org>; Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/gettid.2`; SHA-256 `442f51c434cabe48fbfa67227cd097945d762a83a78dfbf321b6274c076b7997`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`gettid` - conseguir identificación de hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <unistd.h>
```

```
pid_t gettid(void);
```

## Descripción

`gettid()` devuelve el ID de hilo del callador (`TID`). En un proceso de un solo hilo, el ID de hilo es igual al ID de proceso (`PID`, como devuelto por `getpid(2)`). En un proceso multihilo, todos los hilos tienen el mismo `PID`, pero cada uno tiene un `TID` único. Para más detalles, vea la discusión de `CLONE_THREAD` en `clone(2)`.

## Valor de retorno

Con éxito, devuelve la identificación de hilo del hilo invocante.

## Errores

Esta llamada siempre es exitosa.

## Estándares

Linux.

## Historia

Linux 2.4.11, glibc 2.30.

## Notas

El ID de hilo devuelto por esta llamada no es lo mismo que un ID de hilo `POSIX` (es decir, el valor opaco devuelto por `pthread_self(3)`).

En un nuevo grupo de hilos creado por una llamada `clone(2)` que no especifica el indicador `CLONE_THREAD` (o, equivalentemente, un nuevo proceso creado por `fork(2)`), el nuevo proceso es un líder del grupo de hilos, y su ID del grupo de hilos (el valor de retorno por `getpid(2)`) es el mismo que su ID de hilo (el valor de retorno por `gettid()`).

## Véase también

`capget(2)`, `clone(2)`, `fcntl(2)`, `fork(2)`, `get_robust_list(2)`, `getpid(2)`, `ioprio_set(2)`, `perf_event_open(2)`, `sched_setaffinity(2)`, `sched_setparam(2)`, `sched_setscheduler(2)`, `tgkill(2)`, `timer_create(2)`
