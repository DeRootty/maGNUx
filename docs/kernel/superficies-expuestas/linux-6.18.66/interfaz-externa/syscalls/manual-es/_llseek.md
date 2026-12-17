# _llseek(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/_llseek.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2007-2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/_llseek.2`; SHA-256 `d5f12899fdb30fa622e14ebd7a3108a1b5e6a30226628722d6312ad7ec05cb0a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`_llseek` - reposición read/write file offset

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS__llseek, unsigned int fd, unsigned long offset_high,
            unsigned long offset_low, loff_t *result,
            unsigned int whence);
```

## Descripción

La llamada al sistema `_llseek()` repone el offset de la descripción de archivo abierta asociada con el descriptor de archivo `fd` al valor

: (`offset_high` << 32) | `offset_low`

Este nuevo offset es un offset de byte relativo al comienzo del archivo, el desplazamiento del archivo actual o el final del archivo, dependiendo de si `whence` es `SEEK_SET`, `SEEK_CUR`, o `SEEK_END`, respectivamente.

El nuevo desplazamiento del archivo se devuelve en el argumento `result`. El tipo `loff_t` es un tipo 64-bit firmado.

Esta llamada al sistema existe en varias plataformas 32-bit para apoyar la búsqueda de grandes offsets de archivos.

## Valor de retorno

Una vez terminado, `_llseek()` vuelve 0. De lo contrario, se devuelve un valor de -1 y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EFAULT`

: Problema con la copia de resultados al espacio de usuario.

`EINVAL`

: `whence` es inválido.

## Versiones

Probablemente quieras usar la función de envoltura `lseek(2)` en lugar.

## Estándares

Linux.

## Véase también

`llseek(3)`, `lseek(2)`, `open(2)`
