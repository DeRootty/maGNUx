# PR_GET_FP_MODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_FP_MODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_FP_MODE.2const`; SHA-256 `d320e6b5d042db45184d8d54493a26da787e042a46f2cd3f2201d36cd14aec0f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_FP_MODE` - conseguir el modo punto flotante del proceso invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_FP_MODE);
```

## Descripción

Devuelve una máscara de bits que representa el modo actual de punto flotante (ver `PR_SET_FP_MODE(2const)` para detalles).

## Valor de retorno

En cuanto al éxito, esta llamada devuelve el valor no negativo descrito anteriormente. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux. `MIPS`sólo.

## Historia

Linux 4.0 (`MIPS`).

## Véase también

`prctl(2)`, `PR_GET_FP_MODE(2const)`
