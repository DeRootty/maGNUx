# msync(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/msync.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`msync()` cambia los cambios realizados a la copia de un archivo que fue mapeado en memoria usando `mmap(2)` de vuelta al sistema de archivos. Sin uso de esta llamada, no hay garantía de que los cambios se escriben antes de `munmap(2)` se llama. Para ser más preciso, la parte del archivo que corresponde a la zona de memoria que comienza a `addr` y que tiene longitud `length` se actualiza.

El argumento `flags` debe especificar exactamente uno de `MS_ASYNC` y `MS_SYNC`, y puede incluir además el bit `MS_INVALIDATE`. Estos bits tienen los siguientes significados:

`MS_ASYNC`

: Especifica que se programa una actualización, pero la llamada regresa inmediatamente.

`MS_SYNC`

: Pide una actualización y espera que se complete.

`MS_INVALIDATE`

: Pide invalidar otras asignaciones del mismo archivo (para que puedan actualizarse con los valores frescos que se acaban de escribir).

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBUSY`

: `MS_INVALIDATE` fue especificado en `flags`, y existe un bloqueo de memoria para el rango de dirección especificado.

`EINVAL`

: `addr` no es un múltiple de `PAGESIZE`; o cualquier otro bit que `MS_ASYNC` TEN `MS_INVALIDATE` TEN `MS_SYNC` se establece en `flags`; o ambos `MS_SYNC` y `MS_ASYNC` se establecen en `flags`.

`ENOMEM`

: La memoria indicada (o parte de ella) no fue mapeada.

## Versiones

Según `POSIX`, `MS_SYNC` o `MS_ASYNC` debe especificarse en `flags`, y de hecho, el no incluir una de estas indicadores causará que `msync()` falle en algunos sistemas. Sin embargo, Linux permite una llamada a `msync()` que especifica ninguna de estas indicadores, con semántica que son (actualmente) equivalentes a especificar `MS_ASYNC`. (Desde que Linux 2.6.19, `MS_ASYNC` es de hecho un no-op, ya que el núcleo rastrea correctamente las páginas sucias y las hace a almacenamiento según sea necesario).A pesar del comportamiento de Linux, las aplicaciones portátiles y a prueba de futuro deben asegurarse de que especifiquen `MS_SYNC` o `MS_ASYNC` en `flags`.

## Estándares

`POSIX.1`-2024.

## Historia

SUSv1, `POSIX.1`1996.

Esta llamada fue introducida en Linux 1.3.21, y luego usada `EFAULT` en lugar de `ENOMEM`. En Linux 2.4.19, esto fue cambiado al valor `POSIX` `ENOMEM`.

En los sistemas `POSIX` en los que se encuentra disponible `msync()`, tanto `_POSIX_MAPPED_FILES` como `_POSIX_SYNCHRONIZED_IO` se definen en `<unistd.h>` a un valor mayor que 0. (Ver también `sysconf(3)`.)

## Véase también

`mmap(2)`

B.O. Gallmeister, `POSIX.4`, O'Reilly, pp. 128–129 y 389391.
