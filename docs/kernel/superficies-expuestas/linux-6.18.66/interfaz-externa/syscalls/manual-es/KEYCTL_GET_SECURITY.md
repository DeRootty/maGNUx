# KEYCTL_GET_SECURITY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_GET_SECURITY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_GET_SECURITY.2const`; SHA-256 `cc0c71465103c007b3ac411cfc2243d1f584b4833d43b257a5be6c9f93997df2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_GET_SECURITY` - manipular la instalación clave de gestión del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(size_t n;
             SYS_keyctl, KEYCTL_GET_SECURITY, key_serial_t key,
             char buf[_Nullable n], size_t n);
```

## Descripción

`KEYCTL_GET_SECURITY` (desde Linux 2.6.26)

: Obtener la etiqueta de seguridad `LSM` (Linux Security Module) de la llave especificada.

El ID de la clave cuya etiqueta de seguridad debe ser traída se especifica en `key`. La etiqueta de seguridad (terminada por un byte null) se colocará en el búfer apuntado por `buf` argumento; el tamaño del búfer debe ser proporcionado en `n`.

Si `buf` se especifica como `NULL` o el tamaño de búfer especificado en `n` es demasiado pequeño, el tamaño completo de la cadena de etiqueta de seguridad (incluyendo el byte null terminante) se devuelve como resultado de la función, y nada se copia al búfer.

El callador debe tener permiso `view` en la llave especificada.

La cadena de etiqueta de seguridad devuelta se entregará en un formulario apropiado para la `LSM` en vigor. Por ejemplo, con SELinux, puede parecer:

```
unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
```

Si no `LSM` está actualmente en vigor, entonces una cadena vacía se coloca en el búfer.

## Valor de retorno

En caso de éxito, el tamaño de la cadena `LSM` de etiquetas de seguridad (incluyendo el byte null terminante), independientemente del tamaño de búfer proporcionado.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_get_security(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.26.

## Véase también

`keyctl(2)`, `keyctl_get_security(3)`, `keyctl_get_security_alloc(3)`
