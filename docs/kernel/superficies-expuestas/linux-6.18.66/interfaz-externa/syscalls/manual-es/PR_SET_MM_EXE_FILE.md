# PR_SET_MM_EXE_FILE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_EXE_FILE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_EXE_FILE.2const`; SHA-256 `dde8637f35880ed86b525d1cb81eba57e1c47178ce5b85dc1e5a37c9b59f1cd3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_EXE_FILE` - modificar los campos descriptor de memoria del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_MM, PR_SET_MM_EXE_FILE, long fd, 0L, 0L);
```

## Descripción

Supersede el enlace simbólico `/proc/`pid`/exe` con un nuevo archivo que apunta a un nuevo archivo ejecutable identificado por el descriptor de ficheros proporcionado en el argumento `fd`. El descriptor de fichero debe ser obtenido con una llamada regular `open(2)`.

Para cambiar el enlace simbólico, se necesita desmapar todas las áreas de memoria ejecutables existentes, incluyendo las creadas por el propio núcleo (por ejemplo, el núcleo generalmente crea al menos un área de memoria ejecutable para la sección `ELF` `.text`).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El archivo no es ejecutable.

`EBADF`

: El descriptor de archivos pasó en `fd` no es válido.

`EBUSY`

: Este es el segundo intento de cambiar el enlace simbólico `/proc/`pid`/exe`.

## Archivos

`/proc/`pid`/exe`

## Estándares

Linux.

## Historia

Linux 3.5.

En Linux 4.9 y antes, la operación `PR_SET_MM_EXE_FILE` se puede realizar sólo una vez en la vida de un proceso; tratando de realizar la operación por segunda vez resultados en el error `EPERM`. Esta restricción se hizo cumplir por razones de seguridad que posteriormente se consideraron especulativas, y la restricción fue eliminada en Linux 4.10 porque algunas aplicaciones de espacio-usuario necesitaban realizar esta operación más de una vez.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`, `proc_pid_exe(5)`
