# utime(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/utime.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/utime.2`; SHA-256 `29e06b440dc1282eaffaea97085d0d933bcc6e3638b3cacd9a1da7ce27166da6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`utime, utimes` - cambio de archivo último acceso y tiempos de modificación

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <utime.h>
```

```
int utime(const char *path,
          const struct utimbuf *_Nullable times);
```

```
#include <sys/time.h>
```

```
int utimes(const char *path,
          const struct timeval times[_Nullable 2]);
```

## Descripción

`Note:` aplicaciones modernas pueden preferir utilizar las interfaces descritas en `utimensat(2)`.

La llamada al sistema `utime()` cambia los tiempos de acceso y modificación del inodo especificado por `path` a los campos `actime` y `modtime` de `times` respectivamente. El tiempo de cambio de estado (ctime) se fijará en el momento actual, incluso si los sellos de otro tiempo no cambian.

Si `times` es `NULL`, entonces los tiempos de acceso y modificación del archivo se fijan en el momento actual.

Se permite cambiar los horarios cuando: ya sea el proceso tiene privilegios apropiados, o el ID de usuario efectivo equivale al ID de usuario del archivo, o `times` es `NULL` y el proceso tiene permiso de escritura para el archivo.

La estructura `utimbuf` es:

```
struct utimbuf {

    time_t actime;       /* access time */

    time_t modtime;      /* modification time */
};
```

La llamada al sistema `utime()` permite la especificación de los horarios con una resolución de 1 segundo.

La llamada al sistema `utimes()` es similar, pero el argumento `times` se refiere a un array en lugar de a una estructura. Los elementos de este array son `timeval` estructuras, que permiten una precisión de 1 microsegundo para especificar los tiempos. La estructura `timeval` es:

```
struct timeval {

    long tv_sec;        /* seconds */

    long tv_usec;       /* microseconds */
};
```

`times[0]` especifica el nuevo tiempo de acceso, y `times[1]` especifica el nuevo tiempo de modificación. Si `times` es `NULL`, entonces analógicamente a `utime()`, los tiempos de acceso y modificación del archivo se establecen a la hora actual.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se niega el permiso de búsqueda para uno de los directorios en el camino prefijo de `path` (ver también `path_resolution(7)`).

`EACCES`

: `times` es `NULL`, el identificador de usuario efectivo del callador no coincide con el propietario del archivo, el callador no tiene acceso a la escritura del archivo, y el callador no es privilegiado (Linux: no tiene la `CAP_DAC_OVERRIDE` o la capacidad `CAP_FOWNER`).

`EFAULT`

: `path` apunta a una dirección inválida.

`ENOENT`

: `path` no existe.

`EPERM`

: `times` no es `NULL`, el efectivo del callador `UID` no coincide con el propietario del archivo, y el callador no es privilegiado (Linux: no tiene la capacidad `CAP_FOWNER`).

`EROFS`

: `path` reside en un sistema de archivos sólo lectura.

## Estándares

`utime()`

: Ninguno.

`utimes()`

: `POSIX.1`-2024.

## Historia

`utime()`

: SVr4, `POSIX.1`-2001Obsoletos `POSIX.1`-2008. Retirada `POSIX.1`-2024.

`utimes()`

: 4.3BSD, `POSIX.1`-2001.

## Notas

Linux no permite cambiar las marcas de tiempo de un archivo inmutable ni establecer marcas distintas de la hora actual en un archivo de solo adición (append-only).

## Véase también

`chattr(1)`, `touch(1)`, `futimesat(2)`, `stat(2)`, `utimensat(2)`, `futimens(3)`, `futimes(3)`, `inode(7)`
