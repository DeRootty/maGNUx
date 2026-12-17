# PR_CAPBSET_DROP(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_CAPBSET_DROP.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_CAPBSET_DROP.2const`; SHA-256 `8ee7c4a6ab50468794bf20f57bbb4f78f0eb879c67dba732467c9de202a3eb12`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_CAPBSET_DROP` - soltar una capacidad del set de conexión de la capacidad del hilo invocante

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_CAPBSET_DROP, long cap);
```

## Descripción

Deje la capacidad especificada por `cap` desde el conjunto de fijación de la capacidad del hilo invocante. Cualquier niño del hilo invocante heredará el nuevo conjunto de fijación reducido.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Las capacidades de archivo no están habilitadas en el núcleo.

`EINVAL`

: `cap` no especifica una capacidad válida.

`EPERM`

: El callador no tiene la capacidad `CAP_SETPCAP`.

## Versiones

En la biblioteca `libcap(3)` se proporciona una interfaz de alto nivel en la parte superior de esta operación en forma de `cap_drop_bound(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.25.

## Véase también

`prctl(2)`, `PR_CAPBSET_READ(2const)`, `libcap(3)`, `cap_drop_bound(3)`
