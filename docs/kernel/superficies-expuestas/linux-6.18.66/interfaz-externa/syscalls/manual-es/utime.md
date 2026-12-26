# utime(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/utime.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-022.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/utime.2`; SHA-256 `29e06b440dc1282eaffaea97085d0d933bcc6e3638b3cacd9a1da7ce27166da6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`utime`, `utimes` — cambiar las marcas de último acceso y última modificación de un archivo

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

**Nota.** Las aplicaciones modernas pueden preferir las interfaces descritas en `utimensat(2)`.

La llamada al sistema `utime()` asigna a las marcas de último acceso y última modificación del inodo indicado por `path` los valores de los campos `actime` y `modtime` de `times`, respectivamente. La marca del último cambio de estado (`ctime`) se actualiza a la hora actual aunque las otras marcas no cambien.

Si `times` es `NULL`, ambas marcas de acceso y modificación del archivo se fijan en la hora actual.

Se permite modificar las marcas si se cumple cualquiera de estas condiciones.

- El proceso dispone de los privilegios adecuados.
- El ID de usuario efectivo coincide con el ID de usuario del archivo.
- `times` es `NULL` y el proceso tiene permiso de escritura sobre el archivo.

La estructura `utimbuf` tiene la siguiente forma.

```
struct utimbuf {

    time_t actime;       /* access time */

    time_t modtime;      /* modification time */
};
```

La llamada al sistema `utime()` permite especificar marcas de tiempo con una resolución de un segundo.

La llamada al sistema `utimes()` es similar, pero su argumento `times` hace referencia a un vector de estructuras `timeval`. Estas permiten especificar las marcas con una precisión de un microsegundo. La estructura `timeval` tiene la siguiente forma.

```
struct timeval {

    long tv_sec;        /* seconds */

    long tv_usec;       /* microseconds */
};
```

`times[0]` especifica la nueva hora de acceso y `times[1]` la nueva hora de modificación. Si `times` es `NULL`, ambas se fijan en la hora actual, como en `utime()`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EACCES`. Se deniega el permiso de búsqueda en alguno de los directorios del prefijo de `path` (véase también `path_resolution(7)`).
- `EACCES`. `times` es `NULL`, el UID efectivo del invocante no coincide con el del propietario del archivo, el invocante carece de acceso de escritura al archivo y tampoco tiene privilegios (en Linux, carece tanto de `CAP_DAC_OVERRIDE` como de `CAP_FOWNER`).
- `EFAULT`. `path` apunta a una dirección inválida.
- `ENOENT`. `path` no existe.
- `EPERM`. `times` es distinto de `NULL`, el UID efectivo del invocante no coincide con el del propietario del archivo y el invocante carece de privilegios (en Linux, de la capacidad `CAP_FOWNER`).
- `EROFS`. `path` se encuentra en un sistema de archivos de solo lectura.

## Estándares

`utime()`

: Ninguno.

`utimes()`

: `POSIX.1`-2024.

## Historia

- `utime()`. SVr4 y POSIX.1-2001. POSIX.1-2008 la declaró obsoleta y POSIX.1-2024 la retiró.
- `utimes()`. 4.3BSD y POSIX.1-2001.

## Notas

Linux no permite cambiar las marcas de tiempo de un archivo inmutable ni establecer marcas distintas de la hora actual en un archivo de solo adición (append-only).

## Véase también

`chattr(1)`, `touch(1)`, `futimesat(2)`, `stat(2)`, `utimensat(2)`, `futimens(3)`, `futimes(3)`, `inode(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
