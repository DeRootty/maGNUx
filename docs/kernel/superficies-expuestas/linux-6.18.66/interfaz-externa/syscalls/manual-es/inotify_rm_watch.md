# inotify_rm_watch(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/inotify_rm_watch.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Robert Love <rlove@rlove.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/inotify_rm_watch.2`; SHA-256 `cb4fc67b182c7fd3ac7d6c337236ac3e6c3185f2160c7bf5bbbc84d8e1e2f487`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

inotify`_rm_watch` - quitar un reloj existente de una instancia inotify

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/inotify.h>
```

```
int inotify_rm_watch(int fd, int wd);
```

## Descripción

`inotify_rm_watch()` elimina el reloj asociado con el descriptor de reloj `wd` de la instancia inotify asociada con el descriptor de archivo `fd`.

La eliminación de un reloj provoca que se genere un evento `IN_IGNORED` para este descriptor de reloj. (Ver `inotify(7)`.)

## Valor de retorno

En caso de éxito, `inotify_rm_watch()` devuelve cero. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EINVAL`

: El descriptor de reloj `wd` no es válido; o `fd` no es un descriptor de archivos inotify.

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Véase también

`inotify_add_watch(2)`, `inotify_init(2)`, `inotify(7)`
