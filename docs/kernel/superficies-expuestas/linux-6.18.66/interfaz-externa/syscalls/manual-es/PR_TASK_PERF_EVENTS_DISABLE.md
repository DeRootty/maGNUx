# PR_TASK_PERF_EVENTS_DISABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_TASK_PERF_EVENTS_DISABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_TASK_PERF_EVENTS_DISABLE.2const`; SHA-256 `7e40113258c7c5361c5422d56ab5ba8d25b81f42f7cdd5b935e4abceb648c7ba`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_TASK_PERF_EVENTS_DISABLE, PR_TASK_PERF_EVENTS_ENABLE` - deshabilitar o habilitar contadores de rendimiento adjuntos al proceso invocante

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

: Desactivar todos los contadores de rendimiento adjuntos al proceso de convocatoria, independientemente de si los contadores fueron creados por este proceso u otro proceso. Los contadores de rendimiento creados por el proceso de convocatoria para otros procesos no son afectados.

`PR_TASK_PERF_EVENTS_ENABLE`

: El contrario de `PR_TASK_PERF_EVENTS_DISABLE`; habilitar contadores de rendimiento adjuntos al proceso invocante.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Linux 2.6.31.

Originalmente llamado `PR_TASK_PERF_COUNTERS_DISABLE` y `PR_TASK_PERF_COUNTERS_ENABLE`; renombrado (reteniendo el mismo valor numérico) en Linux 2.6.32.

## Véase también

`prctl(2)`

Para obtener más información sobre contadores de rendimiento, consulte el archivo fuente del kernel de Linux `tools/perf/design.txt`.
