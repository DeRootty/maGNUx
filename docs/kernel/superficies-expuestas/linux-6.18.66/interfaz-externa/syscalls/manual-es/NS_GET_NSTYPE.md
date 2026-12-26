# NS_GET_NSTYPE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/NS_GET_NSTYPE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/NS_GET_NSTYPE.2const`; SHA-256 `c88c3529ee1b7a51f261e922883333b3b828721829bf50f45a6ca64259686d41`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`NS_GET_NSTYPE` - descubrir el tipo de espacio de nombres

## Sinopsis

```
#include <linux/nsfs.h>  /* Definition of NS_GET_NSTYPE */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, NS_GET_NSTYPE);
```

## Descripción

La operación `NS_GET_NSTYPE` se puede utilizar para descubrir el tipo de espacio de nombres a que se refiere el descriptor de archivo `fd`.

`fd` hace referencia a un archivo de la forma `/proc/pid/ns/*`.

## Valor de retorno

En caso de éxito, el valor de retorno es uno de los valores `CLONE_NEW*` que se pueden especificar en `clone(2)` o `unshare(2)` para crear un espacio de nombres.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Estándares

Linux.

## Historia

Linux 4.11.

## Véase también

`ioctl(2)`, `ioctl_nsfs(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
