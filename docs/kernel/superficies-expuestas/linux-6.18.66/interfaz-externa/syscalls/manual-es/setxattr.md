# setxattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setxattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, Andreas Grünbacher <agruen@gnu.org>; Copyright 2001, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/setxattr.2`; SHA-256 `dd73af65e94197c2acc00a8d22a5b1cefed85307fbffece3adae315680446774`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setxattr, lsetxattr, fsetxattr` - establecer un valor de atributo extendido

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/xattr.h>
```

```
int setxattr(size_t size;
              const char *path, const char *name,
              const void value[size], size_t size, int flags);
int lsetxattr(size_t size;
              const char *path, const char *name,
              const void value[size], size_t size, int flags);
int fsetxattr(size_t size;
              int fd, const char *name,
              const void value[size], size_t size, int flags);
```

## Descripción

Los atributos extendidos son `name`:`value` pares asociados con inodes (archivos, directorios, enlaces simbólicos, etc.) Son extensiones a los atributos normales que se asocian con todos los inodes en el sistema (es decir, los datos `stat(2)`). Una visión completa de los atributos extendidos conceptos se pueden encontrar en `xattr(7)`.

`setxattr()` establece el `value` del atributo extendido identificado por `name` y asociado con el dado `path` en el sistema de archivos. El argumento `size` especifica el tamaño (en bytes) de `value`; se permite un valor de cero-longitud.

`lsetxattr()` es idéntico a `setxattr()`, excepto en el caso de un enlace simbólico, donde el atributo extendido se establece en el enlace mismo, no el archivo al que se refiere.

`fsetxattr()` es idéntico a `setxattr()`, sólo el atributo extendido se establece en el archivo abierto a que se refiere `fd` (como devuelto por `open(2)`) en lugar de `path`.

Un nombre de atributo extendido es una cadena nula-terminada. El `name` incluye un prefijo espacio de nombres; puede haber varios, espacios de nombre disyuntivos asociados con un inodo individual. El `value` de un atributo extendido es un trozo de datos arbitrarios textuales o binarios de longitud especificada.

Por defecto (es decir, `flags` es cero), el atributo extendido se creará si no existe, o el valor será reemplazado si el atributo ya existe. Para modificar estos semánticos, uno de los siguientes valores se puede especificar en `flags`:

`XATTR_CREATE`

: Realizar una creación pura, que falla si el atributo llamado existe ya.

`XATTR_REPLACE`

: Realizar una operación de reemplazo puro, que falla si el atributo no existe ya.

## Valor de retorno

En caso de éxito, se devuelve cero. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EDQUOT`

: Los límites de cuota de disco significaron que no hay espacio suficiente para almacenar el atributo extendido.

`EEXIST`

: `XATTR_CREATE` fue especificado, y el atributo ya existe.

`ENODATA`

: `XATTR_REPLACE` fue especificado, y el atributo no existe.

`ENOSPC`

: No hay espacio suficiente para almacenar el atributo extendido.

`ENOTSUP`

: El prefijo de `name` no es válido.

`ENOTSUP`

: Los atributos extendidos no son compatibles con el sistema de archivos, o están deshabilitados,

`EPERM`

: El archivo está marcado inmutable o solo anexado. (Ver `FS_IOC_SETFLAGS(2const)`.)

Además, también pueden ocurrir los errores documentados en `stat(2)`.

`ERANGE`

: El tamaño de `name` o `value` supera un límite específico del sistema de archivos.

## Estándares

Linux.

## Historia

Linux 2.4, glibc 2.3.

## Véase también

`getfattr(1)`, `setfattr(1)`, `getxattr(2)`, `listxattr(2)`, `open(2)`, `removexattr(2)`, `stat(2)`, `symlink(7)`, `xattr(7)`
