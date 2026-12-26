# getcwd(3) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getcwd.3) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-106). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-106.md).

Autoría: Copyright 1993, Thomas Koenig <ig25@rz.uni-karlsruhe.de>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man3/getcwd.3`; SHA-256 `e6c44ca98bc37cd5218c9605faef4be5afea8d379c028dd07dd1f130601e4620`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 14; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getcwd, getwd, get_current_dir_name` — obtener el directorio de trabajo actual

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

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

Estas funciones devuelven una cadena terminada en un byte nulo que contiene un nombre de ruta absoluto correspondiente al directorio de trabajo actual del proceso llamante. El nombre de ruta se devuelve como resultado de la función y a través del argumento `buf`, si está presente.

La función `getcwd()` copia un nombre de ruta absoluto del directorio de trabajo actual al array al que apunta `buf`, cuya longitud es `size`.

Si la longitud del nombre de ruta absoluto del directorio de trabajo actual, incluido el byte nulo de terminación, supera `size` bytes, se devuelve `NULL` y se establece `errno` a `ERANGE`; una aplicación debe comprobar si se produce este error y asignar un búfer mayor si es necesario.

Como extensión al estándar POSIX.1-2001, `getcwd()` de glibc asigna dinámicamente el búfer mediante `malloc(3)` si `buf` es `NULL`. En este caso, el búfer asignado tiene una longitud de `size` bytes, salvo si `size` es cero, en cuyo caso se asigna un búfer tan grande como sea necesario. El llamante debe liberar el búfer devuelto mediante `free(3)`.

`get_current_dir_name()` asigna mediante `malloc(3)` un array suficientemente grande para contener el nombre de ruta absoluto del directorio de trabajo actual. Si la variable de entorno `PWD` está establecida y su valor es correcto, se devuelve dicho valor. El llamante debe liberar el búfer devuelto mediante `free(3)`.

`getwd()` no asigna memoria mediante `malloc(3)`. El argumento `buf` debe ser un puntero a un array de al menos `PATH_MAX` bytes de longitud. Si la longitud del nombre de ruta absoluto del directorio de trabajo actual, incluido el byte nulo de terminación, excede `PATH_MAX` bytes, se devuelve `NULL` y se establece `errno` a `ENAMETOOLONG`. (Nótese que, en algunos sistemas, `PATH_MAX` puede no ser una constante en tiempo de compilación; además, su valor puede depender del sistema de archivos, véase `pathconf(3)`). Por razones de portabilidad y seguridad, el uso de `getwd()` está obsoleto.

## Valor de retorno

En caso de éxito, estas funciones devuelven un puntero a una cadena que contiene el nombre de ruta del directorio de trabajo actual. En el caso de `getcwd()` y `getwd()`, este valor es el mismo que `buf`.

En caso de fallo, estas funciones devuelven `NULL` y se establece `errno` para indicar el error. El contenido del array al que apunta `buf` queda indefinido en caso de error.

## Errores

`EACCES`

: Se denegó el permiso para leer o buscar un componente del nombre de archivo.

`EFAULT`

: `buf` apunta a una dirección no válida.

`EINVAL`

: El argumento `size` es cero y `buf` no es un puntero nulo.

`EINVAL`

: `getwd()`: `buf` es `NULL`.

`ENAMETOOLONG`

: `getwd()`: el tamaño de la cadena terminada en un byte nulo que contiene el nombre de ruta absoluto excede `PATH_MAX` bytes.

`ENOENT`

: El directorio de trabajo actual ha sido desenlazado (se ha eliminado su entrada de directorio).

`ENOMEM`

: Memoria insuficiente.

`ERANGE`

: El argumento `size` es menor que la longitud del nombre de ruta absoluto del directorio de trabajo, incluido el byte nulo de terminación. Es necesario asignar un array mayor e intentarlo de nuevo.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

