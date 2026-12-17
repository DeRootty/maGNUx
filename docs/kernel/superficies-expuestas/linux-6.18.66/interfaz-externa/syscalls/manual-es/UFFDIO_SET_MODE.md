# UFFDIO_SET_MODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_SET_MODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_SET_MODE.2const`; SHA-256 `03aa90b8366b58391e019e7ffb9b271bd06ad355e5e7dcde4c72f654a128ed14`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_SET_MODE` - toggle userfaultfd modo de ejecución bits

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_SET_MODE, struct uffdio_set_mode *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_set_mode {
    __u64  enable;   /* Feature bits to set */
    __u64  disable;  /* Feature bits to clear */
};
```

## Descripción

Activa o desactiva funcionalidades de userfaultfd que pueden cambiarse en tiempo de ejecución.

Los bits establecidos en `.enable` activan las funcionalidades indicadas; los establecidos en `.disable` las desactivan. Los dos campos no deben solaparse. Actualmente solo `UFFD_FEATURE_RWP_ASYNC` es un bit válido en cualquiera de los campos; cualquier otro bit hace que el ioctl falle con `EINVAL`. Activar `UFFD_FEATURE_RWP_ASYNC` también requiere haber negociado `UFFD_FEATURE_RWP` al efectuar `UFFDIO_API(2const)`.

La operación se serializa contra fallos de página en vuelo, por lo que el nuevo modo se hace efectivo sólo después de que cada falla que comenzó antes de que la llamada haya terminado, y cualquier falla que comience después de la llamada observa el nuevo modo. Esto permite que un solo usuario se intercambie entre la detección de asinc ligero y el desalojo sincronizado sin reinscribir sus rangos.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Un poco más que `UFFD_FEATURE_RWP_ASYNC` fue especificado en `.enable` o `.disable`.

`EINVAL`

: Los campos `.enable` y `.disable` superponen.

`EINVAL`

: `UFFD_FEATURE_RWP_ASYNC` fue solicitado sin `UFFD_FEATURE_RWP` habiendo sido negociado.

`EFAULT`

: `argp` se refiere a una dirección que está fuera del espacio de dirección accesible del proceso invocante.

## Estándares

Linux.

## Historia

Linux 7.2.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
