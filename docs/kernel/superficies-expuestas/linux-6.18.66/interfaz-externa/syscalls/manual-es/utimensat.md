# utimensat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/utimensat.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 22-12-2026 (CD-20261222-105). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-105.md).

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/utimensat.2`; SHA-256 `6ca7d2d93d702340e528cbc72f04d09df60192f36c794674bb591eb17ce181b0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`utimensat, futimens` — cambiar las marcas temporales de un archivo con precisión de nanosegundos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>            /* Definition of AT_* constants */
#include <sys/stat.h>
```

```
int utimensat(int dirfd, const char *path,
              const struct timespec times[_Nullable 2], int flags);
int futimens(int fd, const struct timespec times[_Nullable 2]);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`utimensat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

`futimens()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _GNU_SOURCE
```

## Descripción

`utimensat()` y `futimens()` actualizan las marcas temporales de un archivo con precisión de nanosegundos. Esto contrasta con las interfaces históricas `utime(2)` y `utimes(2)`, que solo permiten una precisión de segundos y microsegundos, respectivamente, al establecer las marcas temporales de un archivo.

Con `utimensat()`, el archivo se especifica mediante el nombre de ruta indicado en `path`. Con `futimens()`, el archivo cuyas marcas temporales deben actualizarse se especifica mediante un descriptor de archivo abierto, `fd`.

En ambas llamadas, las nuevas marcas temporales del archivo se especifican en el array `times`: `times[0]` especifica el nuevo instante de último acceso (`atime`); `times[1]` especifica el nuevo instante de última modificación (`mtime`). Cada elemento de `times` especifica un instante como el número de segundos y nanosegundos desde la época (Epoch), 1970-01-01 00:00:00 +0000 (UTC). Esta información se transmite en una estructura `timespec(3)`.

Las marcas temporales actualizadas del archivo se establecen al mayor valor admitido por el sistema de archivos que no sea mayor que el instante especificado.

Si el campo `tv_nsec` de una de las estructuras `timespec` tiene el valor especial `UTIME_NOW`, la marca temporal correspondiente del archivo se establece al instante actual. Si el campo `tv_nsec` de una de las estructuras `timespec` tiene el valor especial `UTIME_OMIT`, la marca temporal correspondiente del archivo se deja sin cambios. En ambos casos se ignora el valor del campo `tv_sec` correspondiente.

Si `times` es `NULL`, ambas marcas temporales se establecen al instante actual.

El instante de cambio de estado (`ctime`) se establecerá al instante actual, incluso si las otras marcas temporales no cambian realmente.

### Requisitos de permisos

Para establecer ambas marcas temporales del archivo al instante actual (es decir, `times` es `NULL` o ambos campos `tv_nsec` especifican `UTIME_NOW`), debe cumplirse una de estas condiciones:

1. El llamante debe tener acceso de escritura al archivo;
2. el identificador de usuario efectivo del llamante debe coincidir con el propietario del archivo; o
3. el llamante debe tener los privilegios adecuados.

Para realizar cualquier cambio distinto de establecer ambas marcas temporales al instante actual (es decir, `times` no es `NULL`, ninguno de los campos `tv_nsec` es `UTIME_NOW` y ninguno de los campos `tv_nsec` es `UTIME_OMIT`), debe cumplirse la condición 2 o la 3 anteriores.

Si ambos campos `tv_nsec` se especifican como `UTIME_OMIT`, no se realizan comprobaciones de propiedad o permisos del archivo y las marcas temporales del archivo no se modifican, pero aún pueden detectarse otras condiciones de error.

### Particularidades de `utimensat()`

Si `path` es una ruta relativa, por omisión se interpreta con relación al directorio al que hace referencia el descriptor de archivo abierto `dirfd` (en lugar de interpretarse con relación al directorio de trabajo actual del proceso llamante, como hace `utimes(2)` para un nombre de ruta relativo). Véase `openat(2)` para una explicación de por qué puede resultar útil.

Si `path` es una ruta relativa y `dirfd` tiene el valor especial `AT_FDCWD`, `path` se interpreta con relación al directorio de trabajo actual del proceso llamante (como en `utimes(2)`).

Si `path` es una ruta absoluta, se ignora `dirfd`.

El argumento `flags` es una máscara de bits formada combinando mediante OR bit a bit cero o más de los siguientes valores definidos en `<fcntl.h>`:

`AT_EMPTY_PATH` (desde Linux 5.8)

: Si `path` es una cadena vacía, opera sobre el archivo al que hace referencia `dirfd` (que puede haberse obtenido mediante el indicador `O_PATH` de `open(2)`). En este caso, `dirfd` puede hacer referencia a cualquier tipo de archivo, no solo a un directorio. Si `dirfd` es `AT_FDCWD`, la llamada opera sobre el directorio de trabajo actual. Este indicador es específico de Linux; defínase `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_NOFOLLOW`

: Si `path` especifica un enlace simbólico, actualiza las marcas temporales del enlace en vez de las del archivo al que hace referencia.

## Valor de retorno

En caso de éxito, `utimensat()` y `futimens()` devuelven 0. En caso de error, devuelven -1 y establecen `errno` para indicar el error.

## Errores

`EACCES`

: `times` es `NULL` o ambos valores `tv_nsec` son `UTIME_NOW`, y el identificador de usuario efectivo del llamante no coincide con el propietario del archivo, el llamante carece de acceso de escritura al archivo y el llamante no tiene privilegios (en Linux, no posee ninguna de las capacidades `CAP_FOWNER` o `CAP_DAC_OVERRIDE`).

`EBADF`

: (`futimens()`) `fd` no es un descriptor de archivo válido.

`EBADF`

: (`utimensat()`) `path` es una ruta relativa, pero `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido.

`EFAULT`

