# sched_rr_get_interval(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_rr_get_interval.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_rr_get_interval.2`; SHA-256 `0fb9e4b7511bf1771f64e7fb0fadabdb85458c7af5618109f124f022558785e6`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sched_rr_get_interval` - obtener el intervalo `SCHED_RR` para el proceso indicado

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

`sched_rr_get_interval()` escribe en la estructura `timespec(3)` apuntada por `tp` el cuanto de tiempo de la planificación por turnos (round-robin) del proceso identificado por `pid`. El proceso especificado debe ejecutarse bajo la política de planificación `SCHED_RR`.

Si `pid` es cero, se escribe en `*tp` el cuanto de tiempo del proceso llamante.

## Valor de retorno

En caso de éxito, `sched_rr_get_interval()` devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EFAULT`

: Problema con la copia de información al espacio de usuario.

`EINVAL`

: `pid` no válido.

`ENOSYS`

: La llamada al sistema aún no está implementada (solo en núcleos bastante antiguos).

`ESRCH`

: No se pudo encontrar un proceso con el ID `pid`.

## Versiones

### Linux

Linux 3.9 añadió un nuevo mecanismo para ajustar (y consultar) el cuanto de tiempo de `SCHED_RR`: el archivo `/proc/sys/kernel/sched_rr_timeslice_ms` expone el cuanto como un valor en milisegundos, cuyo valor predeterminado es 100. Escribir 0 en este archivo restablece el cuanto a su valor predeterminado.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

### Linux

`POSIX` no especifica ningún mecanismo para controlar la duración del cuanto de tiempo de la planificación por turnos. Los núcleos Linux más antiguos proporcionan un método no portable para ello: el cuanto puede controlarse ajustando el valor nice del proceso (véase `setpriority(2)`). Asignar un valor nice negativo (es decir, de prioridad alta) produce un cuanto más largo; asignar un valor nice positivo (es decir, de prioridad baja) produce uno más corto. El cuanto predeterminado es de 0,1 segundos; el grado en que modificar el valor nice afecta al cuanto ha variado algo entre versiones del núcleo. Este método de ajuste se eliminó a partir de Linux 2.6.24.

## Notas

Los sistemas `POSIX` en los que `sched_rr_get_interval()` está disponible definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Véase también

`timespec(3)`, `sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
