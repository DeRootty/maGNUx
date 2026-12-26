# F_GETPIPE_SZ(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETPIPE_SZ.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETPIPE_SZ.2const`; SHA-256 `47a8465ac7c2d758b62248a51b03df098cdffe7935e80763d5d10df5f1847085`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETPIPE_SZ, F_SETPIPE_SZ` - obtener o establecer la capacidad de una tubería

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE
#include <fcntl.h>
```

```
int fcntl(int fd, F_SETPIPE_SZ, int arg);
int fcntl(int fd, F_GETPIPE_SZ);
```

## Descripción

`F_SETPIPE_SZ`

: Cambia la capacidad de la tubería a la que se refiere `fd` a un mínimo de `arg` bytes. Un proceso no privilegiado puede ajustar la capacidad a cualquier valor entre el tamaño de página del sistema y el límite definido en `/proc/sys/fs/pipe-max-size` (véase `proc_sys_fs(5)`). Los intentos de fijarla por debajo del tamaño de página se redondean hacia arriba a dicho tamaño sin aviso. Si un proceso no privilegiado intenta fijarla por encima del límite de `/proc/sys/fs/pipe-max-size`, se produce el error `EPERM`; un proceso privilegiado (`CAP_SYS_RESOURCE`) puede superar el límite.

: Al asignar el búfer para la tubería, el núcleo puede utilizar una capacidad mayor que `arg`, si es conveniente para la implementación. (En la implementación actual, la asignación se redondea hacia arriba a un múltiplo del tamaño de página que es potencia de dos.) La capacidad real (en bytes) que se establece se devuelve como resultado de la función.

: Intentar establecer la capacidad de tubería más pequeña que la cantidad de espacio del búfer que se utiliza actualmente para almacenar datos produce el error `EBUSY`.

: Tenga en cuenta que debido a la forma en que las páginas del búfer de tubería se emplean cuando los datos se escriben en la tubería, el número de bytes que pueden escribirse puede ser inferior al tamaño nominal, según el tamaño de las escrituras.

`F_GETPIPE_SZ`

: Devuelve como resultado la capacidad de la tubería a la que se refiere `fd`.

## Valor de retorno

La capacidad de la tubería.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Vea `fcntl(2)`.

`EBUSY`

: `op` es `F_SETPIPE_SZ` y la nueva capacidad de tubería especificada en `arg` es más pequeña que la cantidad de espacio del búfer utilizado actualmente para almacenar datos en la tubería.

`EPERM`

: `op` es `F_SETPIPE_SZ` y se ha alcanzado el límite blando o duro de tuberías del usuario; véase `pipe(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.35.

## Véase también

`fcntl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
