# exit(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/exit.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

En contraste con `_exit(3)`, la llamada al sistema `exit()` termina sólo el hilo invocante, y acciones como la repercusión de procesos infantiles o el envío `SIGCHLD` al proceso de padres se realizan sólo si este es el último hilo en el grupo de hilos.

## Valor de retorno

`exit()` no regresa.

## Estándares

Linux.

## Historia

Linux.

## Véase también

`exit_group(2)`, `_exit(3)`, `exit(3)`, `pthread_exit(3)`
