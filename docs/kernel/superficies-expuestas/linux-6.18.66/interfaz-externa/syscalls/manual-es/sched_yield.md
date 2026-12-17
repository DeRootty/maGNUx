# sched_yield(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sched_yield.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright 1996, Markus Kuhn <mkuhn@acm.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/sched_yield.2`; SHA-256 `58efd68ef8b1017b83402c098a8394fbe2d787dc235f59f4d030f4666d22ad52`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sched_yield` - entregar el procesador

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

`sched_yield()` hace que el hilo invocante se renuncie a la `CPU`. El hilo se mueve al final de la cola por su prioridad estática y un nuevo hilo se ejecuta.

## Valor de retorno

En caso de éxito, `sched_yield()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

En la implementación de Linux, `sched_yield()` siempre tiene éxito.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001 (pero opcional). `POSIX.1`-2008.

Antes `POSIX.1`-2008, los sistemas en los que `sched_yield()` está disponible se definen `_POSIX_PRIORITY_SCHEDULING` en `<unistd.h>`.

## Advertencias

`sched_yield()` está destinado a utilizar con políticas de programación en tiempo real (es decir, `SCHED_FIFO` o `SCHED_RR`). Uso de `sched_yield()` con políticas de programación no determinativas como `SCHED_OTHER` no es especificado y muy probable significa que su diseño de aplicación está roto.

Si el hilo invocante es el único hilo en la lista de máxima prioridad en ese momento, seguirá funcionando después de una llamada a `sched_yield()`.

Evite llamar a `sched_yield()` innecesariamente o inapropiadamente (por ejemplo, cuando los recursos necesarios por otros hilos programables todavía son mantenidos por el callador), ya que hacerlo resultará en interruptores de contexto innecesarios, que degradarán el rendimiento del sistema.

## Véase también

`sched(7)`
