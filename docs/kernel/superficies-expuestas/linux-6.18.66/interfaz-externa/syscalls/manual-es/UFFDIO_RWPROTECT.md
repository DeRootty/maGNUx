# UFFDIO_RWPROTECT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_RWPROTECT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_RWPROTECT.2const`; SHA-256 `bb00c3ab47b47852f9191c87ab3f02f956c566c7a60cdc8ee4ca41460b686b92`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_RWPROTECT` - read-write-protect o desproteger un rango de memoria registrado por el usuariofaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_RWPROTECT, struct uffdio_rwprotect *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_rwprotect {
    struct uffdio_range  range;  /* Range to change RWP on */
    __u64                mode;   /* Mode flags */
};
```

## Descripción

Protección de lectura o desprotección de un rango de memoria registrado por el usuariofaultfd con el modo `UFFDIO_REGISTER_MODE_RWP`.

Se admiten los siguientes bits de modo:

`UFFDIO_RWPROTECT_MODE_RWP`

: Cuando se establece este bit de modo, el ioctl instala protección de escritura de lectura en cada página presente en el rango especificado por `.range`. De lo contrario el ioctl elimina la protección de escritura de lectura de la gama, que es también cómo un controlador de falla resuelve una notificación `UFFD_PAGEFAULT_FLAG_RWP`.

`UFFDIO_RWPROTECT_MODE_DONTWAKE`

: Cuando se establece este bit de modo, no despierte ningún hilo que espere la resolución de página por defecto después de la operación. Esto se puede especificar sólo si `UFFDIO_RWPROTECT_MODE_RWP` no se especifica.

La protección de la escritura de lectura sólo afecta a páginas que actualmente están pobladas en el rango; las direcciones no cubiertas se quedan sin tocar. Para mapas anónimos, la protección se conserva en la página de recuperación (los paseos marcador en la entrada de intercambio) y la migración. Para mapas con shmem y archivos respaldados, la protección se disminuye cuando la página de respaldo se recupera. Los californistas también deben re-armar un rango con `UFFDIO_RWPROTECT` después de cualquier operación que descienda explícitamente la página subyacente: `MADV_DONTNEED` en memoria anónima, agujero-punch en shmem, truncación de un mapeo de archivos.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El campo `start` o `len` de la estructura `uffdio_range` no era un múltiplo del tamaño de la página del sistema, o `len` era cero, o el rango especificado era inválido, o se especificó un bit de modo inválido, o `UFFDIO_RWPROTECT_MODE_DONTWAKE` fue especificado junto con `UFFDIO_RWPROTECT_MODE_RWP`.

`EAGAIN`

: El proceso fue interrumpido; reiniciar esta llamada.

`ENOENT`

: El rango especificado en `.range` no es válido; por ejemplo, la dirección virtual no existe, o parte del rango no está registrado con `UFFDIO_REGISTER_MODE_RWP`.

`EFAULT`

: Encontramos una falla genérica durante el procesamiento.

## Estándares

Linux.

## Historia

Linux 7.2.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
