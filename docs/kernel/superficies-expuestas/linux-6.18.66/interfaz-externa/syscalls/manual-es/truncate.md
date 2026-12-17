# truncate(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/truncate.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/truncate.2`; SHA-256 `55a407806d3fb375958fc00583adcf480f2b3c1743f364b47003eb51f275b3a8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`truncate, ftruncate` - trunque un archivo a una longitud especificada

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int truncate(const char *path, off_t length);
int ftruncate(int fd, off_t length);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`truncate()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

`ftruncate()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.3.5: */ _POSIX_C_SOURCE >= 200112L

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

## Descripción

Las funciones `truncate()` y `ftruncate()` hacen que el archivo regular llamado `path` o a la referencia de `fd` sea truncado a un tamaño de precisamente `length` bytes.

Si el archivo anteriormente era más grande que este tamaño, se pierden los datos extras. Si el archivo previamente era más corto, se extiende, y la parte extendida se lee como bytes null ('\0').

El desplazamiento del archivo no se ha cambiado.

Si el tamaño cambió, entonces se actualizan los campos `st_ctime` y `st_mtime` (respectivamente, el tiempo de cambio de estado y el tiempo de última modificación; véase `inode(7)`) para el archivo, y se pueden limpiar los bits de modo set-user-ID y set-group-ID.

Con `ftruncate()`, el archivo debe estar abierto para escribir; con `truncate()`, el archivo debe ser escrito.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Para `truncate()`:

`EACCES`

: El permiso de búsqueda se niega por un componente del prefijo de la ruta, o el archivo no llamado no es obra del usuario. (Ver también `path_resolution(7)`.)

`EFAULT`

: El argumento `path` apunta fuera del espacio de dirección asignado del proceso.

`EFBIG`

: El argumento `length` es mayor que el tamaño máximo del archivo. (`XSI`)

`ENOSPC`

: No hay suficiente espacio en el dispositivo para ampliar el tamaño del archivo a la `length` dada.

`EINTR`

: Mientras se bloqueaba la espera para completar, la llamada fue interrumpida por un manipulador de señal; véase `fcntl(2)` y `signal(7)`.

`EINVAL`

: El argumento `length` es negativo o mayor que el tamaño máximo del archivo.

`EIO`

: Se produjo un error de I/O actualizando el inode.

`EISDIR`

: El archivo llamado es un directorio.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para traducir el nombre de ruta.

`ENAMETOOLONG`

: Un componente de un nombre de ruta superó a 255 caracteres, o un nombre de ruta completo superó a 1023 caracteres.

`ENOENT`

: El archivo no existe.

`ENOTDIR`

: Un componente del prefijo de ruta no es un directorio.

`EPERM`

: El sistema de archivos subyacente no admite la ampliación de un archivo más allá de su tamaño actual.

`EPERM`

: La operación fue prevenida por un sello de archivo; véase `fcntl(2)`.

`EROFS`

: El archivo nombrado reside en un sistema de archivos sólo lectura.

`ETXTBSY`

: El archivo es un archivo ejecutable que se está ejecutando.

Para `ftruncate()` se aplican los mismos errores, pero en lugar de cosas que pueden estar mal con `path`, ahora tenemos cosas que pueden estar mal con el descriptor de archivos, `fd`:

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EBADF` o `EINVAL`

: `fd` no está abierto para escribir.

`EINVAL`

: `fd` no hace referencia a un archivo regular o a un objeto de memoria compartido `POSIX`.

`EINVAL` o `EBADF`

: El descriptor `fd` no está abierto para escritura. POSIX permite cualquiera de los dos errores en este caso y las aplicaciones portables deben manejar ambos. (Linux produce `EINVAL`.)

## Versiones

Los detalles en `DESCRIPTION` son para sistemas compatibles con `XSI`. Para sistemas no compatibles con`XSI`, el estándar `POSIX` permite dos comportamientos para `ftruncate()` cuando `length` supera la longitud del archivo (nota que `truncate()` no se especifica en absoluto en un entorno como este): ya sea devolver un error o ampliar el archivo. Como la mayoría `UNIX` implementaciones, Linux sigue el requisito `XSI`. Sin embargo, algunos sistemas de archivos no nativos no permiten que `truncate()` y `ftruncate()` se utilicen para extender un archivo más allá de su longitud actual: un ejemplo notable en Linux es `VFAT`.

En algunas arquitecturas 32-bit, la firma de llamadas para este sistema difiere, por las razones descritas en `syscall(2)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.2BSD.

Las llamadas originales de sistema Linux `truncate()` y `ftruncate()` no fueron diseñadas para manejar grandes offsets de archivos. En consecuencia, Linux 2.4 agregó `truncate64()` y `ftruncate64()` llamadas de sistema que manejan archivos grandes. Sin embargo, estos detalles pueden ser ignorados por aplicaciones utilizando glibc, cuyas funciones de envoltura emplean transparentemente las llamadas más recientes del sistema donde están disponibles.

## Notas

`ftruncate()` también se puede utilizar para establecer el tamaño de un objeto de memoria compartido `POSIX`; véase `shm_open(3)`.

## Fallos

Un error de archivo de cabecera en glibc 2.12 significaba que el valor mínimo de `_POSIX_C_SOURCE` requerido para exponer la declaración de `ftruncate()` era 200809L en lugar de 200112L. Esto se ha fijado en versiones posteriores glibc.

## Véase también

`truncate(1)`, `open(2)`, `stat(2)`, `path_resolution(7)`
