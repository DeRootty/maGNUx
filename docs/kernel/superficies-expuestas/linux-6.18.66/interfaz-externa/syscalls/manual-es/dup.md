# dup(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/dup.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

La llamada `dup()` sistema asigna un nuevo descriptor de archivos que se refiere a la misma descripción de archivos abiertos como el descriptor `oldfd`. (Para una explicación de descripciones de archivos abiertos, consulte `open(2)`.) El nuevo número de descriptor de archivos está garantizado que es el descriptor de archivos más bajo número que no se utilizó en el proceso invocante.

Después de un retorno exitoso, los descriptores antiguos y nuevos de archivos pueden ser utilizados invariablemente. Como los dos descriptores de archivo se refieren a la misma descripción de archivo abierto, comparten indicadores de compensación de archivos y estado de archivo; por ejemplo, si el desplazamiento del archivo se modifica utilizando `lseek(2)` en uno de los descriptores de archivos, el offset también se cambia para el otro descriptor de archivo.

Los dos descriptores de archivos no comparten indicadores descriptoras de archivos (el indicador de close-on-exec). La indicador de close-on-exec (`FD_CLOEXEC`; ver `fcntl(2)`) para el descriptor duplicado está apagado.

### `dup2()`

La llamada al sistema `dup2()` realiza la misma tarea que `dup()`, pero en lugar de utilizar el descriptor de archivos no utilizado más bajo numerado, utiliza el número descriptor de archivo especificado en `newfd`. En otras palabras, el descriptor de archivos `newfd` se ajusta de modo que ahora se refiere a la misma descripción de archivo abierto que `oldfd`.

Si el descriptor de archivos `newfd` estaba previamente abierto, se cierra antes de ser reutilizado; el cierre se realiza en silencio (es decir, cualquier error durante el cierre no se reporta por `dup2()`).

Los pasos de cierre y reutilización del descriptor de archivos `newfd` se realizan `atomically`. Esto es importante, porque tratar de implementar la funcionalidad equivalente utilizando `close(2)` y `dup()` estaría sujeto a condiciones de carrera, por las cuales `newfd` podría ser reutilizado entre los dos pasos. Tal reutilización podría ocurrir porque el programa principal es interrumpido por un manipulador de señal que asigna un descriptor de archivos, o porque un hilo paralelo asigna un descriptor de archivo.

Observe los siguientes puntos:

•

: Si `oldfd` no es un descriptor de archivos válido, entonces la llamada falla, y `newfd` no está cerrada.

•

: Si `oldfd` es un descriptor de archivos válido, y `newfd` tiene el mismo valor que `oldfd`, entonces `dup2()` no hace nada, y devuelve `newfd`.

### `dup3()`

`dup3()` es el mismo que `dup2()`, excepto que:

•

: El callador puede forzar el indicador de close-on-exec para ser configurada para el nuevo descriptor de archivos especificando `O_CLOEXEC` en `flags`. Ver la descripción de la misma indicador en `open(2)` por razones por las que esto puede ser útil.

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

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos (véase la discusión de `RLIMIT_NOFILE` en `getrlimit(2)`).

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

## Estándares

`POSIX.1`-2024.

## Historia

`dup()`

`dup2()`

: 4.3BSD, SVr4, `POSIX.1`-1988.

`dup3()`

: `POSIX.1`-2024. Linux 2.6.27, glibc 2.9.

## Notas

El error devuelto por `dup2()` es diferente de que devuelto por `fcntl(`..., `F_DUPFD`, ...`)` cuando `newfd` está fuera de rango. En algunos sistemas, `dup2()` también a veces regresa `EINVAL` como `F_DUPFD`.

Si `newfd` estaba abierto, se pierden errores que habrían sido reportados en `close(2)` tiempo. Si esto es de interés, entonces—a menos que el programa esté solo-aprobado y no asigne descriptores de archivos en controladores de señal—el enfoque correcto no es cerrar `newfd` antes de llamar `dup2()`, debido a la condición de carrera descrita anteriormente. En lugar, codigo algo como lo siguiente podría ser usado:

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
