# getxattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getxattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Los atributos extendidos son pares `name`:`value` asociados a inodos (archivos, directorios, enlaces simbólicos, etc.). Amplían los atributos normales asociados a todos los inodos del sistema (es decir, los datos de `stat(2)`). En `xattr(7)` se ofrece una visión completa de los conceptos relativos a los atributos extendidos.

`getxattr()` recupera el valor del atributo extendido identificado por `name` y asociado a la ruta especificada por `path` en el sistema de archivos. El valor de atributo se coloca en el búfer apuntado por `value`; `size` especifica el tamaño de ese búfer. El valor de retorno de la llamada es el número de bytes depositados en `value`.

`lgetxattr()` es idéntico a `getxattr()`, excepto en el caso de un enlace simbólico, en cuyo caso se consulta el propio enlace, no el archivo al que apunta.

`fgetxattr()` es idéntico a `getxattr()`, salvo que se consulta el archivo abierto al que hace referencia `fd` (tal como lo devuelve `open(2)`), en lugar de `path`.

El nombre (`name`) de un atributo extendido es una cadena terminada en nulo. El nombre incluye un prefijo de espacio de nombres; puede haber varios espacios de nombres disjuntos asociados a un mismo inodo. El valor de un atributo extendido es un bloque de datos arbitrarios, textuales o binarios, asignado mediante `setxattr(2)`.

Si se especifica cero en `size`, estas llamadas devuelven el tamaño actual del atributo extendido indicado por su nombre (y dejan `value` intacto). Esto permite determinar el tamaño del búfer que debe proporcionarse en una llamada posterior. (Sin embargo, el valor del atributo puede cambiar entre ambas llamadas, por lo que sigue siendo necesario comprobar el estado de retorno de la segunda llamada.)

## Valor de retorno

En caso de éxito, estas llamadas devuelven un valor no negativo que es el tamaño (en bytes) del valor de atributo extendido. En caso de fallo se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`E2BIG`

: El tamaño del valor de atributo es mayor que el tamaño máximo permitido; el atributo no se puede recuperar. Esto puede suceder en los sistemas de archivos que soportan valores de atributos muy grandes como NFSv4, por ejemplo.

`ENODATA`

: El atributo indicado por su nombre no existe, o el proceso no tiene acceso a este atributo.

`ENOTSUP`

: El sistema de archivos no admite atributos extendidos, o están deshabilitados.

`ERANGE`

: El tamaño (`size`) del búfer `value` es demasiado pequeño para contener el resultado.

Además, también pueden ocurrir los errores documentados en `stat(2)`.

## Estándares

Linux.

## Historia

Linux 2.4, glibc 2.3.

## Ejemplos

Vea `listxattr(2)`.

## Véase también

`getfattr(1)`, `setfattr(1)`, `listxattr(2)`, `open(2)`, `removexattr(2)`, `setxattr(2)`, `stat(2)`, `symlink(7)`, `xattr(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
