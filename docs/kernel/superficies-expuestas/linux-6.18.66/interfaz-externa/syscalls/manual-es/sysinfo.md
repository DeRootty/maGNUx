# sysinfo(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sysinfo.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Dan Miner <dminer@nyx.cs.du.edu>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sysinfo.2`; SHA-256 `1332fe1d5cec1d8d01172c3b84599b8aa22caf70e48992bdbea41785a16ba88f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sysinfo` - devolver información del sistema

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/sysinfo.h>
```

```
int sysinfo(struct sysinfo *info);
```

## Descripción

`sysinfo()` devuelve ciertas estadísticas sobre el uso de la memoria y del espacio de intercambio (swap), así como la carga media.

Hasta Linux 2.3.16, `sysinfo()` devolvía información en la siguiente estructura:

```
struct sysinfo {

    long uptime;             /* Seconds since boot */

    unsigned long loads[3];  /* 1, 5, and 15 minute load averages */

    unsigned long totalram;  /* Total usable main memory size */

    unsigned long freeram;   /* Available memory size */

    unsigned long sharedram; /* Amount of shared memory */

    unsigned long bufferram; /* Memory used by buffers */

    unsigned long totalswap; /* Total swap space size */

    unsigned long freeswap;  /* Swap space still available */

    unsigned short procs;    /* Number of current processes */

    char _f[22];             /* Pads structure to 64 bytes */
};
```

En la estructura anterior, los tamaños de los campos de memoria y de intercambio se expresan en bytes.

Desde Linux 2.3.23 (i386) y Linux 2.3.48 (todas las arquitecturas) la estructura es:

```
struct sysinfo {

    long uptime;             /* Seconds since boot */

    unsigned long loads[3];  /* 1, 5, and 15 minute load averages */

    unsigned long totalram;  /* Total usable main memory size */

    unsigned long freeram;   /* Available memory size */

    unsigned long sharedram; /* Amount of shared memory */

    unsigned long bufferram; /* Memory used by buffers */

    unsigned long totalswap; /* Total swap space size */

    unsigned long freeswap;  /* Swap space still available */

    unsigned short procs;    /* Number of current processes */

    unsigned long totalhigh; /* Total high memory size */

    unsigned long freehigh;  /* Available high memory size */

    unsigned int mem_unit;   /* Memory unit size in bytes */

    char _f[20-2*sizeof(long)-sizeof(int)];

                             /* Padding to 64 bytes */
};
```

En la estructura anterior, los tamaños de los campos de memoria y de intercambio se expresan en unidades de `mem_unit` bytes.

## Valor de retorno

En caso de éxito, `sysinfo()` devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `info` no es una dirección válida.

## Estándares

Linux.

## Historia

Linux 0.98.pl6.

## Notas

Toda la información proporcionada por esta llamada al sistema también está disponible a través de `/proc/meminfo` y `/proc/loadavg`.

## Véase también

`proc(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
