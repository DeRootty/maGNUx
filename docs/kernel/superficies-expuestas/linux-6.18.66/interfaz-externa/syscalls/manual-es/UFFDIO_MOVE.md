# UFFDIO_MOVE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_MOVE.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-022.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_MOVE.2const`; SHA-256 `c7124d323753c774c2a8c99328e83a39f0a354a369311b760ddb2716fcc2aceb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`UFFDIO_MOVE` — mover atómicamente un bloque contiguo de memoria al intervalo registrado para userfault

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/userfaultfd.h>  /* Definition of UFFD* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, UFFDIO_MOVE, struct uffdio_move *argp);
```

```
#include <linux/userfaultfd.h>
```

```

```

```
struct uffdio_move {
    __u64  dst;   /* Destination of move */
    __u64  src;   /* Source of move */
    __u64  len;   /* Number of bytes to move */
    __u64  mode;  /* Flags controlling behavior of move */
    __s64  move;  /* Number of bytes moved, or negated error */
};
```

## Descripción

Mueve de forma atómica un bloque contiguo de memoria al intervalo registrado para userfault y, opcionalmente, despierta al hilo bloqueado.

Para modificar el comportamiento de `UFFDIO_MOVE` se pueden combinar los siguientes indicadores en `.mode` mediante OR bit a bit.

- `UFFDIO_MOVE_MODE_DONTWAKE`. No despertar al hilo que espera la resolución del fallo de página.
- `UFFDIO_MOVE_MODE_ALLOW_SRC_HOLES`. Permitir huecos en el intervalo de memoria virtual de origen que se va a mover. Si se omite este indicador, los huecos provocan el error `ENOENT`. Si se especifica, los huecos se contabilizan como memoria trasladada correctamente. Esto resulta especialmente útil para mover regiones virtuales alineadas con los límites de páginas enormes sin saber si contienen páginas enormes transparentes y sin correr el riesgo de tener que dividir una página enorme durante la operación.

El núcleo utiliza el campo `.move` para devolver el número de bytes efectivamente trasladados o un error (el negativo de un código de tipo `errno`). El campo `.move` es exclusivamente de salida. La operación `UFFDIO_MOVE` no lo lee.

## Valor de retorno

En caso de éxito se devuelve 0. En ese caso se ha trasladado toda el área. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EAGAIN`. El número de bytes trasladados, devuelto en `.move`, no coincide con el valor indicado en `.len`.
- `EINVAL`. `.dst` o `.len` no era múltiplo del tamaño de página del sistema, o era inválido el intervalo definido por `.src` y `.len` o el definido por `.dst` y `.len`.
- `EINVAL`. Se especificó un bit inválido en `.mode`.
- `ENOENT`. El intervalo de memoria virtual de origen contiene huecos sin mapear y no se ha activado `UFFDIO_MOVE_MODE_ALLOW_SRC_HOLES`.
- `EEXIST`. El intervalo de memoria virtual de destino está total o parcialmente mapeado.
- `EBUSY`. Las páginas del intervalo de memoria virtual de origen están fijadas en memoria o no son exclusivas del proceso. Dejan de ser exclusivas cuando KSM las deduplica o cuando `fork(2)` las comparte con los procesos hijos mediante copia en escritura (COW). Es posible que el núcleo solo haga comprobaciones sencillas para determinar la exclusividad. Para aumentar la probabilidad de éxito se recomienda desactivar KSM, evitar `fork(2)` o configurar `MADV_DONTFORK` en el área de memoria virtual de origen antes de llamar a `fork(2)`.
- `ENOMEM`. Falló la asignación de memoria necesaria para la operación.
- `ESRCH`. El proceso de destino ya ha terminado al realizar la operación `UFFDIO_MOVE`.

## Estándares

Linux.

## Historia

Linux 6.8.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
