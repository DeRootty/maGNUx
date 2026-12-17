# sched_setparam(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_setparam.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_setparam.2`; SHA-256 `c4d942a6072156258f560767b3ca7df61c45923153b5a35570ee4caa2643cb00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sched_setparam, sched_getparam` - establecer y obtener parámetros de programación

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

`sched_setparam()` establece los parámetros de programación asociados a la política de programación del hilo cuyo ID de hilo se especifica en `pid`. Si `pid` es cero, se establecen los parámetros del hilo invocante. La interpretación del argumento `param` depende de la política de programación del hilo identificada por `pid`. Ver `sched(7)` para una descripción de las políticas de programación apoyadas bajo Linux.

`sched_getparam()` recupera los parámetros de programación para el hilo identificado por `pid`. Si `pid` es cero, entonces se recuperan los parámetros del hilo invocante.

`sched_setparam()` revisa la validez de `param` para la política de programación del hilo. El valor `param->sched_priority` debe estar dentro del rango dado por `sched_get_priority_min(2)` y `sched_get_priority_max(2)`.

Para un debate sobre los privilegios y los límites de recursos relacionados con la programación de prioridades y políticas, véase `sched(7)`.

`POSIX` sistemas en los que `sched_setparam()` y `sched_getparam()` están disponibles definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Valor de retorno

En caso de éxito, `sched_setparam()` y `sched_getparam()` volver 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Discusiones inválidas: `param` es `NULL` o `pid` es negativo

`EINVAL`

: (`sched_setparam()`) El argumento `param` no tiene sentido para la actual política de programación.

`EPERM`

: (`sched_setparam()`) El callador no tiene privilegios apropiados (Linux: no tiene la capacidad `CAP_SYS_NICE`).

`ESRCH`

: El hilo cuyo ID es `pid` no se pudo encontrar.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Véase también

`getpriority(2)`, `gettid(2)`, `nice(2)`, `sched_get_priority_max(2)`, `sched_get_priority_min(2)`, `sched_getaffinity(2)`, `sched_getscheduler(2)`, `sched_setaffinity(2)`, `sched_setattr(2)`, `sched_setscheduler(2)`, `setpriority(2)`, `capabilities(7)`, `sched(7)`
