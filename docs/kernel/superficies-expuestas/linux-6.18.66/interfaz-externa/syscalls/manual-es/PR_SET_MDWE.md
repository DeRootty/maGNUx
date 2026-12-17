# PR_SET_MDWE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MDWE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MDWE.2const`; SHA-256 `a0f6b0b9872666115e78b105a5c6c78436962a1259c66a95957a70c53eb4ad64`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MDWE` - establecer la máscara de protección Memory-Deny-Write-Execute para el proceso invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MDWE, unsigned long mask, 0L, 0L, 0L);
```

## Descripción

Establece la máscara de protección Memory-Deny-Write-Execute del proceso invocante. Una vez que se establecen los bits de protección, no se pueden cambiar.

`mask` debe ser una máscara de bits de:

`PR_MDWE_REFUSE_EXEC_GAIN`

: Las nuevas cartografías de memoria no pueden ser ejecutables y no pueden ser ejecutables.

`PR_MDWE_NO_INHERIT (since Linux 6.6)`

: No propagar `MDWE` protección a procesos infantiles en `fork(2)`. La configuración de este bit requiere también fijar `PR_MDWE_REFUSE_EXEC_GAIN`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `mask` no es un valor válido.

## Estándares

Linux.

## Historia

Linux 6.3.

## Véase también

`prctl(2)`, `PR_GET_MDWE(2const)`
