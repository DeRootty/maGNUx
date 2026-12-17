# sync(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sync.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sync.2`; SHA-256 `92d9b84ae6b27d617198bde767a82e265a75e381d76980340a3a6b81b5d5dc53`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sync, syncfs` - comprometer caches de sistema de archivos en disco

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
void sync(void);
```

```
int syncfs(int fd);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sync()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

`syncfs()`:

```


    _GNU_SOURCE
```

## Descripción

`sync()` hace que todas las modificaciones pendientes a los metadatos de sistemas de archivos y los datos de archivos caché sean escritos a los sistemas de archivos subyacentes.

`syncfs()` es como `sync()`, pero sincroniza sólo el sistema de archivos que contiene el archivo a que se refiere el descriptor de archivo abierto `fd`.

## Valor de retorno

`syncfs()` devuelve 0 sobre el éxito; en error, devuelve -1 y establece `errno` para indicar el error.

## Errores

`sync()` siempre tiene éxito.

`syncfs()` puede fallar por al menos las siguientes razones:

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EIO`

: Se produjo un error durante la sincronización. Este error puede relacionarse con datos escritos a cualquier archivo en el sistema de archivos, o en metadatos relacionados con el propio sistema de archivos.

`ENOSPC`

: El espacio de disco se agotó mientras se sincronizaba.

`ENOSPC`

`EDQUOT`

: Los datos se redactaron en un archivo `NFS` u otro sistema de archivos que no asigna espacio en el momento de una llamada al sistema `write(2)`, y algunos escritos anteriores fallaron debido a un espacio de almacenamiento insuficiente.

## Versiones

Según la especificación estándar (es decir, `POSIX.1`), `sync()` programa los escritos, pero puede volver antes de que se haga la escritura real. Sin embargo Linux espera las concluciones I/O, y por lo tanto `sync()` o `syncfs()` proporcionan las mismas garantías que `fsync()` llamó a cada archivo en el sistema o sistema de archivos respectivamente.

## Estándares

`sync()`

: `POSIX.1`-2024.

`syncfs()`

: Linux.

## Historia

`sync()`

: `POSIX.1`-2001, SVr4, 4.3BSD.

`syncfs()`

: Linux 2.6.39, glibc 2.14.

Desde glibc 2.2.2, el prototipo Linux para `sync()` se encuentra como se indica más arriba, siguiendo los diferentes estándares. En glibc 2.2.1 y antes, fue "int sync(void)", y `sync()` siempre regresó 0.

En versiones del kernel de mainline antes de Linux 5.8, `syncfs()` fallará sólo cuando se apruebe un descriptor de archivos mal (`EBADF`). Como Linux 5.8, `syncfs()` también reportará un error si uno o más inodes no se han escrito desde la última llamada `syncfs()`.

## Fallos

Antes de Linux 1.3.20, Linux no esperaba que I/O se completara antes de regresar.

## Véase también

`sync(1)`, `fdatasync(2)`, `fsync(2)`
