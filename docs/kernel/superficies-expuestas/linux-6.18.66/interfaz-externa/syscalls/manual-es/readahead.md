# readahead(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readahead.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2004, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/readahead.2`; SHA-256 `0e734bcba8ece20565fb30c6b88226c3ab05c0c7a8b89bd08c521657da4f85aa`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`readahead` - iniciar la lectura anticipada de un archivo en la caché de páginas

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#define _FILE_OFFSET_BITS 64
#include <fcntl.h>
```

```
ssize_t readahead(int fd, off_t offset, size_t count);
```

## Descripción

`readahead()` inicia la lectura anticipada de un archivo para que las lecturas posteriores puedan satisfacerse desde la caché sin bloquearse esperando la E/S de disco, suponiendo que se haya iniciado con suficiente antelación y que otra actividad del sistema no haya expulsado entretanto las páginas de la caché.

El argumento `fd` es un descriptor de archivo que identifica el archivo que se leerá. `offset` indica la posición inicial de lectura y `count` el número de bytes que se leerán. La E/S se realiza en páginas completas: `offset` se redondea efectivamente hacia abajo hasta un límite de página y se leen bytes hasta el siguiente límite de página mayor o igual que `offset+count`. `readahead()` no lee más allá del final del archivo. El desplazamiento de la descripción de archivo abierto a la que hace referencia `fd` no se modifica.

## Valor de retorno

En caso de éxito, `readahead()` regresa 0; en el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido o no está abierto para la lectura.

`EINVAL`

: `fd` no se refiere a un tipo de archivo al que se puede aplicar `readahead()`.

## Versiones

En algunas arquitecturas de 32 bits difiere la firma de invocación de esta llamada al sistema, por las razones descritas en `syscall(2)`.

## Estándares

Linux.

## Historia

Linux 2.4.13, glibc 2.3.

## Notas

`_FILE_OFFSET_BITS` debe definirse con valor 64 en código que utilice un puntero a `readahead` si se pretende que sea portable a plataformas tradicionales x86 y ARM de 32 bits, donde el ancho predeterminado de `off_t` es de 32 bits.

## Fallos

`readahead()` intenta planificar las lecturas en segundo plano y retornar de inmediato. Sin embargo, puede bloquear mientras lee los metadatos del sistema de archivos necesarios para localizar los bloques solicitados. Esto ocurre con frecuencia con ext[234] en archivos grandes que utilizan bloques indirectos en lugar de extents (extensiones de bloques contiguos), dando la apariencia de que la llamada bloquea hasta que se leen los datos solicitados.

## Véase también

`lseek(2)`, `madvise(2)`, `mmap(2)`, `posix_fadvise(2)`, `read(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
