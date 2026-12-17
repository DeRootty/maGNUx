# PR_GET_SECCOMP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_GET_SECCOMP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_GET_SECCOMP.2const`; SHA-256 `8c5b7a2bcfe86fb0e685b577a4d8fb256cf4774d94072584a425184baa860b9d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`PR_GET_SECCOMP` - obtener el modo de computación seguro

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

Devuelve el modo de cálculo seguro del hilo invocante.

Si el callador no está en modo de computación seguro, esta operación vuelve 0; si el callador está en estricto modo de computación seguro, entonces el `prctl()` La llamada causará una `SIGKILL` señal que se enviará al proceso. Si el callador está en modo de filtro, y esta llamada al sistema está permitida por el seccomp filtros, regresa 2; de lo contrario, el proceso se mata con un `SIGKILL` señal.

Esta operación está disponible sólo si el núcleo está configurado con `CONFIG_SECCOMP` habilitado.

## Valor de retorno

En cuanto al éxito, esta llamada devuelve el valor no negativo descrito anteriormente. En caso de error, -1 es devuelto, y `errno` está establecido para indicar el error; o el proceso es asesinado.

## Errores

`EINVAL`

: El núcleo no se configuraba con `CONFIG_SECCOMP`.

`SIGKILL`

: El callador está en estricto modo de computación seguro.

`SIGKILL`

: El callador está en modo filtro, y esta llamada al sistema no está permitida por los filtros seccomp.

## Archivos

`/proc/`pid`/status`

: Desde Linux 3.8, el campo `Seccomp` de este fichero proporciona un método para obtener la misma información, sin el riesgo de que el proceso sea asesinado; véase `proc_pid_status(5)`.

## Estándares

Linux.

## Historia

Linux 2.6.23.

## Véase también

`prctl(2)`, `PR_SET_SECCOMP(2const)`, `seccomp(2)`
