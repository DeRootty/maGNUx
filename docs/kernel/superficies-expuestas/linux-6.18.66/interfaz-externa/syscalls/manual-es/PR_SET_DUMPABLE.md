# PR_SET_DUMPABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_DUMPABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_DUMPABLE.2const`; SHA-256 `2145acffec3c92afd3e76b8a615ae6314399093823d12214b9e985198daf5ffc`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_DUMPABLE` - establecer el atributo "dumpable" del proceso invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_DUMPABLE, long dumpable);
```

## Descripción

Establezca el estado del atributo "dumpable", que determina si los vertederos básicos se producen para el proceso invocante al entregar una señal cuyo comportamiento predeterminado es producir un vertedero de núcleo.

`dumpable` debe ser `0L` (`SUID_DUMP_DISABLE`, el proceso no es volcado) o `1L` (`SUID_DUMP_USER`, proceso es volcado).

Normalmente, el atributo "dumpable" se establece a 1. Sin embargo, se restablece al valor actual contenido en el archivo `/proc/sys/fs/suid_dumpable` (que por defecto tiene el valor 0), en las siguientes circunstancias:

•

: El proceso de identificación efectiva del usuario o grupo se cambia.

•

: El usuario del sistema de archivos o el ID del grupo del proceso se cambia (ver `credentials(7)`).

•

: El proceso ejecuta (`execve(2)`) un programa set-user-ID o set-group-ID, lo que da lugar a un cambio de la identificación efectiva del usuario o del ID de grupo efectivo.

•

: El proceso ejecuta (`execve(2)`) un programa que tiene capacidades de archivo (ver `capabilities(7)`), pero sólo si las capacidades permitidas ganan exceden las ya permitidas para el proceso.

Los procesos que no son voltibles no pueden ser anexados a través de `ptrace(2)` `PTRACE_ATTACH`; véase `ptrace(2)` para más detalles.

Si un proceso no es factible, la propiedad de los archivos en el directorio `/proc/`pid del proceso se ve afectada como se describe en `proc_pid(5)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `arg2` no es `SUID_DUMP_DISABLE` ni `SUID_DUMP_USER`.

## Archivos

`/proc/sys/fs/suid_dumpable`

`/proc/`pid`/`

## Estándares

Linux.

## Historia

Linux 2.3.20.

Entre Linux 2.6.13 y Linux 2.6.17, también se permitió el valor `2L`, que causó cualquier binario que normalmente no sería dejado para ser dejado legible por root solamente; por razones de seguridad, esta característica ha sido eliminada. (Ver también la descripción de `/proc/sys/fs/suid_dumpable` en `proc_sys_fs(5)`.)

## Véase también

`prctl(2)`, `PR_SET_DUMPABLE(2const)`
