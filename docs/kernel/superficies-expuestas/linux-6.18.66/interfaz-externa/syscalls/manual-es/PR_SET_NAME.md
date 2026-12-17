# PR_SET_NAME(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_NAME.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, Guillem Jover <guillem@hadrons.org>; Copyright 2006-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_NAME.2const`; SHA-256 `7c68a21ab9d44608acce01c1ce55226da6f9286ae85d4230dcb0bc5a32d45890`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_NAME, PR_GET_NAME` - operaciones en un proceso o hilo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_NAME, const char *name);
int prctl(PR_GET_NAME, char name[16]);
```

## Descripción

`PR_SET_NAME`

: Establecer el nombre del hilo invocante, utilizando el valor en la ubicación apuntada por `name`.

: El nombre puede ser hasta 16 bytes largo, incluyendo el byte null final. Si la longitud de la cadena, incluyendo el byte null final, excede 16 bytes, la cadena está silenciosamente truncada.

`PR_GET_NAME` (desde Linux 2.6.11)

: Devuelve el nombre del hilo invocante, en el búfer apuntado por `name`. La cadena devuelta será nula-terminada.

Este es el mismo atributo que se puede configurar a través de `pthread_setname_np(3)` y recuperar utilizando `pthread_getname_np(3)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `name` es una dirección inválida.

## Archivos

`/proc/self/task/`tid`/comm`

: El atributo es igualmente accesible a través de este archivo (ver `proc_pid_comm(5)`), donde `tid` es el ID de hilo del hilo invocante, como devuelto por `gettid(2)`.

## Estándares

Linux.

## Historia

`PR_SET_NAME`

: Linux 2.6.9.

`PR_GET_NAME`

: Linux 2.6.11.

## Véase también

`prctl(2)`, `pthread_setname_np(3)`, `pthread_getname_np(3)`, `proc_pid_comm(5)`
