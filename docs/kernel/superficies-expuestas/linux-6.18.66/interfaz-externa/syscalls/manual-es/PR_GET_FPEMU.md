# PR_GET_FPEMU(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_FPEMU.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_FPEMU.2const`; SHA-256 `b24c893f78a40eb9ceca2abeb0c5d9e14eae7149838454ad2b93b14cf845cc4e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_FPEMU` - conseguir los bits de control de emulación de punto flotante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_FPEMU, int *fpemu);
```

## Descripción

Regresar puntos flotantes de control de emulación bits, en la ubicación apuntada por `fpemu`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `fpemu` es una dirección inválida.

## Estándares

Linux. Sólo ia64.

## Historia

Linux 2.4.18, 2.5.9. (ia64)

## Véase también

`prctl(2)`, `PR_SET_FPEMU(2const)`
