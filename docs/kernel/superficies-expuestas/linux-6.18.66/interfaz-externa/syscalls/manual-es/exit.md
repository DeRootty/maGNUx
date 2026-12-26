# exit(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/exit.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/exit.2`; SHA-256 `7fbbac998126a905884b7d209915c50b72225ecc7620f70467456848546e4a36`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`exit` - terminar el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[noreturn]] long syscall(SYS_exit, int status);
```

## Descripción

`exit()` termina el hilo invocante.

A diferencia de `_exit(3)`, la llamada al sistema `exit()` termina únicamente el hilo invocante, y acciones como la reasignación de los procesos hijo a otro padre o el envío de `SIGCHLD` al proceso padre solo se realizan si este es el último hilo del grupo de hilos.

## Valor de retorno

`exit()` no retorna.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`exit_group(2)`, `_exit(3)`, `exit(3)`, `pthread_exit(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
