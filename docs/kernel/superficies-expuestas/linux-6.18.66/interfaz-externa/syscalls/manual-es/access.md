# access(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/access.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 1993, Ian Jackson <iwj10@cus.cam.ac.uk>; Copyright 2004-2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/access.2`; SHA-256 `4595940e5099710ba678c8bc3444e199c06ccf70b439e748af032d5be277dd79`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 4.

## Nombre

`access, faccessat, faccessat2` - consultar permisos del usuario para un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int access(const char *path, int mode);
```

```
#include <fcntl.h>            /* Definition of AT_* constants */
#include <unistd.h>
```

```
int faccessat(int dirfd, const char *path, int mode, int flags);

                /* But see C library/kernel differences, below */
```

```
#include <fcntl.h>            /* Definition of AT_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_faccessat2,
            int dirfd, const char *path, int mode, int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`faccessat()`:

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`access()` comprueba si el proceso invocante puede acceder al archivo `path`. Si `path` es un enlace simbólico, se desentiende.

El `mode` especifica el cheque(s) de accesibilidad a realizar, y es el valor `F_OK`, o una máscara que consiste en el bitwise OR de uno o más de `R_OK`, `W_OK`, y `X_OK`. `F_OK` pruebas para la existencia del archivo. `R_OK`, `W_OK`, y `X_OK` probar si el archivo existe y otorga permisos de lectura, escritura y ejecución respectivamente.

El cheque se realiza utilizando `real` `UID` y `GID` del proceso invocante, en lugar de los IDs efectivos como se hace cuando se intenta realmente una operación (por ejemplo, `open(2)`) en el archivo. De manera similar, para el usuario raíz, el cheque utiliza el conjunto de capacidades permitidas en lugar de el conjunto de capacidades efectivas; y para los usuarios no root, el cheque utiliza un conjunto vacío de capacidades.

Esto permite que los programas de usuario-ID y los programas dotados de capacidad determinen fácilmente la autoridad del usuario invocando. En otras palabras, `access()` no contesta a la pregunta "¿Puedo leer/escribir/ejecutar este archivo?", responde a una pregunta ligeramente diferente: "(asumiendo que soy un binario setuido) puede el usuario que me invocó leer/escribir/executar este archivo?", que da la posibilidad de configuración para leer.

Si el proceso invocante es privilegiado (es decir, su verdadero `UID` es cero), entonces un cheque `X_OK` es exitoso para un archivo regular si el permiso de ejecución está habilitado para cualquiera del propietario, grupo u otro del archivo.

### `faccessat()`

`faccessat()` funciona exactamente de la misma manera que `access()`, excepto por las diferencias descritas aquí.

Si `path` es relativa, entonces se interpreta en relación al directorio a que se refiere el descriptor de fichero `dirfd` (en vez de relativo al directorio de trabajo actual del proceso de convocatoria, como lo hace `access()` para un nombre de ruta relativo).

Si `path` es relativa y `dirfd` es el valor especial `AT_FDCWD`, entonces `path` se interpreta en relación con el directorio de trabajo actual del proceso invocante (como `access()`).

Si `path` es absoluta, entonces `dirfd` es ignorado.

`flags` se construye mediante ORing juntos cero o más de los siguientes valores:

`AT_EACCESS`

: Realizar cheques de acceso utilizando los IDs de usuario y grupo eficaces. Por defecto, `faccessat()` utiliza los IDs reales (como `access()`).

`AT_EMPTY_PATH` (desde Linux 5.8)

: Si `path` es una cadena vacía, opera en el archivo a que se refiere `dirfd` (que puede haber sido obtenido utilizando el indicador `open(2)` `O_PATH`). En este caso, `dirfd` puede referirse a cualquier tipo de archivo, no sólo un directorio. Si `dirfd` es `AT_FDCWD`, la llamada funciona en el directorio de trabajo actual. Esta indicador es Linux-specific; define `_GNU_SOURCE` para obtener su definición.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo desreferencie: en lugar de devolver información sobre el enlace en sí.

Vea `openat(2)` para una explicación de la necesidad de `faccessat()`.

### `faccessat2()`

La descripción de `faccessat()` dado anteriormente corresponde a `POSIX.1` y la aplicación proporcionada por el glibc. Sin embargo, la aplicación del glibc fue una emulación imperfecta (véase el párrafo 7) `BUGS`) que se repasó sobre el hecho de que el Linux crudo `faccessat()` sistema llamada no tiene `flags` argumentación. Para permitir una implementación adecuada, Linux 5.8 añadidos `faccessat2()` llamada al sistema, que apoya `flags` argumentación y permite una correcta implementación de la `faccessat()` Función de envoltura.

## Valor de retorno

En el éxito (todos los permisos solicitados concedidos, o `mode` es `F_OK` y el archivo existe), se devuelve cero. En el error (al menos un poco en `mode` se pide un permiso que se niega, o `mode` es `F_OK` y el archivo no existe, o se produce algún otro error), -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El acceso solicitado se negaría al archivo, o se denegaría el permiso de búsqueda para uno de los directorios en el camino prefijo de `path`. (Ver también `path_resolution(7)`.)

`EBADF`

: (`faccessat()`) `path` es relativa pero `dirfd` no es `AT_FDCWD` (`faccessat()`) ni un descriptor de fichero válido.

`EFAULT`

: `path` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: `mode` fue especificado incorrectamente.

`EINVAL`

: (`faccessat()`) Bandera inválida especificada en `flags`.

`EIO`

: Se produjo un error de I/O.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: Un componente de `path` no existe o es un enlace simbólico colgando.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`ENOTDIR`

