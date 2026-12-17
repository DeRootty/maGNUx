# flock(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/flock.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/flock.2`; SHA-256 `0986eb4f457320d782871db56df7d86096699ac1a7e9903008e039f3ed6b4e41`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`flock` - aplicar o eliminar una bloqueo de asesoramiento en un archivo abierto

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/file.h>
```

```
int flock(int fd, int op);
```

## Descripción

Aplicar o eliminar una bloqueo de asesoramiento en el archivo abierto especificada por `fd`. El argumento `op` es uno de los siguientes:

`LOCK_SH`

: Coloca una bloqueo compartida. Más de un proceso puede mantener una bloqueo compartida para un archivo dado en un momento dado.

`LOCK_EX`

: Coloca una bloqueo exclusiva. Sólo un proceso puede mantener una bloqueo exclusiva para un archivo dado en un momento dado.

`LOCK_UN`

: Eliminar una bloqueo existente que mantiene este proceso.

Una llamada a `flock()` puede bloquearse si otro proceso tiene un bloqueo incompatible. Para efectuar una solicitud no bloqueante, combine mediante OR el indicador `LOCK_NB` con cualquiera de las operaciones anteriores.

Un mismo archivo no puede tener simultáneamente bloqueos compartidos y exclusivos.

Las bloqueos creadas por `flock()` están asociadas con una descripción de archivo abierta (véase `open(2)`). Esto significa que los descriptores de archivos duplicados (creados por, por ejemplo, `fork(2)` o `dup(2)`) se refieren a la misma bloqueo, y esta bloqueo puede ser modificada o publicada usando cualquiera de estos descriptores de archivos de archivos. Además, la bloqueo se libera mediante una operación explícita `LOCK_UN` en cualquiera de estos descriptores de archivos duplicados

Si un proceso utiliza `open(2)` (o similar) para obtener más de un descriptor de archivo para el mismo archivo, estos descriptores de archivos son tratados independientemente por `flock()`. Un intento de bloquear el archivo utilizando uno de estos descriptores de archivo puede ser negado por una bloqueo que el proceso invocante ya ha colocado a través de otro descriptor de archivo.

Un proceso puede contener sólo un tipo de bloqueo (compartido o exclusivo) en un archivo. Posteriormente `flock()` llamadas en un archivo ya bloqueado convertirá una bloqueo existente al nuevo modo de bloqueo.

Las bloqueos creadas por `flock()` se conservan a través de un `execve(2)`.

Se puede colocar una bloqueo compartida o exclusiva en un archivo independientemente del modo en que se abrió el archivo.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EINTR`

: Mientras esperaba adquirir una bloqueo, la llamada fue interrumpida por la entrega de una señal captada por un manejador; véase `signal(7)`.

`EINVAL`

: `op` es inválido.

`ENOLCK`

: El kernel se quedó sin memoria para asignar los registros de bloqueo.

`EWOULDBLOCK`

: El archivo está bloqueado y se ha seleccionado el indicador `LOCK_NB`.

## Versiones

Desde Linux 2.0, `flock()` se aplica como una llamada al sistema en su propio derecho en lugar de ser emulado en `GNU` Biblioteca C como una llamada a `fcntl(2)`. Con esta implementación, no hay interacción entre los tipos de bloqueo colocados por `flock()` y `fcntl(2)`, y `flock()` no detecta el estancamiento. (Nota, sin embargo, que en algunos sistemas, como los BSD modernos, `flock()` y `fcntl(2)` bloqueos `do` interactuar entre sí.)

### `CIFS`s

Hasta Linux 5.4, `flock()` no se propaga a través de `SMB`. Un archivo con tales bloqueos no aparecerá bloqueado para clientes remotos.

Como Linux 5.5, `flock()` bloqueos se emulan con `SMB` byte-range bloqueos en todo el archivo. De igual manera a `NFS`, esto significa que `fcntl(2)` y `flock()` bloqueos interactúan entre sí. Otro importante efecto secundario es que las bloqueos ya no son consultivas: cualquier OI en un archivo bloqueado siempre fallará con `EACCES` cuando se hace desde un descriptor de archivo separado. Esta diferencia se origina en el diseño de bloqueos en el protocolo `SMB`, que proporciona semántica de bloqueo obligatorio.

La semántica de bloqueo remota y obligatoria puede variar con `SMB` protocolo, opciones de montaje y tipo de servidor. `mount.cifs(8)` para información adicional.

## Estándares

`BSD`.

## Historia

4.4BSD (la llamada `flock()` apareció por primera vez en 4.2BSD).Una versión de `flock()`, posiblemente implementada en términos de `fcntl(2)`, aparece en la mayoría de los sistemas `UNIX`.

### `NFS`s

Hasta Linux 2.6.11, `flock()` no bloquea archivos sobre `NFS` (es decir, el alcance de las bloqueos se limitó al sistema local). En cambio, se podría utilizar `fcntl(2)` byte-range locking, que funciona sobre `NFS`, dada una versión suficientemente reciente de Linux y un servidor que soporta bloqueo.

Desde Linux 2.6.12, `NFS` clientes soportan `flock()` bloqueos emularlos como `fcntl(2)` byte-range bloqueos en todo el archivo. Esto significa que `fcntl(2)` y `flock()` bloquea `do` interactúan entre sí sobre `NFS`. También significa que para colocar una bloqueo exclusiva, el archivo debe ser abierto para escribir.

Desde Linux 2.6.37, el núcleo admite un modo de compatibilidad que permite que `flock()` bloqueos (y también `fcntl(2)` byte región bloquea) sean tratados como locales; vea la discusión de la opción `local_lock` en `nfs(5)`.

## Notas

`flock()` coloca sólo bloqueos de asesoramiento; dado permisos adecuados en un archivo, un proceso es libre de ignorar el uso de `flock()` y realizar I/O en el archivo.

`flock()` y `fcntl(2)` las bloqueos tienen diferentes semánticas con respecto a procesos de forked y `dup(2)`. En sistemas que implementan `flock()` utilizando `fcntl(2)`, la semántica de `flock()` será diferente a los descritos en esta página manual.

No se garantiza la conversión de una bloqueo (que se comprime a exclusiva o viceversa) como atómica: la bloqueo existente se retira primero y se establece una nueva bloqueo. Entre estos dos pasos, se puede conceder una solicitud de bloqueo pendiente por otro proceso, con el resultado de que la conversión sea bloqueada o falla si se especifica `LOCK_NB`. (Este es el comportamiento original `BSD`, y ocurre en muchas otras implementaciones.)

La liberación de una bloqueo cuando un descriptor de archivo está cerrado no se secuencia después de todos los efectos observables de `close(2)`. Por ejemplo, si un proceso escribe un archivo mientras mantiene una bloqueo exclusiva, entonces cierra ese archivo, y otro bloque de proceso colocando una bloqueo compartida en ese archivo para esperar hasta que esté cerrado, puede observar que un posterior `execve(2)` de ese archivo falla con `ETXTBSY`, y `umount(2)` de su sistema de archivos subyacente falla con `EBUSY`, como si el archivo aún estuviera abierto en el primer proceso.

## Véase también

`flock(1)`, `close(2)`, `dup(2)`, `execve(2)`, `fcntl(2)`, `fork(2)`, `open(2)`, `lockf(3)`, `lslocks(8)`

`Documentation/filesystems/locks.rst` en el árbol fuente del núcleo Linux
