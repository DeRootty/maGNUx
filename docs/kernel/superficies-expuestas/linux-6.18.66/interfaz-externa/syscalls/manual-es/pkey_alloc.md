# pkey_alloc(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pkey_alloc.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

El `pkey_alloc()` `flags` está reservado para uso futuro y actualmente debe ser especificado como 0.

El argumento `pkey_alloc()` `access_rights` puede contener operaciones cero o más desactivables:

`PKEY_DISABLE_ACCESS`

: Desactivar todos los datos de acceso a la memoria cubiertos por la clave de protección devuelta.

`PKEY_DISABLE_WRITE`

: Desactivar el acceso a la memoria cubierta por la llave de protección devuelta.

`pkey_free()` libera una clave de protección y la pone a disposición para asignaciones posteriores. Después de que se ha liberado una clave de protección, puede que ya no se utilice en ninguna operación relacionada con la protección.

Una aplicación no debe llamar a `pkey_free()` sobre ninguna clave de protección que haya sido asignada a un rango de dirección por `pkey_mprotect(2)` y que todavía está en uso. El comportamiento en este caso es indefinido y puede resultar en un error.

## Valor de retorno

En caso de éxito, `pkey_alloc()` devuelve un valor clave de protección positivo. En caso de éxito, `pkey_free()` devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `pkey`, `flags`, o `access_rights` es inválido.

`ENOSPC`

: (`pkey_alloc()`) Se han asignado todas las claves de protección disponibles para el proceso actual. El número de claves disponibles es específico para arquitectura y aplicación específica y puede reducirse mediante el uso interno del núcleo de ciertas teclas. Actualmente hay 15 claves disponibles para programas de usuario en x86.

: Este error también será devuelto si el procesador o sistema operativo no soporta las claves de protección. Las aplicaciones siempre deben estar preparadas para manejar este error, ya que factores fuera del control de la aplicación pueden reducir el número de teclas disponibles.

## Estándares

Linux.

## Historia

Linux 4.9, glibc 2.27.

## Notas

`pkey_alloc()` siempre es seguro llamar independientemente de si el sistema operativo soporta las teclas de protección. Se puede utilizar en lugar de cualquier otro mecanismo para detectar soporte de teclas y simplemente fallará con el error `ENOSPC` si el sistema operativo no tiene soporte de teclas.

El núcleo garantiza que el contenido del registro de derechos de hardware (`PKRU`) se conservará sólo para las claves de protección asignadas. Cada vez que una clave no se encuentra asignada (ya antes de la primera llamada que devuelve la tecla `pkey_alloc()` o después de que se libera a través de `pkey_free()`), el núcleo puede realizar cambios arbitrarios a las partes del registro de derechos que afectan el acceso a esa clave.

## Ejemplos

Vea `pkeys(7)`.

## Véase también

`pkey_mprotect(2)`, `pkeys(7)`
