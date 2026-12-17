# inotify_add_watch(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/inotify_add_watch.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Robert Love <rlove@rlove.org>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/inotify_add_watch.2`; SHA-256 `9930824541713348d867a8315e94e588a78b5fc08cfedb0af1b0b255195dc290`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

inotify`_add_watch` - añadir un reloj a una instancia inicializada inotify

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/inotify.h>
```

```
int inotify_add_watch(int fd, const char *path, uint32_t mask);
```

## Descripción

`inotify_add_watch()` añade un nuevo reloj, o modifica un reloj existente, para el archivo cuya ubicación se especifica en `path`; el que llama debe haber leído el permiso para este archivo. `fd` argumentación es un descriptor de archivo que se refiere a inotify instancia cuya lista de relojes debe ser modificada. `path` se especifican en el `mask` discusión de la mascarilla. `inotify(7)` para una descripción de los bits que se pueden establecer `mask`.

Una exitosa llamada a `inotify_add_watch()` devuelve un descriptor de reloj único para este inotify instancia, para el objeto del sistema de archivos (inode) que corresponde a `path`. Si el objeto del sistema de archivos no fue previamente siendo observado por este inotify instancia, entonces el descriptor de relojes está recién asignado. Si el objeto del sistema de archivos ya estaba siendo observado (tal vez a través de un enlace diferente al mismo objeto), entonces el descriptor es devuelto para el reloj existente.

El descriptor de relojes es devuelto por `read(2)`s más tarde desde el descriptor de archivos inotify. Estos lee embrague `inotify_event` estructuras (ver `inotify(7)`) indicando eventos de sistema de archivos; el descriptor de reloj dentro de esta estructura identifica el objeto para el que ocurrió el evento.

## Valor de retorno

En caso de éxito, `inotify_add_watch()` devuelve un descriptor de reloj (un entero no negativo). En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: No se permite el acceso a la información proporcionada.

`EBADF`

: El descriptor de archivo dado no es válido.

`EEXIST`

: `mask` contiene `IN_MASK_CREATE` y `path` se refiere a un archivo que ya está siendo observado por el mismo `fd`.

`EFAULT`

: `path` puntos fuera del espacio de dirección accesible del proceso.

`EINVAL`

: La máscara de evento dada no contiene eventos válidos; o `mask` contiene tanto `IN_MASK_ADD` como `IN_MASK_CREATE`; o `fd` no es un descriptor de archivos inotify.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: Un componente de directorio en `path` no existe o es un enlace simbólico colgando.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOSPC`

: Se alcanzó el límite por usuario del número total de vigilancias inotify, o el kernel no pudo asignar un recurso necesario.

`ENOTDIR`

: `mask` contiene `IN_ONLYDIR` y `path` no es un directorio.

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Ejemplos

Vea `inotify(7)`.

## Véase también

`inotify_init(2)`, `inotify_rm_watch(2)`, `inotify(7)`
