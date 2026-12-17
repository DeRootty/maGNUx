# getxattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getxattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, Andreas Grünbacher <agruen@gnu.org>; Copyright 2001, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/getxattr.2`; SHA-256 `c9fb053a7d0712e9f24aa8d31efa88ccf2f7d6d08c74a86c9aeec3f440f1c4fd`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getxattr, lgetxattr, fgetxattr` - recuperar un valor de atributo extendido

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/xattr.h>
```

```
ssize_t getxattr(size_t size;
                 const char *path, const char *name,
                 void value[size], size_t size);
ssize_t lgetxattr(size_t size;
                 const char *path, const char *name,
                 void value[size], size_t size);
ssize_t fgetxattr(size_t size;
                 int fd, const char *name,
                 void value[size], size_t size);
```

## Descripción

Los atributos extendidos son `name`:`value` pares asociados con inodes (archivos, directorios, enlaces simbólicos, etc.) Son extensiones a los atributos normales que se asocian con todos los inodes en el sistema (es decir, los datos `stat(2)`). Una visión completa de los atributos extendidos conceptos se pueden encontrar en `xattr(7)`.

`getxattr()` recupera el valor del atributo extendido identificado por `name` y asociado con el dado `path` en el sistema de archivos. El valor de atributo se coloca en el búfer apuntado por `value`; `size` especifica el tamaño de ese búfer. El valor de retorno de la llamada es el número de bytes colocado en `value`.

`lgetxattr()` es idéntico a `getxattr()`, excepto en el caso de un enlace simbólico, donde se interroga el enlace mismo, no el archivo al que se refiere.

`fgetxattr()` es idéntico a `getxattr()`, sólo el archivo abierto a que se refiere `fd` (como devuelto por `open(2)`) es interrogado en lugar de `path`.

Un atributo extendido `name` es una cadena delimitada nula. El nombre incluye un prefijo espacio de nombres; puede haber varios espacios de nombres descomunales asociados con un inodo individual. El valor de un atributo extendido es un trozo de datos arbitrarios textuales o binarios que se asignaron utilizando `setxattr(2)`.

Si `size` se especifica como cero, estas llamadas devuelven el tamaño actual del atributo extendido llamado (y dejan `value` sin cambios). Esto puede utilizarse para determinar el tamaño del búfer que debe ser suministrado en una llamada posterior. (Pero, tenga en cuenta que hay una posibilidad de que el valor de atributo puede cambiar entre las dos llamadas, de modo que todavía es necesario comprobar el estado de retorno de la segunda llamada.)

## Valor de retorno

En caso de éxito, estas llamadas devuelven un valor no negativo que es el tamaño (en bytes) del valor de atributo extendido. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`E2BIG`

: El tamaño del valor de atributo es mayor que el tamaño máximo permitido; el atributo no se puede recuperar. Esto puede suceder en los sistemas de archivos que soportan valores de atributos muy grandes como NFSv4, por ejemplo.

`ENODATA`

: El atributo no existe, o el proceso no tiene acceso a este atributo.

`ENOTSUP`

: Los atributos extendidos no son compatibles con el sistema de archivos, o están deshabilitados.

`ERANGE`

: El `size` del buffer `value` es demasiado pequeño para mantener el resultado.

Además, también pueden ocurrir los errores documentados en `stat(2)`.

## Estándares

Linux.

## Historia

Linux 2.4, glibc 2.3.

## Ejemplos

Vea `listxattr(2)`.

## Véase también

`getfattr(1)`, `setfattr(1)`, `listxattr(2)`, `open(2)`, `removexattr(2)`, `setxattr(2)`, `stat(2)`, `symlink(7)`, `xattr(7)`
