# ioctl(2) — controlar un dispositivo

> [Repertorio de llamadas](../referencia-es.md) · [Original roff de man-pages 6.20](original/ioctl.2) · [Licencia](licencias/BSD-4-Clause-UC.txt)

Copyright 1980-1991, Regents of the University of California; copyright de los autores del proyecto Linux man-pages. SPDX-License-Identifier: BSD-4-Clause-UC. Traducción no oficial asistida por IA, 17-12-2026. Se conserva el original íntegro y el texto de su licencia. La fecha interna del original es 2025-09-21. Traducción de todas las secciones visibles; pendiente de revisión humana.

## Nombre

ioctl — controlar un dispositivo.

## Biblioteca

Biblioteca C estándar (libc, `-lc`).

## Sinopsis

```c
#include <sys/ioctl.h>
int ioctl(int fd, unsigned long op, ...); /* glibc, BSD */
int ioctl(int fd, int op, ...);           /* musl, otros UNIX */
```

## Descripción

La llamada ioctl() modifica parámetros de los dispositivos subyacentes a archivos especiales. En particular, permite controlar muchas características operativas de los dispositivos especiales de caracteres (por ejemplo, terminales). El argumento `fd` debe ser un descriptor abierto.

El segundo argumento es un código de operación que depende del dispositivo. El tercero es un puntero sin tipo a memoria. Tradicionalmente se denominaba `char *argp` (de la época en que `void *` todavía no era C válido); se mantendrá este nombre al explicarlo.

El código `op` de un ioctl contiene información codificada sobre si el argumento es de entrada o de salida y sobre el tamaño en bytes de `argp`. Las macros y definiciones utilizadas para especificar `op` están en `<sys/ioctl.h>`. Véanse NOTAS.

## Valor de retorno

Normalmente retorna cero en caso de éxito. Unas pocas operaciones ioctl emplean el valor de retorno como parámetro de salida y devuelven un número no negativo al completarse. En caso de error se retorna -1 y se establece `errno` para indicarlo.

## Errores

- `EBADF`: fd no es un descriptor válido.
- `EFAULT`: argp referencia una zona de memoria inaccesible.
- `EINVAL`: op o argp no es válido.
- `ENOTTY`: fd no está asociado a un dispositivo especial de caracteres.
- `ENOTTY`: la operación especificada no es aplicable al tipo de objeto al que hace referencia fd.

## Versiones

Los argumentos, valores de retorno y semántica de ioctl() dependen del controlador de dispositivo en cuestión; se usa como recurso general para operaciones que no encajan claramente en el modelo UNIX de entrada/salida por flujos.

## Estándares

Ninguno.

## Historia

AT&T UNIX versión 7 dispone de:

```c
ioctl(int fd, int op, struct sgttyb *argp);
```

donde struct sgttyb se utilizó históricamente en stty(2) y gtty(2), y es polimórfica en función del tipo de operación (como un void * si hubiera existido entonces).

SysIII documenta arg sin tipo alguno.

4.3BSD tiene:

```c
ioctl(int d, unsigned long op, char *argp);
```

(con char * igualmente utilizado en lugar de void *).

SysVr4 tiene:

```c
int ioctl(int fd, int op, ... /* arg */);
```

## Notas

Para utilizar la llamada es necesario contar con un descriptor abierto. A menudo open(2) tiene efectos secundarios no deseados que se pueden evitar en Linux proporcionándole el indicador O_NONBLOCK.

### Estructura de ioctl

Los valores op son constantes de 32 bits. En principio son completamente arbitrarios, aunque se ha intentado darles cierta estructura.

En el Linux antiguo predominaban constantes de 16 bits: el último byte era un número de serie y los bytes precedentes indicaban el tipo de controlador. En ocasiones se usaba el número mayor: 0x03 para HDIO_* y 0x06 para LP*. A veces se usaban una o varias letras ASCII. Por ejemplo, TCGETS vale 0x00005401, donde 0x54 = 'T' identifica el controlador de terminal, y CYGETTIMEOUT vale 0x00435906, donde 0x43 0x59 = 'C' 'Y' identifica el controlador cyclades.

Más adelante (0.98p5) se incorporó información adicional al número. Hay dos bits de dirección (00: ninguna; 01: escritura; 10: lectura; 11: lectura/escritura), seguidos de 14 bits de tamaño (tamaño del argumento), un tipo de 8 bits (agrupa los ioctl con propósito común o controlador común) y un número de serie de 8 bits.

Las macros que describen esta estructura viven en `<asm/ioctl.h>`:

```c
_IO(type,nr)
_IOR(type,nr,size)
_IOW(type,nr,size)
_IOWR(type,nr,size)
```

Utilizan sizeof(size), por lo que size es un nombre inadecuado aquí: el tercer argumento es un tipo de dato.

Obsérvese que los bits de tamaño son muy poco fiables. En numerosos casos son incorrectos, ya sea por macros defectuosas que usan sizeof(sizeof(struct)) o por valores heredados.

Así, parece que la nueva estructura solo aportó inconvenientes: no ayuda a hacer comprobaciones y ocasiona valores distintos para las diversas arquitecturas.

## Véase también

execve(2), fcntl(2), ioctl_console(2), ioctl_fat(2), ioctl_fs(2), ioctl_fsmap(2), ioctl_nsfs(2), ioctl_tty(2), ioctl_userfaultfd(2), ioctl_eventpoll(2), open(2), sd(4), tty(4).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
