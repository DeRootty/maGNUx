# PR_GET_SECCOMP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_SECCOMP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_SECCOMP.2const`; SHA-256 `8c5b7a2bcfe86fb0e685b577a4d8fb256cf4774d94072584a425184baa860b9d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_GET_SECCOMP` - obtener el modo de computación segura (seccomp)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_GET_SECCOMP);
```

## Descripción

Devuelve el modo de computación segura del hilo invocante.

Si el invocante no se encuentra en modo de computación segura, la operación devuelve 0. Si se encuentra en modo estricto de computación segura, la llamada a `prctl()` hace que se envíe al proceso una señal `SIGKILL`. Si está en modo de filtro y sus filtros seccomp permiten esta llamada al sistema, devuelve 2; en otro caso el proceso termina por una señal `SIGKILL`.

Esta operación solo está disponible si el kernel está configurado con `CONFIG_SECCOMP` habilitado.

## Valor de retorno

En caso de éxito, devuelve el valor no negativo descrito anteriormente. En caso de error se devuelve -1 y se establece `errno` para indicar el error, o bien termina el proceso.

## Errores

`EINVAL`

: El kernel no se configuró con `CONFIG_SECCOMP`.

`SIGKILL`

: El invocante está en modo estricto de computación segura.

`SIGKILL`

: El invocante está en modo de filtro y sus filtros seccomp no permiten esta llamada al sistema.

## Archivos

`/proc/pid/status`

: Desde Linux 3.8, el campo `Seccomp` de este fichero proporciona un método para obtener la misma información, sin riesgo de que termine el proceso; véase `proc_pid_status(5)`.

## Estándares

Linux.

## Historia

Linux 2.6.23.

## Véase también

`prctl(2)`, `PR_SET_SECCOMP(2const)`, `seccomp(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
