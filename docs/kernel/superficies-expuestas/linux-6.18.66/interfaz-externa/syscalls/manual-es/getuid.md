# getuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getuid.2`; SHA-256 `0ec941402a8b49f34672c729f2abd8c7b3b86df7c0aaab3f75d28e1eae6b30fa`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getuid, geteuid` - obtener la identidad del usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
uid_t getuid(void);
uid_t geteuid(void);
```

## Descripción

`getuid()` devuelve el ID de usuario real del proceso invocante.

`geteuid()` devuelve el ID de usuario efectivo del proceso invocante.

## Errores

Estas funciones siempre son exitosas y nunca modifican `errno`.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, `POSIX.1`-1988.

En `UNIX` V6 la llamada `getuid()` devolvió `(euid << 8) + uid`. `UNIX` V7 presentó llamadas separadas `getuid()` y `geteuid()`.

Las llamadas originales de Linux `getuid()` y `geteuid()` solo soportaban 16-bit IDs de usuario. Posteriormente, Linux 2.4 añadió `getuid32()` y `geteuid32()`, con soporte para identificadores de 32 bits. Las funciones envoltorio `getuid()` y `geteuid()` de glibc gestionan de forma transparente las variaciones entre versiones del kernel.

En la arquitectura Alpha, en lugar de las dos llamadas al sistema `getuid()` y `geteuid()`, se proporciona una sola llamada `getxuid()`, que devuelve el par de UID real y efectivo. Las funciones envoltorio de glibc `getuid()` y `geteuid()` gestionan esta diferencia de forma transparente. Véase `syscall(2)` para los detalles de la asignación de registros.

## Véase también

`getresuid(2)`, `setreuid(2)`, `setuid(2)`, `credentials(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
