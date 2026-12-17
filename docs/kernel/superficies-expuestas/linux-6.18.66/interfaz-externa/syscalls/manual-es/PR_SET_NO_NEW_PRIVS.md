# PR_SET_NO_NEW_PRIVS(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_SET_NO_NEW_PRIVS.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_SET_NO_NEW_PRIVS.2const`; SHA-256 `1284b2cc9fdbf9f3054ebe2da7aeeadd7589b72e21ba8e8c713e80b69c9974e4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_SET_NO_NEW_PRIVS` - establecer el atributo de llamada `no_new_privs`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
int prctl(PR_SET_NO_NEW_PRIVS, 1L, 0L, 0L, 0L);
```

## Descripción

Establecer el atributo `no_new_privs` del hilo invocante. Con `no_new_privs` configurado a 1, `execve(2)` promete no conceder privilegios para hacer cualquier cosa que no pudiera haberse hecho sin la llamada `execve(2)` (por ejemplo, renderizando los bits de modo set-user-ID y set-group-ID, y capacidades de archivo no funcionales).

Una vez establecido, el atributo `no_new_privs` no puede ser desactivado. El ajuste de este atributo es heredado por niños creados por `fork(2)` y `clone(2)`, y conservado a través de `execve(2)`.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: El segundo argumento no es igual a `1L`.

## Archivos

`/proc/`pid`/status`

: Desde Linux 4.10, el valor del atributo `no_new_privs` de un hilo se puede ver a través del campo `NoNewPrivs` en este archivo.

## Estándares

Linux.

## Historia

Linux 3.5.

## Véase también

`prctl(2)`, `PR_GET_NO_NEW_PRIVS(2const)`, `seccomp(2)`

Para más información, consulte el archivo fuente del núcleo `Documentation/userspace-api/no_new_privs.rst`.
