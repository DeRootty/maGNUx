# _llseek(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/_llseek.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2007-2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/_llseek.2`; SHA-256 `d5f12899fdb30fa622e14ebd7a3108a1b5e6a30226628722d6312ad7ec05cb0a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`_llseek` - reposicionar el desplazamiento de lectura/escritura del archivo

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

La llamada al sistema `_llseek()` reposiciona el desplazamiento de la descripción de archivo abierto asociada a `fd` según el valor

: `(offset_high << 32) | offset_low`

Este nuevo desplazamiento se expresa en bytes con respecto al comienzo del archivo, el desplazamiento actual o el final del archivo, según si `whence` es `SEEK_SET`, `SEEK_CUR` o `SEEK_END`, respectivamente.

El nuevo desplazamiento del archivo se devuelve en el argumento `result`. El tipo `loff_t` es un tipo entero con signo de 64 bits.

Esta llamada al sistema existe en varias plataformas de 32 bits para permitir el reposicionamiento a desplazamientos grandes de archivo.

## Valor de retorno

Si termina correctamente, `_llseek()` devuelve 0. En caso contrario, devuelve -1 y establece `errno` para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EFAULT`

: Problema con la copia de resultados al espacio de usuario.

`EINVAL`

: `whence` es inválido.

## Versiones

Probablemente prefiera utilizar la función envoltorio `lseek(2)`.

## Estándares

Linux.

## Véase también

`llseek(3)`, `lseek(2)`, `open(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
