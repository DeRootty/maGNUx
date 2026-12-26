# sched_yield(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_yield.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_yield.2`; SHA-256 `58efd68ef8b1017b83402c098a8394fbe2d787dc235f59f4d030f4666d22ad52`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sched_yield` - ceder el procesador

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sched.h>
```

```
int sched_yield(void);
```

## Descripción

`sched_yield()` hace que el hilo invocante ceda la CPU. El hilo pasa al final de la cola correspondiente a su prioridad estática y se ejecuta otro hilo.

## Valor de retorno

En caso de éxito, `sched_yield()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

En la implementación de Linux, `sched_yield()` siempre tiene éxito.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001 (pero opcional). `POSIX.1`-2008.

Antes de POSIX.1-2008, los sistemas en los que estaba disponible `sched_yield()` definían `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Advertencias

`sched_yield()` está destinado a políticas de planificación en tiempo real (`SCHED_FIFO` o `SCHED_RR`). Su uso con políticas de planificación no deterministas como `SCHED_OTHER` no está especificado y muy probablemente indica un defecto de diseño en la aplicación.

Si el hilo invocante es el único hilo en la lista de máxima prioridad en ese momento, seguirá ejecutándose después de una llamada a `sched_yield()`.

Evítese invocar `sched_yield()` innecesaria o inadecuadamente (por ejemplo, mientras el invocante aún retenga recursos que necesitan otros hilos que pueden ser planificados), pues ello provocará cambios de contexto innecesarios que degradarán el rendimiento del sistema.

## Véase también

`sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
