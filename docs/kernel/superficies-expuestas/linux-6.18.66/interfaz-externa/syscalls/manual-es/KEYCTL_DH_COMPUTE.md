# KEYCTL_DH_COMPUTE(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/KEYCTL_DH_COMPUTE.2const) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-036.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/KEYCTL_DH_COMPUTE.2const`; SHA-256 `363b5d6ddac59a2c440ef4fb3c3a4c3f8e48cb8877d2523393d9081ba8fecc40`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 3.


## Nombre

`KEYCTL_DH_COMPUTE` — calcular un secreto compartido o una clave pública Diffie-Hellman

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

Calcula un secreto compartido o una clave pública Diffie-Hellman, aplicando opcionalmente al resultado una función de derivación de claves (KDF).

El argumento `dh_params` es un puntero a un conjunto de parámetros que contiene los números de serie de tres claves de tipo «user» utilizadas en el cálculo Diffie-Hellman, agrupados en una estructura de esta forma:

```
struct keyctl_dh_params {

    int32_t private; /* The local private key */

    int32_t prime; /* The prime, known to both parties */

    int32_t base;  /* The base integer: either a shared

                      generator or the remote public key */
};
```

Cada una de las tres claves especificadas en esta estructura debe conceder al invocante permiso de lectura (*read*). Los contenidos de estas claves se utilizan para calcular el resultado Diffie-Hellman según:

```
base ^ private mod prime
```

Si la base es el generador compartido, el resultado es la clave pública local. Si la base es la clave pública remota, el resultado es el secreto compartido.

El argumento `buf` apunta al búfer en el que se deposita el resultado del cálculo. El tamaño de ese búfer se especifica en `n`.

El búfer debe ser lo bastante grande para alojar los datos de salida; de lo contrario se devuelve un error. Si se especifica cero en `n`, no se utiliza el búfer y la operación devuelve el tamaño mínimo necesario del búfer (es decir, la longitud del número primo).

Los cálculos Diffie-Hellman pueden realizarse en el espacio de usuario, pero requieren una biblioteca de enteros de precisión múltiple (MPI). Trasladar la implementación al núcleo proporciona acceso a la implementación MPI del núcleo y permite acceder a hardware seguro o de aceleración.

Se consideró adecuado incorporar el cálculo DH a la llamada al sistema `keyctl()` debido al uso del algoritmo DH para derivar claves compartidas; también permite que el tipo de la clave determine qué implementación DH (software o hardware) es apropiada.

Si el argumento `kdf_params` es NULL, se devuelve el propio resultado DH. De lo contrario (desde Linux 4.12), es un puntero a una estructura que especifica los parámetros de la operación KDF que se aplicará:

```
struct keyctl_kdf_params {

    char *hashname;     /* Hash algorithm name */

    char *otherinfo;    /* SP800-56A OtherInfo */

    __u32 otherinfolen; /* Length of otherinfo data */

    __u32 __spare[8];   /* Reserved */
};
```

El campo `hashname` es una cadena terminada en nulo que especifica el nombre de la función hash que se aplicará al resultado DH en la operación KDF (disponible en la API criptográfica del núcleo; la lista de funciones hash disponibles es bastante difícil de consultar. Véase la documentación [Kernel Crypto API Architecture](https://www.kernel.org/doc/html/latest/crypto/architecture.html) para conocer cómo se construyen los nombres de hash, y el código fuente y la configuración del núcleo para saber qué cifrados y plantillas de tipo `CRYPTO_ALG_TYPE_SHASH` están disponibles).

El campo `otherinfo` contiene datos *OtherInfo*, tal como se describe en la sección 5.8.1.2 de SP800-56A, y es específico del algoritmo. Estos datos se concatenan con el resultado de la operación DH y se suministran como entrada a la operación KDF. Su tamaño se especifica en el campo `otherinfolen` y está limitado por la constante `KEYCTL_KDF_MAX_OI_LEN`, definida en `security/keys/internal.h` con un valor de 64.

El campo `__spare` no se utiliza actualmente. Se ignoraba hasta Linux 4.13 (pero aun así debería ser accesible desde el espacio de usuario, pues se copia al núcleo), y debería contener ceros desde Linux 4.13.

La implementación KDF cumple tanto SP800-56A como SP800-108 (KDF en modo contador).

Esta operación se ofrece en `libkeyutils` (desde la versión 1.5.10 de `libkeyutils`) mediante las funciones `keyctl_dh_compute(3)` y `keyctl_dh_compute_alloc(3)`.

## Valor de retorno

En caso de éxito, se devuelve el número de bytes copiados al búfer o, si `n` es 0, el tamaño necesario del búfer.

En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EAGAIN`: se produjo un error durante la inicialización de un módulo criptográfico.
- `EFAULT`: falló alguna de estas operaciones:
  - copia desde el espacio de usuario de `struct keyctl_dh_params`, proporcionada en el argumento `dh_params`;
  - copia desde el espacio de usuario de `struct keyctl_kdf_params`, proporcionada en el argumento `kdf_params` distinto de NULL (si el núcleo admite realizar la operación KDF sobre el resultado de la operación DH);
  - copia desde el espacio de usuario de los datos apuntados por el campo `hashname` de `struct keyctl_kdf_params`;
  - copia desde el espacio de usuario de los datos apuntados por el campo `otherinfo` de `struct keyctl_kdf_params` si el campo `otherinfolen` era distinto de cero;
  - copia del resultado al espacio de usuario.
- `EINVAL` (antes de Linux 4.12): el argumento `kdf_params` era distinto de NULL.
- `EINVAL`: el tamaño del resumen del algoritmo hash suministrado es cero.
- `EINVAL`: el tamaño del búfer proporcionado no basta para contener el resultado. Proporciónese 0 como tamaño del búfer para obtener el tamaño mínimo necesario.
- `EINVAL`: el nombre de hash indicado en el campo `hashname` de `struct keyctl_kdf_params` apuntada por el argumento `kdf_params` es demasiado grande (el límite depende de la implementación y varía entre versiones del núcleo, pero se considera suficiente para todos los nombres de algoritmo válidos).
- `EINVAL`: el campo `__spare` de `struct keyctl_kdf_params` proporcionada en el argumento `kdf_params` contiene valores distintos de cero.
- `EMSGSIZE`: la longitud del búfer supera `KEYCTL_KDF_MAX_OUTPUT_LEN` (actualmente 1024) o el campo `otherinfolen` de `struct keyctl_kdf_parms` pasada en `kdf_params` supera `KEYCTL_KDF_MAX_OI_LEN` (actualmente 64).
- `ENOENT`: no se encontró el algoritmo hash especificado en el campo `hashname` de `struct keyctl_kdf_params` apuntada por el argumento `kdf_params`.
- `ETIMEDOUT`: se agotó el tiempo de espera de la inicialización de los módulos criptográficos.

## Estándares

Linux.

## Historia

Linux 4.7.

## Véase también

`keyctl(2)`, `keyctl_dh_compute(3)`, `keyctl_dh_compute_alloc(3)`, `keyctl_dh_compute_kdf(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