| Interfaz | Atributo | Valor |
|---|---|---|
| `getcwd()`, `getwd()` | Seguridad en presencia de hilos | MT-Safe |
| `get_current_dir_name()` | Seguridad en presencia de hilos | MT-Safe env |

## Versiones

POSIX.1-2001 deja sin especificar el comportamiento de `getcwd()` si `buf` es `NULL`.

POSIX.1-2001 no define ningún error para `getwd()`.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

En Linux, el núcleo proporciona una llamada al sistema `getcwd()`, que las funciones descritas en esta página utilizarán cuando sea posible. La llamada al sistema recibe los mismos argumentos que la función de biblioteca homónima, pero está limitada a devolver como máximo `PATH_MAX` bytes. (Antes de Linux 3.12, el límite de tamaño del nombre de ruta devuelto era el tamaño de página del sistema. En muchas arquitecturas, tanto `PATH_MAX` como el tamaño de página del sistema son de 4096 bytes, pero unas pocas arquitecturas tienen un tamaño de página mayor). Si la longitud del nombre de ruta del directorio de trabajo actual supera este límite, la llamada al sistema falla con el error `ENAMETOOLONG`. En este caso, las funciones de biblioteca recurren a una implementación alternativa (más lenta) que devuelve el nombre de ruta completo.

Tras un cambio en Linux 2.6.36, se antepone la cadena literal `(unreachable)` al nombre de ruta devuelto por la llamada al sistema `getcwd()` si el directorio actual no está por debajo del directorio raíz del proceso actual (por ejemplo, porque el proceso estableció una nueva raíz del sistema de archivos mediante `chroot(2)` sin cambiar su directorio actual a un directorio de la nueva raíz). Este comportamiento también puede ser provocado por un usuario sin privilegios al cambiar el directorio actual a otro espacio de nombres de montaje. Al tratar con nombres de ruta de fuentes no fiables, los llamantes de las funciones descritas en esta página (antes de glibc 2.27) o de la llamada al sistema `getcwd()` directa deberían considerar comprobar si el nombre de ruta devuelto empieza por `/` o por `(`, para evitar interpretar erróneamente una ruta inalcanzable como un nombre de ruta relativo.

## Estándares

`getcwd()`

: POSIX.1-2008.

`get_current_dir_name()`

: GNU.

`getwd()`

: Ninguno.

## Historia

`getcwd()`

: POSIX.1-2001.

`getwd()`

: POSIX.1-2001, pero marcado como LEGACY (heredado). Eliminado en POSIX.1-2008. Úsese `getcwd()` en su lugar.

En Linux, estas funciones utilizan la llamada al sistema `getcwd()` (disponible desde Linux 2.1.92). En sistemas más antiguos consultaban `/proc/self/cwd`. Si faltan tanto la llamada al sistema como el sistema de archivos proc, se recurre a una implementación genérica. Solo en ese caso pueden fallar estas llamadas en Linux con `EACCES`.

## Notas

Estas funciones se utilizan a menudo para guardar la ubicación del directorio de trabajo actual con el fin de volver a él más tarde. Abrir el directorio actual (`.`) y llamar a `fchdir(2)` para regresar suele ser una alternativa más rápida y fiable cuando se dispone de suficientes descriptores de archivo, especialmente en plataformas distintas de Linux.

## Fallos

Desde el cambio de Linux 2.6.36 que añadió `(unreachable)` en las circunstancias descritas anteriormente, la implementación de `getcwd()` de glibc incumplía POSIX y devolvía un nombre de ruta relativo cuando el contrato de la API exigía un nombre de ruta absoluto. A partir de glibc 2.27 se corrige este problema; llamar a `getcwd()` desde una ruta de ese tipo ahora da lugar a un fallo con `ENOENT`.

## Véase también

`pwd(1)`, `chdir(2)`, `fchdir(2)`, `open(2)`, `unlink(2)`, `free(3)`, `malloc(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
