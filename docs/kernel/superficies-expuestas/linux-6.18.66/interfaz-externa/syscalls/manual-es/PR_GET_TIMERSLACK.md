# PR_GET_TIMERSLACK(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_TIMERSLACK.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_TIMERSLACK.2const`; SHA-256 `e3b04f97a65b7fc732e0978f653fe7f3840d20a8818592b9c588e13b33287aa7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_TIMERSLACK` - obtener el valor «actual» de holgura de los temporizadores del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_TIMERSLACK);
```

## Descripción

Devuelve el valor «actual» de holgura de los temporizadores (timer slack) del hilo llamante.

## Valor de retorno

En caso de éxito, esta llamada devuelve el valor no negativo descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Archivos

`/proc/pid/timerslack_ns` (donde `pid` es el identificador de proceso).

## Estándares

Linux.

## Historia

Linux 2.6.28.

## Véase también

`signal(2)`, `PR_SET_TIMERSLACK(2const)`, `proc_pid_timerslack_ns(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
