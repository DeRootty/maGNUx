# PR_SET_DUMPABLE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_DUMPABLE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Establece el estado del atributo «dumpable», que determina si se generan volcados de memoria (core dumps) del proceso invocante cuando recibe una señal cuyo comportamiento predeterminado es producir uno.

`dumpable` debe ser `0L` (`SUID_DUMP_DISABLE`, el proceso no puede volcarse) o `1L` (`SUID_DUMP_USER`, puede volcarse).

Normalmente, el atributo "dumpable" se establece a 1. Sin embargo, se restablece al valor actual contenido en el archivo `/proc/sys/fs/suid_dumpable` (que por defecto tiene el valor 0), en las siguientes circunstancias:

- Cambia el identificador efectivo de usuario o grupo del proceso.
- Cambia el identificador de usuario o grupo del sistema de archivos del proceso (véase `credentials(7)`).
- El proceso ejecuta (`execve(2)`) un programa set-user-ID o set-group-ID, lo que cambia el identificador efectivo de usuario o grupo.
- El proceso ejecuta (`execve(2)`) un programa con capacidades de archivo (véase `capabilities(7)`), pero solo si las capacidades permitidas adquiridas superan las que ya tenía permitidas el proceso.

Los procesos que no admiten volcado no pueden ser objeto de enlace mediante `PTRACE_ATTACH` de `ptrace(2)`; véase `ptrace(2)`.

Si un proceso no admite volcado, se ve afectada la titularidad de los archivos de su directorio `/proc/pid`, como se describe en `proc_pid(5)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `arg2` no es `SUID_DUMP_DISABLE` ni `SUID_DUMP_USER`.

## Archivos

`/proc/sys/fs/suid_dumpable`

`/proc/pid/`

## Estándares

Linux.

## Historia

Linux 2.3.20.

Entre Linux 2.6.13 y Linux 2.6.17 se permitía además `2L`, que hacía que cualquier binario que normalmente no produciría un volcado lo produjera de forma legible únicamente por root; esta funcionalidad se eliminó por motivos de seguridad. (Ver también la descripción de `/proc/sys/fs/suid_dumpable` en `proc_sys_fs(5)`.)

## Véase también

`prctl(2)`, `PR_SET_DUMPABLE(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
