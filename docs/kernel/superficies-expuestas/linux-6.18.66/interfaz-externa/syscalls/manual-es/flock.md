# flock(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/flock.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright 2002, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/flock.2`; SHA-256 `0986eb4f457320d782871db56df7d86096699ac1a7e9903008e039f3ed6b4e41`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`flock` - aplicar o retirar un bloqueo consultivo en un archivo abierto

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

Aplica o retira un bloqueo consultivo (advisory lock) sobre el archivo abierto especificado por `fd`. El argumento `op` es uno de los siguientes:

`LOCK_SH`

: Establece un bloqueo compartido. Más de un proceso puede mantener simultáneamente un bloqueo compartido sobre un archivo dado.

`LOCK_EX`

: Establece un bloqueo exclusivo. Solo un proceso puede mantener un bloqueo exclusivo sobre un archivo dado en un momento determinado.

`LOCK_UN`

: Retira un bloqueo existente mantenido por este proceso.

Una llamada a `flock()` puede bloquearse si otro proceso tiene un bloqueo incompatible. Para efectuar una solicitud no bloqueante, combine mediante OR el indicador `LOCK_NB` con cualquiera de las operaciones anteriores.

Un mismo archivo no puede tener simultáneamente bloqueos compartidos y exclusivos.

Los bloqueos de `flock()` se asocian a una descripción de archivo abierto (véase `open(2)`). Los descriptores duplicados (por ejemplo, mediante `fork(2)` o `dup(2)`) hacen referencia al mismo bloqueo, que se puede modificar o liberar mediante cualquiera de ellos. El bloqueo se libera con una operación explícita `LOCK_UN` sobre cualquiera de estos descriptores duplicados o cuando se han cerrado todos ellos.

Si un proceso utiliza `open(2)` (o similar) para obtener más de un descriptor de archivo para el mismo archivo, estos descriptores de archivos son tratados independientemente por `flock()`. Un intento de bloquear el archivo utilizando uno de estos descriptores de archivo puede ser denegado por un bloqueo que el proceso invocante ya estableció mediante otro descriptor de archivo.

Un proceso solo puede mantener un tipo de bloqueo (compartido o exclusivo) sobre un archivo. Las llamadas posteriores a `flock()` sobre un archivo ya bloqueado convertirán el bloqueo existente al nuevo modo.

Los bloqueos creados por `flock()` se conservan tras `execve(2)`.

Se puede establecer un bloqueo compartido o exclusivo en un archivo independientemente del modo en que se abrió el archivo.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto.

`EINTR`

: Mientras se esperaba adquirir un bloqueo, la llamada fue interrumpida por la entrega de una señal captada por un manejador; véase `signal(7)`.

`EINVAL`

: `op` es inválido.

`ENOLCK`

: El kernel se quedó sin memoria para asignar los registros de bloqueo.

`EWOULDBLOCK`

: El archivo está bloqueado y se ha seleccionado el indicador `LOCK_NB`.

## Versiones

Desde Linux 2.0, `flock()` está implementada como llamada al sistema propia, en vez de emularse en la biblioteca C de GNU mediante `fcntl(2)`. Con esta implementación, no interactúan los bloqueos establecidos por `flock()` y `fcntl(2)`, y `flock()` no detecta interbloqueos. (En algunos sistemas, como los BSD modernos, los bloqueos de ambas llamadas sí interactúan.)

### Particularidades de CIFS

Hasta Linux 5.4, `flock()` no se propaga a través de `SMB`. Un archivo con tales bloqueos no aparecerá bloqueado para clientes remotos.

Desde Linux 5.5, los bloqueos de `flock()` se emulan mediante bloqueos SMB de intervalos de bytes que abarcan el archivo completo. Al igual que en NFS, los bloqueos de `fcntl(2)` y `flock()` interactúan. Otra consecuencia importante es que dejan de ser consultivos: toda E/S sobre un archivo bloqueado falla siempre con `EACCES` si se realiza mediante un descriptor independiente. Esta diferencia se origina en el diseño de bloqueos en el protocolo `SMB`, que proporciona semántica de bloqueo obligatorio.

La semántica de bloqueo remota y obligatoria puede variar según el protocolo SMB, las opciones de montaje y el tipo de servidor. Véase `mount.cifs(8)` para más información.

## Estándares

`BSD`.

## Historia

4.4BSD (la llamada `flock()` apareció por primera vez en 4.2BSD). Una versión de `flock()`, posiblemente implementada en términos de `fcntl(2)`, aparece en la mayoría de los sistemas `UNIX`.

### Particularidades de NFS

Hasta Linux 2.6.11, `flock()` no bloquea archivos sobre `NFS` (es decir, el alcance de los bloqueos se limitó al sistema local). En cambio, se podían usar los bloqueos de intervalos de bytes de `fcntl(2)`, que funcionan sobre NFS si la versión de Linux es suficientemente reciente y el servidor admite bloqueos.

Desde Linux 2.6.12, los clientes NFS admiten los bloqueos de `flock()` emulándolos mediante bloqueos de intervalos de bytes de `fcntl(2)` que abarcan todo el archivo. Esto significa que ambos tipos de bloqueo sí interactúan sobre NFS y que, para establecer un bloqueo exclusivo, el archivo debe abrirse para escritura.

Desde Linux 2.6.37, el núcleo admite un modo de compatibilidad que permite tratar como locales los bloqueos de `flock()` y también los bloqueos de intervalos de bytes de `fcntl(2)`; vea la discusión de la opción `local_lock` en `nfs(5)`.

## Notas

`flock()` establece únicamente bloqueos consultivos; si dispone de los permisos adecuados sobre un archivo, un proceso puede ignorar el uso de `flock()` y realizar E/S sobre él.

Los bloqueos de `flock()` y `fcntl(2)` tienen semánticas distintas con respecto a procesos creados mediante `fork(2)` y a `dup(2)`. En sistemas que implementan `flock()` utilizando `fcntl(2)`, la semántica de `flock()` será diferente a los descritos en esta página manual.

No se garantiza que la conversión de un bloqueo (de compartido a exclusivo o viceversa) sea atómica: primero se retira el existente y después se establece el nuevo. Entre ambos pasos se puede conceder una solicitud pendiente de otro proceso, por lo que la conversión puede bloquearse o fallar si se especificó `LOCK_NB`. (Este es el comportamiento original `BSD`, y ocurre en muchas otras implementaciones.)

La liberación de un bloqueo al cerrar un descriptor no está ordenada necesariamente después de todos los efectos observables de `close(2)`. Por ejemplo, si un proceso escribe un archivo mientras mantiene un bloqueo exclusivo y después lo cierra, y otro proceso se bloquea al solicitar un bloqueo compartido para esperar dicho cierre, este último puede observar que una llamada posterior a `execve(2)` sobre el archivo falla con `ETXTBSY` y que `umount(2)` sobre su sistema de archivos falla con `EBUSY`, como si el archivo siguiera abierto en el primer proceso.

## Véase también

`flock(1)`, `close(2)`, `dup(2)`, `execve(2)`, `fcntl(2)`, `fork(2)`, `open(2)`, `lockf(3)`, `lslocks(8)`

`Documentation/filesystems/locks.rst` en el árbol fuente del núcleo Linux

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
