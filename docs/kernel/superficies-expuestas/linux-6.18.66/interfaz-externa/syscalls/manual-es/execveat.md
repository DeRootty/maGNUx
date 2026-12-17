# execveat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/execveat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Google, Inc.; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/execveat.2`; SHA-256 `c04faec4b9559a677a4c55f409fcd0673d4e05294aa8bb47f5da28abf5bb9ad1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`execveat` - ejecutar programa relativo a un descriptor de ficheros directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/fcntl.h>      /* Definition of AT_* constants */
#include <unistd.h>
```

```
int execveat(int dirfd, const char *path,
             char *const _Nullable argv[],
             char *const _Nullable envp[],
             int flags);
```

## Descripción

La llamada al sistema `execveat()` ejecuta el programa a que se refiere la combinación de `dirfd` y `path`. Funciona exactamente de la misma manera que `execve(2)`, excepto las diferencias descritas en esta página manual.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `execve(2)` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `execve(2)`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

Si `path` es una cadena vacía y se especifica el indicador `AT_EMPTY_PATH`, entonces el descriptor de archivos `dirfd` especifica el archivo a ejecutar (es decir, `dirfd` se refiere a un archivo ejecutable, en lugar de un directorio).

El argumento `flags` es una máscara de bits que puede incluir cero o más de las siguientes indicadores:

`AT_EMPTY_PATH`

: Si `path` es una cadena vacía, operen en el archivo a que se refiere `dirfd` (que puede haber sido obtenido utilizando el indicador `open(2)` `O_PATH`).

`AT_SYMLINK_NOFOLLOW`

: Si el archivo identificado por `dirfd` y un no-`NULL` `path` es un enlace simbólico, entonces la llamada falla con el error `ELOOP`.

## Valor de retorno

En caso de éxito, `execveat()` no regresa. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los mismos errores que se producen para `execve(2)` también pueden ocurrir para `execveat()`. Los siguientes errores adicionales pueden ocurrir para `execveat()`:

`path`

: es relativo pero `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivos válido.

`EINVAL`

: Bandera inválida especificada en `flags`.

`ELOOP`

: `flags` incluye `AT_SYMLINK_NOFOLLOW` y el archivo identificado por `dirfd` y un no-`NULL` `path` es un enlace simbólico.

`ENOENT`

: El programa identificado por `dirfd` y `path` requiere el uso de un programa de intérprete (como un script que comienza con "#!"), pero el descriptor de archivos `dirfd` fue abierto con el `O_CLOEXEC` indicador, con el resultado de que el archivo del programa es inaccesible para el intérprete lanzado. `BUGS`.

`ENOTDIR`

: `path` es relativo y `dirfd` es un descriptor de archivos que se refiere a un archivo que no sea un directorio.

## Estándares

Linux.

## Historia

Linux 3.19, glibc 2.34.

## Notas

Además de las razones explicadas en `openat(2)`, también se necesita la llamada al sistema `execveat()` para permitir que `fexecve(3)` sea implementada en sistemas que no tienen montado el sistema de archivos `/proc`.

Cuando se le pide ejecutar un archivo script, `argv[0]` que se pasa al intérprete del script es una cadena del formulario `/dev/fd/N` o `/dev/fd/N/P`, donde `N` es el número del descriptor de archivo pasado a través del `dirfd` argumentación. Una cadena de la primera forma ocurre cuando `AT_EMPTY_PATH` se emplea. Una cadena de la segunda forma ocurre cuando el script se especifica a través de ambos `dirfd` y `path`; en este caso, `P` es el valor dado en `path`.

Por las mismas razones descritas en `fexecve(3)`, el idioma natural al usar `execveat()` es establecer el indicador de cerca en el sitio `dirfd`. (Pero véase `BUGS`.)

## Fallos

El error `ENOENT` descrito anteriormente significa que no es posible establecer el indicador de cerca en el descriptor de archivo dada a una llamada del formulario:

```
execveat(fd, "", argv, envp, AT_EMPTY_PATH);
```

Sin embargo, la incapacidad de establecer el indicador de close-on-exec significa que un descriptor de archivo que se refiere al script se filtra a través del script en sí. Además de desperdiciar un descriptor de archivos, esta fuga puede llevar a la agotamiento de los archivos-descriptores en escenarios donde los scripts emplean recursivamente `execveat()`.

## Véase también

`execve(2)`, `openat(2)`, `fexecve(3)`
