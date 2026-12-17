# KEYCTL_DH_COMPUTE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_DH_COMPUTE.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_DH_COMPUTE.2const`; SHA-256 `363b5d6ddac59a2c440ef4fb3c3a4c3f8e48cb8877d2523393d9081ba8fecc40`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.

## Nombre

`KEYCTL_DH_COMPUTE` - computar un Diffie-Hellman compartido secreto o clave pública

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
             SYS_keyctl, KEYCTL_DH_COMPUTE,
             struct keyctl_dh_params *dh_params,
             char buf[n], size_t n,
             struct keyctl_kdf_params *_Nullable kdf_params);
```

## Descripción

Computar una clave pública o secreta compartida Diffie-Hellman, aplicando opcionalmente la función de derivación clave (`KDF`) al resultado.

El argumento `dh_params` es un puntero a un conjunto de parámetros que contienen números de serie para tres teclas `"user"` utilizadas en el cálculo Diffie-Hellman, empaquetados en una estructura del siguiente formulario:

```
struct keyctl_dh_params {

    int32_t private; /* The local private key */

    int32_t prime; /* The prime, known to both parties */

    int32_t base;  /* The base integer: either a shared

                      generator or the remote public key */
};
```

Cada una de las tres teclas especificadas en esta estructura debe conceder el permiso de llamada `read`. Las cargas de pago de estas teclas se utilizan para calcular el resultado Diffie-Hellman como:

```
base ^ private mod prime
```

Si la base es el generador compartido, el resultado es la clave pública local. Si la base es la llave pública remota, el resultado es el secreto compartido.

El argumento `buf` apunta a un búfer donde se coloca el resultado del cálculo. El tamaño de ese búfer se especifica en `n`.

El búfer debe ser lo suficientemente grande para acomodar los datos de salida, de lo contrario se devuelve un error. Si `n` es especificado cero, en cuyo caso el búfer no se utiliza y la operación devuelve el tamaño mínimo requerido del búfer (es decir, la longitud de la primera).

Las computaciones Diffie-Hellman se pueden realizar en el espacio de usuario, pero requieren una biblioteca de integer de múltiples precisión (`MPI`). Mover la implementación en el núcleo da acceso al kernel `MPI` implementacion, y permite el acceso a hardware seguro o aceleración.

Añadiendo soporte para la computación DH a la llamada al sistema `keyctl()` se consideró un buen ajuste debido al uso del algoritmo DH para la conducción de claves compartidas; también permite el tipo de la clave para determinar qué implementación DH (software o hardware) es apropiado.

Si el argumento `kdf_params` es `NULL`, entonces el resultado DH se devuelve. De lo contrario (ya que Linux 4.12), es un puntero a una estructura que especifica parámetros de la operación `KDF` para ser aplicado:

```
struct keyctl_kdf_params {

    char *hashname;     /* Hash algorithm name */

    char *otherinfo;    /* SP800-56A OtherInfo */

    __u32 otherinfolen; /* Length of otherinfo data */

    __u32 __spare[8];   /* Reserved */
};
```

El `hashname` campo es una cadena delimitada nula que especifica un nombre de hash (disponible en el criptograma del núcleo) `API`; la lista de los hashes disponibles es bastante difícil de observar; por favor, consulte la ["Kernel Crypto API Architecture"](https://www.kernel.org/doc/html/latest/crypto/architecture.html) documentación para la información sobre cómo se construyen los nombres de hash y la fuente y configuración de su kernel en relación con los criptogramas y plantillas con tipo `CRYPTO_ALG_TYPE_SHASH` están disponibles) que se aplicará al resultado DH en `KDF` operación.

El campo `otherinfo` es un `OtherInfo` datos como se describe en `SP800`-56A seccion 5.8.1.2 y es algoritmo-specific. Estos datos se concaten con el resultado de la operación DH y se proporcionan como entrada a la operación `KDF`. Su tamaño se proporciona en el campo `otherinfolen` y se limita por `KEYCTL_KDF_MAX_OI_LEN` constante que se define en `security/keys/internal.h` a un valor de 64.

El campo `__spare` está actualmente sin usar. Se ignora hasta Linux 4.13 (pero todavía debe ser accesible desde que se copia al núcleo), y debe contener ceros desde Linux 4.13.

La implementación `KDF` cumple con `SP800`-56A y con `SP800`-108 (el mostrador `KDF`).

Esta operación está expuesta por `libkeyutils` (de `libkeyutils` 1.5.10 a) a través de las funciones `keyctl_dh_compute(3)` y `keyctl_dh_compute_alloc(3)`.

## Valor de retorno

En caso de éxito, el número de bytes copiados al búfer, o, si `n` es 0, el tamaño de búfer requerido.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EAGAIN`

: Hubo un error durante la inicialización del módulo criptográfico.

`EFAULT`

: Uno de los siguientes ha fallado:

•

: copia de la `struct keyctl_dh_params`, proporcionada en el argumento `dh_params`, desde el espacio de usuario;

•

: copia de la `struct keyctl_kdf_params`, proporcionado en el no-`NULL` `kdf_params` argumentación, desde el espacio de usuario (en caso de que el kernel apoye la ejecución `KDF` - la operación en el resultado de la operación de DH;

•

: copia de los datos apuntados por el campo `hashname` del `struct keyctl_kdf_params` desde el espacio de usuario;

•

: copia de los datos apuntados por el campo `otherinfo` del `struct keyctl_kdf_params` desde el espacio de usuario si el campo `otherinfolen` no era cero;

•

: copia del resultado al espacio de usuario.

`EINVAL` (antes Linux 4.12)

: Argument `kdf_params` was non-`NULL`.

`EINVAL`

: El tamaño del digestión del algoritmo de hashing suministrado es cero.

`EINVAL`

: El tamaño de la búfer no es suficiente para mantener el resultado. Proporcionar 0 como un tamaño de búfer para obtener el tamaño mínimo de la búfer.

`EINVAL`

: El nombre de hash proporcionado en el campo `hashname` del argumento `struct keyctl_kdf_params` apuntado por `kdf_params` es demasiado grande (el límite es la implementación específica y varía entre versiones del kernel, pero se considera lo suficientemente grande para todos los nombres de algoritmo válidos).

`EINVAL`

: El campo `__spare` de la `struct keyctl_kdf_params` proporcionada en el argumento `kdf_params` contiene valores no cero.

`EMSGSIZE`

: La longitud de buffer supera `KEYCTL_KDF_MAX_OUTPUT_LEN` (que es 1024 actualmente) o el campo `otherinfolen` de `struct keyctl_kdf_parms` pasado en `kdf_params` supera `KEYCTL_KDF_MAX_OI_LEN` (que es 64 actualmente).

`ENOENT`

: El algoritmo de escobilla especificado en el campo `hashname` del `struct keyctl_kdf_params` apuntado por `kdf_params` argumento no ha sido encontrado.

`ETIMEDOUT`

: La inicialización de módulos criptográficos ha sido cedida.

## Estándares

Linux.

## Historia

Linux 4.7.

## Véase también

`keyctl(2)`, `keyctl_dh_compute(3)`, `keyctl_dh_compute_alloc(3)`, `keyctl_dh_compute_kdf(3)`
