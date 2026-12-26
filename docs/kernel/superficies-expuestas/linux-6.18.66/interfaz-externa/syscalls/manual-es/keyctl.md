# keyctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/keyctl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-062.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/keyctl.2`; SHA-256 `78c76d70eeda2d279cf6874a548b31e34119ee55384c852c1e5574a2646d740e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`keyctl` - gestionar las claves del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/keyctl.h>  /* Definition of KEY* constants */
#include <sys/syscall.h>   /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_keyctl, int op, ...);
```

## Descripción

`keyctl()` permite a los programas del espacio de usuario gestionar las claves del núcleo.

El argumento `op` determina la operación que se realizará. La biblioteca `libkeyutils`, incluida en el paquete `keyutils`, ofrece una función específica para cada operación. Así, el compilador puede comprobar los tipos de los argumentos (véase `keyctl(3)`).

El manual enumera los siguientes valores de `op`.

`KEYCTL_GET_KEYRING_ID(2const)`

`KEYCTL_JOIN_SESSION_KEYRING(2const)`

`KEYCTL_UPDATE(2const)`

`KEYCTL_REVOKE(2const)`

`KEYCTL_CHOWN(2const)`

`KEYCTL_SETPERM(2const)`

`KEYCTL_DESCRIBE(2const)`

`KEYCTL_CLEAR(2const)`

`KEYCTL_LINK(2const)`

`KEYCTL_UNLINK(2const)`

`KEYCTL_SEARCH(2const)`

`KEYCTL_READ(2const)`

`KEYCTL_INSTANTIATE(2const)`

`KEYCTL_INSTANTIATE_IOV(2const)`

`KEYCTL_NEGATE(2const)`

`KEYCTL_REJECT(2const)`

`KEYCTL_SET_REQKEY_KEYRING(2const)`

`KEYCTL_SET_TIMEOUT(2const)`

`KEYCTL_ASSUME_AUTHORITY(2const)`

`KEYCTL_GET_SECURITY(2const)`

`KEYCTL_SESSION_TO_PARENT(2const)`

`KEYCTL_INVALIDATE(2const)`

`KEYCTL_GET_PERSISTENT(2const)`

`KEYCTL_DH_COMPUTE(2const)`

`KEYCTL_RESTRICT_KEYRING(2const)`

## Valor de retorno

En caso de éxito, el valor devuelto depende de la operación.

En caso de error, `keyctl()` devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EACCES`

: No se permitió la operación solicitada.

`EDQUOT`

: Crear la clave o vincularla al llavero haría que se superase la cuota de claves del usuario del proceso invocante.

`EINVAL`

: La cadena que especifica el tipo de clave en `arg3` superó los 32 bytes o la que especifica su descripción en `arg4` superó los 4096 bytes. En ambos límites se cuenta el byte nulo final.

`EKEYEXPIRED`

: Se encontró o se especificó una clave caducada.

`EKEYREJECTED`

: Se encontró o se especificó una clave rechazada.

`EKEYREVOKED`

: Se encontró o se especificó una clave revocada.

`ENOKEY`

: No se encontró ninguna clave que coincidiera con los criterios de búsqueda o se especificó una clave no válida.

`ENOMEM`

: Durante la llamada al sistema falló una de las rutinas de asignación de memoria del núcleo.

`ENOTDIR`

: Se esperaba una clave de tipo llavero (`keyring`), pero se proporcionó el identificador de una clave de otro tipo.

## Versiones

La biblioteca `libkeyutils` ofrece una función que encapsula esta llamada al sistema. El paquete correspondiente incluye la cabecera `<keyutils.h>`. El manual recomienda utilizar las funciones de biblioteca específicas que se describen en las páginas de cada operación.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Ejemplos

El programa siguiente implementa parte de la funcionalidad de `request-key(8)`, incluido en el paquete `keyutils`. Con fines ilustrativos, el programa escribe diversos datos en un archivo de registro.

Como se explica en `request_key(2)`, los argumentos de la línea de órdenes con los que se invoca `request-key(8)` describen la clave que se debe instanciar. El programa de ejemplo lee y registra esos argumentos. A continuación, asume la autoridad necesaria para instanciar la clave solicitada y la instancia.

La sesión de terminal que sigue muestra cómo se compila el programa y cómo se utiliza para sustituir temporalmente al programa estándar `request-key(8)`. Mientras el sustituto está instalado, se solicita una clave con el programa de ejemplo de `request_key(2)`.

