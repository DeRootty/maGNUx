# request_key(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/request_key.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Red Hat, Inc.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/request_key.2`; SHA-256 `dfc23e166d78fa98a70ab3da036a9261bf797c2a9db3f3d02f2329c094dd2b02`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`request_key` - solicitar una clave de la instalación de gestión clave del núcleo

## Biblioteca

Utilidades de gestión clave de Linux (`libkeyutils`, `-lkeyutils`)

## Sinopsis

```
#include <keyutils.h>
```

```
key_serial_t request_key(const char *type, const char *description,
                         const char *_Nullable callout_info,
                         key_serial_t dest_keyring);
```

## Descripción

`request_key()` intenta encontrar una clave de la `type` dada con una descripción (nombre) que coincida con la especificada `description`. Si no se puede encontrar tal clave, entonces se crea opcionalmente la clave. Si se encuentra o se crea la clave, `request_key()` se adjunta a la llave cuyo ID se especifica en `dest_keyring` y devuelve el número de serie de la clave.

`request_key()` busca una clave que coincida en todas las claves adjuntas al proceso invocante. Las claves se buscan en el orden: llavero específico para hilos, llavero específico para procesos y luego llavero para sesión.

Si `request_key()` es llamado de un programa invocado por `request_key()` en nombre de algún otro proceso para generar una clave, entonces se buscarán las claves de ese otro proceso, utilizando el ID de usuario de otro proceso, ID de grupo, ID de grupo suplementario y contexto de seguridad para determinar el acceso.

La búsqueda del árbol de llaveros es pantalón: las teclas en cada llavero que se busca se verifican para un partido antes de que se recurra a cualquier llavero para niños. Sólo se pueden buscar llaves para las que el callador tiene permiso `search`, y sólo llaveros para los que el callador tiene permiso `search`.

Si la clave no se encuentra y `callout` es `NULL`, entonces la llamada falla con el error `ENOKEY`.

Si la clave no se encuentra y `callout` no es `NULL`, el kernel intenta invocar un programa de espacio-usuario para instantánear la clave. Los detalles se dan a continuación.

El número de serie `dest_keyring` puede ser el de un llavero válido para el cual el callador tiene permiso `write`, o puede ser uno de los siguientes IDs de llavero especiales:

`KEY_SPEC_THREAD_KEYRING`

: Esto especifica el llavero específico del timbre (ver `thread-keyring(7)`).

`KEY_SPEC_PROCESS_KEYRING`

: Esto especifica el llavero de proceso específico del callador (ver `process-keyring(7)`).

`KEY_SPEC_SESSION_KEYRING`

: Esto especifica el llavero específico de sesión del callador (ver `session-keyring(7)`).

`KEY_SPEC_USER_KEYRING`

: Esto especifica el llavero `UID` específico del callador (ver `user-keyring(7)`).

`KEY_SPEC_USER_SESSION_KEYRING`

: Esto especifica el llavero de la llamada `UID`-sesión (ver `user-session-keyring(7)`).

Cuando se especifica `dest_keyring` como 0 y no se ha realizado ninguna construcción clave, no se hace ningún enlace adicional.

De lo contrario, si `dest_keyring` es 0 y se construye una nueva llave, la nueva clave estará vinculada a la llave "default". Más precisamente, cuando el núcleo intenta determinar a qué llaver la llave nueva debe estar vinculada, se intenta las siguientes claves, comenzando con el conjunto de llavero a través de la operación `keyctl(2)` `KEYCTL_SET_REQKEY_KEYRING` y continuando en el orden que se muestra a continuación hasta encontrar la primera llave que existe:

•

: El llavero del solicitante (`KEY_REQKEY_DEFL_REQUESTOR_KEYRING`, desde Linux 2.6.29).

•

: El llavero específico para hilos (`KEY_REQKEY_DEFL_THREAD_KEYRING`; véase `thread-keyring(7)`).

•

: El llavero específico del proceso (`KEY_REQKEY_DEFL_PROCESS_KEYRING`; véase `process-keyring(7)`).

•

: El llavero específico de sesión (`KEY_REQKEY_DEFL_SESSION_KEYRING`; véase `session-keyring(7)`).

•

: El llavero de sesión para el ID de usuario del proceso (`KEY_REQKEY_DEFL_USER_SESSION_KEYRING`; véase `user-session-keyring(7)`). Se espera que este llavero siempre exista.

•

: La llave `UID`-specific (`KEY_REQKEY_DEFL_USER_KEYRING`; véase `user-keyring(7)`). Esta llavero también se espera que exista siempre.

