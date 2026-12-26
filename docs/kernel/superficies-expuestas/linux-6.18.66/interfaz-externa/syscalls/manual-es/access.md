# access(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/access.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-045.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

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

Macros de prueba de características que exige glibc para `faccessat()` (véase `feature_test_macros(7)`).

```


    Since glibc 2.10:

        _POSIX_C_SOURCE >= 200809L

    Before glibc 2.10:

        _ATFILE_SOURCE
```

## Descripción

`access()` comprueba si el proceso que realiza la llamada puede acceder al archivo indicado por `path`. Si `path` es un enlace simbólico, se sigue el enlace.

`mode` indica qué se debe comprobar. Puede valer `F_OK` o ser una máscara formada mediante el OR bit a bit de uno o varios de los valores `R_OK`, `W_OK` y `X_OK`. `F_OK` comprueba si el archivo existe. `R_OK`, `W_OK` y `X_OK` comprueban si existe y concede permiso de lectura, escritura y ejecución, respectivamente.

La comprobación utiliza el UID y el GID **reales** del proceso que llama. Cuando se intenta efectuar una operación sobre el archivo, por ejemplo con `open(2)`, se emplean los identificadores efectivos. De forma análoga, para el usuario root, `access()` utiliza el conjunto de capacidades permitidas en vez del de capacidades efectivas. Para los demás usuarios emplea un conjunto vacío de capacidades.

Así, los programas con el bit `set-user-ID` activado y los programas dotados de capacidades pueden determinar fácilmente qué permisos tiene el usuario que los invocó. En vez de preguntar «¿puedo leer, escribir o ejecutar este archivo?», `access()` responde a «si soy un ejecutable `setuid`, ¿puede **el usuario que me invocó** leer, escribir o ejecutar este archivo?». Esto permite a los programas con `set-user-ID` impedir que un usuario malintencionado los induzca a leer archivos a los que ese usuario no debería tener acceso.

Si el proceso que llama es privilegiado (su UID real es cero), la comprobación `X_OK` para un archivo ordinario tiene éxito si está habilitado al menos uno de los bits de ejecución correspondientes al propietario, al grupo o a los demás usuarios.

### `faccessat()`

`faccessat()` funciona igual que `access()`, con las diferencias que se describen a continuación.

Si `path` es una ruta relativa, se interpreta a partir del directorio al que apunta el descriptor de archivo `dirfd`. Para las rutas relativas, `access()` toma como referencia el directorio de trabajo actual del proceso que llama.

Si `path` es relativa y `dirfd` tiene el valor especial `AT_FDCWD`, se toma como referencia el directorio de trabajo actual del proceso que llama, igual que con `access()`.

Si `path` es absoluta, se ignora `dirfd`.

`flags` se forma combinando mediante OR bit a bit cero o más de los siguientes valores.

`AT_EACCESS`

: Comprueba el acceso con los identificadores efectivos de usuario y grupo. Por omisión, `faccessat()` usa los identificadores reales, como `access()`.

`AT_EMPTY_PATH` (desde Linux 5.8)

: Si `path` es una cadena vacía, opera sobre el archivo al que apunta `dirfd`. El descriptor puede haberse obtenido con el indicador `O_PATH` de `open(2)`. En este caso, `dirfd` puede referirse a cualquier tipo de archivo, incluidos los directorios. Si `dirfd` vale `AT_FDCWD`, la llamada opera sobre el directorio de trabajo actual. Este indicador es específico de Linux. Para obtener su definición hay que definir `_GNU_SOURCE`.

`AT_SYMLINK_NOFOLLOW`

: Si `path` es un enlace simbólico, no lo sigue. Devuelve información sobre el propio enlace.

En `openat(2)` se explica por qué se necesita `faccessat()`.

### `faccessat2()`

La descripción anterior de `faccessat()` corresponde a POSIX.1 y a la implementación de glibc. Sin embargo, glibc recurría a una emulación imperfecta (véase **Fallos**) para suplir la ausencia del argumento `flags` en la llamada al sistema `faccessat()` de Linux. Linux 5.8 incorporó la llamada al sistema `faccessat2()`, que admite `flags` y permite implementar correctamente la función envoltorio `faccessat()`.

## Valor de retorno

Se devuelve cero si se conceden todos los permisos solicitados o si `mode` vale `F_OK` y el archivo existe. Si se deniega un permiso solicitado por al menos un bit de `mode`, si `mode` vale `F_OK` y el archivo no existe o si se produce cualquier otro error, se devuelve `-1` y se asigna a `errno` el valor que indica la causa.

## Errores

`EACCES`

: Se denegaría el acceso solicitado al archivo o se deniega el permiso de búsqueda en alguno de los directorios del prefijo de `path`. Véase también `path_resolution(7)`.

`EBADF`

: En `faccessat()`, `path` es relativa y `dirfd` no es ni `AT_FDCWD` ni un descriptor de archivo válido.

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible para el proceso.

`EINVAL`

: Se especificó incorrectamente `mode`.

`EINVAL`

: En `faccessat()`, se especificó un indicador no válido en `flags`.

`EIO`

: Se produjo un error de entrada/salida.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos al resolver `path`.

