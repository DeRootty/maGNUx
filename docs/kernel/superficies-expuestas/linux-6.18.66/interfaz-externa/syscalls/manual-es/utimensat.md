# utimensat(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/utimensat.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/utimensat.2`; SHA-256 `6ca7d2d93d702340e528cbc72f04d09df60192f36c794674bb591eb17ce181b0`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`utimensat, futimens` - cambiar tiempos de archivo con nanosegundo precisión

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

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

`utimensat()` y `futimens()` actualizan los tiempos de un archivo con precisión nanosegundo. Esto contrasta con el histórico `utime(2)` y `utimes(2)`, que permiten sólo la precisión de segundo y microsegundo, respectivamente, al establecer tiempos de archivo.

Con `utimensat()` el archivo se especifica a través del nombre de ruta dado en `path`. Con `futimens()` el archivo cuyos horarios deben ser actualizados se especifica a través de un descriptor de fichero abierto, `fd`.

Para ambas llamadas, los nuevos horarios de archivo se especifican en el array `times`: `times[0]` especifica el nuevo "último tiempo de acceso" (`atime`); `times[1]` especifica el nuevo "tiempo de modificación más reciente" (`mtime`). Cada uno de los elementos de `times` especifica un tiempo como el número de segundos y nanosegundos desde la época, 1970-01-01 00:00:00 +0000 (`UTC`). Esta información se transmite en un `timespec(3)` estructura.

Los tiempostamps de archivo actualizados se establecen al mayor valor soportado por el sistema de archivos que no es mayor que el tiempo especificado.

Si el campo `tv_nsec` de una de las estructuras `timespec` tiene el valor especial `UTIME_NOW`, entonces el timetamp de archivo correspondiente se establece en el momento actual. Si el campo `tv_nsec` de una de las estructuras `timespec` tiene el valor especial `UTIME_OMIT`, entonces el timetamp de archivo correspondiente se deja sin cambios. En ambos casos, se ignora el valor del campo correspondiente `tv_sec`.

Si `times` es `NULL`, entonces ambos horarios se fijan a la hora actual.

El tiempo de cambio de estado (ctime) se establecerá en el momento actual, incluso si los sellos de otro tiempo no cambian en realidad.

### Necesidades de permisos

Para configurar ambos tiempos de archivo a la hora actual (es decir, `times` es `NULL`, o ambos campos `tv_nsec` especifican `UTIME_NOW`), ya sea:

•

: el que llama debe tener acceso a la ficha;

•

: el ID de usuario eficaz del callador debe coincidir con el propietario del archivo; o

•

: el que llama debe tener privilegios apropiados.

Para hacer cualquier cambio que no sea la fijación de ambos sellos al momento actual (es decir, `times` no es `NULL`, y ninguno `tv_nsec` campo es `UTIME_NOW` y ninguno `tv_nsec` campo es `UTIME_OMIT`), ya sea condición 2 o 3 arriba debe aplicarse.

Si ambos campos `tv_nsec` se especifican como `UTIME_OMIT`, entonces no se realizan comprobaciones de propiedad de archivos o permisos, y los tiempos de archivo no se modifican, pero otras condiciones de error pueden ser detectadas.

### `utimensat()`specifics

Si `path` es relativa, entonces por defecto se interpreta en relación con el directorio a que se refiere el descriptor de fichero abierto, `dirfd` (en vez de relativo al directorio de trabajo actual del proceso invocante, como lo hace `utimes(2)` para un nombre de ruta relativo). Vea `openat(2)` para una explicación de por qué esto puede ser útil.

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `utimes(2)`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

El argumento `flags` es una máscara de bit creada por ORing juntos cero o más de los siguientes valores definidos en `<fcntl.h>`:

`AT_EMPTY_PATH` (desde Linux 5.8)

: Si `path` es una cadena vacía, opera en el archivo a que se refiere `dirfd` (que puede haber sido obtenido utilizando el indicador `open(2)` `O_PATH`). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio. Si `dirfd` es `AT_FDCWD`, la llamada funciona en el directorio de trabajo actual. Esta indicador es Linux-specific; define `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_NOFOLLOW`

: Si `path` especifica un enlace simbólico, entonces actualice los tiempos del enlace, en lugar del archivo al que se refiere.

## Valor de retorno

En caso de éxito, `utimensat()` y `futimens()` volver 0. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: `times` es `NULL`, o ambos valores `tv_nsec` son `UTIME_NOW`, y el ID de usuario eficaz del callador no coincide con el propietario del archivo, el callador no tiene acceso a la escritura del archivo, y el callador no es privilegiado (Linux: no tiene ni la `CAP_FOWNER` ni la capacidad `CAP_DAC_OVERRIDE`).

`EBADF`

: (`futimens()`) `fd` no es un descriptor de archivos válido.

`EBADF`

