# posix_fadvise(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/posix_fadvise.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Abhijit Menon-Sen <ams@wiw.org>; Copyright 2010-2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/posix_fadvise.2`; SHA-256 `f13c0ac89b71c73d891ce7c61da6ac3339062e067a6a77474bac425dbb5d4fd2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`posix_fadvise` - predeclare un patrón de acceso para los datos de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int posix_fadvise(int fd, off_t offset, off_t size, int advice);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`posix_fadvise()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

Los programas pueden utilizar `posix_fadvise()` para anunciar una intención de acceder a los datos de archivos en un patrón específico en el futuro, permitiendo así que el kernel realice las optimizaciones apropiadas.

La `advice` se aplica a una región (no necesariamente existente) comenzando a `offset` y extendiéndose para `size` bytes (o hasta el final del archivo si `size` es 0) dentro del archivo a que se refiere `fd`. El `advice` no es vinculante; simplemente constituye una expectativa en nombre de la aplicación.

Valores admisibles para `advice` incluyen:

`POSIX_FADV_NORMAL`

: Indica que la aplicación no tiene consejos para dar sobre su patrón de acceso para los datos especificados. Si no se da ningún consejo para un archivo abierto, esta es la suposición predeterminada.

`POSIX_FADV_SEQUENTIAL`

: La aplicación espera acceder a los datos especificados secuencialmente (con menos compensaciones leídas antes de los más altos).

`POSIX_FADV_RANDOM`

: Los datos especificados serán accedidos en orden aleatorio.

`POSIX_FADV_NOREUSE`

: Los datos especificados se accederán sólo una vez.

: Antes de Linux 2.6.18, `POSIX_FADV_NOREUSE` tenía la misma semántica que `POSIX_FADV_WILLNEED`. Probablemente era un error; desde Linux 2.6.18 hasta Linux 6.2 esta indicador era un no-op. Desde Linux 6.3, `POSIX_FADV_NOREUSE` indica que el algoritmo de reemplazo de página del núcleo puede ignorar el acceso a caché de página marcado por esta indicador. Esto es útil, por ejemplo, al streaming de archivos grandes.

`POSIX_FADV_WILLNEED`

: Los datos especificados serán accesibles en un futuro próximo.

: `POSIX_FADV_WILLNEED` inicia una lectura no bloqueante de la región especificada hacia la caché de páginas. El kernel puede reducir la cantidad de datos leídos según la carga de memoria virtual. (Normalmente se satisface por completo una solicitud de unos pocos megabytes; rara vez resulta útil solicitar más.)

`POSIX_FADV_DONTNEED`

: Los datos especificados no serán accesibles en un futuro próximo.

: `POSIX_FADV_DONTNEED` intenta liberar páginas de caché asociadas a la región especificada. Esto es útil, por ejemplo, al tiempo que se transmiten archivos grandes. Un programa puede solicitar periódicamente al kernel que publique datos de caché que ya se hayan utilizado, de modo que no se descarten páginas de caché más útiles.

: Se ignoran las solicitudes de descarte de páginas parciales. Es preferible conservar los datos necesarios que descarte los datos no deseados. Si la aplicación requiere que los datos sean considerados para descarte, entonces `offset` y `size` deben ser alineados por página.

: La implementación puede intentar escribir páginas sucias en la región especificada, pero esto no está garantizado. Cualquier páginas sucias no escritas no serán liberadas. Si la aplicación desea asegurarse de que las páginas sucias serán publicadas, debe llamar a `fsync(2)` o `fdatasync(2)` primero.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, se devuelve un número de error.

## Errores

`EBADF`

: El argumento `fd` no era un descriptor de archivos válido.

`EINVAL`

: Se especificó un valor inválido para `advice`.

`ESPIPE`

: El descriptor de archivos especificado se refiere a una tubería o `FIFO`. (`ESPIPE` es el error especificado por `POSIX`, pero antes de Linux 2.6.16, Linux volvió `EINVAL` en este caso.)

## Versiones

Bajo Linux, `POSIX_FADV_NORMAL` establece la ventana de readahead al tamaño predeterminado del dispositivo de respaldo; `POSIX_FADV_SEQUENTIAL` duplica este tamaño, y `POSIX_FADV_RANDOM` deshabilita el archivo readahead completamente. `POSIX_FADV_NOREUSE` no modifica el tamaño de la ventana de readahead. Estos cambios afectan a todo el archivo, no sólo la región especificada (pero otros mangos abiertos al mismo archivo no son afectados).

### Diferencias de biblioteca/canal C

El nombre de la función de envoltura en la biblioteca C es `posix_fadvise()`. La llamada al sistema subyacente se llama `fadvise64()` (o, en algunas arquitecturas, `fadvise64_64()`); la diferencia entre los dos es que la llamada anterior del sistema supone que el tipo del argumento `size` es `size_t`, mientras que el último espera `loff_t` allí.

### Variantes específicas de la arquitectura

Algunas arquitecturas requieren 64-bit arguments to be alignment in a suitable pair of registers (ver `syscall(2)` para más detalles). En tales arquitecturas, la firma de llamada de `posix_fadvise()` mostrado en `SYNOPSIS` obligaría a un registro a desperdiciar como un acolchado entre el `fd` y `offset` argumentaciones. Por lo tanto, estas arquitecturas definen una versión del sistema que ordena los argumentos de manera adecuada, pero es exactamente igual que `posix_fadvise()`.

Por ejemplo, desde Linux 2.6.14, `ARM` tiene la siguiente llamada al sistema:

```
long arm_fadvise64_64(int fd, int advice,
                      loff_t offset, loff_t size);
```

Estos detalles de arquitectura son generalmente ocultos de aplicaciones por la función glibc `posix_fadvise()` wrapper, que invoca la llamada adecuada del sistema de arquitectura específica.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

El soporte de kernel apareció por primera vez en Linux 2.5.60; la llamada al sistema subyacente se llama `fadvise64()`. El soporte de biblioteca se ha proporcionado desde glibc 2.2, a través de la función de envoltura `posix_fadvise()`.

Desde Linux 3.18, el soporte para la llamada al sistema subyacente es opcional, dependiendo de la configuración de la opción `CONFIG_ADVISE_SYSCALLS`.

El tipo de `size` argumentación fue cambiado `size_t` a `off_t` in in ingles `POSIX.1`-2001 `TC1`.

## Notas

El contenido del caché de amortiguación del núcleo se puede limpiar a través de la interfaz `/proc/sys/vm/drop_caches` descrita en `proc(5)`.

Se puede obtener una instantánea de qué páginas de un archivo son residentes en el caché de amortiguación abriendo un archivo, mapeándolo con `mmap(2)`, y luego aplicando `mincore(2)` a la asignación.

## Fallos

Antes de Linux 2.6.6, si `size` se especificó como 0, entonces esto fue interpretado literalmente como "cero bytes", en lugar de como "todos bytes hasta el final del archivo".

## Véase también

`fincore(1)`, `mincore(2)`, `readahead(2)`, `sync_file_range(2)`, `posix_fallocate(3)`, `posix_madvise(3)`
