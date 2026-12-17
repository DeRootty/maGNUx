# mmap2(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mmap2.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mmap2.2`; SHA-256 `796c4676824c27b251e64847d2dabb33bbbcc1ed5e80c202020cd52e6f5b2f5f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`mmap2` - mapas o dispositivos en memoria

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

Esto probablemente no es la llamada al sistema en la que estás interesado; en lugar de eso, vea `mmap(2)`, que describe la función de envoltura glibc que invoca esta llamada al sistema.

El `mmap2()` sistema llamada proporciona la misma interfaz que `mmap(2)`, excepto que el argumento final especifica el offset en el archivo en 4096- unidades de bytes (en lugar de bytes, como lo hace `mmap(2)`). Esto permite aplicaciones que utilizan 32-bito `off_t` para mapear archivos grandes (hasta 2^44 bytes).

## Valor de retorno

En caso de éxito, `mmap2()` devuelve un puntero a la zona mapeada. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Problema con la obtención de los datos desde el espacio de usuario.

`EINVAL`

: (Paneras interesantes donde el tamaño de la página no es 4096 bytes.) `offset ` 4096* no es un múltiplo del tamaño de la página del sistema.

`mmap2()` también puede devolver cualquiera de los errores descritos en `mmap(2)`.

## Versiones

En arquitecturas donde esta llamada al sistema está presente, la función glibc `mmap()` wrapper invoca esta llamada al sistema en lugar de la llamada al sistema `mmap(2)`.

Esta llamada no existe en x86-64.

En ia64, la unidad para `offset` es en realidad el tamaño de la página del sistema, en lugar de 4096 bytes.

## Estándares

Linux.

## Historia

Linux 2.3.31.

## Véase también

`getpagesize(2)`, `mmap(2)`, `mremap(2)`, `msync(2)`, `shm_open(3)`
