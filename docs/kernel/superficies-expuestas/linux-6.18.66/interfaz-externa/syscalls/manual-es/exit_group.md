# exit_group(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/exit_group.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2004, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/exit_group.2`; SHA-256 `e3988d8cb826913d2498e249a0e005538c49a0c78bd5459d2665982a79495bb3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`exit_group` - salir todos los hilos en un proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>       /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[noreturn]] void syscall(SYS_exit_group, int status);
```

`Note`: glibc no proporciona envoltura para `exit_group()`, necesitando el uso de `syscall(2)`.

## Descripción

Esta llamada al sistema termina todos los hilos en el grupo de hilos del proceso invocante.

## Valor de retorno

Esta llamada al sistema no regresa.

## Estándares

Linux.

## Historia

Linux 2.5.35.

## Notas

Desde glibc 2.3, esta es la llamada al sistema invocada cuando se llama la función de envoltura `_exit(3)`.

## Véase también

`exit(2)`, `_exit(3)`
