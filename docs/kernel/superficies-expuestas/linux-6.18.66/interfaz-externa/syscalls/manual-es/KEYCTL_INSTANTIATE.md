# KEYCTL_INSTANTIATE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_INSTANTIATE.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-024.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_INSTANTIATE.2const`; SHA-256 `c11c890d7a3656fc275bc19ac0655e8855642a7f543b622cf08d2b53e28e529a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`KEYCTL_INSTANTIATE`, `KEYCTL_INSTANTIATE_IOV`, `KEYCTL_NEGATE`, `KEYCTL_REJECT` — funciones de instanciación de claves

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

### KEYCTL_INSTANTIATE

Instancia de forma positiva una clave aún sin instanciar con la carga útil indicada. El argumento `key` identifica la clave. `payload` apunta al búfer que contiene la carga útil y `n` especifica su tamaño.

Si el tipo de clave lo permite, como sucede con un llavero, `payload` puede ser un puntero nulo y el tamaño del búfer puede ser 0. La operación puede fallar si la carga útil tiene un formato incorrecto o si sus datos no son válidos por cualquier otro motivo.

Si `keyring` es distinto de cero, la clave instanciada se enlaza al llavero identificado por `keyring` con las mismas restricciones y reglas que en `KEYCTL_LINK(2const)`.

El invocante debe poseer la clave de autorización adecuada. Una vez instanciada la clave pendiente, se revoca la clave de autorización. Por tanto, solo un programa del tipo `request-key(8)` puede utilizar esta operación. Véase `request_key(2)` para conocer los detalles de las claves pendientes de instanciación y del proceso de instanciación.

### KEYCTL_INSTANTIATE_IOV

Instancia una clave pendiente mediante una carga útil especificada en un vector de búferes. Funciona igual que `KEYCTL_INSTANTIATE`, salvo que los datos se proporcionan mediante un vector de estructuras `iovec` (véase `iovec(3type)`).

`payload` apunta al vector y `n` indica el número de elementos que contiene. Los argumentos `key` y `keyring` se interpretan como en `KEYCTL_INSTANTIATE`.

### KEYCTL_NEGATE

Instancia de forma negativa una clave aún sin instanciar. Equivale a la siguiente llamada.

```
keyctl(KEYCTL_REJECT, key, timeout, ENOKEY, keyring);
    
```

### KEYCTL_REJECT

Marca una clave como instanciada negativamente y activa un temporizador de caducidad para ella. Esta operación amplía la funcionalidad de la anterior, `KEYCTL_NEGATE`.

`key` especifica el identificador de la clave que se va a instanciar negativamente. `timeout` indica su tiempo de vida en segundos. `error` especifica el error que se devolverá cuando una búsqueda encuentre esta clave. Suele ser `EKEYREJECTED`, `EKEYREVOKED` o `EKEYEXPIRED`.

Si `keyring` es distinto de cero, la clave instanciada negativamente se enlaza al llavero identificado por `keyring` con las mismas restricciones y reglas que en `KEYCTL_LINK(2const)`.

El invocante debe poseer la clave de autorización adecuada. Solo un programa del tipo `request-key(8)` puede utilizar esta operación. Una vez instanciada la clave pendiente, se revoca la clave de autorización. Véase `request_key(2)` para conocer los detalles de las claves pendientes y su instanciación.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Versiones

La biblioteca `libkeyutils` proporciona las funciones envoltorio `keyctl_instantiate(3)`, `keyctl_instantiate_iov(3)`, `keyctl_negate(3)` y `keyctl_reject(3)`.

## Estándares

Linux.

## Historia

- `KEYCTL_INSTANTIATE` y `KEYCTL_NEGATE` aparecieron en Linux 2.6.10.
- `KEYCTL_INSTANTIATE_IOV` y `KEYCTL_REJECT` aparecieron en Linux 2.6.39.

## Véase también

`keyctl(2)`, `keyctl_instantiate(3)`, `keyctl_instantiate_iov(3)`, `keyctl_negate(3)`, `keyctl_reject(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
