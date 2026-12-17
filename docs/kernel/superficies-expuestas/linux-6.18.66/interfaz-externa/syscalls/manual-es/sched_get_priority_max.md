# sched_get_priority_max(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_get_priority_max.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_get_priority_max.2`; SHA-256 `057eae24f5b25dc24ff0742ce5d36066760bd2cd843405a28e390f707ada0eca`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_get_priority_max, sched_get_priority_min` - conseguir rango de prioridad estática

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>
```

```
int sched_get_priority_max(int policy);
int sched_get_priority_min(int policy);
```

## Descripción

`sched_get_priority_max()` devuelve el valor de prioridad máximo que se puede utilizar con el algoritmo de programación identificado por `policy`. `sched_get_priority_min()` devuelve el valor mínimo de prioridad que se puede utilizar con el algoritmo de programación identificado por `policy`. Apoyo `policy` valores `SCHED_FIFO`, `SCHED_RR`, `SCHED_OTHER`, `SCHED_BATCH`, `SCHED_IDLE`, y `SCHED_DEADLINE`. En ella se pueden encontrar más detalles sobre estas políticas `sched(7)`.

Los procesos con valores prioritarios numéricos superiores están programados antes de los procesos con valores prioritarios numéricos inferiores. Por lo tanto, el valor de retorno por `sched_get_priority_max()` será mayor que el valor de retorno por `sched_get_priority_min()`.

Linux permite el rango de prioridad estática 1 a 99 para las políticas `SCHED_FIFO` y `SCHED_RR`, y la prioridad 0 para las políticas restantes. No se pueden modificar los rangos de prioridad de programación para las diversas políticas.

La gama de prioridades de programación puede variar en otros sistemas `POSIX`, por lo que es una buena idea que las aplicaciones portátiles utilicen un rango de prioridad virtual y lo mapee al intervalo dado por `sched_get_priority_max()` y `sched_get_priority_min()`. `POSIX.1` requiere una difusión de al menos 32 entre el máximo y los valores mínimos para `SCHED_FIFO` y `SCHED_RR`.

`POSIX` sistemas en los que `sched_get_priority_max()` y `sched_get_priority_min()` están disponibles definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Valor de retorno

En caso de éxito, `sched_get_priority_max()` y `sched_get_priority_min()` devuelven el valor máximo/mínimo de prioridad para la política de programación nombrada. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El argumento `policy` no identifica una política definida de programación.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

## Véase también

`sched_getaffinity(2)`, `sched_getparam(2)`, `sched_getscheduler(2)`, `sched_setaffinity(2)`, `sched_setparam(2)`, `sched_setscheduler(2)`, `sched(7)`
