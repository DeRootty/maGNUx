# brk(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/brk.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006-2008, Michael Kerrisk <tmk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/brk.2`; SHA-256 `2d90180f70cbe71d2c951a5ecb2310b4827af4ccdfff5929c0b603eac74c8696`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`brk, sbrk` - cambio de tamaño del segmento de datos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int brk(void *addr);
void *sbrk(intptr_t increment);
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`brk()`, `sbrk()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

            || ((_XOPEN_SOURCE >= 500) &&

                ! (_POSIX_C_SOURCE >= 200112L))

    From glibc 2.12 to glibc 2.19:

        _BSD_SOURCE || _SVID_SOURCE

            || ((_XOPEN_SOURCE >= 500) &&

                ! (_POSIX_C_SOURCE >= 200112L))

    Before glibc 2.12:

        _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 500
```

## Descripción

`brk()` y `sbrk()` cambian la posición del límite del segmento de datos del programa (program break), que define el final del segmento de datos del proceso: es la primera posición después del final del segmento de datos no inicializados. Aumentar este límite asigna memoria al proceso; reducirlo libera memoria.

`brk()` establece el final del segmento de datos al valor indicado por `addr` si ese valor es válido, el sistema dispone de memoria suficiente y el proceso no supera su tamaño máximo de datos (ver `setrlimit(2)`).

`sbrk()` incrementa el espacio de datos del programa en `increment` bytes. Invocar `sbrk()` con `increment` igual a 0 permite averiguar la posición actual del límite del segmento de datos.

## Valor de retorno

En caso de éxito, `brk()` devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece a `ENOMEM`.

En caso de éxito, `sbrk()` devuelve el límite anterior del segmento de datos. (Si se incrementó el límite, ese valor es un puntero al comienzo de la memoria recién asignada.) En caso de error devuelve `(void *) -1` y establece `errno` a `ENOMEM`.

## Estándares

Ninguno.

## Historia

4.3BSD; SUSv1, marcado `LEGACY` en SUSv2, eliminado en `POSIX.1`-2001.

## Notas

Evite usar `brk()` y `sbrk()`: el paquete de asignación de memoria `malloc(3)` es la forma portátil y cómoda de asignar memoria.

Varios sistemas utilizan varios tipos para el argumento de `sbrk()`. Son habituales `int`, `ssize_t`, `ptrdiff_t` e `intptr_t`.

### Diferencias entre la biblioteca C y el kernel

El valor de retorno descrito anteriormente para `brk()` corresponde al comportamiento de la función envoltorio de glibc para la llamada al sistema `brk()` de Linux. (En la mayoría de las demás implementaciones, el valor de retorno de `brk()` es el mismo; SUSv2 también lo especificaba.) Sin embargo, la llamada al sistema de Linux devuelve el nuevo límite del segmento de datos del programa (program break) en caso de éxito. En caso de fallo devuelve el límite actual. El envoltorio de glibc comprueba si el nuevo límite es menor que `addr` para proporcionar los valores de retorno 0 y -1 descritos antes.

En Linux, `sbrk()` se implementa como una función de biblioteca que utiliza la llamada al sistema `brk()`, y mantiene información interna para poder devolver el valor anterior del límite.

## Véase también

`execve(2)`, `getrlimit(2)`, `end(3)`, `malloc(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
