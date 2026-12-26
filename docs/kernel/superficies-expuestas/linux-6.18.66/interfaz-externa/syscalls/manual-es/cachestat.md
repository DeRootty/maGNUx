# cachestat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/cachestat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/cachestat.2`; SHA-256 `7f6c07e1c72737b4d1c2357839364759286b770d5e9c427de78e083543c0a769`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`cachestat` - consultar las estadísticas de la caché de páginas de un archivo

## Sinopsis

```
#include <sys/mman.h>
```

```
int cachestat(unsigned int fd, struct cachestat_range *cstat_range,
              struct cachestat *cstat, unsigned int flags);
```

```
struct cachestat_range {
    __u64 off;
    __u64 len;
};
```

```
struct cachestat {
    __u64 nr_cache;
    __u64 nr_dirty;
    __u64 nr_writeback;
    __u64 nr_evicted;
    __u64 nr_recently_evicted;
};
```

## Descripción

`cachestat()` consulta el número de páginas en caché, páginas sucias (modificadas), páginas marcadas para escritura diferida (writeback), páginas expulsadas y páginas expulsadas recientemente en el intervalo de bytes especificado por `.off` y `.len` en la estructura `cachestat_range`.

Una página expulsada es una que estaba anteriormente en la caché de páginas, pero que ha sido retirada de ella. Se considera expulsada recientemente si su reingreso en la caché indicaría un uso activo bajo presión de memoria.

Los resultados se devuelven en una estructura `cachestat`, a la que apunta `cstat`.

Los campos `.off` y `.len` deben ser no negativos. Si `.len > 0`, el intervalo consultado es [`.off`, `.off+.len`]. Si `len == 0`, el rango es de `.off` al final del archivo.

El argumento `flags` está reservado para uso futuro y debe establecerse en `0`.

Actualmente, no se admiten archivos `hugetlbfs`.

## Valor de retorno

En caso de éxito, `cachestat()` devuelve 0. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `cstat` o `cstat_range` apuntan a una dirección inválida.

`EINVAL`

: Valor inválido `flags`.

`EBADF`

: Descriptor de archivos inválido.

`EOPNOTSUPP`

: El descriptor de archivos se refiere a un archivo `hugetlbfs`, que no está soportado.

## Estándares

Linux.

## Historia

Linux 6.5.

## Advertencias

El estado de una página puede cambiar después de que `cachestat()` lo consulte y antes de devolver los valores a la aplicación; por ello, los valores pueden estar ligeramente desactualizados.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
