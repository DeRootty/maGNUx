# PR_TASK_PERF_EVENTS_DISABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_TASK_PERF_EVENTS_DISABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_TASK_PERF_EVENTS_DISABLE.2const`; SHA-256 `7e40113258c7c5361c5422d56ab5ba8d25b81f42f7cdd5b935e4abceb648c7ba`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_TASK_PERF_EVENTS_DISABLE, PR_TASK_PERF_EVENTS_ENABLE` - deshabilitar o habilitar contadores de rendimiento asociados al proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_TASK_PERF_EVENTS_DISABLE);
int prctl(PR_TASK_PERF_EVENTS_ENABLE);
```

## Descripción

`PR_TASK_PERF_EVENTS_DISABLE`

: Desactiva todos los contadores de rendimiento asociados al proceso llamante, independientemente de que hayan sido creados por este proceso o por otro. No afecta a los contadores de rendimiento creados por el proceso llamante para otros procesos.

`PR_TASK_PERF_EVENTS_ENABLE`

: La operación inversa de `PR_TASK_PERF_EVENTS_DISABLE`: habilita los contadores de rendimiento asociados al proceso llamante.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.6.31.

Las operaciones se llamaban originalmente `PR_TASK_PERF_COUNTERS_DISABLE` y `PR_TASK_PERF_COUNTERS_ENABLE`; se cambiaron sus nombres (conservando los mismos valores numéricos) en Linux 2.6.32.

## Véase también

`prctl(2)`

Para obtener más información sobre contadores de rendimiento, consulte el archivo fuente del kernel de Linux `tools/perf/design.txt`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
