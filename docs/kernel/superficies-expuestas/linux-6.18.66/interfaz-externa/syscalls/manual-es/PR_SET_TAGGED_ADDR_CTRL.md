# PR_SET_TAGGED_ADDR_CTRL(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_TAGGED_ADDR_CTRL.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_TAGGED_ADDR_CTRL.2const`; SHA-256 `33a7fca3c98624707d69dee985fdde6a5d86ee1c86406f1ffabaabc38021816a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_TAGGED_ADDR_CTRL` - soporte de control para pasar direcciones de usuario-espacio etiquetadas al núcleo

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

Controles de soporte para pasar direcciones de usuario-espacio etiquetadas al núcleo (es decir, direcciones donde bits 56—63 no son todos cero).

El nivel de soporte es seleccionado por `support`, que puede ser uno de los siguientes:

`0L`

: Las direcciones que se transmiten con el propósito de ser desestimadas por el núcleo deben ser sin etiquetar.

`PR_TAGGED_ADDR_ENABLE`

: Las direcciones que se transmiten con el fin de ser desestimadas por el núcleo pueden ser etiquetadas, con las excepciones que se resumen a continuación.

En caso de éxito, el modo especificado en `mode` se establece para el hilo invocante.

Si `prctl(PR_SET_TAGGED_ADDR_CTRL, 0L, 0L, 0L, 0L)` falla con `EINVAL`, entonces todas las direcciones pasan al núcleo deben ser sin etiquetar.

Independientemente de qué modo se establece, las direcciones transmitidas a ciertas interfaces siempre deben ser sin etiquetar:

•

: `brk(2)`, `mmap(2)`, `shmat(2)`, `shmdt(2)`, y el argumento `new_address` de `mremap(2)`.

: (Prior a Linux 5.6 estas direcciones seleccionadas etiquetadas, pero el comportamiento puede no ser lo que esperas. No confías en ello.)

•

: interfaces “polymorfos” que aceptan punteros a tipos arbitrarios lanzados a un *void ** u otro tipo genérico, específicamente `prctl()`, `ioctl(2)`, y en general `setsockopt(2)` (sólo ciertas opciones específicas `setsockopt(2)` permiten direcciones etiquetadas).

Esta lista de exclusiones puede reducirse al pasar de una versión del kernel a otra versión del kernel. Si bien el kernel puede hacer algunas garantías por razones de compatibilidad atrasadas, para los propósitos de nuevo software el efecto de pasar direcciones etiquetadas a estas interfaces no es especificado.

El modo establecido por esta llamada se hereda a través de `fork(2)` y `clone(2)`. El modo se reinicia por `execve(2)` a 0 (es decir, direcciones etiquetadas no permitidas en el usuario/carne `ABI`).

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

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

Esta llamada está destinada principalmente para el uso por el entorno de tiempo de ejecución. Una exitosa llamada `PR_SET_TAGGED_ADDR_CTRL` en otro lugar puede chocar el proceso invocante. Las condiciones para utilizarlo son seguras y dependientes del sistema. No lo use a menos que sepa lo que está haciendo.

## Véase también

`prctl(2)`, `PR_SET_TAGGED_ADDR_CTRL(2const)`

Para más información, consulte el archivo fuente del núcleo `Documentation/arm64/tagged-address-abi.rst`.
