# chroot(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/chroot.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/chroot.2`; SHA-256 `7b38d62faef0f58dd75b2dda14164c646f794c57106bf34b0d3d4b082d1bb4c2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`chroot` - cambio de directorio raíz

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int chroot(const char *path);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`chroot()`:

```


    Since glibc 2.2.2:

        _XOPEN_SOURCE && ! (_POSIX_C_SOURCE >= 200112L)

            || /* Since glibc 2.20: */ _DEFAULT_SOURCE

            || /* glibc <= 2.19: */ _BSD_SOURCE

    Before glibc 2.2.2:

        none
```

## Descripción

`chroot()` cambia el directorio raíz del proceso invocante a lo especificado en `path`. Este directorio se utilizará para los nombres de ruta que comienzan con `/`. Todos los procesos hijo del invocante heredan el directorio raíz.

Sólo un proceso privilegiado (Linux: uno con la capacidad `CAP_SYS_CHROOT` en su espacio de nombres de usuario) puede llamar a `chroot()`.

Esta llamada modifica un elemento del proceso de resolución de nombres de ruta y no hace nada más. En particular, no está destinada a ningún propósito de seguridad, ni a aislar completamente un proceso ni a restringir las llamadas al sistema de archivos. En el pasado, los demonios usaban `chroot()` para restringirse antes de pasar rutas proporcionadas por usuarios no fiables a llamadas al sistema como `open(2)`. Sin embargo, si se mueve un directorio fuera del árbol chroot, un atacante puede aprovecharlo para salir también de él. El original describe como ejemplo cambiar al directorio que va a moverse mediante `chdir(2)`, esperar a que se mueva al exterior y abrir una ruta relativa como `../../../etc/passwd`.

Una variación ligeramente más difícil también funciona en algunas circunstancias si `chdir(2)` no está permitido. Si un daemon permite que se especifique un «directorio chroot», eso significa generalmente que si desea evitar que los usuarios remotos accedan a archivos fuera del directorio chroot, debe asegurarse de que las carpetas nunca se mueven fuera de él.

Esta llamada no cambia el directorio de trabajo actual, de modo que después de la llamada '`.`' pueda estar fuera del árbol arraigado en '`/`'. En particular, el superusuario puede escapar de un «entorno chroot» haciendo:

```
mkdir foo;
chroot foo;
cd ..;
```

Esta llamada no cierra los descriptores de archivos abiertos, y tales descriptores de archivos pueden permitir el acceso a archivos fuera del árbol de chroot.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Dependiendo del sistema de archivos, se pueden devolver otros errores. A continuación se enumeran los errores más generales:

`EACCES`

: El permiso de búsqueda se niega en un componente del prefijo del camino. (Ver también `path_resolution(7)`.)

`EFAULT`

: `path` apunta fuera del espacio de direcciones accesible del proceso.

`EIO`

: Se produjo un error de I/O.

`ELOOP`

: Se encontraron demasiados enlaces simbólicos para resolver `path`.

`ENAMETOOLONG`

: `path` es demasiado largo.

`ENOENT`

: El archivo no existe.

`ENOMEM`

: No había suficiente memoria del kernel disponible.

`ENOTDIR`

: Un componente de `path` no es un directorio.

`EPERM`

: El que llama tiene un privilegio insuficiente.

## Estándares

Ninguno.

## Historia

SVr4, 4.4BSD, SUSv1 (marcado TO BE `WITHDRAWN`), SUSv2 (marcado `LEGACY`). Esta función no es parte de `POSIX.1`-2001.

## Notas

Un proceso hijo creado mediante `fork(2)` hereda el directorio raíz de su padre. `execve(2)` no modifica ese directorio.

El enlace simbólico mágico, `/proc/<pid>/root`, se puede utilizar para descubrir el directorio raíz de un proceso; véase `proc(5)` para más detalles.

FreeBSD tiene una llamada más fuerte al sistema `jail()`.

## Véase también

`chroot(1)`, `chdir(2)`, `pivot_root(2)`, `path_resolution(7)`, `switch_root(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
