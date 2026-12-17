# getcwd(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getcwd.3) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Thomas Koenig <ig25@rz.uni-karlsruhe.de>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/getcwd.3`; SHA-256 `e6c44ca98bc37cd5218c9605faef4be5afea8d379c028dd07dd1f130601e4620`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 14; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getcwd, getwd, get_current_dir_name` - obtener el directorio de trabajo actual

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
char *getcwd(size_t size;
             char buf[size], size_t size);
char *get_current_dir_name(void);
```

```
[[deprecated]] char *getwd(char buf[PATH_MAX]);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`get_current_dir_name()`:

```


    _GNU_SOURCE
```

`getwd()`:

```


    Since glibc 2.12:

        (_XOPEN_SOURCE >= 500) && ! (_POSIX_C_SOURCE >= 200809L)

            || /* glibc >= 2.19: */ _DEFAULT_SOURCE

            || /* glibc <= 2.19: */ _BSD_SOURCE

    Before glibc 2.12:

        _BSD_SOURCE || _XOPEN_SOURCE >= 500
```

## Descripción

Estas funciones devuelven una cadena delimitada con un nombre de ruta absoluto que es el directorio de trabajo actual del proceso invocante. El nombre de ruta se devuelve como resultado de la función y a través del argumento `buf`, si está presente.

La función `getcwd()` copia un nombre de ruta absoluto del directorio de trabajo actual al array apuntado por `buf`, que es de longitud `size`.

Si la longitud del nombre de ruta absoluto del directorio de trabajo actual, incluyendo el byte null terminante, supera `size` bytes, `NULL` es devuelto, y `errno` se establece a `ERANGE`; una aplicación debe verificar por este error, y asignar un búfer más grande si es necesario.

Como extensión a la norma `POSIX.1`-2001, glibc's `getcwd()` asigna el búfer dinámicamente utilizando `malloc(3)` si `buf` es `NULL`. En este caso, el búfer asignado tiene la longitud `size` a menos que `size` sea cero, cuando `buf` se asigna lo más grande posible. El callador debe `free(3)` el búfer devuelto.

`get_current_dir_name()` `malloc(3)` un array lo suficientemente grande como para mantener el nombre de ruta absoluto del directorio de trabajo actual. Si se establece la variable de entorno `PWD`, y su valor es correcto, entonces ese valor será devuelto. El callador debe `free(3)` el búfer devuelto.

`getwd()` no `malloc(3)` cualquier memoria. El argumento `buf` debe ser un puntero a un array al menos `PATH_MAX` bytes long. Si la longitud del nombre de ruta absoluto del directorio de trabajo actual, incluyendo el byte de null terminante, excede `PATH_MAX` bytes, `NULL` es devuelto, y `errno` se establece a `ENAMETOOLONG`. (Nota que en algunos sistemas no sea constante `PATH_MAX` Además, su valor puede depender del sistema de archivos, véase `pathconf(3)`.) Por razones de portabilidad y seguridad, el uso de `getwd()` es deprecado.

## Valor de retorno

En caso de éxito, estas funciones devuelven un puntero a una cadena que contiene el nombre de ruta del directorio de trabajo actual. En el caso de `getcwd()` y `getwd()` este es el mismo valor que `buf`.

Al fallar, estas funciones devuelven `NULL`, y `errno` se establece para indicar el error. El contenido del array apuntado por `buf` no se define en error.

## Errores

`EACCES`

: Se denegaba la autorización para leer o registrar un componente del nombre de archivo.

`EFAULT`

: `buf` apunta a una mala dirección.

`EINVAL`

: El argumento `size` es cero y `buf` no es un puntero nulo.

`EINVAL`

: `getwd()`: `buf` es `NULL`.

`ENAMETOOLONG`

: `getwd()`: El tamaño de la cadena de nombre de ruta absoluta de null-terminated supera `PATH_MAX` bytes.

`ENOENT`

: El directorio de trabajo actual ha sido inconexo.

`ENOMEM`

: Fuera de memoria.

`ERANGE`

