# KEYCTL_RESTRICT_KEYRING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_RESTRICT_KEYRING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_RESTRICT_KEYRING.2const`; SHA-256 `a81da2a046e84ed8c9f2fb0330a026c474a1740f17054b16769271441a81688e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`KEYCTL_RESTRICT_KEYRING` - restringir las claves que pueden enlazarse a un llavero

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, KEYCTL_RESTRICT_KEYRING, key_serial_t keyring,
             const char *_Nullable type, const char *restriction);
```

## Descripción

Aplica una restricción de enlace de claves al llavero cuyo identificador se proporciona en `keyring`. El invocante debe tener permiso `setattr` sobre la clave. Si `type` es `NULL`, se bloquea cualquier intento de añadir una clave al llavero. De lo contrario, `type` apunta a una cadena con el nombre de tipo de clave, y `restriction` apunta a una cadena que describe la restricción específica de ese tipo. Desde Linux 4.12, solo están definidas restricciones para el tipo `"asymmetric"`:

`builtin_trusted`

: Permite únicamente claves firmadas por una clave enlazada al llavero incorporado (`.builtin_trusted_keys`).

`builtin_and_secondary_trusted`

: Permite únicamente claves firmadas por una clave enlazada al llavero secundario (`.secondary_trusted_keys`) o, por extensión, por una clave de un llavero incorporado, puesto que este está enlazado al secundario.

`key_or_keyring:key`

`key_or_keyring:key:chain`

: Si `key` identifica una clave del tipo `"asymmetric"`, solo se permiten claves firmadas por dicha clave.

: Si `key` identifica un llavero, solo se permiten claves firmadas por una clave enlazada a ese llavero.

: Si se especifica el sufijo literal `:chain`, también se permiten las claves firmadas por claves enlazadas al llavero de destino (el llavero identificado en el argumento `keyring`).

Solo se puede establecer una restricción una vez para el llavero especificado; una vez establecida no puede sustituirse.

## Valor de retorno

En caso de éxito se devuelve 0.

En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EDEADLK`

: La restricción de llavero solicitada produciría un ciclo.

`EEXIST`

: El llavero `keyring` ya tiene una restricción establecida.

`ENOENT`

: El tipo proporcionado en el argumento `type` no admite establecer restricciones de enlace de claves.

`EOPNOTSUPP`

: `type` era `"asymmetric"` y la clave especificada por la restricción dada en `restriction` tiene un tipo distinto de `"asymmetric"` y `"keyring"`.

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_restrict_keyring(3)`.

## Estándares

Linux.

## Historia

Linux 4.12.

## Véase también

`keyctl(2)`, `keyctl_restrict_keyring(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
