# readv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/readv.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-079.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`preadv()`, `pwritev()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

La llamada al sistema `readv()` lee `iovcnt` búferes del archivo asociado al descriptor de archivo `fd` en los búferes descritos por `iov` («entrada dispersa», scatter input).

La llamada al sistema `writev()` escribe `iovcnt` búferes de datos descritos por `iov` en el archivo asociado al descriptor de archivo `fd` («salida agrupada», gather output).

El puntero `iov` apunta a una matriz de estructuras `iovec`, descritas en `iovec(3type)`.

La llamada al sistema `readv()` funciona igual que `read(2)`, salvo que se llenan varios búferes.

La llamada al sistema `writev()` funciona igual que `write(2)`, salvo que se escriben varios búferes.

Los búferes se procesan en el orden de la matriz. Esto significa que `readv()` llena por completo `iov[0]` antes de pasar a `iov[1]`, y así sucesivamente. (Si no hay datos suficientes, es posible que no se llenen todos los búferes a los que apunta `iov`.) De manera análoga, `writev()` escribe todo el contenido de `iov[0]` antes de pasar a `iov[1]`, y así sucesivamente.

Las transferencias de datos realizadas por `readv()` y `writev()` son atómicas: los datos escritos por `writev()` se escriben como un único bloque que no se entremezcla con la salida de escrituras efectuadas en otros procesos; de manera análoga, `readv()` garantiza la lectura de un bloque contiguo de datos del archivo, con independencia de las operaciones de lectura realizadas en otros hilos o procesos cuyos descriptores de archivo hagan referencia a la misma descripción de archivo abierto (véase `open(2)`).

### `preadv()` y `pwritev()`

La llamada al sistema `preadv()` combina la funcionalidad de `readv()` y `pread(2)`. Realiza la misma tarea que `readv()`, pero añade un cuarto argumento, `offset`, que especifica el desplazamiento del archivo en el que se ha de realizar la operación de entrada.

La llamada al sistema `pwritev()` combina la funcionalidad de `writev()` y `pwrite(2)`. Realiza la misma tarea que `writev()`, pero añade un cuarto argumento, `offset`, que especifica el desplazamiento del archivo en el que se ha de realizar la operación de salida.

Estas llamadas al sistema no modifican el desplazamiento del archivo. El archivo al que hace referencia `fd` debe permitir el posicionamiento (seek).

### `preadv2()` y `pwritev2()`

Estas llamadas al sistema son similares a `preadv()` y `pwritev()`, pero añaden un quinto argumento, `flags`, que modifica el comportamiento de cada llamada individual.

A diferencia de `preadv()` y `pwritev()`, si el argumento `offset` es -1, se utiliza y actualiza el desplazamiento actual del archivo.

El argumento `flags` contiene un OR bit a bit de cero o más de los siguientes indicadores:

`RWF_DSYNC` (desde Linux 4.7)

: Proporciona un equivalente, para cada escritura, del indicador `O_DSYNC` de `open(2)`. Este indicador solo tiene sentido para `pwritev2()` y su efecto solo se aplica al intervalo de datos escrito por la llamada al sistema.

`RWF_HIPRI` (desde Linux 4.6)

: Lectura/escritura de alta prioridad. Permite a los sistemas de archivos basados en bloques utilizar el sondeo (polling) del dispositivo, lo que proporciona menor latencia, pero puede utilizar recursos adicionales. (Actualmente, esta característica solo puede utilizarse con un descriptor de archivo abierto mediante el indicador `O_DIRECT`.)

`RWF_SYNC` (desde Linux 4.7)

: Proporciona un equivalente, para cada escritura, del indicador `O_SYNC` de `open(2)`. Este indicador solo tiene sentido para `pwritev2()` y su efecto solo se aplica al intervalo de datos escrito por la llamada al sistema.

`RWF_NOWAIT` (desde Linux 4.14)

: No esperar por datos que no estén disponibles de inmediato. Si se especifica este indicador, la llamada al sistema `preadv2()` retornará de inmediato si tuviera que leer datos del almacenamiento subyacente o esperar un bloqueo. Si se han leído algunos datos correctamente, devolverá el número de bytes leídos. Si no se ha leído ningún byte, devolverá -1 y establecerá `errno` en `EAGAIN` (pero véase «Fallos»). Actualmente, este indicador solo tiene sentido para `preadv2()`.

