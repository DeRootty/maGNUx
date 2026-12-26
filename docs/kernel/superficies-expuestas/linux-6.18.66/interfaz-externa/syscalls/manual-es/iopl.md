# iopl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/iopl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/iopl.2`; SHA-256 `9ea07da25c0ca3cb7c062eb38ec39607c7764fec3c76e804a7f8e585ac529058`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`iopl` - cambiar el nivel de privilegios de E/S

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

`iopl()` cambia el nivel de privilegios de E/S del hilo invocante, según especifican los dos bits menos significativos en `level`.

El nivel de privilegios de E/S de un hilo normal es 0. Los permisos se heredan de padres a hijos.

Esta llamada está obsoleta, es considerablemente más lenta que `ioperm(2)` y solo se ofrece para servidores X antiguos que necesitan acceso a los 65536 puertos de E/S. Es principalmente para la arquitectura i386. En muchas otras arquitecturas no existe o siempre devolverá un error.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `level` es mayor que 3.

`ENOSYS`

: Esta llamada no está implementada.

`EPERM`

: El hilo invocante no tiene privilegios suficientes para llamar a `iopl()`; la capacidad `CAP_SYS_RAWIO` es necesaria para elevar el nivel de privilegios de E/S por encima de su valor actual.

## Versiones

glibc2 tiene un prototipo tanto en `<sys/io.h>` como en `<sys/perm.h>`. Evite este último, está disponible sólo en i386.

## Estándares

Linux.

## Historia

Antes de Linux 5.5, `iopl()` permitía al hilo desactivar las interrupciones mientras se ejecutaba con un nivel de privilegios de E/S elevado. Esto probablemente provocaría el fallo del sistema y no se recomienda.

Antes de Linux 3.7, en algunas arquitecturas (como i386), los permisos se heredaban en el proceso hijo creado mediante `fork(2)` y se conservaban tras `execve(2)`. Este comportamiento cambió inadvertidamente en Linux 3.7 y no se restablecerá.

## Véase también

`ioperm(2)`, `outb(2)`, `capabilities(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
