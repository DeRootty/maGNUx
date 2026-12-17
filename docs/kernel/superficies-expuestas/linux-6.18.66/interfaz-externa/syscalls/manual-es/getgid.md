# getgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

En Alfa, en lugar de un par de `getgid()` y `getegid()` llamadas de sistema, un solo `getxgid()` sistema llamada se proporciona, que devuelve un par de GID reales y eficaces. `getgid()` y `getegid()` las funciones de envoltura transparentemente se ocupan de esto. `syscall(2)` para detalles sobre el registro de mapas.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, `POSIX.1`-1988.

Las llamadas originales de Linux `getgid()` y `getegid()` solo soportaban 16-bit IDs de grupo. Posteriormente, Linux 2.4 agregó `getgid32()` y `getegid32()`, apoyando 32-bit IDs. Las funciones glibc `getgid()` y `getegid()` envolvper se ocupan de manera transparente de las variaciones en las versiones del kernel.

## Véase también

`getresgid(2)`, `setgid(2)`, `setregid(2)`, `credentials(7)`
