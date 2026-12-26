# dup(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/dup.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2005-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/dup.2`; SHA-256 `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`dup, dup2, dup3` - duplicar un descriptor de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int dup(int oldfd);
int dup2(int oldfd, int newfd);
```

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <fcntl.h>              /* Definition of O_* constants */
#include <unistd.h>
```

```
int dup3(int oldfd, int newfd, int flags);
```

## Descripción

La llamada al sistema `dup()` asigna un nuevo descriptor de archivo que se refiere a la misma descripción de archivo abierto que `oldfd` (véase `open(2)` para una explicación). Se garantiza que el número del nuevo descriptor es el menor número de descriptor que no estaba en uso en el proceso invocante.

Tras un retorno exitoso, los descriptores antiguo y nuevo pueden utilizarse indistintamente. Como se refieren a la misma descripción de archivo abierto, comparten el desplazamiento en el archivo y los indicadores de estado del archivo; por ejemplo, si se modifica el desplazamiento mediante `lseek(2)` en uno de los descriptores, también cambia para el otro.

Los dos descriptores no comparten los indicadores del descriptor (el indicador close-on-exec). El indicador close-on-exec (`FD_CLOEXEC`; véase `fcntl(2)`) está desactivado para el descriptor duplicado.

### `dup2()`

La llamada al sistema `dup2()` realiza la misma tarea que `dup()`, pero en lugar de utilizar el descriptor de archivo no utilizado de menor número, utiliza el número descriptor de archivo especificado en `newfd`. En otras palabras, el descriptor de archivos `newfd` se ajusta de modo que ahora se refiere a la misma descripción de archivo abierto que `oldfd`.

Si el descriptor de archivos `newfd` estaba previamente abierto, se cierra antes de ser reutilizado; el cierre se realiza en silencio (es decir, cualquier error durante el cierre no se reporta por `dup2()`).

Los pasos de cierre y reutilización del descriptor `newfd` se realizan atómicamente. Esto es importante, porque tratar de implementar la funcionalidad equivalente utilizando `close(2)` y `dup()` estaría sujeto a condiciones de carrera, por las cuales `newfd` podría ser reutilizado entre los dos pasos. Tal reutilización podría ocurrir porque el programa principal es interrumpido por un manejador de señales que asigna un descriptor de archivos, o porque un hilo paralelo asigna un descriptor de archivo.

Observe los siguientes puntos:

•

: Si `oldfd` no es un descriptor de archivos válido, entonces la llamada falla, y `newfd` no se cierra.

•

: Si `oldfd` es un descriptor de archivos válido, y `newfd` tiene el mismo valor que `oldfd`, entonces `dup2()` no hace nada, y devuelve `newfd`.

### `dup3()`

`dup3()` es el mismo que `dup2()`, excepto que:

•

: El invocante puede forzar que se establezca el indicador close-on-exec para el nuevo descriptor de archivo especificando `O_CLOEXEC` en `flags`. Véase la descripción del mismo indicador en `open(2)` para conocer su utilidad.

•

: Si `oldfd` es igual a `newfd`, entonces `dup3()` falla con el error `EINVAL`.

## Valor de retorno

En caso de éxito, estas llamadas de sistema devuelven el nuevo descriptor de archivos. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `oldfd` no es un descriptor de archivos abierto.

`EBADF`

: `newfd` está fuera del rango permitido para descriptores de archivos (ver la discusión de `RLIMIT_NOFILE` en `getrlimit(2)`).

`EBUSY`

: (Sólo Linux) Esto puede ser devuelto por `dup2()` o `dup3()` durante una condición de carrera con `open(2)` y `dup()`.

`EINTR`

: La llamada `dup2()` o `dup3()` fue interrumpida por una señal; véase `signal(7)`.

`EINVAL`

: (`dup3()`) `flags` contienen un valor inválido.

`EINVAL`

: (`dup3()`) `oldfd` era igual a `newfd`.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos (véase la discusión de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENOMEM`

: No había suficiente memoria del kernel disponible.

## Estándares

`POSIX.1`-2024.

## Historia

`dup()`

`dup2()`

: 4.3BSD, SVr4, `POSIX.1`-1988.

`dup3()`

: `POSIX.1`-2024. Linux 2.6.27, glibc 2.9.

## Notas

El error devuelto por `dup2()` difiere del devuelto por `fcntl(..., F_DUPFD, ...)` cuando `newfd` está fuera de rango. En algunos sistemas, `dup2()` también devuelve a veces `EINVAL`, como `F_DUPFD`.

Si `newfd` estaba abierto, se pierden los errores que se habrían notificado al cerrarlo mediante `close(2)`. Si esto es motivo de preocupación —salvo que el programa tenga un solo hilo y no asigne descriptores de archivo en manejadores de señales— lo correcto es no cerrar `newfd` antes de llamar a `dup2()`, debido a la condición de carrera descrita anteriormente. En su lugar podría utilizarse código como el siguiente:

```
/* Obtain a duplicate of 'newfd' that can subsequently

   be used to check for close() errors; an EBADF error

   means that 'newfd' was not open.  */
tmpfd = dup(newfd);
if (tmpfd == -1 && errno != EBADF) {

    /* Handle unexpected dup() error.  */
}
/* Atomically duplicate 'oldfd' on 'newfd'.  */
if (dup2(oldfd, newfd) == -1) {

    /* Handle dup2() error.  */
}
/* Now check for close() errors on the file originally

   referred to by 'newfd'.  */
if (tmpfd != -1) {

    if (close(tmpfd) == -1) {

        /* Handle errors from close.  */

    }
}
```

## Véase también

`close(2)`, `fcntl(2)`, `open(2)`, `pidfd_getfd(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
