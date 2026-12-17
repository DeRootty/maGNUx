# KEYCTL_SEARCH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SEARCH.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SEARCH.2const`; SHA-256 `06570f343a975a15a8fdc038f41775bef0fb6dd314edad0593664ae777d39745`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SEARCH` - buscar un llavero para una llave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_SEARCH, key_serial_t src,
             char *type, char *desc,
             unsigned long dst);
```

## Descripción

Busque una clave en un árbol de llave, devolviendo su ID y enlazando opcionalmente a una llave especificada.

El árbol que se debe buscar se especifica pasando el ID del llavero de la cabeza en `src`. La búsqueda se realiza pantalon primero y recursivamente.

Los argumentos `type` y `desc` especifican la clave que se debe buscar: `type` contiene el tipo clave (una cadena de caracteres null-terminated hasta 32 bytes en tamaño, incluyendo el byte null terminante), y `desc` contiene la descripción de la clave (una cadena de caracteres null-terminated hasta 4096 bytes en tamaño, incluyendo el byte null terminante).

El llavero de origen debe conceder permiso `search` al callador. Al realizar la búsqueda recursiva, sólo se buscarán llaveros que concedan el permiso de llamada `search`. Sólo se pueden encontrar las claves con las que el callador tiene permiso `search`.

Si se encuentra la clave, su ID se devuelve como resultado de la función.

Si la clave se encuentra y `dst` es nonzero, entonces, sujeto a las mismas limitaciones y reglas que `KEYCTL_LINK(2const)`, la clave está vinculada a la llave cuyo ID se especifica en `dst`. Si el llavero de destino especificado en `dst` ya contiene un enlace a una clave que tiene el mismo tipo y descripción, entonces ese enlace será desplazado por un enlace a la clave encontrada por esta operación.

En lugar de los documentos de identificación existentes, la fuente (`src`) y el destino (`dst`) pueden ser uno de los identificadores de llavero especiales enumerados en `KEYCTL_GET_KEYRING_ID(2const)`.

## Valor de retorno

En cuanto al éxito, la identificación de la clave que se encontró.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El tamaño de la descripción en `desc` (incluyendo el byte null terminante) superó 4096 bytes.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_search(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_search(3)`
