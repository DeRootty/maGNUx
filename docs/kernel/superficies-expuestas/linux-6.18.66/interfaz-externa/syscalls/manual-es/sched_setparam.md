# sched_setparam(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setparam.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_setparam.2`; SHA-256 `c4d942a6072156258f560767b3ca7df61c45923153b5a35570ee4caa2643cb00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sched_setparam, sched_getparam` - establecer y obtener parámetros de planificación

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>
```

```
int sched_setparam(pid_t pid, const struct sched_param *param);
int sched_getparam(pid_t pid, struct sched_param *param);
```

```
struct sched_param {

    ...

    int sched_priority;

    ...
};
```

## Descripción

`sched_setparam()` establece los parámetros de planificación asociados a la política de planificación del hilo cuyo identificador se especifica en `pid`. Si `pid` es cero, se establecen los parámetros del hilo invocante. La interpretación del argumento `param` depende de la política de planificación del hilo identificado mediante `pid`. Véase `sched(7)` para una descripción de las políticas de planificación admitidas en Linux.

`sched_getparam()` obtiene los parámetros de planificación para el hilo identificado por `pid`. Si `pid` es cero, entonces se recuperan los parámetros del hilo invocante.

`sched_setparam()` comprueba la validez de `param` para la política de planificación del hilo. El valor `param->sched_priority` debe estar dentro del rango dado por `sched_get_priority_min(2)` y `sched_get_priority_max(2)`.

Para los privilegios y límites de recursos relacionados con la prioridad y la política de planificación, véase `sched(7)`.

Los sistemas POSIX en los que `sched_setparam()` y `sched_getparam()` están disponibles definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Valor de retorno

En caso de éxito, `sched_setparam()` y `sched_getparam()` devuelven 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Argumentos no válidos: `param` es `NULL` o `pid` es negativo.

`EINVAL`

: (`sched_setparam()`) El argumento `param` no tiene sentido para la política de planificación actual.

`EPERM`

: (`sched_setparam()`) El invocante carece de los privilegios adecuados (Linux: no tiene la capacidad `CAP_SYS_NICE`).

`ESRCH`

: El hilo cuyo ID es `pid` no se pudo encontrar.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Véase también

`getpriority(2)`, `gettid(2)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getaffinity(2)`, `sched_getscheduler(2)`, `sched_setaffinity(2)`, `sched_setattr(2)`, `sched_setscheduler(2)`, `setpriority(2)`, `capabilities(7)`, `sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