> **Advertencia.** En algunos sistemas puede ser peligroso desactivar temporalmente el programa estándar `request-key(8)`.

```
$ cc -o key_instantiate key_instantiate.c -lkeyutils;
$ sudo mv /sbin/request-key /sbin/request-key.backup;
$ sudo cp key_instantiate /sbin/request-key;
$ ./t_request_key user mykey somepayloaddata;
Key ID is 20d035bf
$ sudo mv /sbin/request-key.backup /sbin/request-key;
```

El archivo de registro creado por el programa muestra los argumentos que recibió en la línea de órdenes.

```
$ cat /tmp/key_instantiate.log;
Time: Mon Nov  7 13:06:47 2016
Command line arguments:

  argv[0]:            /sbin/request-key

  operation:          create

  key_to_instantiate: 20d035bf

  UID:                1000

  GID:                1000

  thread_keyring:     0

  process_keyring:    0

  session_keyring:    256e6a6
Key description:      user;1000;1000;3f010000;mykey
Auth key payload:     somepayloaddata
Destination keyring:  256e6a6
Auth key description: .request_key_auth;1000;1000;0b010000;20d035bf
```

Las últimas líneas del registro muestran que el programa pudo obtener los siguientes datos.

- La descripción de la clave pendiente de instanciación, incluido su nombre (`mykey`).
- La carga útil de la clave de autorización, formada por los datos `somepayloaddata` que se pasaron a `request_key(2)`.
- El llavero de destino indicado en la llamada a `request_key(2)`.
- La descripción de la clave de autorización. El nombre de esta clave coincide con el identificador de la clave solicitada (`20d035bf`).

El programa de ejemplo de `request_key(2)` indicó `KEY_SPEC_SESSION_KEYRING` como llavero de destino. La salida de `/proc/keys` muestra que ese valor se tradujo en el identificador `0256e6a6`, que en el registro anterior aparece sin el cero inicial. También se ve la clave recién creada, de nombre `mykey` e identificador `20d035bf`.

```
$ cat /proc/keys | egrep 'mykey|256e6a6';
0256e6a6 I--Q---  194 perm 3f030000  1000  1000 keyring  _ses: 3
20d035bf I--Q---    1 perm 3f010000  1000  1000 user     mykey: 16
```

### Código fuente del programa