: (`utimensat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos válido.

`EFAULT`

: `times` señaló una dirección inválida; o, `dirfd` fue `AT_FDCWD`, y `path` es `NULL` o una dirección inválida.

`EINVAL`

: Valor inválido en `flags`.

`EINVAL`

: Valor inválido en uno de los campos `tv_nsec` (valor exterior [0, 999,999,999], y no `UTIME_NOW` o `UTIME_OMIT`); o valor inválido en uno de los campos `tv_sec`.

`EINVAL`

: `path` es `NULL`, `dirfd` no es `AT_FDCWD`, y `flags` contiene `AT_SYMLINK_NOFOLLOW`.

`ELOOP`

: (`utimensat()`) Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: (`utimensat()`) `path` es demasiado largo.

`ENOENT`

: (`utimensat()`) Un componente de `path` no se refiere a un directorio o archivo existente, o `path` es una cadena vacía.

`ENOTDIR`

: (`utimensat()`) `path` es relativa, pero `dirfd` no es `AT_FDCWD` ni un descriptor de archivos que se refiere a un directorio; o, uno de los componentes de prefijo de `path` no es un directorio.

`EPERM`

: El callador intentó cambiar uno o ambos sellos a un valor distinto del tiempo actual, o cambiar uno de los tiempos a la hora actual, dejando el otro timetamp sin cambios, (es decir, `times` no es `NULL`, ni `tv_nsec` campo es `UTIME_NOW`, y ni `tv_nsec` campo es `UTIME_OMIT`) y tampoco:

•

: el identificador de usuario efectivo del callador no coincide con el propietario del archivo, y el callador no es privilegiado (Linux: no tiene la capacidad `CAP_FOWNER`); o,

•

: el archivo está marcado sólo anexion o inmutable (ver `chattr(1)`).

`EROFS`

: El archivo está en un sistema de archivos sólo lectura.

`ESRCH`

: (`utimensat()`) Se niega el permiso de búsqueda para uno de los componentes de prefijo de `path`.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| utimensat (), futimens () | Seguridad de los panes | MT-Safe |

## Versiones

### C biblioteca/borrecimiento `ABI` diferencias

En Linux, `futimens()` es una función de biblioteca implementada en la parte superior de la llamada al sistema `utimensat()`. Para apoyar esto, la llamada al sistema Linux `utimensat()` implementa una función no estándar: si `path` es `NULL`, entonces la llamada modifica los tiempos del archivo referido por el descriptor de fichero `dirfd` (que puede referirse a cualquier tipo de archivo).

```
utimensat(fd, NULL, times, 0);
```

Nota, sin embargo, que el envoltorio glibc para `utimensat()` permite pasar `NULL` como valor para `path`: la función envolvente devuelve el error `EINVAL` en este caso.

## Estándares

`POSIX.1`-2024.

## Historia

`utimensat()`

: Linux 2.6.22, glibc 2.6. `POSIX.1`-2008.

`futimens()`

: glibc 2.6. `POSIX.1`-2008.

## Notas

`utimensat()` obsoletes `futimesat(2)`.

En Linux, los horarios no pueden cambiarse para un archivo marcado inmutable, y el único cambio permitido para los archivos marcados solo de apéndice es establecer los timetamps a la hora actual. (Esto es consistente con el comportamiento histórico de `utime(2)` y `utimes(2)` en Linux.)

Si ambos campos `tv_nsec` se especifican como `UTIME_OMIT`, la implementación de Linux de `utimensat()` tiene éxito incluso si el archivo referido por `dirfd` y `path` no existe.

## Fallos

Varios errores afligen `utimensat()` y `futimens()` antes de Linux 2.6.26. Estos errores no son conformes con la especificación de borrado `POSIX.1` o inconsistencias con el comportamiento histórico de Linux.

•

: `POSIX.1` especifica que si uno de los campos `tv_nsec` tiene el valor `UTIME_NOW` o `UTIME_OMIT`, entonces se debe ignorar el valor del campo correspondiente `tv_sec`. En lugar de ello, el valor del campo `tv_sec` es necesario para ser 0 (o el error `EINVAL` resultados).

•

: Varios errores significan que para los fines de la comprobación de permisos, el caso en el que ambos campos `tv_nsec`s se fijan a `UTIME_NOW` no siempre se trata igual que especificar `times` como `NULL`, y el caso en el que uno `tv_nsec` valor es `UTIME_NOW` y el otro es `UTIME_OMIT` no se trata lo mismo que especificar `times` como puntero para una serie de estructuras que contienen valores de tiempo arbitrarios. Como resultado, en algunos casos: a) los tiempos de archivo pueden ser actualizados por un proceso que no debería tener permiso para realizar actualizaciones; b) los tiempos de archivo no pueden ser actualizados por un proceso que debe tener permiso para realizar actualizaciones; y c) el valor incorrecto `errno` se devuelve en caso de error.

•

: `POSIX.1` dice que un proceso que tiene acceso a la escritura al archivo puede hacer una llamada con `times` como `NULL`, o con `times` apuntando a una serie de estructuras en las que ambos campos `tv_nsec` son `UTIME_NOW`, con el fin de actualizar ambos tiempos a la hora actual. Sin embargo, `futimens()` en lugar de comprobar si el modo de acceso del descriptor de archivos permite la escritura.

## Véase también

`chattr(1)`, `touch(1)`, `futimesat(2)`, `openat(2)`, `stat(2)`, `utimes(2)`, `futimes(3)`, `timespec(3)`, `inode(7)`, `path_resolution(7)`, `symlink(7)`
