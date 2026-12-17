# PR_GET_SPECULATION_CTRL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_SPECULATION_CTRL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2018, Konrad Rzeszutek Wilk <konrad.wilk@oracle.com>; Copyright 2018, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_SPECULATION_CTRL.2const`; SHA-256 `456bd1712b0a915393dce2623f02542ad6355c33b71f77d5b843fe3c52bc4b34`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_SPECULATION_CTRL` - conseguir el estado de una falta de especulación para el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_SPECULATION_CTRL, long misfeature, 0L, 0L, 0L);
```

## Descripción

Devuelve el estado de la fea de especulación especificada en `misfeature`.

Actualmente, `misfeature` debe ser uno de:

`PR_SPEC_STORE_BYPASS`

: Obtenga el estado de la tienda especulativa bypass falsificación.

`PR_SPEC_INDIRECT_BRANCH` (desde Linux 4.20)

: Obtenga el estado de la rama indirecta especulación de la falta de fuerza.

El valor de retorno utiliza bits 0-4 con el siguiente significado:

`PR_SPEC_PRCTL`

: La mitigación puede ser controlada por hilo por `PR_SET_SPECULATION_CTRL(2const)`.

`PR_SPEC_ENABLE`

: La característica de especulación está activada, la mitigación está deshabilitada.

`PR_SPEC_DISABLE`

: La característica de especulación es deshabilitada, la mitigación está habilitada.

`PR_SPEC_FORCE_DISABLE`

: Igual que `PR_SPEC_DISABLE` pero no se puede deshacer.

`PR_SPEC_DISABLE_NOEXEC` (desde Linux 5.1)

: Igual que `PR_SPEC_DISABLE`, pero el estado será despejado en `execve(2)`.

Si todas las bits son 0, entonces el `CPU` no se ve afectado por la falta de especulación.

Si se establece `PR_SPEC_PRCTL`, entonces se puede controlar la mitigación por hilo. Si no se establece, `PR_SET_SPECULATION_CTRL(2const)` para la infusión de especulación fallará.

## Valor de retorno

En caso de éxito, `PR_GET_SPECULATION_CTRL` devuelve el valor no negativo descrito anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`ENODEV`

: El núcleo o `CPU` no soporta la especulación solicitada `misfeature`.

## Estándares

Linux.

## Historia

Linux 4.17.

## Véase también

`prctl(2)`, `PR_SET_SPECULATION_CTRL(2const)`