```
/* key_instantiate.c */
#include <errno.h>
#include <keyutils.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <time.h>
#ifndef KEY_SPEC_REQUESTOR_KEYRING
#define KEY_SPEC_REQUESTOR_KEYRING      (-8)
#endif
int
main(int argc, char *argv[])
{

    int           akp_size;       /* Size of auth_key_payload */

    int           auth_key;

    char          dbuf[256];

    char          auth_key_payload[256];

    char          *operation;

    FILE          *fp;

    gid_t         gid;

    uid_t         uid;

    time_t        t;

    key_serial_t  key_to_instantiate, dest_keyring;

    key_serial_t  thread_keyring, process_keyring, session_keyring;

    if (argc != 8) {

        fprintf(stderr, "Usage: %s op key uid gid thread_keyring "

                        "process_keyring session_keyring\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fp = fopen("/tmp/key_instantiate.log", "w");

    if (fp == NULL)

        exit(EXIT_FAILURE);

    setbuf(fp, NULL);

    t = time(NULL);

    fprintf(fp, "Time: %s\n", ctime(&t));

    /*

     * The kernel passes a fixed set of arguments to the program

     * that it execs; fetch them.

     */

    operation = argv[1];

    key_to_instantiate = atoi(argv[2]);

    uid = atoi(argv[3]);

    gid = atoi(argv[4]);

    thread_keyring = atoi(argv[5]);

    process_keyring = atoi(argv[6]);

    session_keyring = atoi(argv[7]);

    fprintf(fp, "Command line arguments:\n");

    fprintf(fp, "  argv[0]:            %s\n", argv[0]);

    fprintf(fp, "  operation:          %s\n", operation);

    fprintf(fp, "  key_to_instantiate: %jx\n",

            (uintmax_t) key_to_instantiate);

    fprintf(fp, "  UID:                %jd\n", (intmax_t) uid);

    fprintf(fp, "  GID:                %jd\n", (intmax_t) gid);

    fprintf(fp, "  thread_keyring:     %jx\n",

            (uintmax_t) thread_keyring);

    fprintf(fp, "  process_keyring:    %jx\n",

            (uintmax_t) process_keyring);

    fprintf(fp, "  session_keyring:    %jx\n",

            (uintmax_t) session_keyring);

    fprintf(fp, "\n");

    /*

     * Assume the authority to instantiate the key named in argv[2].

     */

    if (keyctl(KEYCTL_ASSUME_AUTHORITY, key_to_instantiate) == -1) {

        fprintf(fp, "KEYCTL_ASSUME_AUTHORITY failed: %s\n",

                strerror(errno));

        exit(EXIT_FAILURE);

    }

    /*

     * Fetch the description of the key that is to be instantiated.

     */

    if (keyctl(KEYCTL_DESCRIBE, key_to_instantiate,

               dbuf, sizeof(dbuf)) == -1) {

        fprintf(fp, "KEYCTL_DESCRIBE failed: %s\n", strerror(errno));

        exit(EXIT_FAILURE);

    }

    fprintf(fp, "Key description:      %s\n", dbuf);

    /*

     * Fetch the payload of the authorization key, which is

     * actually the callout data given to request_key().

     */

    akp_size = keyctl(KEYCTL_READ, KEY_SPEC_REQKEY_AUTH_KEY,

                      auth_key_payload, sizeof(auth_key_payload));

    if (akp_size == -1) {

        fprintf(fp, "KEYCTL_READ failed: %s\n", strerror(errno));

        exit(EXIT_FAILURE);

    }

    auth_key_payload[akp_size] = '\0';

    fprintf(fp, "Auth key payload:     %s\n", auth_key_payload);

    /*

     * For interest, get the ID of the authorization key and

     * display it.

     */

    auth_key = keyctl(KEYCTL_GET_KEYRING_ID,

                      KEY_SPEC_REQKEY_AUTH_KEY);

    if (auth_key == -1) {

        fprintf(fp, "KEYCTL_GET_KEYRING_ID failed: %s\n",

                strerror(errno));

        exit(EXIT_FAILURE);

    }

    fprintf(fp, "Auth key ID:          %jx\n", (uintmax_t) auth_key);

    /*

     * Fetch key ID for the request_key(2) destination keyring.

     */

    dest_keyring = keyctl(KEYCTL_GET_KEYRING_ID,

                          KEY_SPEC_REQUESTOR_KEYRING);

    if (dest_keyring == -1) {

        fprintf(fp, "KEYCTL_GET_KEYRING_ID failed: %s\n",

                strerror(errno));

        exit(EXIT_FAILURE);

    }

    fprintf(fp, "Destination keyring:  %jx\n", (uintmax_t) dest_keyring);

    /*

     * Fetch the description of the authorization key.  This

     * allows us to see the key type, UID, GID, permissions,

     * and description (name) of the key.  Among other things,

     * we will see that the name of the key is a hexadecimal

     * string representing the ID of the key to be instantiated.

     */

    if (keyctl(KEYCTL_DESCRIBE, KEY_SPEC_REQKEY_AUTH_KEY,

               dbuf, sizeof(dbuf)) == -1)

    {

        fprintf(fp, "KEYCTL_DESCRIBE failed: %s\n", strerror(errno));

        exit(EXIT_FAILURE);

    }

    fprintf(fp, "Auth key description: %s\n", dbuf);

    /*

     * Instantiate the key using the callout data that was supplied

     * in the payload of the authorization key.

     */

    if (keyctl(KEYCTL_INSTANTIATE, key_to_instantiate,

               auth_key_payload, akp_size + 1, dest_keyring) == -1)

    {

        fprintf(fp, "KEYCTL_INSTANTIATE failed: %s\n",

                strerror(errno));

        exit(EXIT_FAILURE);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`keyctl(1)`, `add_key(2)`, `request_key(2)`, `keyctl(3)`, `recursive_key_scan(3)`, `recursive_session_key_scan(3)`, `capabilities(7)`, `credentials(7)`, `keyrings(7)`, `keyutils(7)`, `persistent-keyring(7)`, `process-keyring(7)`, `session-keyring(7)`, `thread-keyring(7)`, `user-keyring(7)`, `user_namespaces(7)`, `user-session-keyring(7)`, `request-key(8)`

Archivos del árbol de fuentes del núcleo en `Documentation/security/keys/`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
