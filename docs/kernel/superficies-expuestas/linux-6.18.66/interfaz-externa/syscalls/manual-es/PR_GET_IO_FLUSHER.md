# PR_GET_IO_FLUSHER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_IO_FLUSHER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Mike Christie <mchristi@redhat.com>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_IO_FLUSHER.2const`; SHA-256 `7396d07ec7010fec09db7191faac34dc0a29fead691e33a4c29056628e81f8f3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_IO_FLUSHER` - conseguir el estado `IO_FLUSHER`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_IO_FLUSHER, 0L, 0L, 0L, 0L);
```

## Descripción

Regrese el estado `IO_FLUSHER` del callador. Un valor de 1 indica que el callador está en el estado `IO_FLUSHER`; 0 indica que el callador no está en el estado `IO_FLUSHER`.

El proceso invocante debe tener la capacidad `CAP_SYS_RESOURCE`.

## Valor de retorno

En caso de éxito, esta llamada devuelve el valor booleano descrito anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 5.6.

## Véase también

`prctl(2)`, `PR_SET_IO_FLUSHER(2const)`
