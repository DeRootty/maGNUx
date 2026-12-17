# getrandom(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getrandom.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Theodore Ts'o <tytso@mit.edu>; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getrandom.2`; SHA-256 `ee1629873f274b274a5ca5d0f90cb09aa9f9a8a5b24ee2aff1fe4d0de11badae`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`getrandom` - obtener una serie de bytes aleatorios

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/random.h>
```

```
ssize_t getrandom(size_t size;
                  void buf[size], size_t size, unsigned int flags);
```

## Descripción

La llamada al sistema `getrandom()` llena el búfer apuntado por `buf` con hasta `size` bytes aleatorios. Estos bytes pueden utilizarse para sembrar generadores de números aleatorios de espacio-usuario o para propósitos criptográficos.

Por defecto, `getrandom()` dibuja entropy desde la fuente `urandom` (es decir, la misma fuente que el dispositivo `/dev/urandom`).Este comportamiento puede ser cambiado a través del argumento `flags`.

Si la fuente `urandom` ha sido inicializada, las lecturas de hasta 256 bytes siempre devolverán tantos bytes como se solicite y no serán interrumpidas por señales. Ninguna de estas garantías se aplican para tamaños de buffer más grandes. Por ejemplo, si la llamada es interrumpida por un manipulador de señal, puede devolver un búfer parcialmente lleno, o fallar con el error `EINTR`.

Si la fuente `urandom` aún no se ha inicializado, entonces `getrandom()` bloqueará, a menos que `GRND_NONBLOCK` se especifique en `flags`.

El argumento `flags` es una máscara de bits que puede contener cero o más de los siguientes valores ORDados juntos:

`GRND_RANDOM`

: Si se establece este bit, los bytes aleatorios se extraen de la fuente `random` (es decir, la misma fuente que el dispositivo `/dev/random`) en lugar de la fuente `urandom`. La fuente `random` es limitada en base a la entropía que se puede obtener a partir del ruido ambiental. Si el número de bytes disponibles en la fuente `random` es menor de lo solicitado en `size`, la llamada devuelve sólo los bytes aleatorios disponibles. Si no hay bytes aleatorios disponibles, el comportamiento depende de la presencia de `GRND_NONBLOCK` en el argumento `flags`.

`GRND_NONBLOCK`

: Por defecto, cuando se lee desde la fuente `random`, `getrandom()` bloques si no hay bytes aleatorios disponibles, y cuando se lee desde la fuente `urandom`, bloquea si la piscina entropy aún no ha sido inicializada. Si se establece el indicador `GRND_NONBLOCK`, entonces `getrandom()` no bloquea en estos casos, pero en lugar de inmediato vuelve -1 con `errno` set a `EAGAIN`.

## Valor de retorno

En cuanto al éxito, `getrandom()` devuelve el número de bytes que fueron copiados al búfer `buf`. Esto puede ser inferior al número de bytes solicitados por medio de `size` si `GRND_RANDOM` se especificó en `flags` y insuficiente entropía estaba presente en el `random` fuente o la llamada al sistema fue interrumpida por una señal.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: La entropía solicitada no estaba disponible, y `getrandom()` habría bloqueado si no se hubiera fijado el indicador `GRND_NONBLOCK`.

`EFAULT`

: La dirección a la que se refiere `buf` está fuera del espacio de dirección accesible.

`EINTR`

: La llamada fue interrumpida por un manipulador de señal; vea la descripción de cómo se interrumpen `read(2)` llamadas en dispositivos "lentos" se manejan con y sin el indicador `SA_RESTART` en la página de `signal(7)` hombre.

`EINVAL`

: Se especificó un indicador inválida en `flags`.

`ENOSYS`

: La función de envoltura glibc para `getrandom()` determinó que el núcleo subyacente no implementa esta llamada al sistema.

## Estándares

Linux.

## Historia

Linux 3.17, glibc 2.25.

## Notas

Para una visión general y comparación de las diversas interfaces que pueden utilizarse para obtener aleatoriedad, véase `random(7)`.

A diferencia de `/dev/random` y `/dev/urandom`, `getrandom()` no implica el uso de los nombres de ruta o descriptores de archivos. Por lo tanto, `getrandom()` puede ser útil en casos en los que `chroot(2)` hace invisibles `/dev` pathnames, y donde una aplicación (por ejemplo, un daemon durante el inicio) cierra un descriptor de archivos para uno de estos archivos que fue abierto por una biblioteca.

### Número máximo de bytes devueltos

En Linux 3.19 se aplican los siguientes límites:

•

: Al leer desde la fuente `urandom`, un máximo de 32Mi-1 bytes es devuelto por una sola llamada a `getrandom()` en sistemas donde `int` tiene un tamaño de 32 bits.

•

: Al leer de la fuente `random`, se devuelve un máximo de 512 bytes.

### Interrupción por un manipulador de señal

Al leer desde la fuente `urandom` (`GRND_RANDOM` no está set), `getrandom()` bloqueará hasta que se haya inicializado la piscina entropía (a menos que se especifique el indicador `GRND_NONBLOCK`). Si se solicita leer un gran número de bytes (más que 256), `getrandom()` bloqueará hasta que esos bytes hayan sido generados y transferidos de memoria del núcleo a `buf`. Al leer desde la fuente `random` (`GRND_RANDOM` está activada), `getrandom()` bloqueará hasta que algunos bytes aleatorios estén disponibles (a menos que se especifique el indicador `GRND_NONBLOCK`).

El comportamiento cuando una llamada a `getrandom()` que se bloquea mientras se lee desde la fuente `urandom` es interrumpida por un manipulador de señal depende del estado de inicialización del buffer entropy y del tamaño de la solicitud, `size`. Si la entropía no se inicializa todavía, entonces la llamada falla con el error `EINTR`. Si se ha inicializado la piscina entropy y el tamaño de la solicitud es grande (`size` √≥ 256), la llamada tiene éxito, devolviendo un búfer parcialmente lleno, o falla con el error `EINTR`. Si la piscina entropy ha sido inicializada y el tamaño de la solicitud es pequeño (`size` <= 256), entonces `getrandom()` no fallará con `EINTR`.

Al leer de la fuente `random`, bloquear las solicitudes de cualquier tamaño puede ser interrumpido por un manipulador de señal (la llamada falla con el error `EINTR`).

Utilizar `getrandom()` para leer pequeños búferes (traducido= 256 bytes) de la fuente `urandom` es el modo preferido de uso.

El tratamiento especial de los pequeños valores de `size` fue diseñado para la compatibilidad con el `getentropy(3)` de OpenBSD, que hoy es apoyado por glibc.

El usuario de `getrandom()` debe comprobar siempre el valor de retorno, para determinar si se produjo un error o menos bytes de lo solicitado fueron devueltos. En el caso en que `GRND_RANDOM` no se especifica y `size` es menos o igual a 256, un retorno de menos bytes de lo solicitado nunca debe ocurrir, pero el programador cuidadoso comprobará por esto de todos modos!

## Fallos

En Linux 3.19, existe el siguiente error:

•

: Dependiendo de `CPU` carga, `getrandom()` no reacciona a interrupciones antes de leer todos los bytes solicitados.

## Véase también

`getentropy(3)`, `random(4)`, `urandom(4)`, `random(7)`, `signal(7)`
