# bdflush(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/bdflush.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/bdflush.2`; SHA-256 `34e17bfb01a881ba1a6a7f92f077999c2e9562b939b9c6b31f958e207522d948`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`bdflush` - iniciar, vaciar o ajustar el demonio de vaciado de búferes modificados

## Sinopsis

```
#include <sys/kdaemon.h>
```

```
int bdflush(int func, long data);
```

## Descripción

Esta llamada al sistema se utilizaba para convertir el proceso invocante en el demonio `bdflush`, ajustar sus parámetros o vaciar los «búferes antiguos». Posteriormente perdió progresivamente toda esa funcionalidad.

Consulte `fs/buffer.c` en la versión del kernel que le interese para saber qué hace realmente en ella.

## Errores

`ENOSYS` (esta llamada al sistema no está implementada)

## Estándares

Linux.

## Historia

Esta llamada al sistema se introdujo en Linux 1.1.3, quedó efectivamente obsoleta en Linux 1.3.50, perdió casi toda su utilidad en Linux 2.3.23 y toda ella en Linux 2.5.12, fue declarada oficialmente obsoleta en Linux 2.5.52 y eliminada por completo en Linux 5.15.

A veces, si `func` era par, `data` representaba en realidad un puntero.

La cabecera y el prototipo fueron eliminados en glibc 2.23.

## Véase también

`sync(1)`, `fsync(2)`, `sync(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
