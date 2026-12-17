# F_GET_SEALS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GET_SEALS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GET_SEALS.2const`; SHA-256 `02f54004e8e73e12c2b4383b953cd5ba641488aaa9815ce10a7add8393cd8222`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GET_SEALS, F_ADD_SEALS` - obtener / enviar sellos de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int fcntl(int fd, F_ADD_SEALS, int arg);
int fcntl(int fd, F_GET_SEALS);
```

## Descripción

Las focas de archivo limitan el conjunto de operaciones permitidas en un archivo dado. Para cada sello que se establece en un archivo, un conjunto específico de operaciones fallará con `EPERM` en este archivo a partir de ahora. Se dice que el archivo está sellado. El conjunto predeterminado de sellos depende del tipo de archivo subyacente y sistema de archivos. Para una visión general de sellado de archivos, una discusión de su propósito, y algunos ejemplos de código, ver `memfd_create(2)`.

Actualmente, los sellos de archivos se pueden aplicar sólo a un descriptor de archivos devuelto por `memfd_create(2)` (si se empleaba el `MFD_ALLOW_SEALING`). En otros sistemas de archivos, todas las operaciones `fcntl()` que operan en sellos volverán `EINVAL`.

Las focas son una propiedad de un inodo. Así, todos los descriptores de archivos abiertos que se refieren a la misma inode comparten el mismo conjunto de sellos. Además, los sellos nunca se pueden eliminar, sólo se añade.

`F_ADD_SEALS`

: Agregue las focas dadas en el argumento de la mascarilla `arg` al conjunto de sellos del inodo a que se refiere el descriptor del archivo `fd`. Las focas no pueden ser removidas de nuevo. Una vez que esta llamada tenga éxito, las focas son ejecutadas por el núcleo inmediatamente. Si el conjunto actual de sellos incluye `F_SEAL_SEAL` (ver abajo), entonces esta llamada será rechazada `EPERM`. Agregar un sello que ya está fijado es un no-op, en caso de `F_SEAL_SEAL` no está listo ya. Para colocar un sello, el descriptor de archivos `fd` debe ser escrito.

`F_GET_SEALS`

: Regresar (como resultado de la función) el conjunto actual de sellos del inodo a que se refiere `fd`. Si no se fijan sellos, 0 es devuelto. Si el archivo no soporta sellado, -1 es devuelto y `errno` se establece a `EINVAL`.

Se dispone de los siguientes sellos:

`F_SEAL_SEAL`

: Si se establece este sello, cualquier llamada posterior a `fcntl()` con `F_ADD_SEALS` falla con el error `EPERM`. Por lo tanto, este sello evita cualquier modificación al conjunto de sellos en sí. Si el conjunto inicial de sellos de un archivo incluye `F_SEAL_SEAL`, entonces esto efectivamente hace que el conjunto de sellos sea constante y bloqueado.

`F_SEAL_SHRINK`

: Si se establece este sello, el archivo en cuestión no puede reducirse en tamaño. Esto afecta a `open(2)` con el indicador `O_TRUNC`, así como `truncate(2)` y `ftruncate(2)`. Esas llamadas fallan con `EPERM` si intenta reducir el archivo en cuestión. Aumentar el tamaño del archivo es posible.

`F_SEAL_GROW`

: Si se establece este sello, el tamaño del archivo en cuestión no puede aumentarse. Esto afecta a `write(2)` más allá del final del archivo, `truncate(2)`, `ftruncate(2)`, y `fallocate(2)`. Estas llamadas fallan con `EPERM` si las utilizas para aumentar el tamaño del archivo. Si mantienes el tamaño o lo encoges, esas llamadas todavía funcionan como se esperaba.

`F_SEAL_WRITE`

: Si se establece este sello, no puede modificar el contenido del archivo. Tenga en cuenta que reducir o aumentar el tamaño del archivo sigue siendo posible y permitido. Por lo tanto, este sello se utiliza normalmente en combinación con uno de los otros sellos. Este sello afecta a `write(2)` y `fallocate(2)` (sólo en combinación con el indicador `FALLOC_FL_PUNCH_HOLE`). Esas llamadas fallan con `EPERM` si se establece este sello. Además, intentar crear nuevos mapas de memoria compartidos y receptivos a través de `mmap(2)` también fallará con `EPERM`.

: Utilizando la operación `F_ADD_SEALS` para establecer el sello `F_SEAL_WRITE` falla con `EBUSY` si existe algún registro de asignación compartido. Tales asignaciones deben ser desatendidas antes de que pueda añadir este sello. Además, si hay alguna operación de I/O asincrónica (`io_submit(2)`) pendiente en el archivo, todos los escritos pendientes serán descartados.

`F_SEAL_FUTURE_WRITE` (desde Linux 5.1)

: El efecto de este sello es similar a `F_SEAL_WRITE`, pero el contenido del archivo puede ser modificado aún a través de mapas compartidos de escritura que se crearon antes de que se estableciera el sello. Cualquier intento de crear un nuevo mapeo de escritura en el archivo a través de `mmap(2)` fallará con `EPERM`. Asimismo, un intento de escribir al archivo a través de `write(2)` fallará con `EPERM`.

: Utilizando este sello, un proceso puede crear un búfer de memoria que puede seguir modificando mientras comparte ese búfer en una base "sólo lectura" con otros procesos.

`F_SEAL_EXEC` (desde Linux 6.3)

: Si se establece este sello, los bits de modo de ejecución del archivo no pueden modificarse. Intentar cambiar los bits de modo de ejecución a través de `fchmod(2)` o similar fallarán con `EPERM`. Esto resulta en un memfd que es permanentemente ejecutable o no ejecutable permanentemente.

: Añadiendo este sello implícitamente añade `F_SEAL_GROW`, `F_SEAL_SHRINK`, `F_SEAL_WRITE`, y `F_SEAL_FUTURE_WRITE`. Esto asegura que el código ejecutable no es es escribible. Todos los requisitos previos para añadir los sellos implícitos deben ser encontrados para añadir con éxito `F_SEAL_EXEC`.

## Valor de retorno

`F_GET_SEALS`

: Una máscara de bits que identifica los sellos que se han fijado para el inodo a que se refiere `fd`.

`F_ADD_SEALS`

: Cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Vea `fcntl(2)`.

`EBUSY`

: `op` es `F_ADD_SEALS`, `arg` incluye `F_SEAL_WRITE`, y existe un mapeo compartido y escrito en el archivo a que se refiere `fd`.

`EINVAL`

: `op` es `F_ADD_SEALS` y `arg` incluye un bit de sellado no reconocido.

`EINVAL`

: El sistema de archivos que contiene el inodo a que se refiere `fd` no admite sellado.

`EPERM`

: `op` era `F_ADD_SEALS`, pero `fd` no estaba abierto para escribir o el conjunto actual de sellos en el archivo ya incluye `F_SEAL_SEAL`.

## Estándares

Linux.

## Historia

Linux 3.17.

## Véase también

`fcntl(2)`
