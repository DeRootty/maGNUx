# request_key(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/request_key.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-082.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 2006, Red Hat, Inc.; Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/request_key.2`; SHA-256 `dfc23e166d78fa98a70ab3da036a9261bf797c2a9db3f3d02f2329c094dd2b02`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`request_key` - solicitar una clave al mecanismo de gestión de claves del núcleo

## Biblioteca

Utilidades de gestión de claves de Linux (`libkeyutils`, `-lkeyutils`)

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

`request_key()` intenta encontrar una clave del tipo `type` indicado cuya descripción (nombre) coincida con la `description` especificada. Si no se encuentra tal clave, opcionalmente se crea. Si se encuentra o se crea la clave, `request_key()` la vincula al llavero cuyo ID se especifica en `dest_keyring` y devuelve el número de serie de la clave.

`request_key()` busca primero recursivamente una clave coincidente en todos los llaveros vinculados al proceso invocante. Los llaveros se buscan en este orden: llavero específico del hilo, llavero específico del proceso y, después, llavero de sesión.

Si `request_key()` se llama desde un programa invocado por `request_key()` en nombre de otro proceso para generar una clave, se buscará a continuación en los llaveros de ese otro proceso, utilizando el ID de usuario, el ID de grupo, los ID de grupos suplementarios y el contexto de seguridad de dicho proceso para determinar el acceso.

La búsqueda del árbol de llaveros se realiza en anchura: se comprueba si alguna de las claves de cada llavero en el que se busca coincide antes de descender recursivamente a sus llaveros hijos. Solo pueden encontrarse claves para las que el invocante tenga permiso de búsqueda (`search`), y solo pueden explorarse llaveros para los que el invocante tenga permiso de búsqueda (`search`).

Si no se encuentra la clave y `callout` es NULL, la llamada falla con el error `ENOKEY`.

Si no se encuentra la clave y `callout` no es NULL, el núcleo intenta invocar un programa de espacio de usuario para instanciar la clave. Los detalles se indican más adelante.

El número de serie `dest_keyring` puede ser el de un llavero válido para el que el invocante tenga permiso de escritura (`write`), o puede ser uno de los siguientes ID especiales de llavero:

`KEY_SPEC_THREAD_KEYRING`

: Especifica el llavero específico del hilo del invocante (véase `thread-keyring(7)`).

`KEY_SPEC_PROCESS_KEYRING`

: Especifica el llavero específico del proceso del invocante (véase `process-keyring(7)`).

`KEY_SPEC_SESSION_KEYRING`

: Especifica el llavero específico de la sesión del invocante (véase `session-keyring(7)`).

`KEY_SPEC_USER_KEYRING`

: Especifica el llavero específico del UID del invocante (véase `user-keyring(7)`).

`KEY_SPEC_USER_SESSION_KEYRING`

: Especifica el llavero de sesión del UID del invocante (véase `user-session-keyring(7)`).

Cuando `dest_keyring` se especifica como 0 y no se ha construido ninguna clave, no se realiza ninguna vinculación adicional.

Por el contrario, si `dest_keyring` es 0 y se construye una clave nueva, esta se vincula al llavero «predeterminado». Más precisamente, cuando el núcleo intenta determinar a qué llavero debe vincular la clave recién construida, prueba los siguientes llaveros, comenzando por el llavero establecido mediante la operación `KEYCTL_SET_REQKEY_KEYRING` de `keyctl(2)` y continuando en el orden que se muestra a continuación hasta encontrar el primer llavero que exista:

- El llavero del solicitante (`KEY_REQKEY_DEFL_REQUESTOR_KEYRING`, desde Linux 2.6.29).
- El llavero específico del hilo (`KEY_REQKEY_DEFL_THREAD_KEYRING`; véase `thread-keyring(7)`).
- El llavero específico del proceso (`KEY_REQKEY_DEFL_PROCESS_KEYRING`; véase `process-keyring(7)`).
- El llavero específico de la sesión (`KEY_REQKEY_DEFL_SESSION_KEYRING`; véase `session-keyring(7)`).
- El llavero de sesión del ID de usuario del proceso (`KEY_REQKEY_DEFL_USER_SESSION_KEYRING`; véase `user-session-keyring(7)`). Se espera que este llavero exista siempre.
- El llavero específico del UID (`KEY_REQKEY_DEFL_USER_KEYRING`; véase `user-keyring(7)`). También se espera que este llavero exista siempre.

