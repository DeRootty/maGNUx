# memfd_secret(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/memfd_secret.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, David Herrmann <dh.herrmann@gmail.com>; Copyright 2021, International Business Machines Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/memfd_secret.2`; SHA-256 `cdb9837baf590618a64288b6975ea21301739d00d4c39a599fa93c0d1526d9fb`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`memfd_secret` - crear un archivo anónimo `RAM` basado en acceso a las regiones secretas de memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_memfd_secret, unsigned int flags);
```

`Note`: glibc no proporciona envoltura para `memfd_secret()`, necesitando el uso de `syscall(2)`.

## Descripción

`memfd_secret()` crea un anónimo `RAM`-basado archivo y devuelve un descriptor de archivos que se refiere a él. El archivo proporciona una manera de crear y acceder a las regiones de memoria con mayor protección de lo habitual `RAM`- archivos basados y mapas de memoria anónimos. Una vez que todas las referencias abiertas al archivo están cerradas, se libera automáticamente. El tamaño inicial del archivo se establece en 0. Después de la llamada, el tamaño del archivo debe establecerse utilizando `ftruncate(2)`.

Las áreas de memoria que respaldan el archivo creado con `memfd_secret(2)` son visibles solamente a los procesos que tienen acceso al descriptor de archivos. La región de memoria se elimina de las tablas de página del kernel y sólo las tablas de página de los procesos que sostienen el mapa descriptor de archivos la memoria física correspondiente. (Así, las páginas de la región no pueden ser accedidas por el propio núcleo, de modo que, por ejemplo, los punteros de la región no pueden ser pasados a las llamadas al sistema).

Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para controlar el comportamiento de `memfd_secret()`:

`FD_CLOEXEC`

: Establecer el indicador de cerca en el nuevo descriptor de archivos, lo que hace que la región sea eliminada del proceso en `execve(2)`. Ver la descripción de el indicador `O_CLOEXEC` en `open(2)`

Como su valor de retorno, `memfd_secret()` devuelve un nuevo descriptor de archivos que se refiere a un archivo anónimo. Este descriptor de archivo se abre tanto para lectura como para escritura (`O_RDWR`) y `O_LARGEFILE` se establece para el descriptor de archivos.

Con respecto a `fork(2)` y `execve(2)`, la semántica habitual solicita el descriptor de fichero creado por `memfd_secret()`. Una copia del descriptor de fichero es hereditaria por el niño producido por `fork(2)` y se refiere al mismo fichero. El descriptor de fichero se conserva a través de `execve(2)`, a menos que se haya fijado el indicador de close-on-exec.

La región de memoria está bloqueada en la memoria de la misma manera que con `mlock(2)`, de modo que nunca se escribirá en swap, y la hibernación se inhibe durante el tiempo que existan las descripciones `memfd_secret()`. Sin embargo, la implementación de `memfd_secret()` no intentará poblar toda la gama durante la llamada `mmap(2)` que adjunta la región al espacio de dirección del proceso; en lugar, las páginas sólo se asignan en realidad. La cantidad de memoria permitida para los mapas de memoria del descriptor del archivo obedece las mismas reglas que `mlock(2)` y no puede exceder `RLIMIT_MEMLOCK`.

## Valor de retorno

En caso de éxito, `memfd_secret()` devuelve un nuevo descriptor de archivos. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: `flags` incluye bits desconocidos.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENOMEM`

: No había suficiente memoria para crear un nuevo archivo anónimo.

`ENOSYS`

: `memfd_secret()` no se implementa en esta arquitectura, o no se ha habilitado en la línea de comandos del kernel con `secretmem_enable`=1.

## Estándares

Linux.

## Historia

Linux 5.14.

Antes de Linux 6.5, `memfd_secret()` fue deshabilitado por defecto y sólo disponible si el administrador del sistema lo encendió usando el parámetro del kernel "secretmem.enable=y".

## Notas

La llamada al sistema `memfd_secret()` está diseñada para permitir un proceso de espacio-usuario para crear una gama de memoria que sea inaccesible para cualquier otro - incluido el kernel. No hay ninguna garantía 100% de que el kernel no pueda acceder a los rangos de memoria respaldados por `memfd_secret()` en cualquier circunstancia, pero sin embargo, es mucho más difícil exfiltar datos de estas regiones.

`memfd_secret()` proporciona las siguientes protecciones:

•

: Protección mejorada (en conjunto con todos los otros sistemas de prevención de ataques en canal) contra ataques `ROP`. La ausencia de cualquier primitivo en canal para acceder a la memoria respaldada por `memfd_secret()` significa que un-gadget `ROP` ataque no puede funcionar para realizar la exfiltración de datos. El atacante necesita encontrar suficientes `ROP` gadgets para reconstruir las entradas de la página faltantes, que aumenta significativamente la dificultad de la en su lugar.

•

: Prevenir exposiciones de memoria multiproceso de usuario-espacio. Una vez que se asigna una región para una asignación de memoria `memfd_secret()`, el usuario no puede pasar accidentalmente al núcleo para ser transmitido en algún lugar. Las páginas de memoria en esta región no pueden ser accedidas a través del mapa directo y se desagüen en `get_user_pages`.

•

: Difícile contra los defectos del núcleo explotados. Para acceder a las áreas de memoria respaldadas por `memfd_secret()`, un ataque lado del núcleo tendría que caminar las tablas de página y crear nuevas, o desove un nuevo proceso privilegiado de usuario-espacio para realizar secretos de exfiltración usando `ptrace(2)`.

Para evitar posibles fugas de datos de las regiones de memoria respaldadas por `memfd_secret()` de una imagen de hibernación, se evita la hibernación cuando hay usuarios activos `memfd_secret()`.

## Véase también

`fcntl(2)`, `ftruncate(2)`, `mlock(2)`, `memfd_create(2)`, `mmap(2)`, `setrlimit(2)`
