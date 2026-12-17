# KEYCTL_SET_REQKEY_KEYRING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SET_REQKEY_KEYRING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SET_REQKEY_KEYRING.2const`; SHA-256 `70417aa87df0f0b9fce8813c7d6ada132510733df012ec0dea17667a41810c25`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_SET_REQKEY_KEYRING` - establecer el llavero de destino implícito

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_SET_REQKEY_KEYRING, int op);
```

## Descripción

Establecer el llavero predeterminado a que se solicitarán las claves implícitamente se vincularán para este hilo, y devolver el ajuste anterior. Las solicitudes de clave implícitas son las realizadas por componentes del núcleo interno, como puede ocurrir cuando, por ejemplo, abrir archivos en un sistema de archivos `AFS` o `NFS`. La configuración del llavero predeterminado también tiene un efecto al solicitar una llave desde el espacio de usuario; ver `request_key(2)` para detalles.

El argumento `op` debe contener uno de los siguientes valores, para especificar el nuevo llavero por defecto:

`KEY_REQKEY_DEFL_NO_CHANGE`

: No cambie el llavero predeterminado. Esto se puede utilizar para descubrir el llavero predeterminado actual (sin cambiarlo).

`KEY_REQKEY_DEFL_DEFAULT`

: Esto selecciona el comportamiento predeterminado, que es utilizar el llavero específico de hilo si hay uno, de lo contrario el llavero de proceso específico si hay uno, de lo contrario el llavero de sesión si hay uno, de lo contrario el llavero de sesión `UID` específico, de lo contrario el llavero específico del usuario.

`KEY_REQKEY_DEFL_THREAD_KEYRING`

: Utilice el llavero específico de hilo (`thread-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_PROCESS_KEYRING`

: Utilice el llavero específico del proceso (`process-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_SESSION_KEYRING`

: Utilice el llavero específico de sesión (`session-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_USER_KEYRING`

: Utilice el teclado `UID`-specific (`user-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_USER_SESSION_KEYRING`

: Utilice el teclado `UID`-specific session (`user-session-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_REQUESTOR_KEYRING` (desde Linux 2.6.29)

: Usa el llavero del solicitante.

Todos los demás valores son inválidos.

El entorno controlado por esta operación es heredado por el niño de `fork(2)` y conservado a través de `execve(2)`.

## Valor de retorno

En cuanto al éxito, se vincularon el ID de la llave predeterminada anterior a la que se solicitaron las llaves (uno de `KEY_REQKEY_DEFL_USER_`*).

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_set_reqkey_keyring(3)`

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Véase también

`keyctl(2)`, `keyctl_set_reqkey_keyring(3)`
