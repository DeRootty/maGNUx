# vhangup(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/vhangup.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/vhangup.2`; SHA-256 `a702257cd5cda5fd2a9e959dfaade634c9f2cbc68642eaff7179de2dbb99ff5a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`vhangup` - virtualmente colgar la terminal actual

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int vhangup(void);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`vhangup()`:

```


    Since glibc 2.21:

        _DEFAULT_SOURCE

    In glibc 2.19 and 2.20:

        _DEFAULT_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

    Up to and including glibc 2.19:

        _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)
```

## Descripción

`vhangup()` simula una suspensión en el terminal actual. Esta llamada arregla para que otros usuarios tengan un terminal “limpio” a la hora de inicio de sesión.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: El proceso de convocatoria no tiene suficientes privilegios para llamar a `vhangup()`; se requiere la capacidad `CAP_SYS_TTY_CONFIG`.

## Estándares

Linux.

## Véase también

`init(1)`, `capabilities(7)`
