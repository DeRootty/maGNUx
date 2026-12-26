# mmap2(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mmap2.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mmap2.2`; SHA-256 `796c4676824c27b251e64847d2dabb33bbbcc1ed5e80c202020cd52e6f5b2f5f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mmap2` - mapear archivos o dispositivos en memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>    /* Definition of MAP_* and PROT_* constants */
#include <sys/syscall.h> /* Definition of SYS_* constants */
#include <unistd.h>
```

```
void *syscall(SYS_mmap2, unsigned long addr, unsigned long length,
              unsigned long prot, unsigned long flags,
              unsigned long fd, unsigned long pgoffset);
```

## Descripción

Probablemente esta no sea la llamada al sistema que le interesa; véase `mmap(2)`, que describe la función envoltorio de glibc que la invoca.

La llamada al sistema `mmap2()` ofrece la misma interfaz que `mmap(2)`, salvo que su último argumento especifica el desplazamiento dentro del archivo en unidades de 4096 bytes (en lugar de bytes, como en `mmap(2)`). Así, las aplicaciones que utilizan `off_t` de 32 bits pueden mapear archivos grandes (de hasta 2^44 bytes).

## Valor de retorno

En caso de éxito, `mmap2()` devuelve un puntero a la zona mapeada. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Problema con la obtención de los datos desde el espacio de usuario.

`EINVAL`

: (Diversas plataformas en que el tamaño de página no es de 4096 bytes.) `offset * 4096` no es múltiplo del tamaño de página del sistema.

`mmap2()` también puede devolver cualquiera de los errores descritos en `mmap(2)`.

## Versiones

En arquitecturas donde esta llamada al sistema está presente, la función envoltorio `mmap()` de glibc invoca esta llamada al sistema en lugar de la llamada al sistema `mmap(2)`.

Esta llamada no existe en x86-64.

En ia64, la unidad para `offset` es en realidad el tamaño de la página del sistema, en lugar de 4096 bytes.

## Estándares

Linux.

## Historia

Linux 2.3.31.

## Véase también

`getpagesize(2)`, `mmap(2)`, `mremap(2)`, `msync(2)`, `shm_open(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
