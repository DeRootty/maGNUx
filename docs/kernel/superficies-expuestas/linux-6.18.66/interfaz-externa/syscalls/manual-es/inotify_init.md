# inotify_init(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/inotify_init.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Robert Love <rlove@rlove.org>; Copyright 2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/inotify_init.2`; SHA-256 `0fabd890846ecea70222c7a80a8228bbeec703ce025eca6aee0f3845b0df3bb5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

inotify_init, inotify_init1 - inicializar una instancia inotify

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

Para una visión general de la inotify `API`, vea `inotify(7)`.

`inotify_init()` inicializa una nueva instancia inotify y devuelve un descriptor de archivos asociado con una nueva cola de eventos inotify.

Si `flags` es 0, entonces `inotify_init1()` es el mismo que `inotify_init()`. Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para obtener diferentes comportamientos:

`IN_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (ver `open(2)`) a la que se refiere el nuevo descriptor de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`IN_CLOEXEC`

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

## Valor de retorno

En caso de éxito, estas llamadas de sistema devuelven un nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: (`inotify_init1()`) Se especificó un valor inválido en `flags`.

`EMFILE`

: Se ha alcanzado el límite de usuario en el número total de instancias inotify.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOMEM`

: La memoria del núcleo insuficiente está disponible.

## Estándares

Linux.

## Historia

`inotify_init()`

: Linux 2.6.13, glibc 2.4.

`inotify_init1()`

: Linux 2.6.27, glibc 2.9.

## Véase también

`inotify_add_watch(2)`, `inotify_rm_watch(2)`, `inotify(7)`