`RWF_APPEND` (desde Linux 4.16)

: Proporciona un equivalente, para cada escritura, del indicador `O_APPEND` de `open(2)`. Este indicador solo tiene sentido para `pwritev2()` y su efecto solo se aplica al intervalo de datos escrito por la llamada al sistema. El argumento `offset` no afecta a la operación de escritura; los datos siempre se añaden al final del archivo. Sin embargo, si el argumento `offset` es -1, se actualiza el desplazamiento actual del archivo.

`RWF_NOAPPEND` (desde Linux 6.9)

: No respetar el indicador `O_APPEND` de `open(2)`. Este indicador solo tiene sentido para `pwritev2()`. Históricamente, Linux respetaba el indicador `O_APPEND` si estaba establecido e ignoraba el argumento offset, lo cual es un fallo. Para `pwritev2()`, el argumento `offset` se respeta como se espera si está establecido el indicador `RWF_NOAPPEND`, igual que si no estuviera establecido el indicador `O_APPEND`.

`RWF_ATOMIC` (desde Linux 6.11)

: Exige que las escrituras en archivos regulares de sistemas de archivos basados en bloques se emitan con protección contra escrituras desgarradas (torn-write protection). Esta protección significa que, ante un fallo de alimentación o cualquier otro fallo de hardware, se almacenarán todos los datos de la escritura o ninguno de ellos, pero nunca una mezcla de datos antiguos y nuevos. Este indicador solo tiene sentido para `pwritev2()` y su efecto solo se aplica al intervalo de datos escrito por la llamada al sistema. La longitud total de escritura debe ser una potencia de 2 y encontrarse en el intervalo [`stx_atomic_write_unit_min`, `stx_atomic_write_unit_max`]. La escritura debe realizarse en un desplazamiento dentro del archivo alineado naturalmente con respecto a la longitud total de escritura. Por ejemplo, se permite una escritura de longitud 32 KiB en un desplazamiento de archivo de 32 KiB, pero no una escritura de longitud 32 KiB en un desplazamiento de archivo de 48 KiB. El límite superior de `iovcnt` para `pwritev2()` viene dado por el valor de `stx_atomic_write_segments_max`. La protección contra escrituras desgarradas solo funciona con el indicador `O_DIRECT`, es decir, no se admiten escrituras con búfer. Para garantizar, como resultado de la escritura, la coherencia entre el estado en memoria de un archivo y el dispositivo de almacenamiento, debe especificarse `O_SYNC` o `O_DSYNC` en `open(2)`. Se proporcionan las mismas garantías de E/S sincronizada descritas en `open(2)` cuando se utilizan esos indicadores o sus indicadores y llamadas al sistema equivalentes (por ejemplo, si se especifica `RWF_SYNC` para `pwritev2()`).

`RWF_DONTCACHE` (desde Linux 6.14)

: Las lecturas o escrituras en un archivo regular eliminarán de la caché de páginas el contenido incorporado a ella cuando se complete la operación. Esto difiere de la E/S normal con búfer, en la que los datos suelen permanecer en caché hasta que se recupera esa memoria debido a la presión de memoria. Si los intervalos de la E/S de lectura o escritura ya estaban en caché antes de esta lectura o escritura, no se retirarán al completarse la E/S.

: Además, se iniciará la escritura diferida (writeback) de cualquier intervalo marcado como sucio por una operación de escritura con `RWF_DONTCACHE` establecido. Esto es similar a llamar a `sync_file_range(2)` con `SYNC_FILE_RANGE_WRITE` para iniciar la escritura diferida del intervalo indicado. `RWF_DONTCACHE` es una indicación, o una operación según el mejor esfuerzo posible, sin garantías estrictas sobre el estado de la caché de páginas una vez completada la operación.

: Si se utiliza en un sistema de archivos o dispositivo de bloques que no lo admite, se devolverá -1 y se establecerá `errno` en `EOPNOTSUPP`.

## Valor de retorno

En caso de éxito, `readv()`, `preadv()` y `preadv2()` devuelven el número de bytes leídos; `writev()`, `pwritev()` y `pwritev2()` devuelven el número de bytes escritos.

Obsérvese que no constituye un error que una llamada exitosa transfiera menos bytes de los solicitados (véanse `read(2)` y `write(2)`).

En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

## Errores

