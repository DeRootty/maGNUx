# KEYCTL_SET_TIMEOUT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SET_TIMEOUT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SET_TIMEOUT.2const`; SHA-256 `ab012f5c0a9050388f0dd37fdc42fd854e402d656037a183bffef171a0310993`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SET_TIMEOUT` - establecer el temporizador de caducidad de una clave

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

Establece un plazo de caducidad para una clave.

El identificador de la clave se especifica en `key`. El valor del plazo, en segundos a partir del instante actual, se especifica en `t`. El plazo se mide con el reloj de tiempo real.

Especificar un plazo de 0 elimina cualquier plazo previamente establecido para la clave.

El archivo `/proc/keys` muestra el tiempo restante hasta la caducidad de cada clave. (Es la única forma de averiguar el plazo de una clave.)

El invocante debe tener el permiso `setattr` sobre la clave o poseer un testigo de autorización de instanciación de la clave (véase `request_key(2)`).

Una vez vencido el plazo, la clave y todos sus enlaces serán recogidos automáticamente por el recolector de objetos sin uso. Los intentos posteriores de acceder a la clave fallarán con el error `EKEYEXPIRED`.

Esta operación no puede utilizarse para fijar plazos de claves revocadas, caducadas o instanciadas negativamente.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_set_timeout(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Véase también

`keyctl(2)`, `keyctl_set_timeout(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
