# bdflush(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/bdflush.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/bdflush.2`; SHA-256 `34e17bfb01a881ba1a6a7f92f077999c2e9562b939b9c6b31f958e207522d948`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`bdflush` - iniciar, flush, o sintonizar buffer-dirty-flush daemon

## Sinopsis

```
#include <sys/kdaemon.h>
```

```
int bdflush(int func, long data);
```

## Descripción

Esta llamada al sistema se utilizaba para convertir el proceso invocante en el demonio `bdflush`, ajustar sus parámetros o vaciar los «búferes antiguos». Posteriormente perdió progresivamente toda esa funcionalidad.

Vea `fs/buffer.c` en la versión del kernel que le interesa ver lo que realmente hace allí.

## Errores

`ENOSYS` (esta llamada al sistema es inempleada)

## Estándares

Linux.

## Historia

Esta llamada al sistema se introdujo en Linux 1.1.3, se obsoletó efectivamente en Linux 1.3.50, en su mayoría inútil en Linux 2.3.23, completamente inútil en Linux 2.5.12, oficialmente deprecatado en Linux 2.5.52, y eliminado directamente en Linux 5.15.

A veces, si `func` era incluso, `data` representaba realmente un puntero.

El encabezado y el prototipo fueron eliminados en glibc 2.23.

## Véase también

`sync(1)`, `fsync(2)`, `sync(2)`
