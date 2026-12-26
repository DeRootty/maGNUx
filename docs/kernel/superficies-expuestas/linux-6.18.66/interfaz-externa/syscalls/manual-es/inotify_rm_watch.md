# inotify_rm_watch(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/inotify_rm_watch.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Robert Love <rlove@rlove.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/inotify_rm_watch.2`; SHA-256 `cb4fc67b182c7fd3ac7d6c337236ac3e6c3185f2160c7bf5bbbc84d8e1e2f487`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`inotify_rm_watch` - retirar una vigilancia existente de una instancia inotify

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

`inotify_rm_watch()` retira la vigilancia asociada al descriptor de vigilancia `wd` de la instancia inotify asociada al descriptor de archivo `fd`.

Retirar una vigilancia provoca la generación de un evento `IN_IGNORED` para ese descriptor de vigilancia. (Ver `inotify(7)`.)

## Valor de retorno

En caso de éxito, `inotify_rm_watch()` devuelve cero. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EINVAL`

: El descriptor de vigilancia `wd` no es válido, o `fd` no es un descriptor de archivo de inotify.

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Véase también

`inotify_add_watch(2)`, `inotify_init(2)`, `inotify(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
