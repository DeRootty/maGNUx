# setgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1994, Graeme W. Wilford <G.Wilford@ee.surrey.ac.uk>; Copyright 2010-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setgid.2`; SHA-256 `1b768a0db6cf1ce95cb3212a7cca359efae64fd4979ab806985e678de373c452`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setgid` - grupo de identidad

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int setgid(gid_t gid);
```

## Descripción

`setgid()` establece el ID de grupo efectivo del proceso invocante. Si el proceso invocante es privilegiado (más precisamente: tiene la capacidad `CAP_SETGID` en su espacio de nombres de usuario), el verdadero `GID` y guardado conjunto-grupo-ID también se establecen.

Bajo Linux, `setgid()` se implementa como la versión `POSIX` con la función `_POSIX_SAVED_IDS`. Esto permite un programa set-group-ID que no es set-user-ID-root para dejar todos sus privilegios de grupo, hacer algún trabajo no privatizado, y luego reiniciar el ID de grupo efectivo original de una manera segura.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El ID de grupo especificado en `gid` no es válido en este espacio de nombres de usuario.

`EPERM`

: El proceso invocante no es privilegiado (no tiene la capacidad `CAP_SETGID` en su espacio de nombres de usuario), y `gid` no coincide con el ID de grupo real o conjunto-grupo-ID guardado del proceso invocante.

## Versiones

### Diferencias de biblioteca/canal C

A nivel del núcleo, los IDs de usuario y los IDs de grupo son un atributo per-thread. Sin embargo, `POSIX` requiere que todos los hilos en un proceso compartan las mismas credenciales. La implementación `NPTL` de hilo maneja los requisitos `POSIX` proporcionando funciones de envolver para las diversas llamadas al sistema que cambian el proceso UIDs y GIDs. Estas funciones de envolturación (incluyendo la de `setgid()`) emplean una técnica de hilo de ros de señal para asegurar que cambian las credenciales Para más información, consulte `nptl(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`2001, SVr4.

La llamada original del sistema Linux `setgid()` solo soportaba 16-bit IDs de grupo. Posteriormente, Linux 2.4 agregó `setgid32()` soportando 32-bit IDs. La función glibc `setgid()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

## Véase también

`getgid(2)`, `setegid(2)`, `setregid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`
