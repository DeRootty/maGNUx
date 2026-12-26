# PR_SET_IO_FLUSHER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_IO_FLUSHER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Mike Christie <mchristi@redhat.com>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_IO_FLUSHER.2const`; SHA-256 `df41a0e1894fbf24c0ea72cc93342784ef6e1e21fb615e249eec858a79860b15`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_IO_FLUSHER` - cambiar el estado `IO_FLUSHER`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_IO_FLUSHER, long state, 0L, 0L, 0L);
```

## Descripción

Si un proceso de usuario interviene en la capa de bloques o en la ruta de E/S del sistema de archivos y puede asignar memoria mientras procesa solicitudes de E/S, debe establecer `state` en 1. Esto pone al proceso en el estado `IO_FLUSHER`, que le proporciona un tratamiento especial para poder progresar al asignar memoria. Si `state` es 0, el proceso desactiva el estado `IO_FLUSHER` y se utiliza el comportamiento predeterminado.

El proceso invocante debe tener la capacidad `CAP_SYS_RESOURCE`.

Un proceso hijo creado mediante `fork(2)` hereda el estado `IO_FLUSHER`, que se conserva a través de `execve(2)`.

Son ejemplos de aplicaciones `IO_FLUSHER` los demonios `FUSE`, los demonios de emulación de dispositivos `SCSI` y los demonios que gestionan errores, como las aplicaciones de recuperación de rutas multipath.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `state` no es un valor válido.

## Estándares

Linux.

## Historia

Linux 5.6.

## Véase también

`prctl(2)`, `PR_GET_IO_FLUSHER(2const)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
