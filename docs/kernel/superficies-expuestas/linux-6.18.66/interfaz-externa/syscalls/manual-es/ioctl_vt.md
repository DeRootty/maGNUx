# ioctl_vt(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/ioctl_vt.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-032.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1995, James R. Van Zandt <jrv@vanzandt.mv.com>; Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 1995, Rickard E. Faith <faith@cs.unc.edu>; Copyright 1995, H. Peter Anvin <hpa@storm.net>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/ioctl_vt.2`; SHA-256 `c761069b79bfff9483c1e6b613eb53ac02141b57ae00eebbb3d33e8e385b6ed4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`ioctl_vt` — operaciones ioctl para terminales de consola y consolas virtuales

## Sinopsis

```
#include <linux/vt.h>  /* Definition of VT_* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, unsigned long op, void *argp);
```

## Descripción

Linux admite las siguientes operaciones específicas de `ioctl(2)` para terminales de consola y consolas virtuales.

**`VT_OPENQRY`**. Devuelve la primera consola disponible que no esté abierta. `argp` apunta a un `int` en el que se guarda el número del terminal virtual (`1 <= *argp <= MAX_NR_CONSOLES`).

**`VT_GETMODE`**. Consulta el modo del terminal virtual activo. `argp` apunta a la siguiente estructura, en la que se guarda el modo de ese terminal.

```
struct vt_mode {

    char  mode;    /* vt mode */

    char  waitv;   /* if set, hang on writes if not active */

    short relsig;  /* signal to raise on release op */

    short acqsig;  /* signal to raise on acquisition */

    short frsig;   /* unused (set to 0) */
};
    
```

El campo `mode` toma uno de estos valores.

| Valor | Significado |
| --- | --- |
| `VT_AUTO` | Cambio automático de terminal virtual |
| `VT_PROCESS` | Un proceso controla el cambio de terminal |
| `VT_ACKACQ` | Confirmación del cambio de terminal |

**`VT_SETMODE`**. Establece el modo del terminal virtual activo. `argp` apunta a una estructura `struct vt_mode`.

**`VT_GETSTATE`**. Consulta el estado global de los terminales virtuales. `argp` apunta a la siguiente estructura.

```
struct vt_stat {

    unsigned short v_active;  /* active vt */

    unsigned short v_signal;  /* signal to send */

    unsigned short v_state;   /* vt bit mask */
};
    
```

Por cada terminal virtual en uso se activa el bit correspondiente de `v_state`. (De Linux 1.0 a Linux 1.1.92).

**`VT_RELDISP`**. Libera una pantalla.

**`VT_ACTIVATE`**. Cambia al terminal virtual indicado por `argp` (`1 <= argp <= MAX_NR_CONSOLES`).

**`VT_WAITACTIVE`**. Espera hasta que se active el terminal virtual indicado por `argp`.

**`VT_DISALLOCATE`** (desde Linux 1.1.54). Libera la memoria asociada al terminal virtual indicado por `argp`.

**`VT_RESIZE`** (desde Linux 1.1.54). Establece el tamaño de pantalla que utiliza el núcleo. `argp` apunta a la siguiente estructura.

```
struct vt_sizes {

    unsigned short v_rows;       /* # rows */

    unsigned short v_cols;       /* # columns */

    unsigned short v_scrollsize; /* no longer used */
};
    
```

Esta operación no cambia el modo de vídeo. Véase `resizecons(8)`.

**`VT_RESIZEX`** (desde Linux 1.3.3). Establece varios parámetros de pantalla que utiliza el núcleo. `argp` apunta a la siguiente estructura.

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

El valor cero en cualquier parámetro indica que debe conservarse su valor actual. Si se especifican varios parámetros, deben ser coherentes entre sí. Esta operación no cambia el modo de vídeo. Véase `resizecons(8)`.

**`VT_GETCONSIZECSRPOS`** (desde Linux 6.16). Obtiene el tamaño de la consola y la posición del cursor. `argp` apunta a la siguiente estructura.

```
struct vt_consizecsrpos {

    __u16 con_rows;  /* number of console rows */

    __u16 con_cols;  /* number of console columns */

    __u16 csr_row;   /* current cursor's row */

    __u16 csr_col;   /* current cursor's column */
};
    
```

## Valor de retorno

En caso de éxito se devuelve 0, salvo indicación expresa. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`. El argumento `argp` no es válido.

## Estándares

Linux.

## Véase también

`ioctl(2)`, `ioctl_console(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
