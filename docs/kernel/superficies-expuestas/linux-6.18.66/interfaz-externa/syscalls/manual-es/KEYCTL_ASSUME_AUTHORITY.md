# KEYCTL_ASSUME_AUTHORITY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_ASSUME_AUTHORITY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_ASSUME_AUTHORITY.2const`; SHA-256 `3409563ee23b18d1a486e76baebf63339a87e6cb5dfd3ccdf78e50ba684eb069`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_ASSUME_AUTHORITY` - asumir la autoridad para instantánear una clave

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

Asuma (o sumerja) la autoridad para el hilo invocante para instantánear una llave.

El argumento `key` especifica un ID clave no cero para asumir autoridad, o el valor 0 para la autoridad de buceo.

Si `key` es nozero, entonces especifica el ID de una clave no incitada para la cual se debe asumir la autoridad. Esa clave puede ser instantánea utilizando uno de `KEYCTL_INSTANTIATE(2const)`, `KEYCTL_INSTANTIATE_IOV(2const)`, `KEYCTL_REJECT(2const)`, o `KEYCTL_NEGATE(2const)`. Una vez que la clave ha sido instantánea, el hilo se desvía automáticamente de la autoridad para instantáneaizar la clave.

La autoridad sobre una clave sólo puede asumirse si el hilo invocante tiene presente en sus llaveros la clave de autorización que está asociada con la clave especificada. (En otras palabras, la operación `KEYCTL_ASSUME_AUTHORITY` está disponible sólo desde un programa de estilo `request-key(8)`; véase `request_key(2)` para una explicación de cómo se utiliza esta operación.) El callador debe tener permiso `search` en la clave de autorización.

Si la clave especificada tiene una clave de autorización que coincide, entonces se devuelve el ID de esa clave. La clave de autorización se puede leer (`KEYCTL_READ(2const)`) para obtener la información de llamada que se transmite a `request_key(2)`.

Si el ID dado en `key` es 0, entonces la autoridad actualmente asumida es despejada (divested), y el valor 0 es devuelto.

El mecanismo `KEYCTL_ASSUME_AUTHORITY` permite un programa como `request-key(8)` asumir la autoridad necesaria para instantánear una nueva clave no inventantiada que fue creada como consecuencia de una llamada a `request_key(2)`. Para más información, consulte `request_key(2)` y el archivo fuente del núcleo `Documentation/security/keys/request-key.rst`.

## Valor de retorno

En caso de éxito, ya sea 0, si el ID dado fue 0, o el ID de la clave de autorización que coincida con la clave especificada, si se proporcionó un ID clave no cero.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_assume_authority(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Véase también

`keyctl(2)`, `keyctl_assume_authority(3)`
