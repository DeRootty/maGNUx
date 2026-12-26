# setgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1994, Graeme W. Wilford <G.Wilford@ee.surrey.ac.uk>; Copyright 2010-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setgid.2`; SHA-256 `1b768a0db6cf1ce95cb3212a7cca359efae64fd4979ab806985e678de373c452`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setgid` — establecer la identidad de grupo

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

`setgid()` establece el ID de grupo efectivo del proceso invocante. Si el proceso invocante es privilegiado (más precisamente: tiene la capacidad `CAP_SETGID` en su espacio de nombres de usuario), también se establecen el GID real y el GID guardado (saved set-group-ID).

En Linux, `setgid()` se implementa como la versión POSIX con la característica `_POSIX_SAVED_IDS`. Esta permite que un programa set-group-ID que no sea set-user-ID-root abandone todos sus privilegios de grupo, realice trabajo sin privilegios y luego recupere de manera segura su GID efectivo original.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El ID de grupo especificado en `gid` no es válido en este espacio de nombres de usuario.

`EPERM`

: El proceso invocante no es privilegiado (no tiene la capacidad `CAP_SETGID` en su espacio de nombres de usuario), y `gid` no coincide con el GID real o el GID guardado (saved set-group-ID) del proceso invocante.

## Versiones

### Diferencias entre la biblioteca C y el kernel

En el kernel, los identificadores de usuario y de grupo son atributos de cada hilo. Sin embargo, POSIX exige que todos los hilos de un proceso compartan las mismas credenciales. La implementación de hilos NPTL satisface ese requisito proporcionando funciones envoltorio para las distintas llamadas al sistema que modifican los UID y GID de los procesos. Dichos envoltorios (incluido el de `setgid()`) emplean una técnica basada en señales para garantizar que cuando un hilo cambia sus credenciales, todos los demás hilos del proceso también cambien sus credenciales. Véase `nptl(7)` para más detalles.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4.

La llamada original del sistema Linux `setgid()` solo soportaba 16-bit IDs de grupo. Posteriormente, Linux 2.4 agregó `setgid32()` soportando 32-bit IDs. La función glibc `setgid()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

## Véase también

`getgid(2)`, `setegid(2)`, `setregid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
