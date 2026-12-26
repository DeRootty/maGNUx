# KEYCTL_DESCRIBE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_DESCRIBE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_DESCRIBE.2const`; SHA-256 `6d00721de46caa4ca99c2d01563d8c0fd5b91b93bc8e7e7c8987a072b5c79d5e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_DESCRIBE` - describir una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(size_t size;
             SYS_keyctl, KEYCTL_DESCRIBE, key_serial_t key,
             char desc[_Nullable size], size_t size);
```

## Descripción

Obtiene una cadena que describe los atributos de una clave especificada.

El identificador de la clave se especifica en `key`. La cadena descriptiva se devuelve en el búfer apuntado por `desc`; `size` especifica su tamaño en bytes.

La clave debe conceder al invocante el permiso `view`.

La cadena devuelta termina en un byte nulo y contiene la siguiente información sobre la clave:

`type`;`uid`;`gid`;`perm`;`description`

En lo anterior, `type` y `description` son cadenas, `uid` y `gid` son cadenas decimales y `perm` es una máscara de permisos hexadecimal. La cadena descriptiva se escribe con este formato:

```
%s;%d;%d;%08x;%s
```

**Nota:** se pretende que la cadena descriptiva pueda ampliarse en futuras versiones del kernel. En particular, el original indica que el campo `description` no contendrá puntos y coma; debe analizarse desde el final de la cadena hacia atrás para hallar el último punto y coma. Así podrán añadirse campos delimitados por puntos y coma en futuras versiones.

Solo se intenta escribir en el búfer cuando `desc` no es `NULL` y su tamaño es suficiente para alojar la cadena descriptiva, incluido el byte nulo final. Para saber si el búfer era demasiado pequeño, compruébese si el valor devuelto por la operación es mayor que `size`.

> Nota de cotejo: un comentario FIXME del roff advierte que el kernel no impone la ausencia de puntos y coma en la descripción; no debe interpretarse la intención indicada en el texto como garantía de validación.

## Valor de retorno

En caso de éxito se devuelve el tamaño de la descripción, incluido el byte nulo final, independientemente del tamaño del búfer proporcionado.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_describe(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_describe(3)`, `keyctl_describe_alloc(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
