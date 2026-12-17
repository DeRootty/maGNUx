# KEYCTL_SET_TIMEOUT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SET_TIMEOUT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SET_TIMEOUT.2const`; SHA-256 `ab012f5c0a9050388f0dd37fdc42fd854e402d656037a183bffef171a0310993`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SET_TIMEOUT` - establecer el temporizador de caducidad en una llave

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_SET_TIMEOUT, key_serial_t key, time_t t);
```

## Descripción

Ponga un tiempo en una llave.

El ID de la clave se especifica en `key`. El valor de timeout, en segundos del tiempo actual, se especifica en `t`. El tiempo de salida se mide contra el reloj en tiempo real.

Especificar el valor de tiempo de salida como 0 aclara cualquier tiempo de tiempo existente en la clave.

El archivo `/proc/keys` muestra el tiempo restante hasta que cada clave expira. (Este es el único método de descubrir el tiempo de salida en una clave.)

El callador debe tener el permiso `setattr` en la llave o mantener una autorización de instantánea para la llave (ver `request_key(2)`).

La clave y cualquier enlace a la clave serán automáticamente basura recolectada después de que el tiempo de salida caduca. Los intentos posteriores de acceder a la clave entonces fallarán con el error `EKEYEXPIRED`.

Esta operación no puede utilizarse para fijar los plazos en las teclas revocadas, caducadas o instantáneas negativamente.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_set_timeout(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Véase también

`keyctl(2)`, `keyctl_set_timeout(3)`
