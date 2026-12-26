# posix_fadvise(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/posix_fadvise.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-033.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003, Abhijit Menon-Sen <ams@wiw.org>; Copyright 2010-2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/posix_fadvise.2`; SHA-256 `f13c0ac89b71c73d891ce7c61da6ac3339062e067a6a77474bac425dbb5d4fd2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 2.

## Nombre

`posix_fadvise` — indicar de antemano el patrón de acceso a los datos de un archivo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <fcntl.h>
```

```
int posix_fadvise(int fd, off_t offset, off_t size, int advice);
```

Macros de prueba de características requeridas por glibc (véase `feature_test_macros(7)`):

`posix_fadvise()`:

```


    _POSIX_C_SOURCE >= 200112L
```

## Descripción

Los programas pueden utilizar `posix_fadvise()` para comunicar al núcleo cómo prevén acceder a los datos de un archivo y permitirle aplicar las optimizaciones oportunas.

La indicación `advice` se aplica a una región del archivo al que hace referencia `fd`. La región puede no existir todavía. Comienza en el desplazamiento `offset` y abarca `size` bytes o, si `size` vale 0, se extiende hasta el final del archivo. La indicación expresa una previsión de la aplicación y carece de carácter vinculante.

Entre los valores admitidos para `advice` se encuentran los siguientes.

**`POSIX_FADV_NORMAL`**. La aplicación no indica ningún patrón de acceso para los datos especificados. Es el supuesto predeterminado para un archivo abierto sin indicaciones.

**`POSIX_FADV_SEQUENTIAL`**. La aplicación prevé acceder secuencialmente a los datos, leyendo primero las posiciones de menor desplazamiento.

**`POSIX_FADV_RANDOM`**. Se accederá a los datos en orden aleatorio.

**`POSIX_FADV_NOREUSE`**. Solo se accederá una vez a los datos.

Antes de Linux 2.6.18, `POSIX_FADV_NOREUSE` tenía el mismo significado que `POSIX_FADV_WILLNEED`, probablemente por un fallo. Desde Linux 2.6.18 hasta Linux 6.2 no tenía efecto. Desde Linux 6.3 indica que el algoritmo de reemplazo de páginas del núcleo puede ignorar los accesos a las páginas mapeadas de la caché marcadas con este indicador. Esto resulta útil, por ejemplo, al transmitir archivos grandes de forma continua.

**`POSIX_FADV_WILLNEED`**. Se prevé acceder pronto a los datos.

Inicia una lectura sin bloqueo de la región indicada para incorporarla a la caché de páginas. El núcleo puede reducir la cantidad leída en función de la carga de la memoria virtual. Las solicitudes de unos pocos megabytes suelen satisfacerse por completo y rara vez resulta útil solicitar más.

**`POSIX_FADV_DONTNEED`**. No se prevé acceder a los datos en un futuro próximo.

Intenta liberar las páginas de la caché asociadas a esa región. Al transmitir archivos grandes, por ejemplo, un programa puede pedir periódicamente al núcleo que libere los datos ya utilizados para evitar que se descarten otras páginas más útiles.

Se ignoran las solicitudes de descarte de páginas parciales. Se da prioridad a conservar los datos necesarios. Para que se considere el descarte de los datos, `offset` y `size` deben ser múltiplos del tamaño de página.

La implementación puede intentar escribir en el almacenamiento las páginas modificadas de la región, pero no se garantiza que lo haga. Las páginas modificadas que sigan pendientes de escritura no se liberarán. Si la aplicación quiere asegurarse de que se liberen, debe llamar primero a `fsync(2)` o `fdatasync(2)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve directamente el número de error.

## Errores

- `EBADF`. `fd` no era un descriptor de archivo válido.
- `EINVAL`. Se indicó un valor no válido en `advice`.
- `ESPIPE`. El descriptor corresponde a una tubería o una FIFO. POSIX especifica `ESPIPE`, pero antes de Linux 2.6.16 se devolvía `EINVAL` en este caso.

## Versiones

En Linux, `POSIX_FADV_NORMAL` establece la ventana de lectura anticipada en el tamaño predeterminado del dispositivo de almacenamiento. `POSIX_FADV_SEQUENTIAL` duplica ese tamaño y `POSIX_FADV_RANDOM` desactiva por completo la lectura anticipada del archivo. `POSIX_FADV_NOREUSE` mantiene el tamaño de la ventana. Estos cambios se aplican al archivo entero, más allá de la región indicada, y dejan intactas las demás aperturas del mismo archivo.

### Diferencias entre la biblioteca de C y el núcleo

La función envoltorio de la biblioteca de C se llama `posix_fadvise()`. La llamada al sistema subyacente es `fadvise64()` o, en algunas arquitecturas, `fadvise64_64()`. La primera espera que `size` sea de tipo `size_t` y la segunda espera `loff_t`.

### Variantes específicas de la arquitectura

Algunas arquitecturas exigen alinear los argumentos de 64 bits en un par de registros adecuado (véase `syscall(2)`). En ellas, la firma de `posix_fadvise()` que figura en la sinopsis obligaría a dejar un registro de relleno entre `fd` y `offset`. Por eso definen una variante de la llamada al sistema que reordena los argumentos y en todo lo demás equivale a `posix_fadvise()`.

Por ejemplo, desde Linux 2.6.14, ARM dispone de la siguiente llamada al sistema.

```
long arm_fadvise64_64(int fd, int advice,
                      loff_t offset, loff_t size);
```

La función envoltorio `posix_fadvise()` de glibc suele ocultar estos detalles a las aplicaciones al invocar la llamada adecuada para cada arquitectura.

## Estándares

POSIX.1-2024.

## Historia

POSIX.1-2001.

Linux 2.5.60 incorporó al núcleo la llamada subyacente `fadvise64()`. La biblioteca ofrece la función envoltorio `posix_fadvise()` desde glibc 2.2.

Desde Linux 3.18, la disponibilidad de la llamada subyacente depende de la opción de configuración `CONFIG_ADVISE_SYSCALLS`.

POSIX.1-2001 TC1 cambió el tipo del argumento `size` de `size_t` a `off_t`.

## Notas

La interfaz `/proc/sys/vm/drop_caches`, descrita en `proc(5)`, permite vaciar la caché de búferes del núcleo.

Para saber qué páginas de un archivo residen en la caché de búferes en un momento dado, se abre el archivo, se mapea mediante `mmap(2)` y se aplica `mincore(2)` al mapeo.

## Fallos

Antes de Linux 2.6.6, el valor 0 en `size` se interpretaba literalmente como «cero bytes» en vez de «todos los bytes hasta el final del archivo».

## Véase también

`fincore(1)`, `mincore(2)`, `readahead(2)`, `sync_file_range(2)`, `posix_fallocate(3)`, `posix_madvise(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