Si la operación `keyctl(2)` `KEYCTL_SET_REQKEY_KEYRING` especifica `KEY_REQKEY_DEFL_DEFAULT` (o no `KEYCTL_SET_REQKEY_KEYRING` se realiza), el núcleo busca una llave desde el principio de la lista.

### Solicitud de instantánea del espacio-usuario de una clave

Si el núcleo no puede encontrar una clave que coincida con `type` y `description`, y `callout` no es `NULL`, el kernel intenta invocar un programa de usuario-espacio para instantánear una clave con el `type` y `description` dado. En este caso, se realizan los siguientes pasos:

(1)

: El núcleo crea una llave no invencionada, U, con la `type` y `description` solicitada.

(2)

: El núcleo crea una clave de autorización, V, que se refiere a la clave U y registra los hechos que el callador de `request_key()` es:

(2.1)

: el contexto en el que la clave U debe ser instantánea y segura, y

(2.2)

: el contexto desde el cual las solicitudes clave asociadas pueden estar satisfechas.

: La clave de autorización se construye de la siguiente manera:

•

: El tipo clave es `".request_key_auth"`.

•

: La clave `UID` y `GID` son los mismos que los identificadores correspondientes del sistema de archivos del proceso de solicitud.

•

: Las claves otorgan permisos `view`, `read` y `search` al poseedor clave, así como permiso `view` para el usuario clave.

•

: La descripción (nombre) de la clave es la cadena hexadecimal que representa el ID de la clave que debe ser instantánea en el programa de solicitud.

•

: La carga útil de la clave se toma de los datos especificados en `callout_info`.

•

: Internamente, el núcleo también registra el `PID` del proceso que llamó `request_key()`.

(3)

: El núcleo crea un proceso que ejecuta un servicio de usuario-espacio como `request-key(8)` con un nuevo llavero de sesión que contiene un enlace a la clave de autorización, V.

: Este programa se suministra con los siguientes argumentos de línea de comandos:

[0]

: La cadena `"/sbin/request-key"`.

[1]

: La cadena `"create"` (indicando que se debe crear una clave).

[2]

: El ID de la llave que debe ser instantánea.

[3]

: El sistema de archivos `UID` del callador de `request_key()`.

[4]

: El sistema de archivos `GID` del callador de `request_key()`.

[5]

: El ID del llavero de hilo del callador de `request_key()`. Esto puede ser cero si ese llavero no ha sido creado.

[6]

: El ID del proceso clave del callador de `request_key()`. Esto puede ser cero si ese llavero no ha sido creado.

[7]

: El ID de la sesión clave del callador de `request_key()`.

: `Note`: cada uno de los argumentos de línea de comandos que es un ID clave se codifica en `decimal` (a diferencia de los IDs clave mostrados en `/proc/keys`, que se muestran como valores hexadecimales).

(4)

: El programa se despertó en el paso anterior:

•

: Supone la autoridad para instantánear la clave U usando la `keyctl(2)` `KEYCTL_ASSUME_AUTHORITY` operación (típicamente a través de la `keyctl_assume_authority(3)` función).

•

: Obtiene los datos de llamada de la carga útil de la clave de autorización V (utilizando la operación `keyctl(2)` `KEYCTL_READ` (o, más comúnmente, la función `keyctl_read(3)`) con un valor clave de identificación de `KEY_SPEC_REQKEY_AUTH_KEY`).

•

: Instantiates the key (o execs another program that performs that task), specifying the payload and destination keyring. (The destination keyring that the requestor specified when calling `request_key()` can be accessed using the special key ID `KEY_SPEC_REQUESTOR_KEYRING`.) La instantánea se realiza utilizando la operación `keyctl(2)` `KEYCTL_INSTANTIATE` (o, más comúnmente, la función `keyctl_instantiate(3)`). En este punto, el programa `request_key()` solicitando puede continuar ejecutando,

Si estos pasos no tienen éxito, entonces se devolverá un error `ENOKEY` al callador de `request_key()` y se instalará una clave temporal y negativamente instantánea en el llavero especificado por `dest_keyring`. Esto expirará después de unos segundos, pero causará que las llamadas posteriores a `request_key()` fallen hasta que lo haga. El propósito de esta clave de instantánea negativa es prevenir (posiblemente diferentes) procesos que hacen solicitudes repetidas (que requieren llamadas costosas `request-key(8)`) para una clave que no puede (en el momento) ser positivamente instantánea.

