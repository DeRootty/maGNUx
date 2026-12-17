# UFFDIO_REGISTER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_REGISTER.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_REGISTER.2const`; SHA-256 `998f36c241ea174755fba108e0bb01588840ead182d7c2ae04f0e1bcea5b1ef5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_REGISTER` - registre un rango de dirección de memoria con el objeto userfaultfd

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_REGISTER, struct uffdio_register *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_range {
    __u64  start;   /* Start of range */
    __u64  len;     /* Size of range (bytes) */
};
struct uffdio_register {
    struct uffdio_range  range;
    __u64                mode;    /* Desired mode of operation (input) */
    __u64                ioctls;  /* Available ioctl()s (output) */
};
```

## Descripción

Registrar un rango de dirección de memoria con el objeto userfaultfd. Las páginas del rango deben ser “compatibles”. Por favor, consulte la lista de modos de registro a continuación para los backends de memoria compatibles para cada modo.

El campo `argp->range` define un rango de memoria que comienza a `argp->range.start` y continúa para `argp->range.len` bytes que debe ser manejado por el usuariofaultfd.

El campo `argp->mode` define el modo de operación deseado para esta región de memoria. Los siguientes valores pueden ser combinado mediante OR bit a bit para establecer el modo userfaultfd para el rango especificado:

`UFFDIO_REGISTER_MODE_MISSING`

: Errores de página de seguimiento en páginas desaparecidas. Desde Linux 4.3, sólo los rangos anónimos privados son compatibles. Desde Linux 4.11, los rangos de memoria compartidos y los enormes tlbfs también son compatibles.

`UFFDIO_REGISTER_MODE_WP`

: Errores de página de seguimiento en páginas protegidas por escrito. Desde Linux 5.7, sólo los rangos anónimos privados son compatibles.

`UFFDIO_REGISTER_MODE_MINOR`

: Rastrear fallas de página menores. Desde Linux 5.13, sólo los rangos de tlbfs son compatibles. Desde Linux 5.14, se agregó compatibilidad con rangos de shmem.

`UFFDIO_REGISTER_MODE_RWP` (desde Linux 7.2)

: Errores de página de seguimiento en páginas protegidas por lectura. Cada acceso (leer o escribir) a una página presente dentro del rango registrado genera una notificación una vez que el rango ha sido protegido con `UFFDIO_RWPROTECT(2const)`. Este modo no puede combinarse con `UFFDIO_REGISTER_MODE_WP`; intentar hacerlo falla con `EINVAL`. Anónimo, shmem y enormes rangos de tlbfs son compatibles.

Si la operación es exitosa, el kernel modifica el campo `argp->ioctls` bit-mask para indicar qué operaciones `ioctl(2)` están disponibles para el rango especificado. Esta máscara de bit devuelto puede contener los siguientes bits:

`1 << _UFFDIO_COPY`

: La operación `UFFDIO_COPY` es compatible.

`1 << _UFFDIO_WAKE`

: La operación `UFFDIO_WAKE` es compatible.

`1 << _UFFDIO_WRITEPROTECT`

: La operación `UFFDIO_WRITEPROTECT` es compatible.

`1 << _UFFDIO_ZEROPAGE`

: La operación `UFFDIO_ZEROPAGE` es compatible.

`1 << _UFFDIO_CONTINUE`

: La operación `UFFDIO_CONTINUE` es compatible.

`1 << _UFFDIO_POISON`

: La operación `UFFDIO_POISON` es compatible.

`1 << _UFFDIO_RWPROTECT` (desde Linux 7.2)

: La operación `UFFDIO_RWPROTECT` es compatible. Esta parte se reporta sólo cuando el rango fue registrado con `UFFDIO_REGISTER_MODE_RWP` (que en sí requiere `UFFD_FEATURE_RWP` para haber sido negociado).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EBUSY`

: Un mapeo en el rango especificado se registra con otro objeto de usuario.

`EFAULT`

: `argp` se refiere a una dirección que está fuera del espacio de dirección accesible del proceso invocante.

`EINVAL`

: Se especificó un bit inválido o no soportado en el campo `mode`; o el campo `mode` era cero.

`EINVAL`

: No hay ningún mapeo en el rango de direcciones especificados.

`EINVAL`

: `range.start` o `range.len` no es un múltiplo del tamaño de la página del sistema; o, `range.len` es cero; o estos campos son inválidos de otra manera.

`EINVAL`

: Allí como una asignación incompatible en el rango de direcciones especificado.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Vea `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `UFFDIO_UNREGISTER(2const)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
