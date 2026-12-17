# uretprobe(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/uretprobe.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2024, Jiri Olsa <jolsa@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/uretprobe.2`; SHA-256 `ba544e2c7a24c6af73267af0518a4b2b244e9331f7f1b6db77c505856c7fb913`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`uretprobe` - ejecutar pendientes de retorno uprobes

## Sinopsis

```
int uretprobe(void);
```

## Descripción

`uretprobe()` es una alternativa a las instrucciones de punto de ruptura para activar a los consumidores de uprobe de retorno.

Las llamadas a `uretprobe()` sólo se hacen desde el trampolín del espacio-usuario proporcionado por el núcleo. Las llamadas de cualquier otro lugar resultan en un `SIGILL`.

## Valor de retorno

El valor de retorno es específico para la arquitectura.

## Errores

`SIGILL`

: `uretprobe()` fue llamado por un programa de espacio-usuario.

## Versiones

El comportamiento varía según los sistemas.

## Estándares

Ninguno.

## Historia

Linux 6.11.

`uretprobe()` fue introducida inicialmente para la arquitectura `x86_64` donde se demostró ser más rápido que trampas de puntos de ruptura. Se podría extender a otras arquitecturas.

## Advertencias

`uretprobe()` existe solamente para permitir la invocación de consumidores de uprobe de retorno. Nunca debe ser llamado directamente.
