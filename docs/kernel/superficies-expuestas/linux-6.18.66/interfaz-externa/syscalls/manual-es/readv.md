# readv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readv.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Thomas Koenig <ig25@rz.uni-karlsruhe.de>; Copyright 2007-2010, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/readv.2`; SHA-256 `c993221abe0100b8bf5c8efb56f5653da60285999e2a1d9c0b89f28dfc9ca143`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 3.

## Nombre

`readv, writev, preadv, pwritev, preadv2, pwritev2` - leer o escribir datos en múltiples búferes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/uio.h>
```

```
ssize_t readv(int fd, const struct iovec *iov, int iovcnt);
ssize_t writev(int fd, const struct iovec *iov, int iovcnt);
```

```
ssize_t preadv(int fd, const struct iovec *iov, int iovcnt,
                off_t offset);
ssize_t pwritev(int fd, const struct iovec *iov, int iovcnt,
                off_t offset);
```

```
ssize_t preadv2(int fd, const struct iovec *iov, int iovcnt,
                off_t offset, int flags);
ssize_t pwritev2(int fd, const struct iovec *iov, int iovcnt,
                off_t offset, int flags);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`preadv()`, `pwritev()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

La llamada al sistema `readv()` lee los buffers `iovcnt` del archivo asociado con el descriptor de archivos `fd` en los búferes descritos por `iov` ("introducción de la carpeta").

La llamada al sistema `writev()` escribe `iovcnt` buffers de datos descritos por `iov` al archivo asociado con el descriptor de ficheros `fd` ("salida de la copia").

El puntero `iov` apunta a una matriz de estructuras `iovec`, descrita en `iovec(3type)`.

La llamada al sistema `readv()` funciona igual que `read(2)`, excepto que se llenan múltiples buffers.

La llamada al sistema `writev()` funciona igual que `write(2)`, excepto que se escriben múltiples buffers.

Los buffers se procesan en orden de array. Esto significa que `readv()` rellena completamente `iov[0]` antes de proceder a `iov[1]`, etc. (Si hay datos insuficientes, entonces no todos los buffers señalados por `iov` pueden ser rellenados.) De manera similar, `writev()` escribe todo el contenido de `iov[0]` antes de proceder a `iov[1]`, y así sucesivamente.

Transferencias de datos realizadas `readv()` y `writev()` son atómicas: los datos escritos por `writev()` está escrito como un bloque único que no se intermezcla con la salida de los escritos en otros procesos; analógicamente, `readv()` está garantizado leer un bloque contiguo de datos del archivo, independientemente de las operaciones de lectura realizadas en otros hilos o procesos que tienen descriptores de archivos que se refieren a la misma descripción de archivo abierto (ver `open(2)`).

### `preadv()` y `pwritev()`

La llamada al sistema `preadv()` combina la funcionalidad de `readv()` y `pread(2)`. Realiza la misma tarea que `readv()`, pero añade un cuarto argumento, `offset`, que especifica el offset del archivo en el que se realizará la operación de entrada.

La llamada al sistema `pwritev()` combina la funcionalidad de `writev()` y `pwrite(2)`. Realiza la misma tarea que `writev()`, pero añade un cuarto argumento, `offset`, que especifica el offset del archivo en el que se realizará la operación de salida.

El desplazamiento del archivo no se modifica por estas llamadas al sistema. El archivo a que se refiere `fd` debe ser capaz de buscar.

### `preadv2()` y `pwritev2()`

Estas llamadas son similares a `preadv()` y `pwritev()` llamadas, pero agrega un quinto argumento, `flags`, que modifica el comportamiento en una base per-call.

A diferencia de `preadv()` y `pwritev()`, si el argumento `offset` es -1, entonces se utiliza y actualiza el desplazamiento del archivo actual.

El argumento `flags` contiene un bitwise OR de cero o más de las siguientes indicadores:

`RWF_DSYNC` (desde Linux 4.7)

: Proporcionar un equivalente por escrito de el indicador `O_DSYNC` `open(2)`. Esta indicador es significativa sólo para `pwritev2()`, y su efecto se aplica sólo al rango de datos escrito por la llamada al sistema.

`RWF_HIPRI` (desde Linux 4.6)

: Leído/escribir de alta prioridad. Permite a los sistemas de archivos basados en bloques utilizar la encuesta del dispositivo, que proporciona menor latencia, pero puede utilizar recursos adicionales. (Actualmente, esta característica sólo se utiliza en un descriptor de archivos abierto utilizando el indicador `O_DIRECT`.)

`RWF_SYNC` (desde Linux 4.7)

: Proporcionar un equivalente por escrito de el indicador `O_SYNC` `open(2)`. Esta indicador es significativa sólo para `pwritev2()`, y su efecto se aplica sólo al rango de datos escrito por la llamada al sistema.

`RWF_NOWAIT` (desde Linux 4.14)

: No espere a los datos que no estén disponibles inmediatamente. Si esta indicador está especificada, la `preadv2()` la llamada al sistema volverá al instante si tendría que leer datos del almacenamiento de respaldo o esperar una bloqueo. Si algunos datos se leen con éxito, devolverá el número de bytes leídos. Si no se leen los bytes, devolverá el número de bytes. -1 y conjunto `errno` a `EAGAIN` (pero veamos) `BUGS`). Actualmente, esta indicador es significativa sólo para `preadv2()`.

`RWF_APPEND` (desde Linux 4.16)

: Proporcionar un equivalente por escrito de el indicador `O_APPEND` `open(2)`. Esta indicador es significativa sólo para `pwritev2()`, y su efecto se aplica solamente a la gama de datos escrita por la llamada al sistema. El argumento `offset` no afecta la operación de escritura; los datos siempre se adjuntan al final del archivo. Sin embargo, si el argumento `offset` es -1, el offset actual del archivo se actualiza.

`RWF_NOAPPEND` (desde Linux 6.9)

: No honre el indicador `O_APPEND` `open(2)`. Esta indicador es significativa sólo para `pwritev2()`. Históricamente, Linux honrado `O_APPEND` flag si se establece e ignora el argumento offset, que es un error. Para `pwritev2()`, el argumento `offset` es honrado como se espera si se establece `RWF_NOAPPEND` indicador, igual que si `O_APPEND` indicador no se fijó.

`RWF_ATOMIC` (desde Linux 6.11)

: Requiere que escribe a archivos regulares en sistemas de archivos bloque se emite con protección de escritura rota. Protección de escritura Torn significa que para una potencia o cualquier otro fallo de hardware, todos o ninguno de los datos de la escritura se almacenarán, pero nunca una mezcla de datos antiguos y nuevos. Esta indicador es significativa sólo para `pwritev2()`, y su efecto se aplica sólo a la gama de datos escrita por la llamada al sistema. La longitud total de la escritura debe ser potencia-of-2 y debe ser tallada en el rango [`stx_atomic_write_unit_min`, `stx_atomic_write_unit_max`]. La escritura debe estar en un offset natural dentro del archivo con respecto a la longitud total de la escritura. Por ejemplo, se permite una escritura de longitud 32KiB a un desplazamiento del archivo de 32KiB, sin embargo se permite una escritura de longitud 32KiB en un desplazamiento del archivo de 48KiB no está permitido El límite superior de `iovcnt` para `pwritev2()` es dado por el valor en `stx_atomic_write_segments_max.` Protección de escritura Torn solo funciona con `O_DIRECT` flag, es decir, no se admiten las escrituras amortiguadas. Para garantizar la consistencia de la escritura entre el estado de núcleo del archivo con el dispositivo de almacenamiento, `O_SYNC` o `O_DSYNC` debe ser especificado para `open(2)`. Las mismas garantías sincronizadas de I/O que se describen en `open(2)` se proporcionan cuando estas indicadores o sus indicadores equivalentes y llamadas al sistema se utilizan (por ejemplo, si `RWF_SYNC` se especifica para `pwritev2()`).

`RWF_DONTCACHE` (desde Linux 6.14)

: Leer o escribir a un archivo regular prune instantiated page cache content cuando la operación se completa. Esto es diferente a la normal o amortiguada I/O, donde los datos generalmente permanecen en caché hasta que tal tiempo se recupera debido a la presión de memoria. Si los rangos de la lectura o escritura I/O ya estaban en caché antes de leer o escribir, entonces esos rangos no serán podados en el tiempo de terminación I/O.

: Además, cualquier rango suciado por una operación de escritura con `RWF_DONTCACHE` set será expulsado para el ano. Esto es similar a llamar `sync_file_range(2)` con `SYNC_FILE_RANGE_WRITE` para comenzar el anotación en el rango dado. `RWF_DONTCACHE` es un indicio, o el mejor esfuerzo, donde no se dan garantías duras en el estado de la caché de página una vez que la operación completa.

: Si se utiliza en un sistema de archivos o dispositivo de bloque que no lo soporta, devolverá -1, y `errno` se establecerá a `EOPNOTSUPP`.

## Valor de retorno

En caso de éxito, `readv()`, `preadv()`, y `preadv2()` devuelven el número de bytes leídos; `writev()`, `pwritev()`, y `pwritev2()` devuelven el número de bytes escritos.

Tenga en cuenta que no es un error para una llamada exitosa para transferir menos bytes de lo solicitado (ver `read(2)` y `write(2)`).

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

Los errores se dan para `read(2)` y `write(2)`. Además, `preadv()`, `preadv2()`, `pwritev()`, y `pwritev2()` también pueden fallar por las mismas razones que `lseek(2)`. Además, se definen los siguientes errores:

`EINVAL`

: La suma de los valores `iov_len` desborda un valor `ssize_t`.

`EINVAL`

: Si se especifica `RWF_ATOMIC`, la combinación de la suma de los valores `iov_len` y el valor `offset` no cumple con las reglas de protección de longitud y escritura rotativa offset.

`EINVAL`

: El recuento vectorial, `iovcnt`, es inferior a cero o superior al máximo permitido. Si se especifica `RWF_ATOMIC`, este máximo se da por el valor `stx_atomic_write_segments_max` de `statx.`

`EOPNOTSUPP`

: `RWF_DONTCACHE` fue establecido en `flags` y el archivo no lo soporta.

`EOPNOTSUPP`

: Una indicador desconocida se especifica en `flags`.

## Versiones

### Diferencias de biblioteca/canal C

Las llamadas en crudo `preadv()` y `pwritev()` tienen firmas de llamadas que difieren ligeramente de la correspondiente función de envoltura de la biblioteca `GNU` C mostradas en la `SYNOPSIS`. El argumento final, `offset`, se desempaqueta por las funciones de envoltorio en dos argumentos en las llamadas al sistema:

unsigned long *`pos_l`***, unsigned long***pos*

Estos argumentos contienen, respectivamente, el bajo orden y el alto orden 32 bits de `offset`.

## Estándares

`readv()`

`writev()`

: `POSIX.1`-2024.

`preadv()`

`pwritev()`

: `BSD`.

`preadv2()`

`pwritev2()`

: Linux.

## Historia

`readv()`

`writev()`

: `POSIX.1`-2001, 4.4BSD (primero aparecido en 4.2BSD).

`preadv()`

`pwritev()`

: Linux 2.6.30, glibc 2.10.

`preadv2()`

`pwritev2()`

: Linux 4.6, glibc 2.26.

### Diferencias históricas de la biblioteca C/canal

Para tratar el hecho de que `IOV_MAX` era tan bajo en versiones tempranas de Linux, las funciones de envoltura glibc para `readv()` y `writev()` hizo algún trabajo extra si detectaron que la llamada al sistema del núcleo subyacente falló porque este límite fue superado. `readv()`, la función de envoltura asignó un búfer temporal lo suficientemente grande para todos los elementos especificados por `iov`, pasó ese amortiguador en una llamada `read(2)`, copiado datos del búfer a los lugares especificados por el `iov_base` campos de los elementos de `iov`, y luego libera el búfer. La función de envoltura para `writev()` realizó la tarea análoga utilizando un búfer temporal y una llamada a `write(2)`.

La necesidad de este esfuerzo adicional en las funciones de envoltura glibc se fue con Linux 2.2 y más tarde. Sin embargo, glibc continuó proporcionando este comportamiento hasta glibc 2.10. Empezando con glibc 2.9, las funciones de encintado proporcionan este comportamiento sólo si la biblioteca detecta que el sistema está ejecutando un kernel de Linux más antiguo que Linux 2.6.18 (una versión de kernel seleccionada arbitrariamente). Y desde glibc 2.20 (que requiere un mínimo de Linux 2.6.32), las funciones de envoltura glibc siempre simplemente invocan directamente las llamadas al sistema.

## Notas

`POSIX.1` permite una implementación para establecer un límite en el número de elementos que se pueden pasar en `iov`. Una implementación puede anunciar su límite definiendo `IOV_MAX` en `<limits.h>` o en tiempo de ejecución a través del valor de retorno de `sysconf(_SC_IOV_MAX)`. En los sistemas Linux modernos, el límite es 1024. Volver a Linux 2.0 días, este límite era 16.

## Fallos

Linux 5.9 y Linux 5.10 tienen un error donde `preadv2()` con el indicador `RWF_NOWAIT` puede volver 0 incluso cuando no al final del archivo.

## Ejemplos

La siguiente muestra de código muestra el uso de `writev()`:

```
char          *str0 = "hello ";
char          *str1 = "world\n";
ssize_t       nwritten;
struct iovec  iov[2];
iov[0].iov_base = str0;
iov[0].iov_len = strlen(str0);
iov[1].iov_base = str1;
iov[1].iov_len = strlen(str1);
nwritten = writev(STDOUT_FILENO, iov, 2);
```

## Véase también

`pread(2)`, `read(2)`, `write(2)`