: El argumento `size` es menos que la longitud del nombre de ruta absoluto del directorio de trabajo, incluyendo el byte null final. Necesita asignar un array más grande y probar de nuevo.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| getcwd (), getwd () | Seguridad de los panes | MT-Safe |
| `get_current_dir_name` () | Seguridad de los panes | MT-Safe env |

## Versiones

`POSIX.1`-2001 deja el comportamiento de `getcwd()` no especificado si `buf` es `NULL`.

`POSIX.1`-2001 no define ningún error para `getwd()`.

## Versiones

### Diferencias de biblioteca/canal C

En Linux, el núcleo proporciona una llamada al sistema `getcwd()`, que las funciones descritas en esta página utilizarán si es posible. La llamada al sistema toma los mismos argumentos que la función de biblioteca del mismo nombre, pero se limita a regresar a la mayoría de los bytes `PATH_MAX`. (Antes de Linux 3.12, el límite en el tamaño del nombre de ruta devuelto era el tamaño de página del sistema. En muchas arquitecturas, `PATH_MAX` y el tamaño de la página del sistema son tanto 4096 bytes, pero algunas arquitecturas tienen un tamaño de página más grande.) Si la longitud del nombre de ruta del directorio de trabajo actual excede este límite, entonces la llamada al sistema falla con el error `ENAMETOOLONG`. En este caso, las funciones de la biblioteca se remontan a una (slower) aplicación alternativa que devuelve el nombre completo del camino.

Tras un cambio en Linux 2.6.36, el nombre de ruta devuelto por la llamada al sistema `getcwd()` se prefijará con la cadena "(inalcanzable)" si el directorio actual no está por debajo del directorio raíz del proceso actual (por ejemplo, porque el proceso establece una nueva raíz del sistema de archivos utilizando `chroot(2)` sin cambiar su directorio actual en la nueva raíz). Tal comportamiento también puede ser causado por un usuario no privilegiado al cambiar el directorio actual. Al tratar los nombres de las fuentes no confiadas, los calladores de las funciones descritas en esta página (antes de glibc 2.27) o la llamada al sistema cruda `getcwd()` deben considerar comprobar si el nombre de ruta devuelto comienza con '/' o '(' para evitar malinterpretar un camino inalcanzable como un nombre de ruta relativo.

## Estándares

`getcwd()`

: `POSIX.1`-2008.

`get_current_dir_name()`

: `GNU`.

`getwd()`

: Ninguno.

## Historia

`getcwd()`

: `POSIX.1`-2001.

`getwd()`

: `POSIX.1`-2001, pero marcado `LEGACY`. Removido en `POSIX.1`-2008. Usar `getcwd()` en lugar.

Bajo Linux, estas funciones hacen uso de la llamada al sistema `getcwd()` (disponible desde Linux 2.1.92). En sistemas antiguos se preguntarían `/proc/self/cwd`. Si tanto el sistema llama y proc filesystem falta, se llama una implementación genérica. Sólo en ese caso pueden estas llamadas fallar bajo Linux con `EACCES`.

## Notas

Estas funciones se utilizan a menudo para guardar la ubicación del directorio de trabajo actual con el propósito de volver a él más tarde. Abrir el directorio actual (".) y llamar a `fchdir(2)` para regresar es generalmente una alternativa más rápida y confiable cuando hay suficientes descriptores de archivos disponibles, especialmente en plataformas distintas de Linux.

## Fallos

Desde el cambio Linux 2.6.36 que agregó "(no alcanzable)" en las circunstancias descritas anteriormente, la implementación glibc de `getcwd()` no se ha ajustado a `POSIX` y devuelto un nombre relativo cuando el contrato `API` requiere un nombre de ruta absoluto. Con glibc 2.27 en adelante esto es corregido; llamar a `getcwd()` de tal nombre de ruta ahora resultará en fracaso con `ENOENT`.

## Véase también

`pwd(1)`, `chdir(2)`, `fchdir(2)`, `open(2)`, `unlink(2)`, `free(3)`, `malloc(3)`
