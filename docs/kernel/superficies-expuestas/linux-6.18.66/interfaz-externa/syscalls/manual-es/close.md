# close(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/close.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/close.2`; SHA-256 `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`close` - cerrar un descriptor de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int close(int fd);
```

## Descripción

`close()` cierra un descriptor de archivos, de modo que ya no se refiere a ningún archivo y puede ser reutilizado. Cualquier bloqueo de registro (ver `fcntl(2)`) se mantiene en el archivo que fue asociado, y propiedad del proceso, se eliminan independientemente del descriptor de archivo que se utilizó para obtener la bloqueo. Esto tiene algunas consecuencias desafortunadas y uno debe ser extra cuidadoso al utilizar el bloqueo de registro de asesoramiento. `fcntl(2)` para el debate de los riesgos y consecuencias, así como para los bloqueos de descripción de archivos abiertos (probablemente preferidos).

Si `fd` es el último descriptor de archivos que se refiere a la descripción de archivo abierta subyacente (ver `open(2)`), los recursos asociados con la descripción de archivo abierto son liberados; si el descriptor de archivo fue la última referencia a un archivo que se ha eliminado utilizando `unlink(2)`, el archivo se elimina.

## Valor de retorno

`close()` devuelve cero en el éxito. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: `fd` no es un descriptor de archivos abierto válido.

`EINTR`

: La llamada `close()` fue interrumpida por una señal; véase `signal(7)`.

`EIO`

: Se produjo un error de I/O.

`ENOSPC`

`EDQUOT`

: En `NFS`, estos errores no se reportan normalmente contra la primera escritura que supera el espacio de almacenamiento disponible, sino contra un `write(2)` posterior, `fsync(2)`, o `close()`.

Vea `CAVEATS` para una discusión de por qué `close()` no debe ser retrigido después de un error.

## Estándares

`POSIX.1`-2008.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

## Notas

La indicador descriptor de archivo close-on-exec puede utilizarse para asegurar que un descriptor de archivo se cierre automáticamente en un `execve(2)` exitoso; véase `fcntl(2)` para más detalles.

## Advertencias

Un cierre exitoso no garantiza que los datos se hayan guardado con éxito en el disco, ya que el núcleo utiliza el caché de amortiguación para aplazar los escritos. Típicamente, los sistemas de archivos no descargan los búferes cuando se cierra un archivo. Si necesita estar seguro de que los datos se almacenan físicamente en el disco subyacente, use `fsync(2)`. (Se dependerá del hardware de disco en este punto.)

### Procesos multiteleados y `close()`

Es probablemente poco prudente cerrar descriptores de archivos mientras que pueden estar en uso por llamadas al sistema en otros hilos en el mismo proceso. Como un descriptor de archivos puede ser reutilizado, hay algunas condiciones de raza oscuras que pueden causar efectos secundarios no deseados.

Además, considere el siguiente escenario en el que dos hilos están realizando operaciones en el mismo descriptor de archivos:

(1)

: Un hilo está bloqueado en una llamada al sistema I/O en el descriptor de archivos. Por ejemplo, está tratando de `write(2)` a una tubería que ya está llena, o tratando de `read(2)` de un flujo socket que actualmente no tiene datos disponibles.

(2)

: Otro hilo cierra el descriptor de archivos.

El comportamiento en esta situación varía según los sistemas. En algunos sistemas, cuando el descriptor de archivos está cerrado, la llamada al sistema de bloqueo regresa inmediatamente con un error.

En Linux (y posiblemente en otros sistemas), el comportamiento es diferente: la llamada al sistema I/O bloqueado tiene una referencia a la descripción de archivos abiertos subyacentes, y esta referencia mantiene la descripción abierta hasta que la llamada al sistema I/O termine. (Ver `open(2)` para una discusión de descripciones de archivos abiertos.) Por lo tanto, la llamada al sistema de bloqueo en el primer hilo puede completarse con éxito después de `close()` en el segundo hilo.

### Tratar con los retornos de error de `close()`

Un programador cuidadoso comprobará el valor de retorno de `close()`, ya que es bastante posible que los errores en una operación anterior `write(2)` se reporten solamente en la final `close()` que libera la descripción de archivo abierto. No poder comprobar el valor de retorno al cerrar un archivo puede conducir a `silent` pérdida de datos. Esto se puede observar especialmente con `NFS` y con cuota de disco.

No obstante, cabe señalar que el retorno de fallos sólo debe utilizarse para fines diagnósticos (es decir, una advertencia a la aplicación de que puede haber todavía I/O pendiente o puede haber sido fallado I/O) o fines de reparación (por ejemplo, escribir el archivo una vez más o crear una copia de seguridad).

Retrying the `close()` after a failure return is the wrong thing to do, since this may cause a reused file descriptor from another thread to be closed. Esto puede ocurrir porque el kernel de Linux siempre libera el descriptor de ficheros temprano en la operación cercana, liberándolo para reutilizar; los pasos que pueden devolver un error, como el despilfarro de datos al sistema de archivos o dispositivo, ocurren sólo más tarde en la operación cercana.

Muchas otras implementaciones igualmente cierran siempre el descriptor de archivos (excepto en el caso de `EBADF`, lo que significa que el descriptor de archivos fue inválido) incluso si posteriormente reportan un error al regresar de `close()`. `POSIX.1`-2008 no se dio cuenta de este punto.

Un programador cuidadoso que quiere saber sobre los errores de I/O puede preceder a `close()` con una llamada a `fsync(2)`.

El error `EINTR` es un caso algo especial. En cuanto al error `EINTR`, `POSIX.1`-2008 dijo:

Si `close()` es interrumpido por una señal que debe ser capturada, devolverá -1 con `errno` con `EINTR` y el estado de `fd` no es especificado.

Esto permite el comportamiento que ocurre en Linux y muchas otras implementaciones, donde, como con otros errores que pueden ser reportados por `close()`, se garantiza que el descriptor de archivos esté cerrado. Sin embargo, también permite otra posibilidad: que la implementación devuelve un error `EINTR` y mantiene abierto el descriptor de archivos. (Según su documentación, HP-UX's `close()` ) El callador debe entonces una vez más utilizar `close()` para cerrar el descriptor de archivos, para evitar filtraciones descriptor de archivos. Esta divergencia en los comportamientos de implementación proporciona un obstáculo difícil para aplicaciones portátiles, ya que en muchas implementaciones, `close()` no debe ser llamado de nuevo después de un `EINTR` error, y en al menos uno, `close()` debe llamarse de nuevo.

`POSIX.1`-2024 estandarizó el comportamiento de HP-UX, haciendo Linux y muchas otras implementaciones no conformadas. No hay planes para cambiar el comportamiento en Linux.

## Véase también

`close_range(2)`, `fcntl(2)`, `fsync(2)`, `open(2)`, `shutdown(2)`, `unlink(2)`, `fclose(3)`
