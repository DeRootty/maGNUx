# msync(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msync.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Andries E. Brouwer <aeb@cwi.nl>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/msync.2`; SHA-256 `bcc4f0e32233431b7b486b1202bc6a3a123218b73eadc2588ad45c3dd071c959`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`msync` - sincronizar un archivo con un mapa de memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
int msync(size_t length;
          void addr[length], size_t length, int flags);
```

## Descripción

`msync()` vuelca al sistema de archivos las modificaciones hechas en la copia en memoria de un archivo mapeado mediante `mmap(2)`. Sin esta llamada, no se garantiza que los cambios se escriban antes de llamar a `munmap(2)`. Más precisamente, se actualiza la parte del archivo correspondiente al intervalo de memoria que comienza en `addr` y tiene longitud `length`.

El argumento `flags` debería especificar exactamente uno de `MS_ASYNC` y `MS_SYNC`, y puede incluir además el bit `MS_INVALIDATE`. Estos bits tienen los siguientes significados:

`MS_ASYNC`

: Especifica que se programa una actualización, pero la llamada regresa inmediatamente.

`MS_SYNC`

: Pide una actualización y espera que se complete.

`MS_INVALIDATE`

: Pide invalidar otros mapeos del mismo archivo (para que puedan actualizarse con los valores recién escritos).

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EBUSY`

: `MS_INVALIDATE` fue especificado en `flags`, y existe un bloqueo de memoria para el rango de dirección especificado.

`EINVAL`

: `addr` no es un múltiple de `PAGESIZE`; o está establecido en `flags` cualquier bit ajeno a la máscara `MS_ASYNC | MS_INVALIDATE | MS_SYNC`; o ambos `MS_SYNC` y `MS_ASYNC` se establecen en `flags`.

`ENOMEM`

: La memoria indicada (o parte de ella) no fue mapeada.

## Versiones

Según POSIX, `flags` debe incluir `MS_SYNC` o `MS_ASYNC`; si no se incluye uno de ellos, `msync()` falla en algunos sistemas. Sin embargo, Linux permite llamadas sin ninguno de esos indicadores, con una semántica actualmente equivalente a especificar `MS_ASYNC`. (Desde Linux 2.6.19, `MS_ASYNC` no tiene efecto: el kernel sigue el estado de las páginas sucias y las vuelca al almacenamiento según sea necesario). Independientemente del comportamiento de Linux, las aplicaciones portables y preparadas para el futuro deberían asegurarse de especificar `MS_SYNC` o `MS_ASYNC` en `flags`.

## Estándares

`POSIX.1`-2024.

## Historia

SUSv1, `POSIX.1`-1996.

Esta llamada fue introducida en Linux 1.3.21, y entonces utilizaba `EFAULT` en lugar de `ENOMEM`. En Linux 2.4.19, esto fue cambiado al valor `POSIX` `ENOMEM`.

En los sistemas `POSIX` en los que se encuentra disponible `msync()`, tanto `_POSIX_MAPPED_FILES` como `_POSIX_SYNCHRONIZED_IO` se definen en `<unistd.h>` a un valor mayor que 0. (Ver también `sysconf(3)`.)

## Véase también

`mmap(2)`

B.O. Gallmeister, `POSIX.4`, O'Reilly, pp. 128–129 y 389–391.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
