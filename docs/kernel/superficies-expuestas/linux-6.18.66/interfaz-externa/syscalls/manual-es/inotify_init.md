# inotify_init(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/inotify_init.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Robert Love <rlove@rlove.org>; Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/inotify_init.2`; SHA-256 `0fabd890846ecea70222c7a80a8228bbeec703ce025eca6aee0f3845b0df3bb5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`inotify_init, inotify_init1` - inicializar una instancia de inotify

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/inotify.h>
```

```
int inotify_init(void);
int inotify_init1(int flags);
```

## Descripción

Para una visión general de la API de inotify, véase `inotify(7)`.

`inotify_init()` inicializa una nueva instancia inotify y devuelve un descriptor de archivos asociado con una nueva cola de eventos inotify.

Si `flags` vale 0, `inotify_init1()` equivale a `inotify_init()`. Para obtener otros comportamientos se pueden combinar los siguientes valores mediante OR bit a bit en `flags`:

`IN_NONBLOCK`

: Establece el indicador de estado `O_NONBLOCK` en la descripción de archivo abierto (véase `open(2)`) a la que se refiere el nuevo descriptor. Este indicador evita llamadas adicionales a `fcntl(2)` para conseguir el mismo resultado.

`IN_CLOEXEC`

: Establece el indicador de cierre al ejecutar (`FD_CLOEXEC`) en el nuevo descriptor de archivo. Véase la descripción de `O_CLOEXEC` en `open(2)` para conocer su utilidad.

## Valor de retorno

En caso de éxito, estas llamadas de sistema devuelven un nuevo descriptor de archivos. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: (`inotify_init1()`) Se especificó un valor inválido en `flags`.

`EMFILE`

: Se ha alcanzado el límite de usuario en el número total de instancias inotify.

`EMFILE`

: Se ha alcanzado el límite por proceso de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOMEM`

: No hay suficiente memoria disponible en el kernel.

## Estándares

Linux.

## Historia

`inotify_init()`

: Linux 2.6.13, glibc 2.4.

`inotify_init1()`

: Linux 2.6.27, glibc 2.9.

## Véase también

`inotify_add_watch(2)`, `inotify_rm_watch(2)`, `inotify(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
