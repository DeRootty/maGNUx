# truncate(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/truncate.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/truncate.2`; SHA-256 `55a407806d3fb375958fc00583adcf480f2b3c1743f364b47003eb51f275b3a8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`truncate, ftruncate` - truncar un archivo a una longitud especificada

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

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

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

Las funciones `truncate()` y `ftruncate()` hacen que el archivo regular identificado por `path` o referenciado por `fd` tenga exactamente `length` bytes de tamaño.

Si el archivo anteriormente era más grande que este tamaño, se pierden los datos extras. Si el archivo previamente era más corto, se extiende, y la parte ampliada se lee como bytes nulos (`'\0'`).

El desplazamiento del archivo no se modifica.

Si cambia el tamaño, se actualizan los campos `st_ctime` y `st_mtime` del archivo (respectivamente, la fecha y hora del último cambio de estado y de la última modificación; véase `inode(7)`), y pueden borrarse los bits de modo set-user-ID y set-group-ID.

Con `ftruncate()`, el archivo debe estar abierto para escribir; con `truncate()`, el archivo debe permitir la escritura.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Para `truncate()`:

`EACCES`

: Se deniega el permiso de búsqueda para un componente del prefijo de la ruta, o el usuario carece de permiso de escritura sobre el archivo indicado. (Ver también `path_resolution(7)`.)

`EFAULT`

: El argumento `path` apunta fuera del espacio de direcciones asignado al proceso.

`EFBIG`

: El argumento `length` es mayor que el tamaño máximo del archivo. (`XSI`)

`ENOSPC`

: No hay suficiente espacio en el dispositivo para ampliar el tamaño del archivo a la `length` dada.

`EINTR`

: Mientras estaba bloqueada esperando a completarse, la llamada fue interrumpida por un manejador de señales; véase `fcntl(2)` y `signal(7)`.

`EINVAL`

: El argumento `length` es negativo o mayor que el tamaño máximo del archivo.

`EIO`

: Se produjo un error de E/S al actualizar el inodo.

`EISDIR`

: El archivo llamado es un directorio.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al resolver el nombre de ruta.

`ENAMETOOLONG`

: Un componente de un nombre de ruta superó a 255 caracteres, o un nombre de ruta completo superó a 1023 caracteres.

`ENOENT`

: El archivo no existe.

`ENOTDIR`

: Un componente del prefijo de ruta no es un directorio.

`EPERM`

: El sistema de archivos subyacente no admite la ampliación de un archivo más allá de su tamaño actual.

`EPERM`

: Un sello del archivo impidió la operación; véase `fcntl(2)`.

`EROFS`

: El archivo nombrado reside en un sistema de archivos sólo lectura.

`ETXTBSY`

: El archivo es un archivo ejecutable que se está ejecutando.

Para `ftruncate()` se aplican los mismos errores, salvo que las condiciones relativas a `path` se sustituyen por condiciones relativas al descriptor de archivo `fd`:

`EBADF`

: `fd` no es un descriptor de archivos válido.

`EBADF` o `EINVAL`

: `fd` no está abierto para escribir.

`EINVAL`

: `fd` no hace referencia a un archivo regular o a un objeto de memoria compartido `POSIX`.

`EINVAL` o `EBADF`

: El descriptor `fd` no está abierto para escritura. POSIX permite cualquiera de los dos errores en este caso y las aplicaciones portables deben manejar ambos. (Linux produce `EINVAL`.)

## Versiones

La descripción anterior se refiere a sistemas conformes con XSI. En sistemas no conformes con XSI, POSIX permite dos comportamientos de `ftruncate()` cuando `length` supera la longitud del archivo (en ese entorno no se especifica `truncate()`): devolver un error o ampliar el archivo. Al igual que la mayoría de las implementaciones UNIX, Linux cumple el requisito XSI al operar sobre sistemas de archivos nativos. Sin embargo, algunos sistemas de archivos no nativos no permiten que `truncate()` y `ftruncate()` se utilicen para extender un archivo más allá de su longitud actual: un ejemplo notable en Linux es `VFAT`.

En algunas arquitecturas de 32 bits difiere la firma de invocación de estas llamadas al sistema, por las razones descritas en `syscall(2)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.2BSD.

Las llamadas originales de sistema Linux `truncate()` y `ftruncate()` no fueron diseñadas para manejar desplazamientos de archivo grandes. En consecuencia, Linux 2.4 añadió las llamadas al sistema `truncate64()` y `ftruncate64()`, que permiten manejar archivos grandes. Sin embargo, estos detalles pueden ser ignorados por aplicaciones utilizando glibc, cuyas funciones envoltorio utilizan de forma transparente las llamadas al sistema más recientes cuando están disponibles.

## Notas

`ftruncate()` también se puede utilizar para establecer el tamaño de un objeto de memoria compartido `POSIX`; véase `shm_open(3)`.

## Fallos

Un error de archivo de cabecera en glibc 2.12 significaba que el valor mínimo de `_POSIX_C_SOURCE` requerido para exponer la declaración de `ftruncate()` era 200809L en lugar de 200112L. Esto se corrigió en versiones posteriores de glibc.

## Véase también

`truncate(1)`, `open(2)`, `stat(2)`, `path_resolution(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
