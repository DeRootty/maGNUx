# PR_GET_AUXV(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_AUXV.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_AUXV.2const`; SHA-256 `13829030cd2219537f3adbe0b161f7b7919943042a5ccbfd971ead4108cb51e1`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_AUXV` - conseguir el vector auxiliar

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(size_t size;
          PR_GET_AUXV, void auxv[size], unsigned long size, 0L, 0L);
```

## Descripción

Consiga el vector auxiliar (auxv) en el búfer apuntado por `auxv`, cuyo tamaño es dado por `size`.

Si el búfer no es lo suficientemente largo para el vector auxiliar completo, la copia será truncada.

## Valor de retorno

En caso de éxito, esta llamada devuelve el tamaño completo del vector auxiliar. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `auxv` es una dirección inválida.

## Estándares

Linux.

## Historia

Linux 6.4.

## Véase también

`prctl(2)`
