# idle(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/idle.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/idle.2`; SHA-256 `5fd151cc0926edb1d82222640c9ee6073dd3284c5324a6dae0be12791b06008c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`idle` - hacer proceso 0 idle

## Sinopsis

```
#include <unistd.h>
```

```
[[deprecated]] int idle(void);
```

## Descripción

`idle()` es una llamada interna del sistema utilizada durante el arranque. Marca las páginas del proceso como swappable, reduce su prioridad, y entra en el bucle principal de programación. `idle()` nunca regresa.

Sólo el proceso 0 puede llamar `idle()`. Cualquier proceso de usuario, incluso un proceso con permiso de superusuario, recibirá `EPERM`.

## Valor de retorno

`idle()` nunca regresa para el proceso 0, y siempre vuelve -1 para un proceso de usuario.

## Errores

`EPERM`

: Siempre, para un proceso de usuario.

## Estándares

Linux.

## Historia

Retirado en Linux 2.3.13.
