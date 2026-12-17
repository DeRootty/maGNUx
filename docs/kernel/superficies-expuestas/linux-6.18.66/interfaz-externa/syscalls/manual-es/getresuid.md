# getresuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getresuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1997, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getresuid.2`; SHA-256 `b91be2bb889d4b9b01df094983e8dd9a70216532cf31ec25028d93ab2add272d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getresuid, getresgid` - obtener datos reales, efectivos y guardados de ID de usuario/grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <unistd.h>
```

```
int getresuid(uid_t *ruid, uid_t *euid, uid_t *suid);
int getresgid(gid_t *rgid, gid_t *egid, gid_t *sgid);
```

## Descripción

`getresuid()` devuelve el verdadero `UID`, el efectivo `UID`, y el marcador-ID guardado del proceso de convocatoria, en los argumentos `ruid`, `euid`, y `suid`, respectivamente. `getresgid()` realiza la tarea análoga para los IDs de grupo del proceso.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Uno de los argumentos especificaba una dirección fuera del espacio de dirección del programa de llamadas.

## Estándares

`POSIX.1`-2024 `XSI`.

## Historia

Linux 2.1.44, glibc 2.3.2, `POSIX.1`-2024 `XSI`.

Las llamadas originales de Linux `getresuid()` y `getresgid()` solo soportaban 16-bit IDs de usuario y grupo. Posteriormente, Linux 2.4 agregó `getresuid32()` y `getresgid32()`, apoyando 32-bit IDs. Las funciones glibc `getresuid()` y `getresgid()` envolvper transparentemente se ocupan de las variaciones en las versiones del kernel.

## Véase también

`getuid(2)`, `setresuid(2)`, `setreuid(2)`, `setuid(2)`, `credentials(7)`
