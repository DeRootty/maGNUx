# inotify_add_watch(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/inotify_add_watch.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Robert Love <rlove@rlove.org>; Copyright 2006, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/inotify_add_watch.2`; SHA-256 `9930824541713348d867a8315e94e588a78b5fc08cfedb0af1b0b255195dc290`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`inotify_add_watch` - añadir una vigilancia a una instancia inotify inicializada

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

`inotify_add_watch()` añade una nueva vigilancia (watch) o modifica una vigilancia existente para el archivo cuya ubicación se especifica en `path`; el invocante debe tener permiso de lectura sobre ese archivo. El argumento `fd` es un descriptor de archivo que identifica la instancia inotify cuya lista de vigilancias se va a modificar. Los eventos que se deben vigilar para `path` se especifican en el argumento de máscara de bits `mask`. Véase `inotify(7)` para la descripción de los bits que se pueden establecer en `mask`.

Una llamada a `inotify_add_watch()` que tenga éxito devuelve un descriptor de vigilancia único dentro de esa instancia inotify, correspondiente al objeto del sistema de archivos (inodo) que identifica `path`. Si esa instancia inotify no estaba vigilando previamente el objeto, se asigna un nuevo descriptor de vigilancia. Si el objeto ya estaba siendo vigilado (quizá mediante un enlace distinto al mismo objeto), se devuelve el descriptor de la vigilancia existente.

Las llamadas posteriores a `read(2)` sobre el descriptor de archivo de inotify devuelven el descriptor de vigilancia. Esas lecturas obtienen estructuras `inotify_event` (véase `inotify(7)`) que indican eventos del sistema de archivos; el descriptor de vigilancia dentro de esa estructura identifica el objeto para el cual se produjo el evento.

## Valor de retorno

En caso de éxito, `inotify_add_watch()` devuelve un descriptor de vigilancia (un entero no negativo). En caso de error devuelve -1 y establece `errno` para indicar el error.

## Errores

`EACCES`

: No se permite el acceso de lectura al archivo indicado.

`EBADF`

: El descriptor de archivo dado no es válido.

`EEXIST`

: `mask` contiene `IN_MASK_CREATE` y `path` se refiere a un archivo que ya está siendo observado por el mismo `fd`.

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible del proceso.

`EINVAL`

: La máscara de evento dada no contiene eventos válidos; o `mask` contiene tanto `IN_MASK_ADD` como `IN_MASK_CREATE`; o `fd` no es un descriptor de archivos inotify.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: Un componente de directorio de `path` no existe o es un enlace simbólico cuyo destino no existe.

`ENOMEM`

: No había suficiente memoria disponible en el núcleo.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
