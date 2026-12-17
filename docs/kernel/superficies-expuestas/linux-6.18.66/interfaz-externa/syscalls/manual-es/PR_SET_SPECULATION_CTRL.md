# PR_SET_SPECULATION_CTRL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_SPECULATION_CTRL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2018, Konrad Rzeszutek Wilk <konrad.wilk@oracle.com>; Copyright 2018, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_SPECULATION_CTRL.2const`; SHA-256 `65726947db53df39d1f68e59c4009b393c202dad3faf0c6a8787e9873f3f803f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_SPECULATION_CTRL` - establecer el estado de una falta de especulación para el hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_SPECULATION_CTRL, long misfeature, long val, 0L, 0L);
```

## Descripción

Establece el estado de la insignia de especulación especificada en `misfeature`. Los ajustes de especulación-comida son atributos per-tele.

Actualmente, `misfeature` debe ser uno de:

`PR_SPEC_STORE_BYPASS`

: Establece el estado de la tienda especulativa bypass falsificación.

`PR_SPEC_INDIRECT_BRANCH` (desde Linux 4.20)

: Establece el estado de la rama indirecta especulación de la infundición.

El argumento `val` se utiliza para entregar el valor de control, que es uno de los siguientes:

`PR_SPEC_ENABLE`

: La característica de especulación está activada, la mitigación está deshabilitada.

`PR_SPEC_DISABLE`

: La característica de especulación es deshabilitada, la mitigación está habilitada.

`PR_SPEC_FORCE_DISABLE`

: Igual que `PR_SPEC_DISABLE`, pero no se puede deshacer.

`PR_SPEC_DISABLE_NOEXEC` (desde Linux 5.1)

: Igual que `PR_SPEC_DISABLE`, pero el estado será despejado en `execve(2)`. Actualmente solo se admite para `PR_SPEC_STORE_BYPASS`.

La función de especulación también puede ser controlada por el parámetro de arranque `spec_store_bypass_disable`. Este parámetro puede hacer cumplir una política de sólo lectura que dará lugar a la llamada `prctl()` fallando con el error `ENXIO`. Para más detalles, consulte el archivo fuente del núcleo `Documentation/admin-guide/kernel-parameters.rst`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`ENODEV`

: El núcleo o `CPU` no soporta la especulación solicitada `misfeature`.

`ENXIO`

: El control de la falta de especulación seleccionada no es posible. Vea `PR_GET_SPECULATION_CTRL` para los campos de bits para determinar qué opción está disponible.

`EPERM`

: La especulación fue deshabilitada con `PR_SPEC_FORCE_DISABLE` y el callador trató de habilitarlo de nuevo.

`ERANGE`

: `misfeature` no es un valor válido.

## Estándares

Linux.

## Historia

Linux 4.17.

## Véase también

`prctl(2)`, `PR_GET_SPECULATION_CTRL(2const)`
