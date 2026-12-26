# PR_SET_PTRACER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_PTRACER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2013-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_PTRACER.2const`; SHA-256 `132ac6e8ae267d185cc7ce870d86ed1c6f97a3c5d10e87ca41dfdf0c88504364`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_PTRACER` - permitir a procesos rastrear mediante ptrace(2) al proceso llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_PTRACER, long pid);
```

## Descripción

Esta operación solo tiene sentido cuando el `LSM` Yama está habilitado y en el modo 1 ("restricted ptrace", visible a través de `/proc/sys/kernel/yama/ptrace_scope`).

Cuando se pasa en `pid` un identificador de proceso rastreador (ptracer), el llamante declara que ese proceso puede rastrear al proceso llamante mediante `ptrace(2)` como si fuera un antecesor directo.

Cada operación `PR_SET_PTRACER` reemplaza el identificador de proceso rastreador anterior.

Utilizar `PR_SET_PTRACER` con `pid` igual a 0 elimina el identificador de proceso rastreador del llamante. Si `pid` es `PR_SET_PTRACER_ANY`, se desactivan de hecho para el proceso llamante las restricciones de ptrace introducidas por Yama.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `pid` no es 0, `PR_SET_PTRACER_ANY`, ni el `PID` de un proceso existente.

## Estándares

Linux.

## Historia

Linux 3.4.

## Véase también

`prctl(2)`

Para más información, consulte el archivo fuente del núcleo `Documentation/admin-guide/LSM/Yama.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
