# KEYCTL_ASSUME_AUTHORITY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_ASSUME_AUTHORITY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_ASSUME_AUTHORITY.2const`; SHA-256 `3409563ee23b18d1a486e76baebf63339a87e6cb5dfd3ccdf78e50ba684eb069`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_ASSUME_AUTHORITY` - asumir la autoridad para instanciar una clave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_ASSUME_AUTHORITY, key_serial_t key);
```

## Descripción

Asume (o abandona) la autoridad del hilo invocante para instanciar una clave.

El argumento `key` indica un identificador de clave distinto de cero para asumir la autoridad, o 0 para abandonarla.

Si `key` no es cero, identifica una clave aún no instanciada sobre la que se desea asumir autoridad. La clave puede instanciarse mediante `KEYCTL_INSTANTIATE(2const)`, `KEYCTL_INSTANTIATE_IOV(2const)`, `KEYCTL_REJECT(2const)` o `KEYCTL_NEGATE(2const)`. Una vez instanciada la clave, el hilo abandona automáticamente la autoridad para instanciarla.

Solo puede asumirse la autoridad sobre una clave si está presente en los llaveros del hilo invocante la clave de autorización asociada a la clave especificada. (En otras palabras, la operación `KEYCTL_ASSUME_AUTHORITY` solo está disponible desde un programa del tipo `request-key(8)`; véase `request_key(2)` para una explicación de su uso.) El invocante debe tener permiso `search` sobre la clave de autorización.

Si la clave especificada tiene una clave de autorización correspondiente, se devuelve el identificador de esta última. Puede leerse la clave de autorización mediante `KEYCTL_READ(2const)` para obtener los datos de petición pasados a `request_key(2)`.

Si el identificador dado en `key` es 0, se abandona la autoridad actualmente asumida y se devuelve 0.

El mecanismo `KEYCTL_ASSUME_AUTHORITY` permite que un programa como `request-key(8)` asuma la autoridad necesaria para instanciar una clave nueva, todavía no instanciada, que se creó como consecuencia de una llamada a `request_key(2)`. Para más información, véanse `request_key(2)` y el archivo fuente del kernel `Documentation/security/keys/request-key.rst`.

## Valor de retorno

En caso de éxito se devuelve 0 si se dio un identificador 0, o el identificador de la clave de autorización correspondiente si se dio un identificador distinto de cero.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_assume_authority(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Véase también

`keyctl(2)`, `keyctl_assume_authority(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
