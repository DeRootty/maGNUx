# TIOCMSET(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCMSET.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCMSET.2const`; SHA-256 `4f586c232f2e393fec02c8bbc3ed0ebb3211709434342099ef771aec1c77c3ef`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCMGET, TIOCMSET, TIOCMBIC, TIOCMBIS, TIOCMIWAIT, TIOCGICOUNT` - control de módem

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/termbits.h>  /* Definition of TIOC* constants */
#include <sys/ioctl.h>
```

```
int ioctl(int fd, TIOCMGET, int *argp);
int ioctl(int fd, TIOCMSET, const int *argp);
int ioctl(int fd, TIOCMBIC, const int *argp);
int ioctl(int fd, TIOCMBIS, const int *argp);
int ioctl(int fd, TIOCMIWAIT, int arg);
int ioctl(int fd, TIOCGICOUNT, struct serial_icounter_struct *argp);
```

```
#include <linux/serial.h>
```

```
struct serial_icounter_struct;
```

## Descripción

`TIOCMGET`

: Obtenga el estado de los bits de módem.

`TIOCMSET`

: Establecer el estado de las mordidas de módem.

`TIOCMBIC`

: Limpiar los bits de módem indicados.

`TIOCMBIS`

: Establece los bits de módem indicados.

Los siguientes bits son utilizados por los ioctls anteriores:

|  |  |
| --- | --- |
| `TIOCM_LE` | `DSR` (dispositivo de línea/listo de datos) |
| `TIOCM_DTR` | `DTR` (pataje de datos listo) |
| `TIOCM_RTS` | `RTS` (Solicitud de enviar) |
| `TIOCM_ST` | Secundaria `TXD` (transmitir) |
| `TIOCM_SR` | Secundaria `RXD` (recibir) |
| `TIOCM_CTS` | `CTS` (claro para enviar) |
| `TIOCM_CAR` | `DCD` (comparación de portaaviones de datos) |
| `TIOCM_CD` | ver `TIOCM_CAR` |
| `TIOCM_RNG` | `RNG` (ring) |
| `TIOCM_RI` | ver `TIOCM_RNG` |
| `TIOCM_DSR` | `DSR` (data lista) |

`TIOCMIWAIT`

: Espere a que cambien los bits 4 módem (`DCD`, RI, `DSR`, `CTS`).Los bits de interés se especifican como una máscara de bits en `arg`, mediante el ORing juntos cualquiera de los valores bits, `TIOCM_RNG`, `TIOCM_DSR`, `TIOCM_CD`, y `TIOCM_CTS`. El callador debe usar `TIOCGICOUNT` para ver qué bit ha cambiado.

`TIOCGICOUNT`

: Consigue conteos de interrumpidas de línea de serie de entrada (`DCD`, RI, `DSR`, `CTS`). Los conteos se escriben a la estructura `serial_icounter_struct` señalada por `argp`.

: Nota: se cuentan las transiciones 1-prop0 y 0- título1, excepto las transiciones RI, donde se cuentan solamente 0-conferencia1 transiciones.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Ejemplos

Compruebe la condición de `DTR` en el puerto serie.

```
#include <asm/termbits.h>
#include <fcntl.h>
#include <stdio.h>
#include <sys/ioctl.h>
#include <unistd.h>
int
main(void)
{

    int fd, serial;

    fd = open("/dev/ttyS0", O_RDONLY);

    ioctl(fd, TIOCMGET, &serial);

    if (serial & TIOCM_DTR)

        puts("TIOCM_DTR is set");

    else

        puts("TIOCM_DTR is not set");

    close(fd);
}
```

## Véase también

`ioctl(2)`, `ioctl_tty(2)`
