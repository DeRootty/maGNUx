# KEYCTL_GET_SECURITY(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_GET_SECURITY.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_GET_SECURITY.2const`; SHA-256 `cc0c71465103c007b3ac411cfc2243d1f584b4833d43b257a5be6c9f93997df2`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`KEYCTL_GET_SECURITY` - manipular el mecanismo de gestión de claves del kernel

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

: Obtiene la etiqueta de seguridad del `LSM` (módulo de seguridad de Linux) de la clave especificada.

El identificador de la clave cuya etiqueta de seguridad se quiere obtener se especifica en `key`. La etiqueta de seguridad, terminada por un byte nulo, se deposita en el búfer apuntado por `buf`; el tamaño del búfer se indica en `n`.

Si `buf` es `NULL` o el tamaño especificado en `n` es demasiado pequeño, se devuelve el tamaño completo de la cadena de la etiqueta, incluido el byte nulo final, sin copiar nada al búfer.

El invocante debe tener permiso `view` sobre la clave especificada.

La cadena de la etiqueta adopta el formato apropiado para el `LSM` activo. Por ejemplo, con SELinux, podría ser:

```
unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023
```

Si no hay ningún `LSM` activo, se deposita una cadena vacía en el búfer.

## Valor de retorno

En caso de éxito se devuelve el tamaño de la cadena de la etiqueta de seguridad del `LSM`, incluido el byte nulo final, independientemente del tamaño del búfer proporcionado.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_get_security(3)`.

## Estándares

Linux.

## Historia

Linux 2.6.26.

## Véase también

`keyctl(2)`, `keyctl_get_security(3)`, `keyctl_get_security_alloc(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
