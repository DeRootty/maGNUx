# nice(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/nice.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/nice.2`; SHA-256 `cff0cd7bd37c5b4d2118f502eb248ff120f996b4622bdb3d4790895a89260498`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`nice` - cambiar la prioridad del proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int nice(int inc);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`nice()`:

```


    _XOPEN_SOURCE

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE || _SVID_SOURCE
```

## Descripción

`nice()` añade `inc` al valor nice del hilo invocante. (Un valor nice mayor significa una prioridad menor.)

El intervalo del valor nice va de +19 (prioridad baja) a -20 (prioridad alta). Los intentos de establecer un valor fuera del intervalo se limitan a sus extremos.

Tradicionalmente, solo un proceso privilegiado podía reducir el valor nice (es decir, establecer una prioridad más alta). Sin embargo, desde Linux 2.6.12, un proceso sin privilegios puede reducir el valor nice de un proceso objetivo que tenga un límite blando `RLIMIT_NICE` adecuado; véase `getrlimit(2)`.

## Valor de retorno

En caso de éxito se devuelve el nuevo valor nice (pero véase VERSIONES más abajo). En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

Una llamada exitosa puede devolver legítimamente -1. Para detectar un error, establézcase `errno` a 0 antes de la llamada y compruébese si es distinto de cero cuando `nice()` devuelva -1.

## Errores

`EPERM`

: El proceso invocante intentó aumentar su prioridad al suministrar un `inc` negativo pero tiene privilegios insuficientes. Bajo Linux, se requiere la capacidad `CAP_SYS_NICE`. (Pero vea la discusión del límite de recursos `RLIMIT_NICE` en `setrlimit(2)`.)

## Versiones

### Diferencias entre la biblioteca C y el kernel

POSIX.1 especifica que `nice()` debería devolver el nuevo valor nice. Sin embargo, la syscall directa de Linux devuelve 0 en caso de éxito. Asimismo, la función envoltorio `nice()` de glibc 2.2.3 y anteriores devuelve 0 en caso de éxito.

Desde glibc 2.2.4, la función envoltorio `nice()` de glibc cumple POSIX.1 invocando `getpriority(2)` para obtener el nuevo valor nice, que después devuelve al invocante.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Notas

Para más detalles sobre el valor nice, consulte `sched(7)`.

**Nota:** la incorporación de la característica «autogroup» en Linux 2.6.38 significa que el valor nice ya no tiene su efecto tradicional en muchas circunstancias. Para más detalles, consulte `sched(7)`.

## Véase también

`nice(1)`, `renice(1)`, `fork(2)`, `getpriority(2)`, `getrlimit(2)`, `setpriority(2)`, `capabilities(7)`, `sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