: Un componente utilizado como directorio en `path` no es, de hecho, un directorio.

`ENOTDIR`

: (`faccessat()`) `path` es relativa y `dirfd` es un descriptor de archivos que se refiere a un archivo distinto de un directorio.

`EPERM`

: Se pidió permiso de escritura a un archivo que tiene el conjunto de indicador inmutable. Vea también `FS_IOC_SETFLAGS(2const)`.

`EROFS`

: Se pidió permiso de escritura para un archivo en un sistema de archivos sólo lectura.

`ETXTBSY`

: Se solicitó acceso por escrito a un ejecutable que se está ejecutando.

## Versiones

Si el proceso de convocatoria tiene privilegios apropiados (es decir, es superusuario), `POSIX.1`-2001 permite una implementación para indicar el éxito de un cheque `X_OK` incluso si no se establecen ninguno de los bits de permiso de archivo de ejecución. Linux no hace esto.

### Diferencias de biblioteca/canal C

La llamada al sistema `faccessat()` cruda sólo toma los tres primeros argumentos. Las indicadores `AT_EACCESS` y `AT_SYMLINK_NOFOLLOW` se implementan efectivamente dentro de la función de envoltura glibc para `faccessat()`. Si se especifican cualquiera de estas indicadores, entonces la función de envoltura emplea `fstatat(2)` para determinar permisos de acceso, pero véase `BUGS`.

### notas de glibc

En los núcleos más antiguos donde `faccessat()` no está disponible (y cuando no se especifican los indicadores `AT_EACCESS` y `AT_SYMLINK_NOFOLLOW`), la función de envoltura glibc se remonta al uso de `access()`. Cuando `path` es relativa, glibc construye un nombre de ruta basado en el enlace simbólico en `/proc/self/fd` que corresponde al argumento `dirfd`.

## Estándares

`access()`

`faccessat()`

: `POSIX.1`-2024.

`faccessat2()`

: Linux.

## Historia

`access()`

: 4.3BSD, SVr4, `POSIX.1`-1988.

`faccessat()`

: Linux 2.6.16, glibc 2.4, `POSIX.1`-2008.

`faccessat2()`

: Linux 5.8.

## Notas

`Warning`: Usando estas llamadas para comprobar si un usuario está autorizado, por ejemplo, para abrir un archivo antes de hacerlo realmente utilizando `open(2)` crea un agujero de seguridad, porque el usuario puede explotar el intervalo de tiempo corto entre comprobar y abrir el archivo para manipularlo. Por esta razón, se debe evitar el uso de esta llamada al sistema. (En el ejemplo que acaba de describir, una alternativa más segura sería cambiar temporalmente el ID de usuario eficaz del proceso al ID real y luego llamar `open(2)`.)

`access()` siempre dereferencias enlaces simbólicos. Si necesita comprobar los permisos en un enlace simbólico, utilice `faccessat()` con el indicador `AT_SYMLINK_NOFOLLOW`.

Estas llamadas devuelven un error si se niega alguno de los tipos de acceso en `mode`, incluso si se permiten algunos de los otros tipos de acceso en `mode`.

Un archivo es accesible sólo si los permisos en cada uno de los directorios en la ruta prefijo de `path` acceso de la búsqueda de la subvención (es decir, ejecutar). Si cualquier directorio es inaccesible, entonces la llamada `access()` falla, independientemente de los permisos en el archivo mismo.

Sólo se verifican bits de acceso, no el tipo de archivo o contenidos. Por lo tanto, si se encuentra un directorio que es writable, probablemente significa que los archivos pueden crearse en el directorio, y no que el directorio puede ser escrito como un archivo. De forma similar, un archivo `DOS` puede ser reportado como ejecutable, pero la llamada `execve(2)` todavía fallará.

Estas llamadas pueden no funcionar correctamente en los sistemas de archivos NFSv2 con `UID` habilitado, porque `UID` asignación se hace en el servidor y se oculta del cliente, que verifica permisos. (`NFS` versiones 3 y superior realizar el cheque en el servidor.) Problemas similares pueden ocurrir a `FUSE` monturas.

## Fallos

Porque el núcleo Linux `faccessat()` sistema llamada no apoya una `flags` argumentación, el glibc `faccessat()` función de envoltura proporcionada en glibc 2.32 y antes emula la funcionalidad requerida usando una combinación de la `faccessat()` sistema de llamadas y `fstatat(2)`Sin embargo, esta emulación no tiene en cuenta los LCA. 2.33, la función envolvente evita este fallo haciendo uso de la `faccessat2()` llamada al sistema donde está proporcionada por el núcleo subyacente.

En Linux 2.4 (y antes) hay algo extraño en el manejo de `X_OK` pruebas para superusuario. Si todas las categorías de permiso de ejecución están deshabilitadas para un archivo no directorio, entonces el único `access()` prueba que devuelve -1 cuando `mode` se especifica como `X_OK`; si `R_OK` o `W_OK` se especifica también en `mode`Entonces `access()` de retornos 0 para tales archivos. Linux 2.6 (hasta e incluyendo Linux 2.6.3) también se comportaba de la misma manera que Linux 2.4.

Antes de Linux 2.6.20, estas llamadas ignoraron el efecto de el indicador `MS_NOEXEC` si se utilizaba a `mount(2)` el sistema de archivos subyacente. Desde Linux 2.6.20, se honra el indicador `MS_NOEXEC`.

## Véase también

`chmod(2)`, `chown(2)`, `open(2)`, `setgid(2)`, `setuid(2)`, `stat(2)`, `euidaccess(3)`, `credentials(7)`, `path_resolution(7)`, `symlink(7)`
