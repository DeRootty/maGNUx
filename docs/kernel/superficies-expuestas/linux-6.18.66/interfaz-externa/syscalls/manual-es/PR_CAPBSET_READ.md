# PR_CAPBSET_READ(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAPBSET_READ.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAPBSET_READ.2const`; SHA-256 `c762b176c20d5c5f69cc2c6e9a71fb96b5d6c395194b2a8da4fff1657814a3c4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAPBSET_READ` - leer el set de atado de la capacidad del hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAPBSET_READ, long cap);
```

## Descripción

Regrese 1 si la capacidad especificada en `cap` está en el conjunto de atados de la capacidad del hilo invocante, o 0 si no lo es.

Las constantes de capacidad se definen en `<linux/capability.h>`.

El conjunto de fijación de la capacidad dicta si el proceso puede recibir la capacidad a través de la capacidad permitida de un archivo en una llamada posterior a `execve(2)`.

## Valor de retorno

En caso de éxito, esta llamada devuelve el valor booleano descrito anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `cap` no especifica una capacidad válida.

## Versiones

En la biblioteca `libcap(3)` se proporciona una interfaz de alto nivel en la parte superior de esta operación en forma de `cap_get_bound(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.25.

## Véase también

`prctl(2)`, `PR_CAPBSET_DROP(2const)`, `libcap(3)`, `cap_get_bound(3)`
