# setxattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setxattr.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-022.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

Los atributos extendidos son pares `name:value` asociados a inodos (archivos, directorios, enlaces simbólicos, etc.). Amplían los atributos normales asociados a todos los inodos del sistema, es decir, los datos de `stat(2)`. Véase `xattr(7)` para una descripción completa de estos conceptos.

`setxattr()` establece el valor `value` del atributo extendido identificado por `name` y asociado a la ruta `path` del sistema de archivos. El argumento `size` especifica el tamaño en bytes de `value`. Se permite un valor de longitud cero.

`lsetxattr()` funciona igual que `setxattr()` salvo en el caso de un enlace simbólico, en el que establece el atributo sobre el propio enlace en vez de sobre su destino.

`fsetxattr()` funciona igual que `setxattr()`, con la diferencia de que establece el atributo en el archivo abierto identificado por el descriptor `fd` que devuelve `open(2)`, en lugar de utilizar `path`.

El nombre del atributo es una cadena terminada en un byte nulo. `name` incluye un prefijo de espacio de nombres. Un mismo inodo puede tener asociados varios espacios de nombres disjuntos. El valor `value` es un bloque de datos arbitrarios de texto o binarios de la longitud especificada.

Por defecto, con `flags` igual a cero, se crea el atributo si no existe o se sustituye su valor si ya existe. Para cambiar este comportamiento puede especificarse en `flags` uno de los valores siguientes.

- `XATTR_CREATE`. Solo permite crear el atributo. Falla si ya existe un atributo con ese nombre.
- `XATTR_REPLACE`. Solo permite sustituir el valor. Falla si no existe el atributo con ese nombre.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EDQUOT`. Los límites de la cuota de disco dejan espacio insuficiente para almacenar el atributo extendido.
- `EEXIST`. Se especificó `XATTR_CREATE` y el atributo ya existe.
- `ENODATA`. Se especificó `XATTR_REPLACE` y el atributo no existe.
- `ENOSPC`. No queda espacio suficiente para almacenar el atributo extendido.
- `ENOTSUP`. El prefijo del espacio de nombres de `name` no es válido.
- `ENOTSUP`. El sistema de archivos no admite atributos extendidos o los tiene deshabilitados.
- `EPERM`. El archivo está marcado como inmutable o de solo adición (véase `FS_IOC_SETFLAGS(2const)`).
- `ERANGE`. El tamaño de `name` o de `value` supera un límite específico del sistema de archivos.

También pueden producirse los errores documentados en `stat(2)`.

## Estándares

Linux.

## Historia

Linux 2.4, glibc 2.3.

## Véase también

`getfattr(1)`, `setfattr(1)`, `getxattr(2)`, `listxattr(2)`, `open(2)`, `removexattr(2)`, `stat(2)`, `symlink(7)`, `xattr(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
