# ioctl_vt(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_vt.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, James R. Van Zandt <jrv@vanzandt.mv.com>; Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 1995, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1995, H. Peter Anvin <hpa@storm.net>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioctl_vt.2`; SHA-256 `c761069b79bfff9483c1e6b613eb53ac02141b57ae00eebbb3d33e8e385b6ed4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ioctl_vt` - ioctls para consolas terminales y consolas virtuales

## Sinopsis

```
#include <linux/vt.h>  /* Definition of VT_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, unsigned long op, void *argp);
```

## Descripción

Las siguientes operaciones `ioctl(2)` específicas para Linux son compatibles con terminales de consolas y consolas virtuales.

`VT_OPENQRY`

: Devuelve la primera consola disponible (no abierta). `argp` apunta a un `int` que se establece al número del terminal virtual (`1 <= *argp <= MAX_NR_CONSOLES`).

`VT_GETMODE`

: Obtener el modo activo vt. `argp` puntos a

:

```
struct vt_mode {

    char  mode;    /* vt mode */

    char  waitv;   /* if set, hang on writes if not active */

    short relsig;  /* signal to raise on release op */

    short acqsig;  /* signal to raise on acquisition */

    short frsig;   /* unused (set to 0) */
};
    
```

: que se establece en el modo de la activa vt. `mode` se establece en uno de estos valores:

|  |  |
    | --- | --- |
| `VT_AUTO` | auto vt conmutando |
| `VT_PROCESS` | control de proceso conmutación |
| `VT_ACKACQ` | interruptor de reconocimiento |

`VT_SETMODE`

: Establecer el modo activo vt. `argp` puntos a `struct vt_mode`.

`VT_GETSTATE`

: Obtener información global vt estado. `argp` puntos a a

:

```
struct vt_stat {

    unsigned short v_active;  /* active vt */

    unsigned short v_signal;  /* signal to send */

    unsigned short v_state;   /* vt bit mask */
};
    
```

: Para cada vt en uso, se establece el bit correspondiente en el miembro `v_state`. (Linux 1.0 a través de Linux 1.1.92.)

`VT_RELDISP`

: Libera una pantalla.

`VT_ACTIVATE`

: Cambia al terminal virtual `argp` (`1 <= argp <= MAX_NR_CONSOLES`).

`VT_WAITACTIVE`

: Espera hasta que vt `argp` haya sido activado.

`VT_DISALLOCATE`

: Conceda la memoria asociada con vt `argp`. (Desde Linux 1.1.54.)

`VT_RESIZE`

: Establecer la idea del kernel de screensize. `argp` apunta a un

:

```
struct vt_sizes {

    unsigned short v_rows;       /* # rows */

    unsigned short v_cols;       /* # columns */

    unsigned short v_scrollsize; /* no longer used */
};
    
```

: Tenga en cuenta que esto no cambia el videomodo. Ver `resizecons(8)`. (Desde Linux 1.1.54.)

`VT_RESIZEX`

: Establecer la idea del núcleo de varios parámetros de pantalla. `argp` apunta a un

:

```
struct vt_consize {

    unsigned short v_rows;  /* number of rows */

    unsigned short v_cols;  /* number of columns */

    unsigned short v_vlin;  /* number of pixel rows

                               on screen */

    unsigned short v_clin;  /* number of pixel rows

                               per character */

    unsigned short v_vcol;  /* number of pixel columns

                               on screen */

    unsigned short v_ccol;  /* number of pixel columns

                               per character */
};
    
```

: Cualquier parámetro puede ser fijado a cero, indicando "no cambio", pero si se establecen varios parámetros, deben ser auto-consistentes. Tenga en cuenta que esto no cambia el videomodo. Ver `resizecons(8)`. (Desde Linux 1.3.3.)

`VT_GETCONSIZECSRPOS`

: Obtener tamaño de consola y posición de cursor. `argp` puntos a

:

```
struct vt_consizecsrpos {

    __u16 con_rows;  /* number of console rows */

    __u16 con_cols;  /* number of console columns */

    __u16 csr_row;   /* current cursor's row */

    __u16 csr_col;   /* current cursor's column */
};
    
```

: (Desde Linux 6.16.)

## Valor de retorno

En caso de éxito, 0 es devuelto (excepto dónde se indica). En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `argp` es inválido.

## Estándares

Linux.

## Véase también

`ioctl(2)`, `ioctl_console(2)`
