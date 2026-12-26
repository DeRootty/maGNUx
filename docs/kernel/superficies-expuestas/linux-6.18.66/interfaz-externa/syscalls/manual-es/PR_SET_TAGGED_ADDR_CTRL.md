# PR_SET_TAGGED_ADDR_CTRL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TAGGED_ADDR_CTRL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TAGGED_ADDR_CTRL.2const`; SHA-256 `33a7fca3c98624707d69dee985fdde6a5d86ee1c86406f1ffabaabc38021816a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_TAGGED_ADDR_CTRL` - controlar la admisión de direcciones etiquetadas del espacio de usuario que se pasan al núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_TAGGED_ADDR_CTRL, long mode, 0L, 0L, 0L);
```

## Descripción

Controla la admisión de direcciones etiquetadas del espacio de usuario que se pasan al núcleo (es decir, direcciones cuyos bits 56 a 63 no son todos cero).

El nivel de admisión se selecciona mediante el argumento que el original denomina `support` (aunque en la sinopsis y el resto de la página figura como `mode`), que puede tomar uno de los valores siguientes:

`0L`

: Las direcciones que se pasan para que el núcleo las desreferencie deben carecer de etiqueta.

`PR_TAGGED_ADDR_ENABLE`

: Las direcciones que se pasan para que el núcleo las desreferencie pueden estar etiquetadas, con las excepciones que se resumen a continuación.

En caso de éxito, el modo especificado en `mode` se establece para el hilo invocante.

Si `prctl(PR_SET_TAGGED_ADDR_CTRL, 0L, 0L, 0L, 0L)` falla con `EINVAL`, entonces todas las direcciones que se pasan al núcleo deben carecer de etiqueta.

Independientemente del modo establecido, las direcciones que se pasan a determinadas interfaces deben carecer siempre de etiqueta:

•

: `brk(2)`, `mmap(2)`, `shmat(2)`, `shmdt(2)`, y el argumento `new_address` de `mremap(2)`.

: (Antes de Linux 5.6 aceptaban direcciones etiquetadas, pero su comportamiento podría no ser el esperado. No se debe confiar en ello.)

•

: interfaces «polimórficas» que aceptan punteros a tipos arbitrarios convertidos a `void *` u otro tipo genérico, concretamente `prctl()`, `ioctl(2)` y, en general, `setsockopt(2)` (solo determinadas opciones específicas de `setsockopt(2)` permiten direcciones etiquetadas).

Esta lista de exclusiones puede reducirse al pasar de una versión del núcleo a otra posterior. Aunque el núcleo puede ofrecer ciertas garantías por compatibilidad con versiones anteriores, para el software nuevo no está especificado el efecto de pasar direcciones etiquetadas a esas interfaces.

El modo establecido por esta llamada se hereda a través de `fork(2)` y `clone(2)`. `execve(2)` restablece el modo a 0 (es decir, no se permiten direcciones etiquetadas en la ABI entre el espacio de usuario y el núcleo).

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EINVAL`

: `mode` es inválido o no soportado.

`EINVAL`

: Esta función está deshabilitada a través de `/proc/sys/abi/tagged_addr_disabled`.

## Archivos

`/proc/sys/abi/tagged_addr_disabled`

## Estándares

Linux. arm64 solamente.

## Historia

Linux 5.4 (arm64).

## Advertencias

Esta llamada está destinada principalmente al entorno de ejecución. Una llamada a `PR_SET_TAGGED_ADDR_CTRL` que tenga éxito fuera de ese contexto puede provocar el fallo del proceso invocante. Las condiciones para utilizarla de forma segura son complejas y dependen del sistema. No la utilice a menos que sepa lo que está haciendo.

## Véase también

`prctl(2)`, `PR_SET_TAGGED_ADDR_CTRL(2const)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arm64/tagged-address-abi.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
