# lookup_dcookie(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/lookup_dcookie.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, John Levon <levon@movementarian.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/lookup_dcookie.2`; SHA-256 `b2764c4fc302da2cc700d9b656399167849173e24bfa465cdfc8b6df34259943`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`lookup_dcookie` - devolver la ruta de una entrada de directorio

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

Nota: glibc no proporciona una función envoltorio para `lookup_dcookie()`, por lo que debe usarse `syscall(2)`.

## Descripción

Busque la ruta completa de la entrada del directorio especificada por el valor `cookie`. La cookie es un identificador opaco que identifica inequívocamente una entrada de directorio concreta. El búfer proporcionado se rellena con su ruta completa.

Para que `lookup_dcookie()` tenga éxito, el kernel debe conservar todavía una referencia de cookie a la entrada de directorio.

## Valor de retorno

En caso de éxito, `lookup_dcookie()` devuelve la longitud de la cadena de ruta copiada en el búfer. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: El búfer no era válido.

`EINVAL`

: El kernel no tiene correspondencias registradas entre cookies y entradas de directorio al efectuar la consulta, o la cookie no hace referencia a una entrada de directorio válida.

`ENAMETOOLONG`

: El nombre no podía encajar en el búfer.

`ENOMEM`

: El kernel no pudo asignar memoria para el búfer temporal que contiene la ruta.

`EPERM`

: El proceso no tiene la capacidad `CAP_SYS_ADMIN` necesaria para buscar valores de cookies.

`ERANGE`

: El búfer no era suficientemente grande para contener la ruta de la entrada de directorio.

## Estándares

Linux.

## Historia

Linux 2.5.43.

El error `ENAMETOOLONG` se agregó en Linux 2.5.70.

## Notas

`lookup_dcookie()` es una llamada al sistema de uso específico que, según el original, solo utiliza el perfilador `oprofile(1)`. Depende de un controlador del kernel para registrar cookies de las entradas de directorio.

La ruta devuelta puede llevar el sufijo literal ` (deleted)` si se ha eliminado la entrada de directorio.

## Véase también

`oprofile(1)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
