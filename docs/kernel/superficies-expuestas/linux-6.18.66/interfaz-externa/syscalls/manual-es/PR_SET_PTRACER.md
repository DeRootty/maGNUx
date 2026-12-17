# PR_SET_PTRACER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_PTRACER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2013-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_PTRACER.2const`; SHA-256 `132ac6e8ae267d185cc7ce870d86ed1c6f97a3c5d10e87ca41dfdf0c88504364`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_PTRACER` - permitir procesos a ptrace(2) el proceso invocante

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

Esto es significativo sólo cuando el Yama `LSM` está habilitado y en modo 1 ("restricted ptrace", visible a través de `/proc/sys/kernel/yama/ptrace_scope`).

Cuando se transmite un "digno de proceso de identificación de ptracer" en `pid`, el callador declara que el proceso de ptracer puede `ptrace(2)` el proceso invocante como si fuera un antepasado de proceso directo.

Cada operación `PR_SET_PTRACER` reemplaza el anterior "digno de proceso de ptracer".

Empleando `PR_SET_PTRACER` con `pid` configurado a 0, se aclara el "digno de proceso de captación" del destinatario. Si `pid` es `PR_SET_PTRACER_ANY`, las restricciones ptrace introducidas por Yama son efectivamente desactivadas para el proceso de convocatoria.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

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
