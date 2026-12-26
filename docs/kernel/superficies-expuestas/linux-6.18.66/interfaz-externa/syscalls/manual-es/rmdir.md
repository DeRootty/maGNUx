# rmdir(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/rmdir.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/rmdir.2`; SHA-256 `dd39b24ddbca098b09b58c2f56dad0823989e2f3c8b2bd7221c95e210353a190`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`rmdir` - borrar un directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int rmdir(const char *path);
```

## Descripción

`rmdir()` elimina un directorio, que debe estar vacío.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: No se permitió el acceso de escritura al directorio que contiene `path`, o se denegó el permiso de búsqueda en uno de los directorios del prefijo de `path`. (Ver también `path_resolution(7)`.)

`EBUSY`

: `path` está actualmente en uso por el sistema o algún proceso que impide su eliminación. En Linux, esto significa que `path` se utiliza actualmente como punto de montaje o es el directorio raíz del proceso invocante.

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible del proceso.

`EINVAL`

: `path` tiene `.` como último componente.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: `path` era demasiado largo.

`ENOENT`

: Un componente de directorio en `path` no existe o es un enlace simbólico cuyo destino no existe.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOTDIR`

: `path`, o un componente utilizado como directorio en `path`, no es, de hecho, un directorio.

`ENOTEMPTY`

: `path` contiene entradas distintas a `.` y `..`; o, `path` tiene `..` como componente final. `POSIX.1` también permite `EEXIST` para esta condición.

`EPERM`

: El directorio que contiene `path` tiene establecido el bit sticky (`S_ISVTX`), el UID efectivo del proceso no coincide con el UID del archivo que se va a eliminar ni con el del directorio que lo contiene, y el proceso carece de privilegios (Linux: no tiene la capacidad `CAP_FOWNER`).

`EPERM`

: El sistema de archivos que contiene `path` no admite la eliminación de directorios.

`EROFS`

: `path` se refiere a un directorio en un sistema de archivos sólo lectura.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Fallos

Las deficiencias del protocolo subyacente de NFS pueden provocar la desaparición inesperada de directorios que todavía se están utilizando.

## Véase también

`rm(1)`, `rmdir(1)`, `chdir(2)`, `chmod(2)`, `mkdir(2)`, `rename(2)`, `unlink(2)`, `unlinkat(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
