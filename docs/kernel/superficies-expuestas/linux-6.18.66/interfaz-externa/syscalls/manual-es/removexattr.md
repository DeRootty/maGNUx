# removexattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/removexattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Los atributos extendidos son pares nombre:valor asociados con inodos (archivos, directorios, enlaces simbólicos, etc.). Amplían los atributos normales asociados con todos los inodos del sistema (los datos de `stat(2)`). Véase `xattr(7)` para una visión completa de los conceptos relativos a atributos extendidos.

`removexattr()` elimina el atributo extendido identificado por `name` y asociado a la ruta `path` indicada en el sistema de archivos.

`lremovexattr()` es idéntico a `removexattr()`, excepto en el caso de un enlace simbólico, donde el atributo extendido se elimina del propio enlace, no del archivo al que hace referencia.

`fremovexattr()` es idéntico a `removexattr()`, salvo que el atributo se elimina del archivo abierto al que hace referencia `fd` (devuelto por `open(2)`), en lugar de utilizar `path`.

El nombre de un atributo extendido es una cadena terminada en un byte nulo. `name` incluye un prefijo de espacio de nombres; pueden existir varios espacios de nombres disjuntos asociados a un mismo inodo.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
