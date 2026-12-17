# TCSETS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TCSETS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TCSETS.2const`; SHA-256 `c3e57fff7d7f555aacbd0e9b29f86cebf436828d9cc4df059328059647d9f0d8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`TCGETS, TCSETS, TCSETSW, TCSETSF, TCGETS2, TCSETS2, TCSETSW2, TCSETSF2, TCGETA, TCSETA, TCSETAW, TCSETAF` - conseguir y establecer atributos terminales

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

`TCGETS`

: Equivalente a tcgetattr(fd, argp).

: Consigue la configuración actual del puerto serie.

`TCSETS`

: Equivalente a tcsetattr(fd, `TCSANOW`, argp).

: Establecer la configuración actual del puerto serie.

`TCSETSW`

: Equivalente a tcsetattr(fd, `TCSADRAIN`, argp).

: Permitir que el amortiguador de salida se drena, y establecer la configuración actual del puerto serie.

`TCSETSF`

: Equivalente a tcsetattr(fd, `TCSAFLUSH`, argp).

: Permitir que el búfer de salida se drena, descarte la entrada pendiente, y establecer la configuración actual del puerto serie.

Los siguientes cuatro ioctls son como `TCGETS`, `TCSETS`, `TCSETSW`, `TCSETSF`, excepto que toman un *struct termios2 ** en lugar de un *struct termios \. Si el miembro de la estructura `c_cflag` contiene el indicador `BOTHER`, entonces la tasa de baudio se almacena en los miembros de la estructura `c_ispeed` y `c_ospeed`** como valores enteros. Estos ioctls no son soportados en todas las arquitecturas.

`TCGETS2`

`TCSETS2`

`TCSETSW2`

`TCSETSF2`

Los siguientes cuatro ioctls son como `TCGETS`, `TCSETS`, `TCSETSW`, `TCSETSF`, excepto que toman un *struct termio ** en lugar de un *struct termios **.

`TCGETA`

`TCSETA`

`TCSETAW`

`TCSETAF`

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Un permiso insuficiente.

## Historia

`TCGETS2`

`TCSETS2`

`TCSETSW2`

`TCSETSF2`

: Linux 2.6.20.

## Advertencias

struct termios de `<asm/termbits.h>` es diferente e incompatible con struct termios de `<termios.h>`. Estas llamadas ioctl requieren struct termios de `<asm/termbits.h>`.

## Ejemplos

Obtener o establecer baudio arbitrario en el puerto serie.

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
