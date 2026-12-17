# add_key(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/add_key.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Red Hat, Inc.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/add_key.2`; SHA-256 `4b8db726635f92517f73be7ceb8472f4acfe76b5f81b1aab555e93e02abe315b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`add_key` - añadir una clave a la instalación clave de gestión del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <keyutils.h>
```

```
key_serial_t add_key(size_t size;
                     const char *type, const char *description,
                     const void payload[size], size_t size,
                     key_serial_t keyring);
```

`Note`: No hay envoltura de glibc para esta llamada al sistema; ver `NOTES`.

## Descripción

`add_key()` crea o actualiza una clave de la `type` y `description` dada, la instantánea con la `payload` de tamaño `size`, se adjunta a la nominada `keyring`, y devuelve el número de serie de la llave.

La clave puede ser rechazada si los datos proporcionados están en el formato equivocado o es inválida de alguna otra manera.

Si el destino `keyring` ya contiene una llave que coincide con la especificada `type` y `description`, entonces, si el tipo clave lo soporta, esa clave será actualizada en lugar de crear una nueva clave; si no, se creará una nueva clave (con un ID diferente) y desplazará el enlace a la tecla extante desde el llavero.

El destino `keyring` número de serie puede ser el de un llavero válido para el cual el callador tiene permiso `write`. Alternativamente, puede ser uno de los siguientes IDs de llavero especial:

`KEY_SPEC_THREAD_KEYRING`

: Esto especifica el llavero específico del timbre (`thread-keyring(7)`).

`KEY_SPEC_PROCESS_KEYRING`

: Esto especifica el llavero de proceso específico del callador (`process-keyring(7)`).

`KEY_SPEC_SESSION_KEYRING`

: Esto especifica el llavero específico de sesión del destinatario (`session-keyring(7)`).

`KEY_SPEC_USER_KEYRING`

: Esto especifica el llavero `UID` específico del callador (`user-keyring(7)`).

`KEY_SPEC_USER_SESSION_KEYRING`

: Esto especifica el llavero de la llamada `UID`-session (`user-session-keyring(7)`).

### Tipos de clave

La clave `type` es una cadena que especifica el tipo de clave. Internamente, el núcleo define un número de tipos clave que están disponibles en el código de gestión clave núcleo. Entre los tipos que están disponibles para el uso del espacio-usuario y pueden ser especificados como el argumento `type` a `add_key()` son los siguientes:

`"keyring"`

: Los llaveros son tipos clave especiales que pueden contener enlaces a secuencias de otras teclas de cualquier tipo. Si esta interfaz se utiliza para crear un llavero, entonces `payload` debe ser `NULL` y `size` debe ser cero.

`"user"`

: Este es un tipo de clave de propósito general cuya carga útil puede ser leída y actualizada por aplicaciones de usuario-espacio. La clave se mantiene enteramente dentro de la memoria del núcleo. La carga de pago para las llaves de este tipo es un bloque de datos arbitrarios de hasta 32,767 bytes.

`"logon"` (desde Linux 3.3)

: Este tipo de clave es esencialmente el mismo que `"user"`, pero no permite que la clave lea. Esto es adecuado para almacenar las cargas de pago que usted no desea ser legible desde el espacio de usuario.

Este tipo clave ve la `description` para asegurar que esté calificado por un prefijo "servicio", comprobando para asegurar que la `description` contenga un ':' que es precedido por otros caracteres.

`"big_key"` (desde Linux 3.13)

: Este tipo de clave es similar a `"user"`, pero puede tener una carga útil de hasta 1 MiB. Si la carga útil clave es lo suficientemente grande, entonces puede ser almacenada encriptada en tmpfs (que puede ser intercambiada) en lugar de memoria del núcleo.

Para más detalles sobre estos tipos de teclas, consulte `keyrings(7)`.

## Valor de retorno

En caso de éxito, `add_key()` devuelve el número de serie de la clave que creó o actualizó. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El llavero no estaba disponible para la modificación del usuario.

`EDQUOT`

: La cuota clave para este usuario se superaría creando esta clave o vinculandola con la llave.

`EFAULT`

: Uno o más de `type`, `description`, y `payload` puntos fuera del espacio de dirección accesible del proceso.

`EINVAL`

: El tamaño de la cadena (incluyendo el byte null terminante) especificado en `type` o `description` superó el límite (32 bytes y 4096 bytes respectivamente).

`EINVAL`

: Los datos de carga útil no fueron válidos.

`EINVAL`

: `type` era `"logon"` y el `description` no estaba calificado con una cadena de prefijo del formulario `"service:"`.

`EKEYEXPIRED`

: El llavero ha expirado.

`EKEYREVOKED`

: El llavero ha sido revocado.

`ENOKEY`

: El llavero no existe.

`ENOMEM`

: Memoria insuficiente para crear una llave.

`EPERM`

: El `type` comenzó con un período ('.'). Los tipos clave que comienzan con un período se reservan a la implementación.

`EPERM`

: `type` fue `"keyring"` y el `description` comenzó con un periodo ('.'). Los llaveros con descripciones (nombres) que comienzan con un período se reservan a la implementación.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Notas

glibc no proporciona un envoltorio para esta llamada al sistema. Un envoltorio se proporciona en la biblioteca `libkeyutils`. (El paquete acompañante proporciona el archivo `<keyutils.h>` header.) Al emplear el envoltorio en esa biblioteca, enlace con `-lkeyutils`.

## Ejemplos

El programa de abajo crea una clave con el tipo, descripción y carga útil especificados en sus argumentos de línea de comandos, y enlaces que clave en el llavero de sesión. La siguiente sesión de shell demuestra el uso del programa:

```
$ ./a.out user mykey "Some payload";
Key ID is 64a4dca
$ grep '64a4dca' /proc/keys;
064a4dca I--Q---    1 perm 3f010000  1000  1000 user    mykey: 12
```

### Código fuente del programa

```
#include <keyutils.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int
main(int argc, char *argv[])
{

    key_serial_t key;

    if (argc != 4) {

        fprintf(stderr, "Usage: %s type description payload\n",

                argv[0]);

        exit(EXIT_FAILURE);

    }

    key = add_key(argv[1], argv[2], argv[3], strlen(argv[3]),

                  KEY_SPEC_SESSION_KEYRING);

    if (key == -1) {

        perror("add_key");

        exit(EXIT_FAILURE);

    }

    printf("Key ID is %jx\n", (uintmax_t) key);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`keyctl(1)`, `keyctl(2)`, `request_key(2)`, `keyctl(3)`, `keyrings(7)`, `keyutils(7)`, `persistent-keyring(7)`, `process-keyring(7)`, `session-keyring(7)`, `thread-keyring(7)`, `user-keyring(7)`, `user-session-keyring(7)`

Los archivos fuente del núcleo `Documentation/security/keys/core.rst` y `Documentation/keys/request-key.rst`.
