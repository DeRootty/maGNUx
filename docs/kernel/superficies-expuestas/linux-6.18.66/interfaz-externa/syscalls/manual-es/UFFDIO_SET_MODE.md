# UFFDIO_SET_MODE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_SET_MODE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_SET_MODE.2const`; SHA-256 `03aa90b8366b58391e019e7ffb9b271bd06ad355e5e7dcde4c72f654a128ed14`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_SET_MODE` - activar o desactivar bits de modo de userfaultfd en tiempo de ejecución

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

La operación se serializa con los fallos de página en curso, por lo que el nuevo modo solo entra en vigor después de que hayan terminado todos los fallos iniciados antes de la llamada, y los fallos que se inicien después observan el nuevo modo. Esto permite que un mismo userfaultfd cambie entre la detección asíncrona de bajo coste y la expulsión síncrona sin volver a registrar sus rangos.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Se especificó un bit distinto de `UFFD_FEATURE_RWP_ASYNC` en `.enable` o `.disable`.

`EINVAL`

: Los campos `.enable` y `.disable` se solapan.

`EINVAL`

: Se solicitó `UFFD_FEATURE_RWP_ASYNC` sin haber negociado `UFFD_FEATURE_RWP`.

`EFAULT`

: `argp` se refiere a una dirección que está fuera del espacio de direcciones accesible del proceso invocante.

## Estándares

Linux.

## Historia

Linux 7.2.

> Nota de alcance: el original sitúa esta operación en Linux 7.2, posterior a la versión 6.18.66 objeto del catálogo. Su inclusión conserva el inventario de man-pages 6.20, no demuestra disponibilidad en ese kernel.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
