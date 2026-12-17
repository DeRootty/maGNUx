# keyctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/keyctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2016, Eugene Syromyatnikov <evgsyr@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/keyctl.2`; SHA-256 `78c76d70eeda2d279cf6874a548b31e34119ee55384c852c1e5574a2646d740e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`keyctl` - manipular la instalación clave de gestión del núcleo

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

`keyctl()` permite que los programas de usuario-espacio realicen la manipulación de claves.

La operación realizada por `keyctl()` se determina por el valor del argumento `op`. Cada una de estas operaciones está envuelta por la biblioteca `libkeyutils` (provista por el paquete `keyutils`) en funciones individuales (ver `keyctl(3)`) para permitir que el compilador pueda comprobar tipos.

Los valores permitidos para `op` son:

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

Para una llamada exitosa, el valor de retorno depende de la operación.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: No se permitió la operación solicitada.

`EDQUOT`

: La cuota clave para el usuario del callador sería excedida creando una llave o vinculandola con el llavero.

`EINVAL`

: El tamaño de la cadena (incluyendo el byte null terminante) especificado en `arg3` (el tipo clave) o `arg4` (la descripción clave) superó el límite (32 bytes y 4096 bytes respectivamente).

`EKEYEXPIRED`

: Se encontró o especificó una llave caducada.

`EKEYREJECTED`

: Se encontró o especificó una llave rechazada.

`EKEYREVOKED`

: Se encontró o especificó una llave revocada.

`ENOKEY`

: No se encontró llave que coincida o se especificó una llave inválida.

`ENOMEM`

: Una de las rutinas de asignación de memoria del núcleo falló durante la ejecución de la síscall.

`ENOTDIR`

: Se esperaba una clave de tipo llavero, pero se proporcionó el ID de una llave con un tipo diferente.

## Versiones

Un envoltorio se proporciona en la biblioteca `libkeyutils`. (El paquete acompañante proporciona el archivo `<keyutils.h>` header.) Sin embargo, en lugar de utilizar esta llamada al sistema directamente, probablemente desea utilizar las diversas funciones de biblioteca mencionadas en las descripciones de operaciones individuales arriba.

## Estándares

Linux.

## Historia

Linux 2.6.10.

## Ejemplos

El programa que aparece a continuación proporciona subconjunto de la funcionalidad del programa `request-key(8)` proporcionado por el paquete `keyutils`. Para fines informativos, el programa registra varias informaciones en un archivo de registro.

Como se describe en `request_key(2)`, el programa `request-key(8)` se invoca con argumentos de línea de comandos que describen una clave que debe ser instantánea. El programa de ejemplo sembra y registra estos argumentos. El programa asume autoridad para instantánear la clave solicitada, y luego instantánea esa clave.

La siguiente sesión de shell demuestra el uso de este programa. En la sesión, compilamos el programa y luego lo usamos para reemplazar temporalmente el programa estándar `request-key(8)`. (Nota que temporalmente desactivar el programa estándar `request-key(8)` puede no estar seguro en algunos sistemas.) Mientras que nuestro programa de ejemplo está instalado, utilizamos el programa de ejemplo mostrado en `request_key(2)` para solicitar una clave.

```
$ cc -o key_instantiate key_instantiate.c -lkeyutils;
$ sudo mv /sbin/request-key /sbin/request-key.backup;
$ sudo cp key_instantiate /sbin/request-key;
$ ./t_request_key user mykey somepayloaddata;
Key ID is 20d035bf
$ sudo mv /sbin/request-key.backup /sbin/request-key;
```

Mirando el archivo de registro creado por este programa, podemos ver los argumentos de línea de comandos suministrados a nuestro programa de ejemplo:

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

Las últimas líneas de la salida anterior muestran que el programa de ejemplo fue capaz de buscar:

•

: la descripción de la clave que debe ser instantánea, que incluye el nombre de la clave (`mykey`);

•

: la carga útil de la clave de autorización, que consistía en los datos (`somepayloaddata`) pasados a `request_key(2)`;

•

: el llavero de destino que se especificó en la llamada a `request_key(2)`; y

•

: la descripción de la clave de autorización, donde podemos ver que el nombre de la clave de autorización coincide con el ID de la clave que debe ser instantánea (`20d035bf`).

El programa de ejemplo en `request_key(2)` especificó el llavero de destino como `KEY_SPEC_SESSION_KEYRING`. Al examinar el contenido de `/proc/keys`, podemos ver que esto se tradujo al ID del llavero de destino (`0256e6a6`) mostrado en la salida de registro arriba; también podemos ver la clave de nueva creación con el nombre `mykey` y ID `20d035bf`.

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

Los archivos fuente del núcleo bajo `Documentation/security/keys/`.
