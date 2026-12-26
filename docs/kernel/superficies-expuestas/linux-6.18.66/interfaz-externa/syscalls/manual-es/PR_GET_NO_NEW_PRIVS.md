# PR_GET_NO_NEW_PRIVS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_NO_NEW_PRIVS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_NO_NEW_PRIVS.2const`; SHA-256 `34da2d2a93fbf977f7b3106eaa84af9e6e624fad4a3f0353dca38946102255c2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_GET_NO_NEW_PRIVS` - obtener el atributo `no_new_privs` del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_NO_NEW_PRIVS, 0L, 0L, 0L, 0L);
```

## Descripción

Devuelve el valor del atributo `no_new_privs` para el hilo invocante. Un valor de 0 indica el comportamiento habitual de `execve(2)`. Un valor de 1 indica que `execve(2)` operará en el modo de restricción de privilegios descrito en `PR_SET_NO_NEW_PRIVS(2const)`.

## Valor de retorno

En caso de éxito, `PR_GET_NO_NEW_PRIVS` devuelve el valor booleano descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Archivos

`/proc/pid/status` (donde `pid` es el identificador de proceso).

: Desde Linux 4.10, el valor del atributo `no_new_privs` de un hilo se puede ver a través del campo `NoNewPrivs` en este archivo.

## Estándares

Linux.

## Historia

Linux 3.5.

## Véase también

`prctl(2)`, `PR_SET_NO_NEW_PRIVS(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
