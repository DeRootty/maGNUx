# mincore(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mincore.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, Bert Hubert <ahu@ds9a.nl>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mincore.2`; SHA-256 `7f116fa8d1301257ea293d3edba257a69ab1359f4cd158646bb1c4ce0f73c040`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mincore` - determinar si las páginas son residentes en memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
int mincore(size_t length;
            void addr[length], size_t length, unsigned char *vec);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`mincore()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE || _SVID_SOURCE
```

## Descripción

`mincore()` devuelve un vector que indica si las páginas de la memoria virtual del proceso invocante son residentes en el núcleo (`RAM`), y por lo tanto no causará un acceso al disco (falta de página) si se hace referencia. El núcleo devuelve información de residencia sobre las páginas que comienzan en la dirección `addr`, y continúa para `length` bytes.

El argumento `addr` debe ser un múltiplo del tamaño de la página del sistema. El argumento `length` no necesita ser un múltiplo del tamaño de la página, pero dado que la información de residencia es devuelta para páginas enteras, `length` es efectivamente redondeado hasta el siguiente múltiplo del tamaño de la página. Uno puede obtener el tamaño de la página (`PAGE_SIZE`) utilizando `sysconf(_SC_PAGESIZE)`.

El argumento `vec` debe apuntar a un array que contiene al menos `(length+PAGE_SIZE-1) / PAGE_SIZE` bytes. A cambio, el bit menos significativo de cada byte se establecerá si la página correspondiente es actualmente residente en memoria, y ser claro de otra manera. (Los ajustes de los otros bits en cada byte son indefinidos; Estos bits se reservan para su posible uso posterior.) Por supuesto, la información devuelta en `vec` es sólo una instantánea: páginas que no están bloqueadas en la memoria pueden venir y ir en cualquier momento, y el contenido de `vec` puede ya estar estancado para el momento en que esta llamada regrese.

## Valor de retorno

En caso de éxito, `mincore()` devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN` kernel está temporalmente fuera de recursos.

`EFAULT`

: `vec` apunta a una dirección inválida.

`EINVAL`

: `addr` no es un múltiplo del tamaño de la página.

`ENOMEM`

: `length` es mayor que (`TASK_SIZE` - `addr`). (Esto podría ocurrir si se especifica un valor negativo para `length`, ya que ese valor se interpretará como un entero grande sin firmar.) En Linux 2.6.11 y antes, el error `EINVAL` fue devuelto para esta condición.

`ENOMEM`

: `addr` a `addr` + `length` contenía memoria no cubierta.

## Estándares

Ninguno.

## Historia

SunOS 4.1, 4.4BSD, FreeBSD 2.2, Solaris 8, Linux 2.3.99pre1, glibc 2.2, NetBSD 1.5, OpenBSD 2.9, `AIX` 5.1.

## Fallos

Antes de Linux 2.6.21, `mincore()` no devolvió la información correcta para asignaciones `MAP_PRIVATE`, o para asignaciones no lineales (establecidas usando `remap_file_pages(2)`).

## Véase también

`fincore(1)`, `madvise(2)`, `mlock(2)`, `mmap(2)`, `posix_fadvise(2)`, `posix_madvise(3)`