: `times` apuntaba a una dirección no válida; o bien `dirfd` era `AT_FDCWD` y `path` es `NULL` o una dirección no válida.

`EINVAL`

: Valor no válido en `flags`.

`EINVAL`

: Valor no válido en uno de los campos `tv_nsec` (valor fuera del intervalo [0, 999 999 999] y distinto de `UTIME_NOW` y `UTIME_OMIT`); o un valor no válido en uno de los campos `tv_sec`.

`EINVAL`

: `path` es `NULL`, `dirfd` no es `AT_FDCWD` y `flags` contiene `AT_SYMLINK_NOFOLLOW`.

`ELOOP`

: (`utimensat()`) Se encontraron demasiados enlaces simbólicos al resolver `path`.

`ENAMETOOLONG`

: (`utimensat()`) `path` es demasiado largo.

`ENOENT`

: (`utimensat()`) Un componente de `path` no hace referencia a un directorio o archivo existente, o `path` es una cadena vacía.

`ENOTDIR`

: (`utimensat()`) `path` es una ruta relativa, pero `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo que haga referencia a un directorio; o bien uno de los componentes del prefijo de `path` no es un directorio.

`EPERM`

: El llamante intentó cambiar una o ambas marcas temporales a un valor distinto del instante actual, o cambiar una de las marcas temporales al instante actual dejando la otra sin cambios (es decir, `times` no es `NULL`, ninguno de los campos `tv_nsec` es `UTIME_NOW` y ninguno de los campos `tv_nsec` es `UTIME_OMIT`), y se cumple una de estas condiciones:

  - el identificador de usuario efectivo del llamante no coincide con el propietario del archivo y el llamante no tiene privilegios (en Linux, no posee la capacidad `CAP_FOWNER`); o
  - el archivo está marcado como de solo adición (append-only) o inmutable (véase `chattr(1)`).

`EROFS`

: El archivo está en un sistema de archivos de solo lectura.

`ESRCH`

: (`utimensat()`) Se deniega el permiso de búsqueda en uno de los componentes del prefijo de `path`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

| Interfaz | Atributo | Valor |
|---|---|---|
| `utimensat()`, `futimens()` | Seguridad en presencia de hilos | MT-Safe |

## Versiones

### Diferencias de ABI entre la biblioteca C y el núcleo

En Linux, `futimens()` es una función de biblioteca implementada sobre la llamada al sistema `utimensat()`. Para permitirlo, la llamada al sistema `utimensat()` de Linux implementa una característica no estándar: si `path` es `NULL`, la llamada modifica las marcas temporales del archivo al que hace referencia el descriptor de archivo `dirfd` (que puede hacer referencia a cualquier tipo de archivo). Mediante esta característica, la llamada `futimens(fd, times)` se implementa como:

```
utimensat(fd, NULL, times, 0);
```

Obsérvese, sin embargo, que el envoltorio de glibc de `utimensat()` **no permite** pasar `NULL` como valor de `path`: en ese caso, la función envoltorio devuelve el error `EINVAL`.

## Estándares

POSIX.1-2024.

## Historia

`utimensat()`

: Linux 2.6.22, glibc 2.6. POSIX.1-2008.

`futimens()`

: glibc 2.6. POSIX.1-2008.

## Notas

`utimensat()` deja obsoleta `futimesat(2)`.

En Linux no pueden cambiarse las marcas temporales de un archivo marcado como inmutable, y el único cambio permitido para los archivos marcados como de solo adición es establecer las marcas temporales al instante actual. (Esto es coherente con el comportamiento histórico de `utime(2)` y `utimes(2)` en Linux).

Si ambos campos `tv_nsec` se especifican como `UTIME_OMIT`, la implementación de Linux de `utimensat()` tiene éxito incluso si el archivo al que hacen referencia `dirfd` y `path` no existe.

## Fallos

Varios errores afectan a `utimensat()` y `futimens()` antes de Linux 2.6.26. Estos errores constituyen incumplimientos del borrador de especificación POSIX.1 o incoherencias con el comportamiento histórico de Linux.

- POSIX.1 especifica que si uno de los campos `tv_nsec` tiene el valor `UTIME_NOW` o `UTIME_OMIT`, debe ignorarse el valor del campo `tv_sec` correspondiente. En cambio, se exige que el valor del campo `tv_sec` sea 0 (de lo contrario se produce el error `EINVAL`).
- Diversos errores hacen que, a efectos de la comprobación de permisos, el caso en que ambos campos `tv_nsec` se establecen a `UTIME_NOW` no siempre reciba el mismo tratamiento que especificar `times` como `NULL`, y que el caso en que un valor `tv_nsec` es `UTIME_NOW` y el otro es `UTIME_OMIT` no reciba el mismo tratamiento que especificar `times` como un puntero a un array de estructuras que contienen valores temporales arbitrarios. Como consecuencia, en algunos casos: a) un proceso que no debería tener permiso para realizar las actualizaciones puede actualizar las marcas temporales del archivo; b) un proceso que debería tener permiso para realizar las actualizaciones no puede actualizar las marcas temporales del archivo; y c) se devuelve un valor de `errno` incorrecto en caso de error.
- POSIX.1 establece que un proceso que tiene *acceso de escritura al archivo* puede realizar una llamada con `times` igual a `NULL`, o con `times` apuntando a un array de estructuras cuyos dos campos `tv_nsec` son `UTIME_NOW`, para actualizar ambas marcas temporales al instante actual. Sin embargo, `futimens()` comprueba en su lugar si *el modo de acceso del descriptor de archivo permite la escritura*.

## Véase también

`chattr(1)`, `touch(1)`, `futimesat(2)`, `openat(2)`, `stat(2)`, `utimes(2)`, `futimes(3)`, `timespec(3)`, `inode(7)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
