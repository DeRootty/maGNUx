# execveat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/execveat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Google, Inc.; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/execveat.2`; SHA-256 `c04faec4b9559a677a4c55f409fcd0673d4e05294aa8bb47f5da28abf5bb9ad1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`execveat` — ejecutar un programa con relación a un descriptor de archivo de directorio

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

La llamada al sistema `execveat()` ejecuta el programa al que hace referencia la combinación de `dirfd` y `path`. Funciona exactamente igual que `execve(2)`, salvo por las diferencias descritas en esta página.

Si `path` es una ruta relativa, se interpreta con relación al directorio al que hace referencia el descriptor de archivo `dirfd` (en lugar de hacerlo con relación al directorio de trabajo actual del proceso invocante, como hace `execve(2)` con una ruta relativa).

Si `path` es una ruta relativa y `dirfd` tiene el valor especial `AT_FDCWD`, entonces `path` se interpreta con relación al directorio de trabajo actual del proceso invocante (como en `execve(2)`).

Si `path` es una ruta absoluta, se ignora `dirfd`.

Si `path` es una cadena vacía y se especifica el indicador `AT_EMPTY_PATH`, el descriptor de archivo `dirfd` especifica el archivo que se va a ejecutar (es decir, `dirfd` hace referencia a un archivo ejecutable, no a un directorio).

El argumento `flags` es una máscara de bits que puede incluir cero o más de los siguientes indicadores:

`AT_EMPTY_PATH`

: Si `path` es una cadena vacía, operar sobre el archivo al que hace referencia `dirfd` (que pudo haberse obtenido mediante el indicador `O_PATH` de `open(2)`).

`AT_SYMLINK_NOFOLLOW`

: Si el archivo identificado mediante `dirfd` y un `path` distinto de `NULL` es un enlace simbólico, la llamada falla con el error `ELOOP`.

## Valor de retorno

En caso de éxito, `execveat()` no retorna. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Los mismos errores que se pueden producir con `execve(2)` pueden producirse con `execveat()`. Además, pueden producirse los siguientes:

- `path` es una ruta relativa, pero `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido. (El original no identifica el código de error para este caso).

`EINVAL`

: Se especificó un indicador inválido en `flags`.

`ELOOP`

: `flags` incluye `AT_SYMLINK_NOFOLLOW` y el archivo identificado mediante `dirfd` y un `path` distinto de `NULL` es un enlace simbólico.

`ENOENT`

: El programa identificado mediante `dirfd` y `path` requiere utilizar un programa intérprete (como un script que comienza por «#!»), pero el descriptor de archivo `dirfd` fue abierto con el indicador `O_CLOEXEC`, por lo que el archivo del programa resulta inaccesible al intérprete iniciado. Véase Fallos.

`ENOTDIR`

: `path` es una ruta relativa y `dirfd` es un descriptor de archivo que hace referencia a un archivo que no es un directorio.

## Estándares

Linux.

## Historia

Linux 3.19, glibc 2.34.

## Notas

Además de las razones explicadas en `openat(2)`, la llamada al sistema `execveat()` también es necesaria para permitir que se implemente `fexecve(3)` en sistemas que no tienen montado el sistema de archivos `/proc`.

Al solicitar la ejecución de un archivo de script, el `argv[0]` que se pasa al intérprete del script es una cadena de la forma `/dev/fd/N` o `/dev/fd/N/P`, donde `N` es el número del descriptor de archivo que se pasa mediante el argumento `dirfd`. Se utiliza la primera forma cuando se emplea `AT_EMPTY_PATH`. La segunda aparece cuando se especifica el script mediante ambos argumentos, `dirfd` y `path`; en ese caso, `P` es el valor dado en `path`.

Por las mismas razones descritas en `fexecve(3)`, la forma idiomática de utilizar `execveat()` consiste en establecer el indicador de cierre al ejecutar (close-on-exec) en `dirfd`. (Pero véase Fallos.)

## Fallos

El error `ENOENT` descrito anteriormente significa que no es posible establecer el indicador de cierre al ejecutar en el descriptor de archivo que se pasa a una llamada de la forma:

```
execveat(fd, "", argv, envp, AT_EMPTY_PATH);
```

Sin embargo, la imposibilidad de establecer ese indicador significa que el descriptor de archivo correspondiente al script se filtra al propio script. Además de desperdiciar un descriptor, esta fuga puede provocar el agotamiento de descriptores de archivo cuando los scripts utilizan `execveat()` recursivamente.

## Véase también

`execve(2)`, `openat(2)`, `fexecve(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
