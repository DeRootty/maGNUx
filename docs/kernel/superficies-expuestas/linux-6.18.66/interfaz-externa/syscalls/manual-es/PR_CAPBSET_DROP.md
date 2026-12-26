# PR_CAPBSET_DROP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAPBSET_DROP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAPBSET_DROP.2const`; SHA-256 `8ee7c4a6ab50468794bf20f57bbb4f78f0eb879c67dba732467c9de202a3eb12`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAPBSET_DROP` - eliminar una capacidad del conjunto delimitador de capacidades del hilo llamante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAPBSET_DROP, long cap);
```

## Descripción

Elimina la capacidad indicada por `cap` del conjunto delimitador de capacidades del hilo llamante. Todo descendiente directo del hilo llamante heredará el conjunto delimitador reducido.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: Las capacidades de archivo no están habilitadas en el núcleo.

`EINVAL`

: `cap` no especifica una capacidad válida.

`EPERM`

: El llamante no dispone de la capacidad `CAP_SETPCAP`.

## Versiones

La biblioteca `libcap(3)` proporciona una interfaz de nivel superior basada en esta operación, mediante `cap_drop_bound(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.25.

## Véase también

`prctl(2)`, `PR_CAPBSET_READ(2const)`, `libcap(3)`, `cap_drop_bound(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
