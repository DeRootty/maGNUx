# stime(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/stime.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/stime.2`; SHA-256 `9f56c4da883064d5680ca471b42e4f050d4e8a3bba7219078155b0e7a687c643`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`stime` - establecer la hora del sistema

## Sinopsis

```
#include <time.h>
```

```
[[deprecated]] int stime(const time_t *t);
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`stime()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _SVID_SOURCE
```

## Descripción

Nota: esta función está obsoleta; utilice `clock_settime(2)` en su lugar.

`stime()` establece la hora y la fecha del sistema. El instante al que apunta `t` se mide en segundos desde la Época (1970-01-01 00:00:00 +0000 UTC). Solo el superusuario puede ejecutar `stime()`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Error en obtener información desde el espacio de usuario.

`EPERM`

: El proceso invocante carece de privilegios suficientes. En Linux se requiere la capacidad `CAP_SYS_TIME`.

## Estándares

Ninguno.

## Historia

SVr4.

Desde glibc 2.31, esta función ya no está disponible para aplicaciones recién enlazadas y ya no está declarada en `<time.h>`.

## Véase también

`date(1)`, `settimeofday(2)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
