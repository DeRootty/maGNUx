# read(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/read.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2009-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/read.2`; SHA-256 `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`read` - leer desde un descriptor de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
ssize_t read(size_t count;
             int fd, void buf[count], size_t count);
```

## Descripción

`read()` intenta leer hasta `count` bytes desde el descriptor de archivos `fd` en el buffer comenzando a `buf`.

En los archivos que admiten la búsqueda, la operación de lectura comienza en el desplazamiento del archivo, y el desplazamiento del archivo se incrementa por el número de bytes leídos. Si el desplazamiento del archivo está a o pasado el final del archivo, no se leen bytes, y `read()` devuelve cero.

Si `count` es cero, `read()` puede detectar los errores descritos a continuación. En ausencia de errores, o si `read()` no se comprueba por errores, a `read()` con un `count` de 0 devuelve cero y no tiene otros efectos.

Según `POSIX.1`, si `count` es mayor que `SSIZE_MAX`, el resultado es definido por la implementación; véase `NOTES` para el límite superior en Linux.

## Valor de retorno

En caso de éxito, el número de bytes leídos se devuelve (cero indica el final del archivo), y la posición del archivo es avanzada por este número. No es un error si este número es menor que el número de bytes solicitado; esto puede suceder por ejemplo porque menos bytes están disponibles en este momento (quizás porque estábamos cerca del extremo del archivo, o porque estamos leyendo de una tubería, o de una terminal), o porque `read()` fue interrumpido por una señal. Vea también `NOTES`.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error. En este caso, se deja sin especificar si la posición del archivo (si hay) cambia.

## Errores

`EAGAIN`

: El descriptor de archivos `fd` se refiere a un archivo que no sea socket y ha sido marcado como no bloque (`O_NONBLOCK`), y la lectura bloquearía. Ver `open(2)` para más detalles sobre el indicador `O_NONBLOCK`.

`EAGAIN` o `EWOULDBLOCK`

: El descriptor de archivos `fd` se refiere a socket y ha sido marcado como no bloque (`O_NONBLOCK`), y la lectura bloquearía. `POSIX.1`-2001 permite que se devuelva el error para este caso, y no requiere que estas constantes tengan el mismo valor, por lo que una aplicación portátil debe comprobar para ambas posibilidades.

`EBADF`

: `fd` no es un descriptor de archivos válido o no está abierto para la lectura.

`EFAULT`

: `buf` está fuera de su espacio de dirección accesible.

`EINTR`

: La llamada fue interrumpida por una señal antes de que se lea cualquier dato; véase `signal(7)`.

`EINVAL`

: `fd` se adjunta a un objeto que no es adecuado para la lectura; o el archivo fue abierto con el indicador `O_DIRECT`, y o la dirección especificada en `buf`, el valor especificado en `count`, o el offset del archivo no está alineado adecuadamente.

`EINVAL`

: `fd` fue creado mediante una llamada a `timerfd_create(2)` y el búfer de tamaño incorrecto fue dado a `read()`; véase `timerfd_create(2)` para más información.

`EIO`

: Error I/O. Esto sucederá por ejemplo cuando el proceso está en un grupo de proceso de fondo, trata de leer desde su terminal controladora, y ya sea ignorando o bloqueando `SIGTTIN` o su grupo de proceso está huérfano. También puede ocurrir cuando hay un error de I/O bajo nivel mientras se lee desde un disco o cinta. Otra posible causa de `EIO` en sistemas de archivos en red es cuando se ha eliminado un bloqueo de asesoramiento y se ha perdido este archivo. Vea la sección de bloqueos perdidos de `fcntl(2)` para más detalles.

`EISDIR`

: `fd` se refiere a un directorio.

Pueden ocurrir otros errores, dependiendo del objeto conectado a `fd`.

## Estándares

`POSIX.1`-2008.

## Historia

SVr4, 4.3BSD, `POSIX.1`-2001.

## Notas

En Linux, `read()` (y llamadas similares) se transferirá a la mayoría de `0x7ffff000` (2,147,479,552) bytes, devolviendo el número de bytes realmente transferidos. (Esto es cierto tanto en los sistemas 32-bit como en los 64-bit).

En `NFS` sistemas de archivos, leer pequeñas cantidades de datos actualizará el timetamp sólo la primera vez, las llamadas posteriores pueden no hacerlo. Esto es causado por el caching de atributo lateral del cliente, porque la mayoría si no todos los clientes `NFS` salen `st_atime` (último tiempo de acceso al archivo) actualizaciones al servidor, y el lado del cliente lee satisfecho desde el cache del cliente no causará actualizaciones `st_atime` en el servidor ya que no hay lecturas del lado del servidor. `UNIX` semantics se puede obtener desactivando el caché de atributos lado cliente, pero en la mayoría de las situaciones esto aumentará sustancialmente la carga del servidor y disminuirá el rendimiento.

## Fallos

Según `POSIX.1`-2008/SUSv4 Section `XSI` 2.9.7 ("Interacciones de lectura con operaciones de archivos regulares"):

Todas las funciones siguientes serán atómicas respecto de los efectos especificados en `POSIX.1`-2008 cuando se ejecuten en archivos regulares o enlaces simbólicos: ...

Entre las APIs que se enumeran posteriormente se encuentran `read()` y `readv(2)`. Y entre los efectos que deben ser atómicos en los hilos (y procesos) se encuentran actualizaciones del desplazamiento del archivo. Sin embargo, antes de Linux 3.14, este no fue el caso: si dos procesos que comparten una descripción de archivo abierta (ver `open(2)`) realizan un `read()` (o `readv(2)`) al mismo tiempo, entonces las operaciones I/O no fueron a un resultado de actualización de los procesos ( incorrectamente) superposición en los bloques de datos que obtuvieron. Este problema se fijó en Linux 3.14.

## Véase también

`close(2)`, `fcntl(2)`, `ioctl(2)`, `lseek(2)`, `open(2)`, `pread(2)`, `readdir(2)`, `readlink(2)`, `readv(2)`, `select(2)`, `write(2)`, `fread(3)`
