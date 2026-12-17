# PR_SET_VMA(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_VMA.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2021, Colin Cross <ccross@google.com>; Copyright 2023, Nick Gregory <nick@nickgregory.me>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_VMA.2const`; SHA-256 `d7b1842fb7c563b2c667060f99ea638a05530800e5cc49829b0f89cf79370339`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_SET_VMA` - establecer un atributo para áreas de memoria virtual

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_VMA, long attr, unsigned long addr, unsigned long size,
          const char *_Nullable val);
```

## Descripción

Establece un atributo especificado en `attr` para áreas de memoria virtual a partir de la dirección especificada en `addr` y abarcando el tamaño especificado en `size`. `val` especifica el valor del atributo a ser fijado.

Tenga en cuenta que asignar un atributo a un área de memoria virtual podría evitar que se fusione con áreas de memoria virtual adyacentes debido a la diferencia en el valor de ese atributo.

Actualmente, `attr` debe ser uno de:

`PR_SET_VMA_ANON_NAME`

: Establecer un nombre para áreas de memoria virtual anónimas. `val` debe ser un puntero a una cadena de duración nula que contiene el nombre. La longitud del nombre incluyendo byte null no puede exceder 80 Bytes, si `val` es `NULL`, el nombre de las áreas de memoria virtual anónimas apropiadas se restablecerá. El nombre sólo puede contener caracteres ascii imprimibles (`isprint(3)`), excepto `'['`, `']'`, `'\'`, `'$'`, y `''`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `attr` no es un atributo válido.

`EINVAL`

: `addr` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 5.17.

## Véase también

`prctl(2)`
