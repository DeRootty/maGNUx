# sgetmask(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sgetmask.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sgetmask.2`; SHA-256 `7637d77f68fcf93d1d0fef6e0a581729ee1df5f310bdcd1136d6a5335fd9f28b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sgetmask, ssetmask` - manipulación de máscara de señal (obsoleto)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
[[deprecated]] long syscall(SYS_sgetmask, void);
[[deprecated]] long syscall(SYS_ssetmask, long newmask);
```

## Descripción

Estas llamadas al sistema son obsoletas. No las use; use `sigprocmask(2)` en lugar.

`sgetmask()` devuelve la máscara de señal del proceso invocante.

`ssetmask()` establece la máscara de señal del proceso invocante al valor dado en `newmask`. La máscara de señal anterior es devuelta.

Las máscaras de señal tratadas por estas dos llamadas son máscaras de bit simple (a diferencia de `sigset_t` utilizado por `sigprocmask(2)`); use `sigmask(3)` para crear e inspeccionar estas máscaras.

## Valor de retorno

`sgetmask()` siempre regresa con éxito la máscara de señal. `ssetmask()` siempre tiene éxito, y devuelve la máscara de señal anterior.

## Errores

Este sistema llama siempre tener éxito.

## Estándares

Linux.

## Historia

Desde Linux 3.16, el soporte para estas llamadas de sistema es opcional, dependiendo de si el núcleo fue construido con la opción `CONFIG_SGETMASK_SYSCALL`.

## Notas

Estas llamadas al sistema no son conscientes de los números de señal más grandes que 31 (es decir, señales en tiempo real).

Estas llamadas al sistema no existen en x86-64.

No es posible bloquear `SIGSTOP` o `SIGKILL`.

## Véase también

`sigprocmask(2)`, `signal(7)`
