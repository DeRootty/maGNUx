# KEYCTL_UPDATE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_UPDATE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_UPDATE.2const`; SHA-256 `f4285c5d31b232bf08f44a578fb156d97f9b5a7168bc18b84fc8207ebf42d66d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_UPDATE` - actualizar la carga útil de datos de una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(size_t size;
             SYS_keyctl, KEYCTL_UPDATE, key_serial_t key,
             void payload[size], size_t size);
```

## Descripción

Actualiza la carga útil de datos de una clave.

`key` indica el identificador de la clave que se actualizará. `payload` apunta a la nueva carga útil y `size` contiene su nuevo tamaño en bytes.

El llamante debe disponer del permiso `write` sobre la clave indicada y el tipo de clave debe admitir la actualización.

Una clave instanciada negativamente (véase `KEYCTL_REJECT(2const)`) puede instanciarse positivamente mediante esta operación.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

El tipo de clave no admite la actualización.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_update(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Véase también

`keyctl(2)`, `keyctl_update(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