`ENAMETOOLONG`

: La ruta `path` es demasiado larga.

`ENOENT`

: Algún componente de `path` no existe o es un enlace simbólico cuyo destino no existe.

`ENOMEM`

: No había suficiente memoria en el núcleo.

`ENOTDIR`

: Un componente de `path` utilizado como directorio no es un directorio.

`ENOTDIR`

: En `faccessat()`, `path` es relativa y `dirfd` es un descriptor que apunta a un archivo que no es un directorio.

`EPERM`

: Se solicitó permiso de escritura sobre un archivo con el indicador de inmutabilidad activado. Véase también `FS_IOC_SETFLAGS(2const)`.

`EROFS`

: Se solicitó permiso de escritura sobre un archivo de un sistema de archivos de solo lectura.

`ETXTBSY`

: Se solicitó acceso de escritura a un ejecutable que se está ejecutando.

## Versiones

Si el proceso que llama tiene los privilegios adecuados (es el superusuario), POSIX.1-2001 permite que la implementación indique que la comprobación `X_OK` ha tenido éxito incluso si ninguno de los bits de permiso de ejecución del archivo está activado. Linux no lo hace.

### Diferencias entre la biblioteca de C y el núcleo

La llamada al sistema `faccessat()` solo acepta los tres primeros argumentos. La función envoltorio `faccessat()` de glibc implementa los indicadores `AT_EACCESS` y `AT_SYMLINK_NOFOLLOW`. Si se especifica cualquiera de ellos, la función emplea `fstatat(2)` para determinar los permisos de acceso. Véase **Fallos**.

### Notas sobre glibc

En núcleos antiguos que carecen de `faccessat()`, si no se especifica ninguno de los indicadores `AT_EACCESS` y `AT_SYMLINK_NOFOLLOW`, la función envoltorio de glibc recurre a `access()`. Si `path` es relativa, glibc construye una ruta a partir del enlace simbólico de `/proc/self/fd` que corresponde al argumento `dirfd`.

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

**Advertencia.** Usar estas llamadas para comprobar, por ejemplo, si un usuario está autorizado a abrir un archivo antes de abrirlo con `open(2)` crea un problema de seguridad. El usuario podría manipular el archivo en el breve intervalo entre la comprobación y la apertura. **Por este motivo se debe evitar el uso de esta llamada al sistema.** En el ejemplo descrito, sería más seguro cambiar temporalmente el identificador de usuario efectivo del proceso por el real y llamar entonces a `open(2)`.

`access()` siempre sigue los enlaces simbólicos. Para comprobar los permisos del propio enlace simbólico, utilice `faccessat()` con `AT_SYMLINK_NOFOLLOW`.

Estas llamadas devuelven un error si se deniega cualquiera de los tipos de acceso indicados en `mode`, aunque se permitan otros de los solicitados.

Para acceder a un archivo se necesita permiso de búsqueda (ejecución) en cada directorio del prefijo de `path`. Si alguno es inaccesible, `access()` falla con independencia de los permisos del propio archivo.

Solo se comprueban los bits de acceso. No se examinan el tipo ni el contenido del archivo. Por eso, que un directorio admita escritura probablemente significa que se pueden crear archivos en él, no que se pueda escribir en él como en un archivo. Asimismo, un archivo de DOS puede figurar como ejecutable y aun así fallará la llamada a `execve(2)`.

Estas llamadas pueden funcionar incorrectamente en sistemas de archivos NFSv2 con traducción de UID activada. El servidor traduce los UID sin que el cliente, que comprueba los permisos, vea esa traducción. En NFS versión 3 y posteriores, la comprobación se realiza en el servidor. Pueden darse problemas similares en montajes FUSE.

## Fallos

Como la llamada al sistema `faccessat()` del núcleo Linux carece del argumento `flags`, en glibc 2.32 y anteriores la función envoltorio `faccessat()` emula la funcionalidad necesaria combinando esa llamada con `fstatat(2)`. Esta emulación omite las listas de control de acceso (ACL). Desde glibc 2.33, la función evita este fallo mediante la llamada al sistema `faccessat2()` cuando el núcleo la proporciona.

En Linux 2.4 y anteriores, las comprobaciones `X_OK` para el superusuario presentan una peculiaridad. Si un archivo que no es un directorio tiene desactivados todos los permisos de ejecución, `access()` solo devuelve `-1` cuando `mode` vale exclusivamente `X_OK`. Si `mode` incluye también `R_OK` o `W_OK`, `access()` devuelve 0 para esos archivos. Las primeras versiones de Linux 2.6, hasta la 2.6.3 inclusive, se comportaban igual que Linux 2.4.

Antes de Linux 2.6.20, estas llamadas ignoraban el efecto del indicador `MS_NOEXEC` si se había usado al montar con `mount(2)` el sistema de archivos subyacente. Desde Linux 2.6.20 se respeta `MS_NOEXEC`.

## Véase también

`chmod(2)`, `chown(2)`, `open(2)`, `setgid(2)`, `setuid(2)`, `stat(2)`, `euidaccess(3)`, `credentials(7)`, `path_resolution(7)`, `symlink(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
