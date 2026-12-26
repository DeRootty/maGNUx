# sync(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sync.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sync.2`; SHA-256 `92d9b84ae6b27d617198bde767a82e265a75e381d76980340a3a6b81b5d5dc53`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`sync, syncfs` - volcar las cachés de los sistemas de archivos a disco

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
void sync(void);
```

```
int syncfs(int fd);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`sync()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

`syncfs()`:

```


    _GNU_SOURCE
```

## Descripción

`sync()` hace que todas las modificaciones pendientes a los metadatos de sistemas de archivos y los datos de archivos almacenados en caché se escriban en los sistemas de archivos subyacentes.

`syncfs()` es como `sync()`, pero sincroniza sólo el sistema de archivos que contiene el archivo a que se refiere el descriptor de archivo abierto `fd`.

## Valor de retorno

`syncfs()` devuelve 0 sobre el éxito; en error, devuelve -1 y establece `errno` para indicar el error.

## Errores

`sync()` siempre tiene éxito.

`syncfs()` puede fallar por al menos las siguientes razones:

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EIO`

: Se produjo un error durante la sincronización. Este error puede relacionarse con datos escritos a cualquier archivo en el sistema de archivos, o en metadatos relacionados con el propio sistema de archivos.

`ENOSPC`

: El espacio de disco se agotó mientras se sincronizaba.

`ENOSPC`

`EDQUOT`

: Se escribieron datos en un archivo de NFS u otro sistema de archivos que no asigna espacio en el momento de una llamada al sistema `write(2)`, y alguna escritura anterior falló por falta de espacio de almacenamiento.

## Versiones

Según la especificación estándar (POSIX.1), `sync()` programa las escrituras, pero puede retornar antes de ejecutar la escritura efectiva. Linux, sin embargo, espera a que se completen las operaciones de E/S, por lo que `sync()` y `syncfs()` ofrecen las mismas garantías que llamar a `fsync()` en cada archivo del sistema o del sistema de archivos, respectivamente.

## Estándares

`sync()`

: `POSIX.1`-2024.

`syncfs()`

: Linux.

## Historia

`sync()`

: `POSIX.1`-2001, SVr4, 4.3BSD.

`syncfs()`

: Linux 2.6.39, glibc 2.14.

Desde glibc 2.2.2, el prototipo Linux para `sync()` se encuentra como se indica más arriba, siguiendo los diferentes estándares. En glibc 2.2.1 y antes, fue "int sync(void)", y `sync()` siempre regresó 0.

En versiones de la rama principal del kernel anteriores a Linux 5.8, `syncfs()` solo falla cuando se le pasa un descriptor de archivo inválido (`EBADF`). Desde Linux 5.8 también notifica un error si ha fallado el volcado diferido (write-back) de uno o más inodos desde la última llamada a `syncfs()`.

## Fallos

Antes de Linux 1.3.20, Linux no esperaba que I/O se completara antes de regresar.

## Véase también

`sync(1)`, `fdatasync(2)`, `fsync(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