Si la operación `KEYCTL_SET_REQKEY_KEYRING` de `keyctl(2)` especifica `KEY_REQKEY_DEFL_DEFAULT` (o no se realiza ninguna operación `KEYCTL_SET_REQKEY_KEYRING`), el núcleo busca un llavero desde el principio de la lista.

### Solicitud de instanciación de una clave en espacio de usuario

Si el núcleo no puede encontrar una clave que coincida con `type` y `description`, y `callout` no es NULL, intenta invocar un programa de espacio de usuario para instanciar una clave con el `type` y la `description` indicados. En este caso se realizan los siguientes pasos:

(1)

: El núcleo crea una clave U sin instanciar, con el `type` y la `description` solicitados.

(2)

: El núcleo crea una clave de autorización V que hace referencia a la clave U y registra el hecho de que el invocante de `request_key()` es:

  (2.1) el contexto en el que debe instanciarse y protegerse la clave U; y

  (2.2) el contexto desde el cual pueden satisfacerse las solicitudes de claves asociadas.

: La clave de autorización se construye del siguiente modo:

  - El tipo de clave es `".request_key_auth"`.
  - El UID y el GID de la clave son iguales a los correspondientes identificadores de sistema de archivos del proceso solicitante.
  - La clave concede al poseedor de la clave los permisos de visualización (`view`), lectura (`read`) y búsqueda (`search`), así como el permiso de visualización (`view`) al usuario de la clave.
  - La descripción (nombre) de la clave es la cadena hexadecimal que representa el ID de la clave que se ha de instanciar en el programa solicitante.
  - La carga útil de la clave se obtiene de los datos especificados en `callout_info`.
  - Internamente, el núcleo registra también el PID del proceso que llamó a `request_key()`.

(3)

: El núcleo crea un proceso que ejecuta un servicio de espacio de usuario como `request-key(8)` con un nuevo llavero de sesión que contiene un enlace a la clave de autorización V.

: Se suministran a este programa los siguientes argumentos de la línea de órdenes:

  [0] La cadena `"/sbin/request-key"`.

  [1] La cadena `"create"` (indica que se ha de crear una clave).

  [2] El ID de la clave que debe instanciarse.

  [3] El UID de sistema de archivos del invocante de `request_key()`.

  [4] El GID de sistema de archivos del invocante de `request_key()`.

  [5] El ID del llavero de hilo del invocante de `request_key()`. Puede ser cero si no se ha creado dicho llavero.

  [6] El ID del llavero de proceso del invocante de `request_key()`. Puede ser cero si no se ha creado dicho llavero.

  [7] El ID del llavero de sesión del invocante de `request_key()`.

: *Nota:* cada argumento de la línea de órdenes que sea un ID de clave se codifica en decimal (a diferencia de los ID de clave que se muestran en `/proc/keys`, donde se presentan como valores hexadecimales).

(4)

: El programa creado en el paso anterior:

  - Asume la autoridad para instanciar la clave U mediante la operación `KEYCTL_ASSUME_AUTHORITY` de `keyctl(2)` (normalmente mediante la función `keyctl_assume_authority(3)`).
  - Obtiene los datos de invocación a partir de la carga útil de la clave de autorización V (mediante la operación `KEYCTL_READ` de `keyctl(2)` o, más comúnmente, la función `keyctl_read(3)`, con el valor `KEY_SPEC_REQKEY_AUTH_KEY` como ID de clave).
  - Instancia la clave (o ejecuta mediante exec otro programa que realiza esa tarea), especificando la carga útil y el llavero de destino. (Se puede acceder al llavero de destino que el solicitante especificó al llamar a `request_key()` mediante el ID especial de clave `KEY_SPEC_REQUESTOR_KEYRING`.) La instanciación se realiza mediante la operación `KEYCTL_INSTANTIATE` de `keyctl(2)` (o, más comúnmente, la función `keyctl_instantiate(3)`). En este momento finaliza la llamada a `request_key()` y el programa solicitante puede continuar su ejecución.

