# remap_file_pages(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/remap_file_pages.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/remap_file_pages.2`; SHA-256 `bc947bb69a0cfa48c43bba8959a973d072235a085dbeaf3825a7acb622c5c344`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`remap_file_pages` - crear una asignación de archivos no lineal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <sys/mman.h>
```

```
[[deprecated]] int remap_file_pages(size_t size;
                                    void addr[size], size_t size,
                                    int prot, size_t pgoff, int flags);
```

## Descripción

Nota: esta llamada al sistema se caracterizó como deprecated comenzando con Linux 3.16. En Linux 4.0, la implementación fue reemplazada por una emulación de canal más lenta. Esas pocas aplicaciones que utilizan esta llamada al sistema deben considerar la migración a alternativas. Este cambio se hizo porque el código del núcleo de esta llamada al sistema era complejo, y se cree que es poco utilizado o quizás incluso completamente desuso. Mientras que tenía algunos casos de uso en aplicaciones de base de datos en 32- sistemas de bits, esos casos de uso no existen en 64- sistemas de bits.

La llamada al sistema `remap_file_pages()` se utiliza para crear una asignación no lineal, es decir, una asignación en la que las páginas del archivo se mapean en un orden no secuencial en memoria. La ventaja de utilizar `remap_file_pages()` sobre el uso de llamadas repetidas a `mmap(2)` es que el enfoque anterior no requiere que el núcleo cree estructuras de datos adicionales `VMA` (Virtual Memory Area).

Para crear una asignación no lineal realizamos los siguientes pasos:

1.

: Utilice `mmap(2)` para crear una asignación (que es inicialmente lineal). Esta asignación debe crearse con el indicador `MAP_SHARED`.

2.

: Utilice una o más llamadas a `remap_file_pages()` para reorganizar la correspondencia entre las páginas de la asignación y las páginas del archivo. Es posible mapear la misma página de un archivo en múltiples ubicaciones dentro de la región mapeada.

Los argumentos `pgoff` y `size` especifican la región del archivo que se va a reubicar dentro de la asignación: `pgoff` es un desplazamiento del archivo en unidades del tamaño de página del sistema; `size` es la longitud de la región en bytes.

El argumento `addr` sirve dos propósitos. Primero, identifica la asignación cuyas páginas queremos reorganizar. Por lo tanto, `addr` debe ser una dirección que se encuentra dentro de una región previamente mapeada por una llamada a `mmap(2)`. Segundo, `addr` especifica la dirección a la que se colocarán las páginas de archivo identificadas por `pgoff` y `size`.

Los valores especificados en `addr` y `size` deben ser múltiples del tamaño de la página del sistema. Si no lo son, entonces el núcleo redondea ambos valores `down` al múltiplo más cercano del tamaño de la página.

El argumento `prot` debe ser especificado como 0.

El argumento `flags` tiene el mismo significado que para `mmap(2)`, pero todas los indicadores distintas de `MAP_NONBLOCK` son ignoradas.

## Valor de retorno

En caso de éxito, `remap_file_pages()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `addr` no se refiere a una asignación válida creada con el indicador `MAP_SHARED`.

`EINVAL`

: `addr`, `size`, `prot`, o `pgoff` es inválido.

## Estándares

Linux.

## Historia

Linux 2.5.46, glibc 2.3.3.

## Notas

Desde Linux 2.6.23, `remap_file_pages()` crea mapas no lineales solamente en sistemas de archivos en memoria tales como `tmpfs(5)`, enormestlbfs o ramfs. En sistemas de archivos con una tienda de respaldo, `remap_file_pages()` no es mucho más eficiente que usar `mmap(2)` para ajustar las partes del archivo se mapean a qué direcciones.

## Véase también

`getpagesize(2)`, `mmap(2)`, `mmap2(2)`, `mprotect(2)`, `mremap(2)`, `msync(2)`
