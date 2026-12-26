# KEYCTL_SEARCH(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SEARCH.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SEARCH.2const`; SHA-256 `06570f343a975a15a8fdc038f41775bef0fb6dd314edad0593664ae777d39745`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SEARCH` - buscar una clave en un llavero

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

Busca una clave en un árbol de llaveros, devuelve su identificador y, opcionalmente, la enlaza a un llavero especificado.

El árbol en el que buscar se especifica pasando el identificador de su llavero raíz en `src`. La búsqueda se realiza recursivamente y en anchura.

Los argumentos `type` y `desc` especifican la clave buscada: `type` contiene el tipo de clave (cadena terminada en nulo de hasta 32 bytes, incluido el byte nulo final) y `desc` contiene la descripción de la clave (cadena terminada en nulo de hasta 4096 bytes, incluido el byte nulo final).

El llavero de origen debe conceder al invocante permiso `search`. Durante la búsqueda recursiva, solo se examinan los llaveros que le conceden ese permiso. Solo se pueden encontrar claves sobre las que el invocante tenga permiso `search`.

Si se encuentra la clave, la función devuelve su identificador.

Si se encuentra la clave y `dst` es distinto de cero, se enlaza la clave al llavero cuyo identificador especifica `dst`, sujeto a las mismas restricciones y reglas que `KEYCTL_LINK(2const)`. Si el llavero de destino ya contiene un enlace a una clave del mismo tipo y descripción, se sustituye ese enlace por otro a la clave encontrada por esta operación.

En lugar de identificadores de llaveros existentes válidos, el llavero de origen (`src`) y el de destino (`dst`) pueden especificarse mediante uno de los identificadores especiales de llavero enumerados en `KEYCTL_GET_KEYRING_ID(2const)`.

## Valor de retorno

En caso de éxito se devuelve el identificador de la clave encontrada.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: El tamaño de la descripción en `desc`, incluido el byte nulo final, superó los 4096 bytes.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_search(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_search(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