Si estos pasos no tienen éxito, se devuelve el error `ENOKEY` al invocante de `request_key()` y se instala una clave temporal instanciada negativamente en el llavero especificado por `dest_keyring`. Esta caducará al cabo de unos segundos, pero hasta que lo haga provocará que las llamadas posteriores a `request_key()` fallen. La finalidad de esta clave instanciada negativamente es evitar que procesos (posiblemente distintos) realicen solicitudes reiteradas (que requieren invocaciones costosas de `request-key(8)`) de una clave que no puede instanciarse positivamente en ese momento.

Una vez instanciada la clave, se revoca la clave de autorización (`KEY_SPEC_REQKEY_AUTH_KEY`) y deja de ser accesible el llavero de destino (`KEY_SPEC_REQUESTOR_KEYRING`) desde el programa `request-key(8)`.

Si se crea una clave, independientemente de que sea válida o esté instanciada negativamente, desplazará a cualquier otra clave del mismo tipo y descripción del llavero especificado en `dest_keyring`.

## Valor de retorno

En caso de éxito, `request_key()` devuelve el número de serie de la clave que encontró o cuya creación provocó. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`EACCES`

: El llavero no estaba disponible para su modificación por parte del usuario.

`EDQUOT`

: La cuota de claves del usuario se superaría al crear esta clave o vincularla al llavero.

`EFAULT`

: Uno de `type`, `description` o `callout_info` apunta fuera del espacio de direcciones accesible del proceso.

`EINTR`

: La solicitud fue interrumpida por una señal; véase `signal(7)`.

`EINVAL`

: El tamaño de la cadena especificada en `type` o `description` (incluido el byte nulo final) superó el límite (32 bytes y 4096 bytes, respectivamente).

`EINVAL`

: El tamaño de la cadena especificada en `callout_info` (incluido el byte nulo final) superó el tamaño de página del sistema.

`EKEYEXPIRED`

: Se encontró una clave caducada, pero no se pudo obtener ninguna de sustitución.

`EKEYREJECTED`

: Se rechazó el intento de generar una clave nueva.

`EKEYREVOKED`

: Se encontró una clave revocada, pero no se pudo obtener ninguna de sustitución.

`ENOKEY`

: No se encontró ninguna clave coincidente.

`ENOMEM`

: Memoria insuficiente para crear una clave.

`EPERM`

: El argumento `type` comenzaba con un punto ('.').

## Estándares

Linux.

## Historia

Linux 2.6.10.

La capacidad de instanciar claves a petición se añadió en Linux 2.6.13.

## Ejemplos

El programa que se muestra a continuación demuestra el uso de `request_key()`. Los argumentos `type`, `description` y `callout_info` de la llamada al sistema se toman de los valores suministrados en los argumentos de la línea de órdenes. La llamada especifica el llavero de sesión como llavero de destino.

Para demostrar este programa, primero creamos una entrada adecuada en el archivo `/etc/request-key.conf`.

```
$ sudo sh;
# echo 'create user mtk:* *   /bin/keyctl instantiate %k %c %S' \
          > /etc/request-key.conf;
# exit;
```

Esta entrada especifica que, cuando deba instanciarse una nueva clave de tipo «user» con el prefijo «mtk:», dicha tarea se realizará mediante la operación `instantiate` de la orden `keyctl(1)`. Los argumentos suministrados a la operación `instantiate` son: el ID de la clave sin instanciar (`%k`); los datos de invocación suministrados a la llamada a `request_key()` (`%c`); y el llavero de sesión (`%S`) del solicitante (es decir, el invocante de `request_key()`). Véase `request-key.conf(5)` para conocer los detalles de estos especificadores `%`.

Después ejecutamos el programa y comprobamos el contenido de `/proc/keys` para verificar que se ha instanciado la clave solicitada:

```
$ ./t_request_key user mtk:key1 "Payload data";
$ grep '2dddaf50' /proc/keys;
2dddaf50 I--Q---  1 perm 3f010000  1000  1000 user  mtk:key1: 12
```

Para otro ejemplo de uso de este programa, véase `keyctl(2)`.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
