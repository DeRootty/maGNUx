# UFFDIO_MOVE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/UFFDIO_MOVE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/UFFDIO_MOVE.2const`; SHA-256 `c7124d323753c774c2a8c99328e83a39f0a354a369311b760ddb2716fcc2aceb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`UFFDIO_MOVE` - mover atómico un trozo de memoria continuo en el rango registrado por el usuario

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

Atómico mueve un trozo de memoria continuo en el rango registrado por defecto del usuario y opcionalmente despierta el hilo bloqueado.

El siguiente valor puede ser combinado mediante OR bit a bit en `.mode` para cambiar el comportamiento de la operación `UFFDIO_MOVE`:

`UFFDIO_MOVE_MODE_DONTWAKE`

: No despierte el hilo que espera para la resolución por página

`UFFDIO_MOVE_MODE_ALLOW_SRC_HOLES`

: Permitir agujeros en el rango virtual de origen que se mueve. Cuando no se especifica, los agujeros resultarán en error `ENOENT`. Cuando se especifica, los agujeros se contabilizarán como memoria conmovida con éxito. Esto es principalmente útil para mover las regiones virtuales alineadas de gran página sin saber si hay enormes páginas transparentes en las regiones o no, pero evitando el riesgo de tener que dividir la página enorme durante la operación.

El campo `.move` es utilizado por el kernel para devolver el número de bytes que se movió en realidad, o un error (un valor de estilo `errno`).El campo `.move` es sólo de salida; no es leído por la operación `UFFDIO_MOVE`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En este caso, toda la zona fue movida.

En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: El número de bytes movido (es decir, el valor de retorno en el campo `.move`) no equivale al valor especificado en el campo `.len`.

`EINVAL`

: Ya sea `.dst` o `.len` no era un múltiplo del tamaño de la página del sistema, o el rango especificado por `.src` y `.len` o `.dst` y `.len` fue inválido.

`EINVAL`

: Se especificó un bit inválido en el campo `.mode`.

`ENOENT`

: El rango de memoria virtual fuente tiene agujeros sin cortar y `UFFDIO_MOVE_MODE_ALLOW_SRC_HOLES` no está establecido.

`EEXIST`

: El rango de memoria virtual de destino está completamente o parcialmente mapeado.

`EBUSY`

: Las páginas del rango de memoria virtual de origen están o bien enfiladas o no exclusivas del proceso. `KSM` deduplica páginas o `fork(2)` `COW`- Ajusta páginas durante `fork(2)` con procesos infantiles, ya no son exclusivos. El núcleo solo puede realizar controles ligeros para detectar si las páginas son exclusivas. Para hacer la operación más probable que tenga éxito, `KSM` debe ser deshabilitado, `fork(2)` debe ser evitado o `MADV_DONTFORK` debe configurarse para el área de memoria virtual de origen antes `fork(2)`.

`ENOMEM`

: La asignación de la memoria necesaria para la operación falló.

`ESRCH`

: El proceso de destino ha salido en el momento de una operación `UFFDIO_MOVE`.

## Estándares

Linux.

## Historia

Linux 6.8.

## Véase también

`ioctl(2)`, `ioctl_userfaultfd(2)`, `userfaultfd(2)`

`linux.git/Documentation/admin-guide/mm/userfaultfd.rst`
