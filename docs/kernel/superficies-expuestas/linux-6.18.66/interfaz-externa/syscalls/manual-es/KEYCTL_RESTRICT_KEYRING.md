# KEYCTL_RESTRICT_KEYRING(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_RESTRICT_KEYRING.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_RESTRICT_KEYRING.2const`; SHA-256 `a81da2a046e84ed8c9f2fb0330a026c474a1740f17054b16769271441a81688e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`KEYCTL_RESTRICT_KEYRING` - restringir las teclas que pueden estar vinculadas a una llave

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

Aplicar una restricción de enlace clave a la llave con el ID proporcionado en `keyring`. El que llama debe haber `setattr` permiso en la llave. `type` es `NULL`, cualquier intento de añadir una llave a la llave está bloqueada; de lo contrario contiene un puntero a una cadena con un nombre de tipo clave y `restriction` contiene un puntero a cadena que describe la restricción específica del tipo. 4.12, sólo el tipo "asymmetric" tiene restricciones definidas:

`builtin_trusted`

: Permite solamente llaves que se firman por una llave vinculada a la llave incorporada ("`builtin_trusted_keys`").

`builtin_and_secondary_trusted`

: Permite solamente llaves que se firman por una llave vinculada a la llave secundaria ("`secondary_trusted_keys`") o, por extensión, una llave en un llavero incorporado, ya que ésta está vinculada a la primera.

`key_or_keyring:`*key*

`key_or_keyring:`*key***:chain**

: Si `key` especifica el ID de una clave de tipo "asymmetric", entonces sólo se permiten las claves que están firmadas por esta clave.

: Si `key` especifica el ID de una llave, sólo se admiten las claves que se firman por una llave vinculada a esta llave.

: Si se especifica ":chain", se permiten también las claves que se firman por una clave vinculada al llavero de destino (es decir, el llavero con el ID especificado en el argumento `keyring`).

Tenga en cuenta que una restricción puede configurarse sólo una vez para el llavero especificado; una vez que se establece una restricción, no puede ser sobrescribida.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EDEADLK`

: La restricción solicitada de claves daría lugar a un ciclo.

`EEXIST`

: `keyring` ya tiene un set de restricción.

`ENOENT`

: El tipo proporcionado en `type` argument no soporta establecer restricciones clave de enlace.

`EOPNOTSUPP`

: `type` era "asymmetric", y la clave especificada en la especificación de restricción proporcionada en `restriction` tiene tipo distinto a "asymmetric" o "keyring".

## Versiones

En la biblioteca `libkeyutils` se proporciona un envoltorio: `keyctl_restrict_keyring(3)`.

## Estándares

Linux.

## Historia

Linux 4.12.

## Véase también

`keyctl(2)`, `keyctl_restrict_keyring(3)`
