# getresuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getresuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1997, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getresuid.2`; SHA-256 `b91be2bb889d4b9b01df094983e8dd9a70216532cf31ec25028d93ab2add272d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getresuid, getresgid` - obtener los identificadores de usuario/grupo reales, efectivos y guardados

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

`getresuid()` devuelve el UID real, el UID efectivo y el UID guardado (saved set-user-ID) del proceso invocante en los argumentos `ruid`, `euid` y `suid`, respectivamente. `getresgid()` realiza la operación análoga para los identificadores de grupo del proceso.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Uno de los argumentos especificaba una dirección fuera del espacio de direcciones del programa invocante.

## Estándares

`POSIX.1`-2024 `XSI`.

## Historia

Linux 2.1.44, glibc 2.3.2, `POSIX.1`-2024 `XSI`.

Las llamadas al sistema originales `getresuid()` y `getresgid()` de Linux solo admitían identificadores de usuario y grupo de 16 bits. Posteriormente, Linux 2.4 añadió `getresuid32()` y `getresgid32()`, con soporte para identificadores de 32 bits. Las funciones envoltorio `getresuid()` y `getresgid()` de glibc gestionan transparentemente las variaciones entre versiones del kernel.

## Véase también

`getuid(2)`, `setresuid(2)`, `setreuid(2)`, `setuid(2)`, `credentials(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
