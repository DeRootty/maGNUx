# removexattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/removexattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, Andreas Grünbacher <agruen@gnu.org>; Copyright 2001, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/removexattr.2`; SHA-256 `3d16ffedbeaa0e677e8a17461d815592bad96f86d9370881407bbcef8e73dae9`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`removexattr, lremovexattr, fremovexattr` - eliminar un atributo extendido

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/xattr.h>
```

```
int removexattr(const char *path, const char *name);
int lremovexattr(const char *path, const char *name);
int fremovexattr(int fd, const char *name);
```

## Descripción

Los atributos extendidos son `name`:`value` pares asociados con inodes (archivos, directorios, enlaces simbólicos, etc.) Son extensiones a los atributos normales que se asocian con todos los inodes en el sistema (es decir, los datos `stat(2)`). Una visión completa de los atributos extendidos conceptos se pueden encontrar en `xattr(7)`.

`removexattr()` elimina el atributo extendido identificado por `name` y asociado con el dado `path` en el sistema de archivos.

`lremovexattr()` es idéntico a `removexattr()`, excepto en el caso de un enlace simbólico, donde el atributo extendido se elimina del enlace en sí mismo, no el archivo al que se refiere.

`fremovexattr()` es idéntico a `removexattr()`, sólo el atributo extendido se elimina del archivo abierto a que se refiere `fd` (como devuelto por `open(2)`) en lugar de `path`.

Un nombre de atributo extendido es una cadena delimitada. El `name` incluye un prefijo espacio de nombres; puede haber varios espacios de nombres descomunales asociados con un inodo individual.

## Valor de retorno

En caso de éxito, se devuelve cero. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`ENODATA`

: El atributo no existe.

`ENOTSUP`

: Los atributos extendidos no son compatibles con el sistema de archivos, o están deshabilitados.

Además, también pueden ocurrir los errores documentados en `stat(2)`.

## Estándares

Linux.

## Historia

Linux 2.4, glibc 2.3.

## Véase también

`getfattr(1)`, `setfattr(1)`, `getxattr(2)`, `listxattr(2)`, `open(2)`, `setxattr(2)`, `stat(2)`, `symlink(7)`, `xattr(7)`
