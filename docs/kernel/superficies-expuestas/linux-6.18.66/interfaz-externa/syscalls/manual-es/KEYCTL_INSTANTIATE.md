# KEYCTL_INSTANTIATE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_INSTANTIATE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_INSTANTIATE.2const`; SHA-256 `c11c890d7a3656fc275bc19ac0655e8855642a7f543b622cf08d2b53e28e529a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`KEYCTL_INSTANTIATE, KEYCTL_INSTANTIATE_IOV, KEYCTL_NEGATE, KEYCTL_REJECT` - funciones clave de instantánea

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
             SYS_keyctl, KEYCTL_INSTANTIATE, key_serial_t key,
             const void payload[n], size_t n,
             key_serial_t keyring);
long syscall(size_t n;
             SYS_keyctl, KEYCTL_INSTANTIATE_IOV, key_serial_t key,
             const struct iovec payload[n], unsigned int n,
             key_serial_t keyring);
long syscall(SYS_keyctl, KEYCTL_NEGATE, key_serial_t key,
             unsigned int timeout, key_serial_t keyring);
long syscall(SYS_keyctl, KEYCTL_REJECT, key_serial_t key,
             unsigned int timeout, int error, key_serial_t keyring);
```

## Descripción

`KEYCTL_INSTANTIATE`

: (Positivamente) instantánea una llave no inventante con una carga útil especificada.

: La identificación de la clave para ser instantánea se proporciona en `key`.

: La carga útil clave se especifica en el búfer apuntado por `payload`; el tamaño de ese búfer se especifica en `n`.

: La carga útil puede ser un puntero nulo y el tamaño del búfer puede ser 0 si esto es compatible con el tipo de clave (por ejemplo, es un llavero).

: La operación puede fallar si los datos de carga de pago están en el formato equivocado o es de otra manera inválido.

: Si `keyring` es nozero, entonces, sujeto a las mismas limitaciones y reglas que `KEYCTL_LINK(2const)`, la clave instantánea está vinculada a la llave cuyo ID especificado en `keyring`.

: El callador debe tener la clave de autorización adecuada, y una vez que la clave no incontiguada ha sido instantánea, se revoca la clave de autorización. En otras palabras, esta operación está disponible sólo desde un programa de `request-key(8)`. Ver `request_key(2)` para una explicación de claves no inantidas y instantánea clave.

`KEYCTL_INSTANTIATE_IOV`

: Instantiate una llave sin incomodar con una carga útil especificada a través de un vector de buffers.

: Esta operación es la misma que `KEYCTL_INSTANTIATE`, pero los datos de carga de pago se especifican como una matriz de estructuras `iovec` (ver `iovec(3type)`).

: El puntero del vector de carga se especifica en `payload`. El número de elementos en el vector se especifica en `n`.

: Los `key` y `keyring` se interpretan como para `KEYCTL_INSTANTIATE`.

`KEYCTL_NEGATE`

: Negativamente instantánea una llave inesperada.

: Esta operación equivale a la llamada:

```
keyctl(KEYCTL_REJECT, key, timeout, ENOKEY, keyring);
    
```

`KEYCTL_REJECT`

: Marcar una clave como instantánea negativa y establecer un temporizador de caducidad en la clave. Esta operación proporciona un superset de la funcionalidad de la operación anterior `KEYCTL_NEGATE`.

: El ID de la clave que debe ser instantánea negativamente se especifica en `key`. El argumento `timeout` especifica la vida útil de la clave, en segundos. El argumento `error` especifica el error a devolver cuando una búsqueda golpea esta clave; típicamente, ésta es una de `EKEYREJECTED`, `EKEYREVOKED`, o `EKEYEXPIRED`.

: Si `keyring` es nozero, entonces, sujeto a las mismas limitaciones y reglas que `KEYCTL_LINK(2const)`, la clave de instantánea negativa está vinculada a la llave cuyo ID se especifica en `keyring`.

: El callador debe tener la clave de autorización adecuada. En otras palabras, esta operación está disponible sólo desde una `request-key(8)`- programa de estilo. `request_key(2)`.

: El callador debe tener la clave de autorización adecuada, y una vez que la clave no incontiguada ha sido instantánea, se revoca la clave de autorización. En otras palabras, esta operación está disponible sólo desde un programa de `request-key(8)`. Ver `request_key(2)` para una explicación de claves no inantidas y instantánea clave.

## Valor de retorno

En caso de éxito, 0 es devuelto.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Versiones

Los Wrappers se suministran en la biblioteca `libkeyutils`: `keyctl_instantiate(3)`, `keyctl_instantiate_iov(3)`, `keyctl_negate(3)`, y `keyctl_reject(3)`.

## Estándares

Linux.

## Historia

`KEYCTL_INSTANTIATE`

`KEYCTL_NEGATE`

: Linux 2.6.10.

`KEYCTL_INSTANTIATE_IOV`

`KEYCTL_REJECT`

: Linux 2.6.39.

## Véase también

`keyctl(2)`, `keyctl_instantiate(3)`, `keyctl_instantiate_iov(3)`, `keyctl_negate(3)`, `keyctl_reject(3)`
