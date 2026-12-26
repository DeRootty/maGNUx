# TCSETS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TCSETS.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-023.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TCSETS.2const`; SHA-256 `c3e57fff7d7f555aacbd0e9b29f86cebf436828d9cc4df059328059647d9f0d8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`TCGETS, TCSETS, TCSETSW, TCSETSF, TCGETS2, TCSETS2, TCSETSW2, TCSETSF2, TCGETA, TCSETA, TCSETAW, TCSETAF` — consultar y establecer atributos del terminal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TC* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TCGETS, struct termios *argp);
int ioctl(int fd, TCSETS, const struct termios *argp);
int ioctl(int fd, TCSETSW, const struct termios *argp);
int ioctl(int fd, TCSETSF, const struct termios *argp);
```

```
int ioctl(int fd, TCGETS2, struct termios2 *argp);
int ioctl(int fd, TCSETS2, const struct termios2 *argp);
int ioctl(int fd, TCSETSW2, const struct termios2 *argp);
int ioctl(int fd, TCSETSF2, const struct termios2 *argp);
```

```
[[deprecated]] int ioctl(int fd, TCGETA, struct termio *argp);
[[deprecated]] int ioctl(int fd, TCSETA, const struct termio *argp);
[[deprecated]] int ioctl(int fd, TCSETAW, const struct termio *argp);
[[deprecated]] int ioctl(int fd, TCSETAF, const struct termio *argp);
```

```
#include <asm/termbits.h>
```

```
struct termios;
struct termios2;
struct [[deprecated]] termio;
```

## Descripción

| Operación | Equivalencia | Efecto en el puerto serie |
|---|---|---|
| `TCGETS` | `tcgetattr(fd, argp)` | Obtiene la configuración actual. |
| `TCSETS` | `tcsetattr(fd, TCSANOW, argp)` | Establece la configuración de inmediato. |
| `TCSETSW` | `tcsetattr(fd, TCSADRAIN, argp)` | Espera a que se transmita el contenido del búfer de salida y aplica la configuración. |
| `TCSETSF` | `tcsetattr(fd, TCSAFLUSH, argp)` | Espera a que se transmita el contenido del búfer de salida, descarta la entrada pendiente y aplica la configuración. |

`TCGETS2`, `TCSETS2`, `TCSETSW2` y `TCSETSF2` funcionan, respectivamente, como `TCGETS`, `TCSETS`, `TCSETSW` y `TCSETSF`, con la diferencia de que reciben un `struct termios2 *` en lugar de un `struct termios *`. Si el miembro `c_cflag` contiene el indicador `BOTHER`, las velocidades en baudios se almacenan como valores enteros en `c_ispeed` y `c_ospeed`. Estas cuatro operaciones no están disponibles en todas las arquitecturas.

`TCGETA`, `TCSETA`, `TCSETAW` y `TCSETAF` funcionan, respectivamente, como `TCGETS`, `TCSETS`, `TCSETSW` y `TCSETSF`, pero reciben un `struct termio *` en lugar de un `struct termios *`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EPERM`. Permisos insuficientes.

## Historia

`TCGETS2`, `TCSETS2`, `TCSETSW2` y `TCSETSF2` aparecieron en Linux 2.6.20.

## Advertencias

La estructura `struct termios` de `<asm/termbits.h>` es distinta e incompatible con la de `<termios.h>`. Estas llamadas a `ioctl` requieren la definición de `struct termios` de `<asm/termbits.h>`.

## Ejemplos

Consultar o establecer una velocidad arbitraria en baudios en el puerto serie.

```
/* SPDX-License-Identifier: GPL-2.0-or-later */
#include <asm/termbits.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ioctl.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{
#if !defined BOTHER

    fprintf(stderr, "BOTHER is unsupported\n");

    /* Program may fallback to TCGETS/TCSETS with Bnnn constants */

    exit(EXIT_FAILURE);
#else

    /* Declare tio structure, its type depends on supported ioctl */
# if defined TCGETS2

    struct termios2 tio;
# else

    struct termios tio;
# endif

    int fd, rc;

    if (argc != 2 && argc != 3 && argc != 4) {

        fprintf(stderr, "Usage: %s device [output [input] ]\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd = open(argv[1], O_RDWR | O_NONBLOCK | O_NOCTTY);

    if (fd < 0) {

        perror("open");

        exit(EXIT_FAILURE);

    }

    /* Get the current serial port settings via supported ioctl */
# if defined TCGETS2

    rc = ioctl(fd, TCGETS2, &tio);
# else

    rc = ioctl(fd, TCGETS, &tio);
# endif

    if (rc) {

        perror("TCGETS");

        close(fd);

        exit(EXIT_FAILURE);

    }

    /* Change baud rate when more arguments were provided */

    if (argc == 3 || argc == 4) {

        /* Clear the current output baud rate and fill a new value */

        tio.c_cflag &= ~CBAUD;

        tio.c_cflag |= BOTHER;

        tio.c_ospeed = atoi(argv[2]);

        /* Clear the current input baud rate and fill a new value */

        tio.c_cflag &= ~(CBAUD << IBSHIFT);

        tio.c_cflag |= BOTHER << IBSHIFT;

        /* When 4th argument is not provided reuse output baud rate */

        tio.c_ispeed = (argc == 4) ? atoi(argv[3]) : atoi(argv[2]);

        /* Set new serial port settings via supported ioctl */
# if defined TCSETS2

        rc = ioctl(fd, TCSETS2, &tio);
# else

        rc = ioctl(fd, TCSETS, &tio);
# endif

        if (rc) {

            perror("TCSETS");

            close(fd);

            exit(EXIT_FAILURE);

        }

        /* And get new values which were really configured */
# if defined TCGETS2

        rc = ioctl(fd, TCGETS2, &tio);
# else

        rc = ioctl(fd, TCGETS, &tio);
# endif

        if (rc) {

            perror("TCGETS");

            close(fd);

            exit(EXIT_FAILURE);

        }

    }

    close(fd);

    printf("output baud rate: %u\n", tio.c_ospeed);

    printf("input baud rate: %u\n", tio.c_ispeed);

    exit(EXIT_SUCCESS);
#endif
}
```

## Véase también

`ioctl(2)`, `ioctl_tty(2)`, `termios(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
