# KEYCTL_SET_REQKEY_KEYRING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SET_REQKEY_KEYRING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Establece el llavero predeterminado al que se vincularán las claves solicitadas implícitamente para este hilo y devuelve la configuración anterior. Las solicitudes implícitas de claves son las realizadas por componentes internos del núcleo, como puede ocurrir al abrir archivos en un sistema de archivos AFS o NFS. Establecer el llavero predeterminado también afecta a las solicitudes de claves desde el espacio de usuario; véase `request_key(2)`.

El argumento `op` debe contener uno de los siguientes valores, para especificar el nuevo llavero por defecto:

`KEY_REQKEY_DEFL_NO_CHANGE`

: No cambie el llavero predeterminado. Esto se puede utilizar para descubrir el llavero predeterminado actual (sin cambiarlo).

`KEY_REQKEY_DEFL_DEFAULT`

: Selecciona el comportamiento predeterminado: usar el llavero específico del hilo si existe; en su defecto, el del proceso si existe; en su defecto, el de la sesión si existe; en su defecto, el llavero de sesión específico del UID; y, finalmente, el específico del usuario.

`KEY_REQKEY_DEFL_THREAD_KEYRING`

: Utilice el llavero específico de hilo (`thread-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_PROCESS_KEYRING`

: Utilice el llavero específico del proceso (`process-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_SESSION_KEYRING`

: Utilice el llavero específico de sesión (`session-keyring(7)`) como el nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_USER_KEYRING`

: Utiliza el llavero específico del UID (`user-keyring(7)`) como nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_USER_SESSION_KEYRING`

: Utiliza el llavero de sesión específico del UID (`user-session-keyring(7)`) como nuevo llavero predeterminado.

`KEY_REQKEY_DEFL_REQUESTOR_KEYRING` (desde Linux 2.6.29)

: Usa el llavero del solicitante.

Todos los demás valores son inválidos.

El proceso hijo creado por `fork(2)` hereda la configuración controlada por esta operación, y esta se conserva al ejecutar `execve(2)`.

## Valor de retorno

En caso de éxito, devuelve el identificador de la configuración anterior del llavero predeterminado al que se vinculaban las claves solicitadas implícitamente (el original indica uno de `KEY_REQKEY_DEFL_USER_*`).

> **Reserva de cotejo:** el original restringe aquí el patrón de constantes devueltas a `KEY_REQKEY_DEFL_USER_*`, aunque en la descripción enumera otras configuraciones posibles. Se conserva esa discrepancia para contrastarla, sin deducir de ella restricciones adicionales.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_set_reqkey_keyring(3)`

## Estándares

Linux.

## Historia

Linux 2.6.13.

## Véase también

`keyctl(2)`, `keyctl_set_reqkey_keyring(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