Una vez que se ha instantáneado la clave de autorización (`KEY_SPEC_REQKEY_AUTH_KEY`) se revoca, y el llavero de destino (`KEY_SPEC_REQUESTOR_KEYRING`) ya no es accesible desde el programa `request-key(8)`.

Si se crea una clave, entonces, independientemente de si es una clave válida o una clave de instantánea negativa, desplazará cualquier otra clave con el mismo tipo y descripción del llavero especificado en `dest_keyring`.

## Valor de retorno

En caso de éxito, `request_key()` devuelve el número de serie de la clave que encontró o causó ser creada. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EACCES`

: El llavero no estaba disponible para la modificación del usuario.

`EDQUOT`

: La cuota clave para este usuario se superaría creando esta clave o vinculandola con la llave.

`EFAULT`

: Uno de `type`, `description`, o `callout_info` puntos fuera del espacio de dirección accesible del proceso.

`EINTR`

: La solicitud fue interrumpida por una señal; véase `signal(7)`.

`EINVAL`

: El tamaño de la cadena (incluyendo el byte null terminante) especificado en `type` o `description` superó el límite (32 bytes y 4096 bytes respectivamente).

`EINVAL`

: El tamaño de la cadena (incluyendo el byte null terminante) especificado en `callout_info` superó el tamaño de la página del sistema.

`EKEYEXPIRED`

: Se encontró una llave caducada, pero no se pudo obtener ningún reemplazo.

`EKEYREJECTED`

: El intento de generar una nueva clave fue rechazado.

`EKEYREVOKED`

: Se encontró una llave revocada, pero no se pudo obtener ningún reemplazo.

`ENOKEY`

: No se encontró llave.

`ENOMEM`

: Memoria insuficiente para crear una llave.

`EPERM`

: El argumento `type` comenzó con un período ('.').

## Estándares

Linux.

## Historia

Linux 2.6.10.

La capacidad de instantáneas de llaves a petición se agregó en Linux 2.6.13.

## Ejemplos

El programa que aparece a continuación demuestra el uso de `request_key()`. Los argumentos `type`, `description` y `callout_info` para la llamada al sistema se toman de los valores suministrados en los argumentos de línea de comandos. La llamada especifica el llavero de sesión como el llavero de destino.

Para demostrar este programa, creamos primero una entrada adecuada en el archivo `/etc/request-key.conf`.

```
$ sudo sh;
# echo 'create user mtk:* *   /bin/keyctl instantiate %k %c %S' \
          > /etc/request-key.conf;
# exit;
```

Esta entrada especifica que cuando una nueva tecla "usuario" con el prefijo "mtk:" debe ser instantánea, esa tarea debe realizarse a través de la operación `keyctl(1)` command's `instantiate`. Los argumentos suministrados a la operación `instantiate` son: el ID de la llave no invencionada (`%k`); los datos de llamada suministrados a la llamada `request_key()` (`%c`); y el llavero de sesión (`%S`) del solicitante (es decir, el llamador de `request_key()`). Ver `request-key.conf(5)` para más detalles de estos especificadores `%`.

Luego ejecutamos el programa y revisamos el contenido de `/proc/keys` para verificar que la clave solicitada ha sido instantánea:

```
$ ./t_request_key user mtk:key1 "Payload data";
$ grep '2dddaf50' /proc/keys;
2dddaf50 I--Q---  1 perm 3f010000  1000  1000 user  mtk:key1: 12
```

Por otro ejemplo del uso de este programa, véase `keyctl(2)`.

### Código fuente del programa

```
/* t_request_key.c */
#include <keyutils.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
int
main(int argc, char *argv[])
{

    key_serial_t key;

    if (argc != 4) {

        fprintf(stderr, "Usage: %s type description callout-data\n",

                argv[0]);

        exit(EXIT_FAILURE);

    }

    key = request_key(argv[1], argv[2], argv[3],

                      KEY_SPEC_SESSION_KEYRING);

    if (key == -1) {

        perror("request_key");

        exit(EXIT_FAILURE);

    }

    printf("Key ID is %jx\n", (uintmax_t) key);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`keyctl(1)`, `add_key(2)`, `keyctl(2)`, `keyctl(3)`, `capabilities(7)`, `keyrings(7)`, `keyutils(7)`, `persistent-keyring(7)`, `process-keyring(7)`, `session-keyring(7)`, `thread-keyring(7)`, `user-keyring(7)`, `user-session-keyring(7)`, `request-key(8)`

Los archivos fuente del núcleo `Documentation/security/keys/core.rst` y `Documentation/keys/request-key.rst`.
