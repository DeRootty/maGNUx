# KEYCTL_SESSION_TO_PARENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_SESSION_TO_PARENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_SESSION_TO_PARENT.2const`; SHA-256 `a6737a50e11b5f54ec5be31fc451ede4d722c56e92aa9bbf7781fd3c8810cc8c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`KEYCTL_SESSION_TO_PARENT` - establecer el proceso de sesión de los padres clavering

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_SESSION_TO_PARENT);
```

## Descripción

Sustitúyase la sesión clave a la que se suscribe la `parent` del proceso de convocatoria con la sesión clave del proceso de convocatoria.

La llave se reemplazará en el proceso padre en el punto en que el padre transiciones del espacio del núcleo al espacio del usuario.

La llave debe existir y debe conceder al callador `link` el proceso padre debe ser unificado y tener la misma propiedad efectiva que este proceso y no debe ser establecido-usuario-ID o grupo-ID. `UID` de la sesión existente del proceso padre llave (f tiene uno), así como el `UID` la sesión del callador que llave mucho coincide con la eficacia del callador `UID`.

El hecho de que sea el proceso padre afectado por esta operación permite un programa como la cáscara para iniciar un proceso infantil que utiliza esta operación para cambiar el llavero de sesión de la cáscara. (Esto es lo que hace el comando `keyctl(1)` `new_session`).

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: Todos los UIDs (GIDs) del proceso padre no coinciden con el efectivo `UID` (`GID`) del proceso de convocatoria.

`EPERM`

: El `UID` de la sesión existente de los padres llavero o el `UID` de la sesión de la persona llamada no coincidía con el efectivo `UID` del destinatario.

`EPERM`

: El proceso padre no está preparado para un solo hilo.

`EPERM`

: El proceso padre es `init(1)` o un hilo de núcleo.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_session_to_parent(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.32.

## Véase también

`keyctl(2)`, `keyctl_session_to_parent(3)`
