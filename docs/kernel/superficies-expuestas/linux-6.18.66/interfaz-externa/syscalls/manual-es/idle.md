# idle(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/idle.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/idle.2`; SHA-256 `5fd151cc0926edb1d82222640c9ee6073dd3284c5324a6dae0be12791b06008c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`idle` - poner el proceso 0 en estado inactivo

## Sinopsis

```
#include <unistd.h>
```

```
[[deprecated]] int idle(void);
```

## Descripción

`idle()` es una llamada interna del sistema utilizada durante el arranque. Marca las páginas del proceso como susceptibles de intercambio (swap), reduce su prioridad y entra en el bucle principal del planificador. `idle()` nunca retorna.

Solo el proceso 0 puede invocar `idle()`. Cualquier proceso de usuario, incluso un proceso con permiso de superusuario, recibirá `EPERM`.

## Valor de retorno

`idle()` nunca retorna para el proceso 0 y siempre devuelve -1 para un proceso de usuario.

## Errores

`EPERM`

: Siempre, para un proceso de usuario.

## Estándares

Linux.

## Historia

Retirado en Linux 2.3.13.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
