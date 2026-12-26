# getgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getgid.2`; SHA-256 `2d91450eb00b4c6e3580fca83ef20c21271b3507efc2790ed3d232bfdf31a7bd`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getgid, getegid` - obtener identidad de grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
gid_t getgid(void);
gid_t getegid(void);
```

## Descripción

`getgid()` devuelve el ID de grupo real del proceso invocante.

`getegid()` devuelve el ID de grupo efectivo del proceso invocante.

## Errores

Estas funciones siempre son exitosas y nunca modifican `errno`.

## Versiones

En la arquitectura Alpha, en lugar de las dos llamadas al sistema `getgid()` y `getegid()`, se proporciona una sola llamada `getxgid()` que devuelve el par de GID real y efectivo. Los envoltorios `getgid()` y `getegid()` de glibc gestionan esta diferencia de forma transparente. Véase `syscall(2)` para los detalles de la asignación de registros.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, `POSIX.1`-1988.

Las llamadas originales de Linux `getgid()` y `getegid()` solo soportaban 16-bit IDs de grupo. Posteriormente, Linux 2.4 añadió `getgid32()` y `getegid32()`, con soporte para identificadores de 32 bits. Las funciones envoltorio `getgid()` y `getegid()` de glibc gestionan de forma transparente las variaciones entre versiones del kernel.

## Véase también

`getresgid(2)`, `setgid(2)`, `setregid(2)`, `credentials(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
