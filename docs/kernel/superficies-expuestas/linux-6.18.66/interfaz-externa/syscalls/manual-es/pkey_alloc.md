# pkey_alloc(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pkey_alloc.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Intel Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pkey_alloc.2`; SHA-256 `a00436d54fa2adc81f32d45391ac1056c55a151139023f68203909862c3ace3a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`pkey_alloc, pkey_free` - asignar o liberar una clave de protección

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sys/mman.h>
```

```
int pkey_alloc(unsigned int flags, unsigned int access_rights);
int pkey_free(int pkey);
```

## Descripción

`pkey_alloc()` asigna una clave de protección (pkey) y permite que se transmita a `pkey_mprotect(2)`.

El argumento `flags` de `pkey_alloc()` está reservado para uso futuro y actualmente debe valer siempre 0.

El argumento `access_rights` de `pkey_alloc()` puede contener cero o más operaciones de desactivación:

`PKEY_DISABLE_ACCESS`

: Desactiva todo acceso a datos en la memoria cubierta por la clave de protección devuelta.

`PKEY_DISABLE_WRITE`

: Desactiva el acceso de escritura a la memoria cubierta por la clave de protección devuelta.

`pkey_free()` libera una clave de protección y la pone a disposición para asignaciones posteriores. Después de que se ha liberado una clave de protección, ya no debe utilizarse en ninguna operación relacionada con claves de protección.

Una aplicación no debe llamar a `pkey_free()` sobre ninguna clave de protección que haya sido asignada a un intervalo de direcciones por `pkey_mprotect(2)` y que todavía está en uso. El comportamiento en este caso es indefinido y puede resultar en un error.

## Valor de retorno

En caso de éxito, `pkey_alloc()` devuelve un valor positivo de clave de protección. En caso de éxito, `pkey_free()` devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `pkey`, `flags`, o `access_rights` es inválido.

`ENOSPC`

: (`pkey_alloc()`) Se han asignado todas las claves de protección disponibles para el proceso actual. El número de claves disponibles depende de la arquitectura y de la implementación, y puede reducirse por el uso interno de ciertas claves por el kernel. Actualmente hay 15 claves disponibles para programas de usuario en x86.

: Este error también será devuelto si el procesador o sistema operativo no admite claves de protección. Las aplicaciones siempre deben estar preparadas para manejar este error, ya que factores fuera del control de la aplicación pueden reducir el número de claves disponibles.

## Estándares

Linux.

## Historia

Linux 4.9, glibc 2.27.

## Notas

Es seguro llamar a `pkey_alloc()` independientemente de que el sistema operativo admita claves de protección. Puede utilizarse en lugar de cualquier otro mecanismo de detección de compatibilidad; simplemente fallará con `ENOSPC` si el sistema operativo no las admite.

El núcleo garantiza que el contenido del registro de derechos de hardware (`PKRU`) se conservará sólo para las claves de protección asignadas. Mientras una clave no está asignada (ya sea antes de la primera llamada a `pkey_alloc()` que la devuelva, o tras liberarla mediante `pkey_free()`), el kernel puede modificar arbitrariamente las partes del registro de derechos que afectan al acceso mediante esa clave.

## Ejemplos

Vea `pkeys(7)`.

## Véase también

`pkey_mprotect(2)`, `pkeys(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
