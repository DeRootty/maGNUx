# F_GET_SEALS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/F_GET_SEALS.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-031.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/F_GET_SEALS.2const`; SHA-256 `02f54004e8e73e12c2b4383b953cd5ba641488aaa9815ce10a7add8393cd8222`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`F_GET_SEALS`, `F_ADD_SEALS` — consultar y añadir sellos de archivo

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

Los sellos de archivo limitan las operaciones permitidas sobre un archivo. Cada sello hace que, a partir de su aplicación, determinadas operaciones fallen con `EPERM`. Se dice entonces que el archivo está sellado. Los sellos predeterminados dependen del tipo de archivo y del sistema de archivos subyacente. Véase `memfd_create(2)` para una introducción al sellado, su finalidad y ejemplos de código.

Actualmente solo se pueden aplicar sellos a un descriptor devuelto por `memfd_create(2)` si se utilizó `MFD_ALLOW_SEALING`. En otros sistemas de archivos, todas las operaciones de `fcntl()` relativas a sellos fallan con `EINVAL`.

Los sellos son una propiedad del inodo. Todos los descriptores abiertos que hacen referencia al mismo inodo comparten el mismo conjunto de sellos. Una vez añadidos, los sellos nunca se pueden retirar.

### Operaciones

`F_ADD_SEALS` añade los sellos de la máscara de bits `arg` al conjunto de sellos del inodo al que hace referencia `fd`. El núcleo los aplica inmediatamente cuando la llamada tiene éxito y ya no se pueden retirar. Si el conjunto ya incluye `F_SEAL_SEAL`, la llamada falla con `EPERM`. En ausencia de `F_SEAL_SEAL`, añadir un sello que ya está presente no tiene efecto. Para añadir sellos, `fd` debe estar abierto para escritura.

`F_GET_SEALS` devuelve como resultado de la función el conjunto actual de sellos del inodo al que hace referencia `fd`. Si no hay sellos, devuelve 0. Si el archivo no admite el sellado, devuelve -1 y establece `errno` en `EINVAL`.

### Sellos disponibles

**`F_SEAL_SEAL`**. Toda llamada posterior a `fcntl()` con `F_ADD_SEALS` falla con `EPERM`. Así se impide modificar el propio conjunto de sellos. Si el conjunto inicial ya incluye `F_SEAL_SEAL`, queda fijado desde el principio.

**`F_SEAL_SHRINK`**. Impide reducir el tamaño del archivo. Si se intenta reducirlo con `open(2)` y el indicador `O_TRUNC`, con `truncate(2)` o con `ftruncate(2)`, la llamada falla con `EPERM`. Sigue siendo posible aumentar el tamaño.

**`F_SEAL_GROW`**. Impide aumentar el tamaño del archivo. Las escrituras con `write(2)` más allá del final del archivo y las llamadas a `truncate(2)`, `ftruncate(2)` y `fallocate(2)` fallan con `EPERM` si aumentan su tamaño. Las operaciones que mantienen o reducen el tamaño siguen funcionando de la forma habitual.

**`F_SEAL_WRITE`**. Impide modificar el contenido del archivo, aunque aún permite reducir o aumentar su tamaño. Por eso suele combinarse con otro sello. Tanto `write(2)` como `fallocate(2)` (esta última solo con `FALLOC_FL_PUNCH_HOLE`) fallan con `EPERM`. También falla con `EPERM` todo intento de crear mediante `mmap(2)` un nuevo mapeo compartido con permiso de escritura.

Si existe algún mapeo compartido con permiso de escritura, el intento de añadir `F_SEAL_WRITE` mediante `F_ADD_SEALS` falla con `EBUSY`. Antes de añadir el sello deben deshacerse esos mapeos. Además, si quedan operaciones de E/S asíncrona (`io_submit(2)`) pendientes en el archivo, se descartan todas las escrituras pendientes.

**`F_SEAL_FUTURE_WRITE`** (desde Linux 5.1). Su efecto es similar al de `F_SEAL_WRITE`, pero permite seguir modificando el contenido mediante los mapeos compartidos con permiso de escritura creados antes de aplicar el sello. Intentar crear un nuevo mapeo con permiso de escritura mediante `mmap(2)` o escribir en el archivo mediante `write(2)` provoca el error `EPERM`.

Este sello permite a un proceso crear un búfer de memoria que puede seguir modificando mientras lo comparte en modo de solo lectura con otros procesos.

**`F_SEAL_EXEC`** (desde Linux 6.3). Impide modificar los bits de permiso de ejecución del archivo. Intentar cambiarlos mediante `fchmod(2)` o una operación similar provoca el error `EPERM`. El `memfd` conserva permanentemente su condición de ejecutable o de no ejecutable.

Añadir este sello añade implícitamente `F_SEAL_GROW`, `F_SEAL_SHRINK`, `F_SEAL_WRITE` y `F_SEAL_FUTURE_WRITE` para impedir que se escriba en el código ejecutable. Para añadir `F_SEAL_EXEC` deben cumplirse todos los requisitos de los sellos implícitos.

## Valor de retorno

`F_GET_SEALS` devuelve una máscara de bits que identifica los sellos del inodo al que hace referencia `fd`. `F_ADD_SEALS` devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Véase `fcntl(2)`.

- `EBUSY`. `op` es `F_ADD_SEALS`, `arg` incluye `F_SEAL_WRITE` y existe un mapeo compartido con permiso de escritura del archivo al que hace referencia `fd`.
- `EINVAL`. `op` es `F_ADD_SEALS` y `arg` incluye un bit de sellado desconocido.
- `EINVAL`. El sistema de archivos que contiene el inodo al que hace referencia `fd` no admite el sellado.
- `EPERM`. `op` era `F_ADD_SEALS`, pero `fd` no estaba abierto para escritura o el conjunto de sellos del archivo ya incluía `F_SEAL_SEAL`.

## Estándares

Linux.

## Historia

Linux 3.17.

## Véase también

`fcntl(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