Los errores son los indicados para `read(2)` y `write(2)`. Además, `preadv()`, `preadv2()`, `pwritev()` y `pwritev2()` también pueden fallar por los mismos motivos que `lseek(2)`. Se definen asimismo los siguientes errores:

`EINVAL`

: La suma de los valores `iov_len` desborda un valor de tipo `ssize_t`.

`EINVAL`

: Si se especifica `RWF_ATOMIC`, la combinación de la suma de los valores `iov_len` y el valor de `offset` no cumple las reglas de longitud y desplazamiento de la protección contra escrituras desgarradas.

`EINVAL`

: El número de elementos del vector, `iovcnt`, es menor que cero o mayor que el máximo permitido. Si se especifica `RWF_ATOMIC`, este máximo viene dado por el valor `stx_atomic_write_segments_max` de `statx`.

`EOPNOTSUPP`

: Se ha establecido `RWF_DONTCACHE` en `flags` y el archivo no lo admite.

`EOPNOTSUPP`

: Se ha especificado un indicador desconocido en `flags`.

## Versiones

### Diferencias entre la biblioteca C y el núcleo

Las llamadas al sistema directas `preadv()` y `pwritev()` tienen signaturas de llamada que difieren ligeramente de las de las funciones envoltorio correspondientes de la biblioteca C de GNU mostradas en la sinopsis. Las funciones envoltorio descomponen el argumento final, `offset`, en dos argumentos en las llamadas al sistema:

`unsigned long pos_l, unsigned long pos`

Estos argumentos contienen, respectivamente, los 32 bits de menor peso y los 32 bits de mayor peso de `offset`.

## Estándares

`readv()`

`writev()`

: POSIX.1-2024.

`preadv()`

`pwritev()`

: BSD.

`preadv2()`

`pwritev2()`

: Linux.

## Historia

`readv()`

`writev()`

: POSIX.1-2001, 4.4BSD (aparecieron por primera vez en 4.2BSD).

`preadv()`

`pwritev()`

: Linux 2.6.30, glibc 2.10.

`preadv2()`

`pwritev2()`

: Linux 4.6, glibc 2.26.

### Diferencias históricas entre la biblioteca C y el núcleo

Para hacer frente al hecho de que `IOV_MAX` tenía un valor tan bajo en las primeras versiones de Linux, las funciones envoltorio de glibc para `readv()` y `writev()` realizaban un trabajo adicional si detectaban que la llamada al sistema subyacente del núcleo había fallado por haberse superado ese límite. En el caso de `readv()`, la función envoltorio reservaba un búfer temporal lo suficientemente grande para todos los elementos especificados por `iov`, pasaba ese búfer en una llamada a `read(2)`, copiaba los datos del búfer a las ubicaciones especificadas por los campos `iov_base` de los elementos de `iov` y liberaba después el búfer. La función envoltorio de `writev()` realizaba la tarea análoga utilizando un búfer temporal y una llamada a `write(2)`.

La necesidad de este trabajo adicional en las funciones envoltorio de glibc desapareció con Linux 2.2 y versiones posteriores. Sin embargo, glibc siguió proporcionando este comportamiento hasta glibc 2.10. A partir de glibc 2.9, las funciones envoltorio solo proporcionan este comportamiento si la biblioteca detecta que el sistema está ejecutando un núcleo Linux anterior a Linux 2.6.18 (una versión del núcleo seleccionada arbitrariamente). Y desde glibc 2.20 (que requiere como mínimo Linux 2.6.32), las funciones envoltorio de glibc se limitan siempre a invocar directamente las llamadas al sistema.

## Notas

POSIX.1 permite que una implementación establezca un límite en el número de elementos que pueden pasarse en `iov`. Una implementación puede anunciar su límite definiendo `IOV_MAX` en `<limits.h>` o, en tiempo de ejecución, mediante el valor devuelto por `sysconf(_SC_IOV_MAX)`. En los sistemas Linux modernos, el límite es 1024. En tiempos de Linux 2.0, este límite era de 16.

## Fallos

Linux 5.9 y Linux 5.10 tienen un fallo por el que `preadv2()` con el indicador `RWF_NOWAIT` puede devolver 0 incluso cuando no se ha alcanzado el final del archivo.

## Ejemplos

El siguiente fragmento de código demuestra el uso de `writev()`:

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
