# sched_rr_get_interval(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_rr_get_interval.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_rr_get_interval.2`; SHA-256 `0fb9e4b7511bf1771f64e7fb0fadabdb85458c7af5618109f124f022558785e6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_rr_get_interval` - obtener el intervalo `SCHED_RR` para el proceso llamado

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>
```

```
int sched_rr_get_interval(pid_t pid, struct timespec *tp);
```

## Descripción

`sched_rr_get_interval()` escribe en la estructura `timespec(3)` señalada por `tp` el cuantono de tiempo de la rotulación para el proceso identificado por `pid`. El proceso especificado debe estar funcionando bajo la política de programación `SCHED_RR`.

Si `pid` es cero, el plazo para el proceso invocante se escribe en ``tp*.

## Valor de retorno

En caso de éxito, `sched_rr_get_interval()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Problema con la copia de información al espacio de usuario.

`EINVAL`

: Invalid `pid`.

`ENOSYS`

: La llamada al sistema aún no se implementa (sólo en núcleos antiguos).

`ESRCH`

: No se pudo encontrar un proceso con el ID `pid`.

## Versiones

### Linux

Linux 3.9 agregó un nuevo mecanismo para ajustar (y visualizar) el quantum `SCHED_RR`: el archivo `/proc/sys/kernel/sched_rr_timeslice_ms` expone el quantum como un valor milisegundo, cuyo valor por defecto es 100. Escribir 0 a este archivo reasienta el quantum al valor predeterminado.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

### Linux

`POSIX` no especifica ningún mecanismo para controlar el tamaño del cuantum de tiempo de la ronja redonda. Los núcleos Linux más antiguos proporcionan un método (noportable) de hacer esto. El cuántico puede ser controlado ajustando el valor agradable del proceso (ver `setpriority(2)`). Asignar un negativo (es decir, alto) buenos resultados de valor en un quántico más largo; asignar un positivo (es decir, bajo) buenos resultados de valor en un cuántico más corto. El quántico predeterminado es 0.1 segundos; el grado en que cambiar el valor agradable afecta el cuántico ha variado un poco a través de versiones del kernel. Este método de ajuste del cuántico se removió comenzando con Linux 2.6.24.

## Notas

`POSIX` sistemas en los que `sched_rr_get_interval()` está disponible definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Véase también

`timespec(3)`, `sched(7)`
