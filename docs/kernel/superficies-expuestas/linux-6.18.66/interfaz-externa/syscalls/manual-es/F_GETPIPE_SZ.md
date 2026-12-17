# F_GETPIPE_SZ(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GETPIPE_SZ.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GETPIPE_SZ.2const`; SHA-256 `47a8465ac7c2d758b62248a51b03df098cdffe7935e80763d5d10df5f1847085`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GETPIPE_SZ, F_SETPIPE_SZ` - conseguir/configurar la capacidad de una tubería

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

: Cambiar la capacidad de la tubería a la que se refiere `fd` por lo menos `arg` bytes. Un proceso no privilegiado puede ajustar la capacidad de la tubería a cualquier valor entre el tamaño de la página del sistema y el límite definido en `/proc/sys/fs/pipe-max-size` (véase el párrafo 1 del artículo 7 del programa) `proc_sys_fs(5)`). Los intentos de establecer la capacidad de tubería por debajo del tamaño de la página están redondeados silenciosamente hasta el tamaño de la página. Intentos por un proceso no privilegiado para establecer la capacidad de la tubería por encima del límite en `/proc/sys/fs/pipe-max-size` rendimiento del error `EPERM`; un proceso privilegiado (`CAP_SYS_RESOURCE`) puede anular el límite.

: Al asignar el búfer para la tubería, el núcleo puede utilizar una capacidad mayor que `arg`, si es conveniente para la implementación. (En la implementación actual, la asignación es el siguiente potencia superior de dos paginas de tamaño múltiple del tamaño solicitado.) La capacidad real (en bytes) que se establece se devuelve como resultado de la función.

: Intentar establecer la capacidad de tubería más pequeña que la cantidad de espacio de amortiguación que se utiliza actualmente para almacenar datos produce el error `EBUSY`.

: Tenga en cuenta que debido a la forma en que las páginas del búfer de tubería se emplean cuando los datos se escriben en la tubería, el número de bytes que pueden escribirse puede ser inferior al tamaño nominal, dependiendo del tamaño de los escritos.

`F_GETPIPE_SZ`

: Regresar (como resultado de la función) la capacidad de la tubería a la que se refiere `fd`.

## Valor de retorno

La capacidad de tubería.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`EBUSY`

: `op` es `F_SETPIPE_SZ` y la nueva capacidad de tubería especificada en `arg` es más pequeña que la cantidad de espacio de amortiguación utilizado actualmente para almacenar datos en la tubería.

`EPERM`

: `op` es `F_SETPIPE_SZ` y se ha alcanzado el límite de tuberías suave o duro; véase `pipe(7)`.

## Estándares

Linux.

## Historia

Linux 2.6.35.

## Véase también

`fcntl(2)`
