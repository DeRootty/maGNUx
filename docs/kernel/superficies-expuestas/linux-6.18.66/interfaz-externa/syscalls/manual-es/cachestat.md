# cachestat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/cachestat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/cachestat.2`; SHA-256 `7f6c07e1c72737b4d1c2357839364759286b770d5e9c427de78e083543c0a769`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`cachestat` - consulta la página de estadísticas de un archivo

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

`cachestat()` consulta el número de páginas en caché, páginas sucias, páginas marcadas para el ano, páginas desalojadas y páginas recientemente desalojadas en el rango de byte especificadas por `.off` y `.len` en la estructura `cachestat_range`.

Una página desalojada es una que estaba anteriormente en el caché de la página pero que ha sido desalojada. Una página se considera recientemente desalojada si su reingreso en el caché indicaría el uso activo bajo presión de memoria.

Los resultados se devuelven en una estructura `cachestat`, señalada por el argumento `cstat`.

Los campos `.off` y `.len` deben ser no negativos. Si `.len > 0`, el rango de correos es [`.off`, `.off+.len`]. Si `len == 0`, el rango es de `.off` al final del archivo.

El argumento `flags` está reservado para uso futuro y debe ser fijado a `0`.

Actualmente, los archivos `hugetlbfs` no son compatibles.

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

Tenga en cuenta que el estado de una página puede cambiar después de `cachestat()` recuperarla pero antes de que los valores sean devueltos a la aplicación; por lo tanto, los valores pueden ser ligeramente obsoletos.
