# mincore(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mincore.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Requisitos de macros de comprobación de características de glibc (véase `feature_test_macros(7)`):

`mincore()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE || _SVID_SOURCE
```

## Descripción

`mincore()` devuelve un vector que indica si las páginas de la memoria virtual del proceso llamante residen en la memoria principal (`RAM`) y, por tanto, no provocarán un acceso al disco (fallo de página) si se hace referencia a ellas. El núcleo devuelve información de residencia de las páginas a partir de la dirección `addr` y a lo largo de `length` bytes.

El argumento `addr` debe ser un múltiplo del tamaño de la página del sistema. El argumento `length` no necesita ser un múltiplo del tamaño de la página, pero dado que la información de residencia es devuelta para páginas enteras, `length` se redondea efectivamente hacia arriba al siguiente múltiplo del tamaño de página. Uno puede obtener el tamaño de la página (`PAGE_SIZE`) utilizando `sysconf(_SC_PAGESIZE)`.

El argumento `vec` debe apuntar a un array que contiene al menos `(length+PAGE_SIZE-1) / PAGE_SIZE` bytes. Al retornar, el bit menos significativo de cada byte estará a uno si la página correspondiente reside actualmente en memoria, y a cero en caso contrario. (Los valores de los demás bits de cada byte son indefinidos; se reservan para un posible uso posterior.) Naturalmente, la información devuelta en `vec` es solo una instantánea: las páginas no bloqueadas en memoria pueden entrar y salir de ella en cualquier momento, y el contenido de `vec` puede haber quedado obsoleto cuando retorne la llamada.

## Valor de retorno

En caso de éxito, `mincore()` devuelve cero. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EAGAIN`

: El núcleo se ha quedado temporalmente sin recursos.

`EFAULT`

: `vec` apunta a una dirección inválida.

`EINVAL`

: `addr` no es un múltiplo del tamaño de la página.

`ENOMEM`

: `length` es mayor que (`TASK_SIZE` - `addr`). (Esto podría ocurrir si se especifica un valor negativo para `length`, puesto que se interpretará como un entero grande sin signo.) En Linux 2.6.11 y anteriores se devolvía `EINVAL` para esta condición.

`ENOMEM`

: El intervalo de `addr` a `addr` + `length` contenía memoria no mapeada.

## Estándares

Ninguno.

## Historia

SunOS 4.1, 4.4BSD, FreeBSD 2.2, Solaris 8, Linux 2.3.99pre1, glibc 2.2, NetBSD 1.5, OpenBSD 2.9, `AIX` 5.1.

## Fallos

Antes de Linux 2.6.21, `mincore()` no devolvía información correcta para mapeos `MAP_PRIVATE` ni para mapeos no lineales (establecidas usando `remap_file_pages(2)`).

## Véase también

`fincore(1)`, `madvise(2)`, `mlock(2)`, `mmap(2)`, `posix_fadvise(2)`, `posix_madvise(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
