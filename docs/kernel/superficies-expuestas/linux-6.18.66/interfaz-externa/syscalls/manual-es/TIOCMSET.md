# TIOCMSET(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/TIOCMSET.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-029.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2002, Walter Harms <walter.harms@informatik.uni-oldenburg.de>; Copyright 2002, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2const/TIOCMSET.2const`; SHA-256 `4f586c232f2e393fec02c8bbc3ed0ebb3211709434342099ef771aec1c77c3ef`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 7; segmentos con conservación literal por fragmentos: 0.

## Nombre

`TIOCMGET`, `TIOCMSET`, `TIOCMBIC`, `TIOCMBIS`, `TIOCMIWAIT`, `TIOCGICOUNT` — control del módem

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

- `TIOCMGET`. Consulta el estado de los bits del módem.
- `TIOCMSET`. Fija el estado de los bits del módem.
- `TIOCMBIC`. Pone a cero los bits indicados.
- `TIOCMBIS`. Pone a uno los bits indicados.

Las operaciones `ioctl` anteriores utilizan los siguientes bits.

| Bit | Señal o función |
| --- | --- |
| `TIOCM_LE` | DSR (equipo de comunicaciones de datos listo / habilitación de línea) |
| `TIOCM_DTR` | DTR (terminal de datos listo) |
| `TIOCM_RTS` | RTS (solicitud de envío) |
| `TIOCM_ST` | TXD secundaria (transmisión) |
| `TIOCM_SR` | RXD secundaria (recepción) |
| `TIOCM_CTS` | CTS (permiso para enviar) |
| `TIOCM_CAR` | DCD (detección de portadora de datos) |
| `TIOCM_CD` | Véase `TIOCM_CAR` |
| `TIOCM_RNG` | RNG (timbre de llamada) |
| `TIOCM_RI` | Véase `TIOCM_RNG` |
| `TIOCM_DSR` | DSR (equipo de comunicaciones de datos listo) |

`TIOCMIWAIT` espera a que cambie cualquiera de los bits seleccionados entre los cuatro del módem (DCD, RI, DSR y CTS). Para indicar cuáles interesan, se pasa en `arg` una máscara formada al combinar mediante OR bit a bit los valores deseados de `TIOCM_RNG`, `TIOCM_DSR`, `TIOCM_CD` y `TIOCM_CTS`. Para averiguar qué bit ha cambiado, el proceso que llama debe usar `TIOCGICOUNT`.

`TIOCGICOUNT` obtiene los recuentos de interrupciones de las líneas de entrada del puerto serie (DCD, RI, DSR y CTS). Los escribe en la estructura `serial_icounter_struct` a la que apunta `argp`.

Se cuentan tanto las transiciones de 1 a 0 como las de 0 a 1. Para RI solo se cuentan las de 0 a 1.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Ejemplos

El ejemplo comprueba el estado de DTR en el puerto serie.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
