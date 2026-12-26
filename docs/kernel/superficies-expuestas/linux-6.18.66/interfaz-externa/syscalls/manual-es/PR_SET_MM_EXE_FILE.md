# PR_SET_MM_EXE_FILE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_MM_EXE_FILE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@gmail.com>; Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_MM_EXE_FILE.2const`; SHA-256 `dde8637f35880ed86b525d1cb81eba57e1c47178ce5b85dc1e5a37c9b59f1cd3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_MM_EXE_FILE` - modificar campos del descriptor del mapa de memoria del kernel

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

Sustituye el enlace simbólico `/proc/pid/exe` por otro que apunta a un nuevo archivo ejecutable identificado por el descriptor de archivo proporcionado en el argumento `fd`. El descriptor debe obtenerse mediante una llamada ordinaria a `open(2)`.

Para cambiar el enlace simbólico es necesario desmapear todas las áreas de memoria ejecutables existentes, incluidas las creadas por el propio kernel (por ejemplo, el kernel suele crear al menos un área de memoria ejecutable para la sección ELF `.text`).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: El archivo no es ejecutable.

`EBADF`

: El descriptor de archivo pasado en `fd` no es válido.

`EBUSY`

: Es el segundo intento de cambiar el enlace simbólico `/proc/pid/exe`.

## Archivos

`/proc/pid/exe`

## Estándares

Linux.

## Historia

Linux 3.5.

En Linux 4.9 y anteriores, la operación `PR_SET_MM_EXE_FILE` solo podía realizarse una vez durante la vida de un proceso; intentar realizarla por segunda vez producía el error `EPERM`. La restricción se impuso por motivos de seguridad que posteriormente se consideraron infundados; se eliminó en Linux 4.10 porque algunas aplicaciones del espacio de usuario necesitaban realizar la operación más de una vez.

## Véase también

`prctl(2)`, `PR_SET_MM(2const)`, `proc_pid_exe(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
