# KEYCTL_INVALIDATE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_INVALIDATE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_INVALIDATE.2const`; SHA-256 `232c81e850fe25f3e3d6346b9f6dc223d0d38471aba4dd9711ef953eeaad7516`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_INVALIDATE` - invalidar una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_INVALIDATE, key_serial_t key);
```

## Descripción

Marca una clave como inválida.

El identificador de la clave que se invalidará se indica en `key`.

Para invalidar una clave, el llamante debe disponer del permiso `search` sobre ella.

Esta operación marca la clave como inválida y programa su recolección inmediata de basura. El recolector desvincula la clave invalidada de todos los llaveros y la elimina cuando su contador de referencias llega a cero. Después de esta operación, todas las búsquedas ignoran la clave aunque aún no se haya eliminado.

Las claves marcadas como inválidas dejan de ser visibles inmediatamente para las operaciones normales sobre claves, aunque siguen apareciendo en `/proc/keys` (marcadas con un indicador `i`) hasta que se eliminan realmente.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_invalidate(3)`.

## Estándares

Linux.

## Historia

Linux 3.5.

## Véase también

`keyctl(2)`, `keyctl_invalidate(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
