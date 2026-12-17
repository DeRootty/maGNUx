# PR_SET_IO_FLUSHER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_IO_FLUSHER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Mike Christie <mchristi@redhat.com>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_IO_FLUSHER.2const`; SHA-256 `df41a0e1894fbf24c0ea72cc93342784ef6e1e21fb615e249eec858a79860b15`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_IO_FLUSHER` - cambiar el estado `IO_FLUSHER`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_IO_FLUSHER, long state, 0L, 0L, 0L);
```

## Descripción

Si un proceso de usuario está involucrado en la capa de bloque o la ruta I/O del sistema de archivos, y puede asignar la memoria mientras procesa las solicitudes I/O debe establecer `state` a 1. Esto pondrá el proceso en el estado `IO_FLUSHER`, lo que le permite un tratamiento especial para hacer progresos al asignar la memoria. Si `state` es 0, el proceso limpiará el estado `IO_FLUSHER`, y el comportamiento predeterminado será utilizado.

El proceso invocante debe tener la capacidad `CAP_SYS_RESOURCE`.

El estado `IO_FLUSHER` es heredado por un proceso de niño creado a través de `fork(2)` y se conserva a través de `execve(2)`.

Ejemplos de aplicaciones `IO_FLUSHER` son `FUSE` daemons, `SCSI` dispositivo emulation daemons, y daemons que realizan el manejo de errores como aplicaciones de recuperación de caminos multipatriles.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `state` no es un valor válido.

## Estándares

Linux.

## Historia

Linux 5.6.

## Véase también

`prctl(2)`, `PR_GET_IO_FLUSHER(2const)`
