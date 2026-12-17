# readahead(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readahead.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2004, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/readahead.2`; SHA-256 `0e734bcba8ece20565fb30c6b88226c3ab05c0c7a8b89bd08c521657da4f85aa`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`readahead` - iniciar archivo readahead en página cache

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

`readahead()` inicia readahead en un archivo para que las lecturas posteriores de ese archivo se satisfagan del caché, y no bloqueen el disco I/O (asumiendo que la cabeza de lectura se inició lo suficientemente temprano y que otra actividad en el sistema no hizo en el tiempo las páginas de descarga de la caché).

El `fd` argumentación es un descriptor de archivo que identifica el archivo que debe ser leído. `offset` argument especifica el punto de partida desde el cual se deben leer y leer los datos `count` especifica el número de bytes que se leen. I/O se realiza en páginas enteras, de modo que `offset` es efectivamente redondeado a un límite de página y los bytes se leen hasta el límite de la página siguiente mayor o igual a `(offset+count)`. `readahead()` no lee más allá del final del archivo. El desplazamiento del archivo de la descripción de archivo abierta a la que se refiere el descriptor de archivo `fd` se deja sin cambios.

## Valor de retorno

En caso de éxito, `readahead()` regresa 0; en el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos válido o no está abierto para la lectura.

`EINVAL`

: `fd` no se refiere a un tipo de archivo al que se puede aplicar `readahead()`.

## Versiones

En algunas arquitecturas 32-bit, la firma de llamadas para esta llamada al sistema difiere, por las razones descritas en `syscall(2)`.

## Estándares

Linux.

## Historia

Linux 2.4.13, glibc 2.3.

## Notas

`_FILE_OFFSET_BITS` debe definirse para ser 64 en código que utiliza un puntero a `readahead`, si el código está destinado a ser portátil a las plataformas tradicionales 32-bit x86 y `ARM` donde la anchura de `off_t` predetermina a 32 bits.

## Fallos

`readahead()` intenta programar las lecturas en el fondo y volver inmediatamente. Sin embargo, puede bloquear mientras lee los metadatos del sistema de archivos necesarios para localizar los bloques solicitados. Esto ocurre con frecuencia con ext[234] en grandes archivos utilizando bloques indirectos en lugar de las dimensiones, dando la apariencia de que la llamada bloquea hasta que se leen los datos solicitados.

## Véase también

`lseek(2)`, `madvise(2)`, `mmap(2)`, `posix_fadvise(2)`, `read(2)`
