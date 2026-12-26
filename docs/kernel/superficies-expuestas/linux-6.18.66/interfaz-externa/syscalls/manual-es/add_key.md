# add_key(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/add_key.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-041.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, Red Hat, Inc.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/add_key.2`; SHA-256 `4b8db726635f92517f73be7ceb8472f4acfe76b5f81b1aab555e93e02abe315b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`add_key` - añadir una clave al sistema de gestión de claves del núcleo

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

**Nota.** glibc no ofrece un envoltorio para esta llamada al sistema. Véase el apartado Notas.

## Descripción

`add_key()` crea o actualiza una clave con el tipo `type` y la descripción `description` indicados, la inicializa con la carga útil `payload` de tamaño `size`, la enlaza al llavero `keyring` designado y devuelve el número de serie de la clave.

La clave puede rechazarse si los datos suministrados tienen un formato incorrecto o son inválidos por algún otro motivo.

Si el llavero de destino `keyring` ya contiene una clave cuyo tipo y descripción coinciden con `type` y `description`, se actualiza esa clave siempre que su tipo lo admita. Si el tipo no admite la actualización, se crea una clave con un identificador distinto y el enlace a la nueva clave sustituye en el llavero al enlace a la clave anterior.

Como destino, `keyring` puede contener el número de serie de un llavero válido sobre el que el invocante tenga permiso de escritura (*write*). También puede tomar uno de los siguientes identificadores especiales.

- `KEY_SPEC_THREAD_KEYRING`. Llavero específico del hilo invocante (`thread-keyring(7)`).
- `KEY_SPEC_PROCESS_KEYRING`. Llavero específico del proceso invocante (`process-keyring(7)`).
- `KEY_SPEC_SESSION_KEYRING`. Llavero específico de la sesión del invocante (`session-keyring(7)`).
- `KEY_SPEC_USER_KEYRING`. Llavero específico del UID del invocante (`user-keyring(7)`).
- `KEY_SPEC_USER_SESSION_KEYRING`. Llavero de sesión asociado al UID del invocante (`user-session-keyring(7)`).

### Tipos de clave

`type` es una cadena que especifica el tipo de la clave. El núcleo define internamente varios tipos disponibles en el código central de gestión de claves. Entre los que pueden utilizarse desde el espacio de usuario y especificarse en el argumento `type` de `add_key()` figuran los siguientes.

- `"keyring"`. Los llaveros son claves especiales que pueden contener enlaces a secuencias de otras claves de cualquier tipo. Si se usa esta interfaz para crear un llavero, se recomienda que `payload` sea `NULL` y que `size` valga cero.
- `"user"`. Tipo de clave de propósito general cuya carga útil pueden leer y actualizar las aplicaciones del espacio de usuario. La clave se mantiene íntegramente en la memoria del núcleo. Su carga útil es un bloque de datos arbitrarios de hasta 32 767 bytes.
- `"logon"` (desde Linux 3.3). Este tipo es esencialmente igual a `"user"`, pero no permite leer la clave. Resulta adecuado para almacenar cargas útiles que se desea mantener fuera del alcance de lectura del espacio de usuario. Este tipo comprueba que `description` incluya un prefijo de servicio. Para ello verifica que la descripción contenga un carácter `:` precedido de otros caracteres.
- `"big_key"` (desde Linux 3.13). Es similar a `"user"`, pero admite una carga útil de hasta 1 MiB. Si es suficientemente grande, puede almacenarse cifrada en tmpfs, cuyo contenido puede pasar al espacio de intercambio, en lugar de mantenerse en la memoria del núcleo.

Véase `keyrings(7)` para más detalles sobre estos tipos de clave.

## Valor de retorno

En caso de éxito, `add_key()` devuelve el número de serie de la clave creada o actualizada. En caso de error, devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EACCES`. El usuario no podía modificar el llavero.
- `EDQUOT`. Crear esta clave o enlazarla al llavero superaría la cuota de claves del usuario.
- `EFAULT`. Al menos uno de los argumentos `type`, `description` o `payload` apunta fuera del espacio de direcciones accesible para el proceso.
- `EINVAL`. La longitud de la cadena especificada en `type` o `description`, incluido el byte nulo final, superó el límite respectivo de 32 o 4096 bytes.
- `EINVAL`. Los datos de la carga útil eran inválidos.
- `EINVAL`. `type` era `"logon"` y `description` carecía de un prefijo de la forma `"service:"`.
- `EKEYEXPIRED`. El llavero ha caducado.
- `EKEYREVOKED`. Se ha revocado el llavero.
- `ENOKEY`. El llavero no existe.
- `ENOMEM`. Memoria insuficiente para crear una clave.
- `EPERM`. `type` comenzaba por un punto (`.`). Los tipos de clave que empiezan por un punto están reservados a la implementación.
- `EPERM`. `type` era `"keyring"` y `description` comenzaba por un punto (`.`). Los llaveros cuyas descripciones (nombres) empiezan por un punto están reservados a la implementación.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Notas

glibc no proporciona un envoltorio para esta llamada al sistema. La biblioteca `libkeyutils` ofrece uno y el paquete que la acompaña incluye la cabecera `<keyutils.h>`. Si utiliza ese envoltorio, enlace con `-lkeyutils`.

## Ejemplos

El programa siguiente crea una clave con el tipo, la descripción y la carga útil especificados en los argumentos de la línea de órdenes y la enlaza al llavero de sesión. La siguiente sesión de shell muestra cómo utilizarlo.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
