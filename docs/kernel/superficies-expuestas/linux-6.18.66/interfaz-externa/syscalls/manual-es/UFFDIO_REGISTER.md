# UFFDIO_REGISTER(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_REGISTER.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-033.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2016, International Business Machines Corp.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_REGISTER.2const`; SHA-256 `998f36c241ea174755fba108e0bb01588840ead182d7c2ae04f0e1bcea5b1ef5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`UFFDIO_REGISTER` — registrar un intervalo de direcciones de memoria en el objeto userfaultfd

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

Registra un intervalo de direcciones de memoria en el objeto `userfaultfd`. Las páginas del intervalo deben ser compatibles con el modo de registro elegido. A continuación se indican los tipos de memoria admitidos en cada modo.

El campo `argp->range` define el intervalo que gestionará `userfaultfd`. Comienza en `argp->range.start` y tiene una longitud de `argp->range.len` bytes.

El campo `argp->mode` indica el modo de funcionamiento deseado para esa región. Para configurarlo se pueden combinar los siguientes valores mediante OR bit a bit, con las restricciones indicadas.

- `UFFDIO_REGISTER_MODE_MISSING`. Detecta fallos de página por ausencia de la página. En Linux 4.3 solo se admitían intervalos anónimos privados. Desde Linux 4.11 también se admiten intervalos de `hugetlbfs` y de memoria compartida.
- `UFFDIO_REGISTER_MODE_WP`. Detecta fallos de página en páginas protegidas contra escritura. Desde Linux 5.7, el manual indica que solo son compatibles los intervalos anónimos privados.
- `UFFDIO_REGISTER_MODE_MINOR`. Detecta fallos de página menores. En Linux 5.13 solo se admitían intervalos de `hugetlbfs`. Linux 5.14 añadió la compatibilidad con intervalos de `shmem`.
- `UFFDIO_REGISTER_MODE_RWP` (desde Linux 7.2). Detecta fallos de página en páginas protegidas contra lectura y escritura. Una vez protegido el intervalo con `UFFDIO_RWPROTECT(2const)`, cada acceso de lectura o escritura a una página presente dentro del intervalo registrado genera una notificación. Combinar este modo con `UFFDIO_REGISTER_MODE_WP` provoca el error `EINVAL`. Se admiten intervalos anónimos, de `shmem` y de `hugetlbfs`.

Si la operación tiene éxito, el núcleo actualiza la máscara de bits `argp->ioctls` para indicar las operaciones de `ioctl(2)` disponibles en ese intervalo.

| Bit | Operación admitida |
| --- | --- |
| `1 << _UFFDIO_COPY` | `UFFDIO_COPY` |
| `1 << _UFFDIO_WAKE` | `UFFDIO_WAKE` |
| `1 << _UFFDIO_WRITEPROTECT` | `UFFDIO_WRITEPROTECT` |
| `1 << _UFFDIO_ZEROPAGE` | `UFFDIO_ZEROPAGE` |
| `1 << _UFFDIO_CONTINUE` | `UFFDIO_CONTINUE` |
| `1 << _UFFDIO_POISON` | `UFFDIO_POISON` |
| `1 << _UFFDIO_RWPROTECT` | `UFFDIO_RWPROTECT` (desde Linux 7.2) |

El bit de `UFFDIO_RWPROTECT` solo se comunica si el intervalo se registró con `UFFDIO_REGISTER_MODE_RWP`, que a su vez exige haber negociado `UFFD_FEATURE_RWP`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EBUSY`. Un mapeo del intervalo indicado ya está registrado en otro objeto `userfaultfd`.
- `EFAULT`. `argp` apunta fuera del espacio de direcciones accesible del proceso que llama.
- `EINVAL`. El campo `mode` contiene un bit no válido o no admitido, o bien vale cero.
- `EINVAL`. No hay ningún mapeo en el intervalo indicado.
- `EINVAL`. `range.start` o `range.len` no es múltiplo del tamaño de página del sistema, `range.len` vale cero o estos campos no son válidos por otro motivo.
- `EINVAL`. Hay un mapeo incompatible en el intervalo de direcciones indicado.

## Estándares

Linux.

## Historia

Linux 4.3.

## Ejemplos

Véase `userfaultfd(2)`.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `UFFDIO_UNREGISTER(2const)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
