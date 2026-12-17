# lookup_dcookie(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/lookup_dcookie.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, John Levon <levon@movementarian.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/lookup_dcookie.2`; SHA-256 `b2764c4fc302da2cc700d9b656399167849173e24bfa465cdfc8b6df34259943`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`lookup_dcookie` - devolver el camino de entrada del directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(size_t size;
            SYS_lookup_dcookie, uint64_t cookie, char buffer[size],
            size_t size);
```

`Note`: glibc no proporciona envoltura para `lookup_dcookie()`, necesitando el uso de `syscall(2)`.

## Descripción

Busque la ruta completa de la entrada del directorio especificada por el valor `cookie`. La cookie es un identificador opaco que identifica una entrada de directorio particular. El búfer dado está lleno con la ruta completa de la entrada del directorio.

Para `lookup_dcookie()` volver con éxito, el núcleo debe mantener una referencia de cookie a la entrada del directorio.

## Valor de retorno

En caso de éxito, `lookup_dcookie()` devuelve la longitud de la cadena de ruta copiada en el búfer. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: El búfer no era válido.

`EINVAL`

: El núcleo no tiene registros de entrada de cookie/directorio registrados en el momento de la búsqueda, o la cookie no se refiere a una entrada válida del directorio.

`ENAMETOOLONG`

: El nombre no podía encajar en el búfer.

`ENOMEM`

: El núcleo no pudo asignar memoria para el búfer temporal que sostiene el camino.

`EPERM`

: El proceso no tiene la capacidad `CAP_SYS_ADMIN` necesaria para buscar valores de cookies.

`ERANGE`

: El búfer no era lo suficientemente grande para mantener el camino de la entrada del directorio.

## Estándares

Linux.

## Historia

Linux 2.5.43.

El error `ENAMETOOLONG` se agregó en Linux 2.5.70.

## Notas

`lookup_dcookie()` es una llamada para el sistema de usos especiales, actualmente utilizada sólo por el perfilr `oprofile(1)`. Se basa en un controlador de núcleo para registrar cookies para las entradas del directorio.

El camino devuelto puede ser sufijado por la cadena " (suprimido)" si se ha eliminado la entrada del directorio.

## Véase también

`oprofile(1)`
