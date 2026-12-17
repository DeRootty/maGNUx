# iopl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/iopl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/iopl.2`; SHA-256 `9ea07da25c0ca3cb7c062eb38ec39607c7764fec3c76e804a7f8e585ac529058`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`iopl` - cambio de nivel de privilegios I/O

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/io.h>
```

```
[[deprecated]] int iopl(int level);
```

## Descripción

`iopl()` cambia el nivel de privilegio I/O del hilo invocante, según especifican los dos bits menos significativos en `level`.

El nivel de privilegios I/O para un hilo normal es 0. Las permisos son heredadas de padres a hijos.

Esta llamada es deprecatada, es significativamente más lenta que `ioperm(2)`, y sólo se proporciona para servidores X antiguos que requieren acceso a todos los puertos 65536 I/O. Es principalmente para la arquitectura i386. En muchas otras arquitecturas no existe o siempre devolverá un error.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `level` es mayor que 3.

`ENOSYS`

: Esta llamada no es ampliada.

`EPERM`

: El hilo invocante no tiene privilegios suficientes para llamar a `iopl()`; la capacidad `CAP_SYS_RAWIO` es necesaria para elevar el nivel de privilegios I/O por encima de su valor actual.

## Versiones

glibc2 tiene un prototipo tanto en `<sys/io.h>` como en `<sys/perm.h>`. Evite este último, está disponible sólo en i386.

## Estándares

Linux.

## Historia

Antes de Linux 5.5 `iopl()` permitió que el hilo desactivara las interrupciones mientras funcionaba a un nivel de privilegios I/O más alto. Esto probablemente chocará el sistema, y no se recomienda.

Antes de Linux 3.7, en algunas arquitecturas (como i386), los permisos `were` heredados por el niño producido por `fork(2)` y se conservaban a través de `execve(2)`. Este comportamiento fue cambiado inadvertidamente en Linux 3.7, y no será reinstalado.

## Véase también

`ioperm(2)`, `outb(2)`, `capabilities(7)`
