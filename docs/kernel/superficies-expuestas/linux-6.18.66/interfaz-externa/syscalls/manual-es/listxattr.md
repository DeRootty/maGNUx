# listxattr(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/listxattr.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, Andreas Grünbacher <agruen@gnu.org>; Copyright 2001, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/listxattr.2`; SHA-256 `fe8250625581802af5968596bb933899d2daef9cdaf488915c40e051706a8c3c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`listxattr, llistxattr, flistxattr` - lista de nombres de atributos extendidos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/xattr.h>
```

```
ssize_t listxattr(const char *path, char *_Nullable list, size_t size);
ssize_t llistxattr(const char *path, char *_Nullable list, size_t size);
ssize_t flistxattr(int fd, char *_Nullable list, size_t size);
```

## Descripción

Los atributos extendidos son `name`:`value` pares asociados con inodes (archivos, directorios, enlaces simbólicos, etc.) Son extensiones a los atributos normales que se asocian con todos los inodes en el sistema (es decir, los datos `stat(2)`). Una visión completa de los atributos extendidos conceptos se pueden encontrar en `xattr(7)`.

`listxattr()` recupera la lista de nombres de atributos extendidos asociados con el dado `path` en el sistema de archivos. La lista recuperada se coloca en `list`, un búfer de callador alocado cuyo tamaño (en bytes) se especifica en el argumento `size`. La lista es el conjunto de nombres (noll-terminated), uno tras otro. Nombres de atributos extendidos a los que el proceso invocante no tiene acceso puede ser omitido de la lista. La longitud del nombre de atributo `list` es devuelto.

`llistxattr()` es idéntica a `listxattr()`, excepto en el caso de un enlace simbólico, donde se recupera la lista de nombres de atributos extendidos asociados con el enlace mismo, no el archivo al que se refiere.

`flistxattr()` es idéntico a `listxattr()`, sólo el archivo abierto a que se refiere `fd` (como devuelto por `open(2)`) es interrogado en lugar de `path`.

Un atributo extendido único `name` es una cadena delimitada nula. El nombre incluye un prefijo espacio de nombres; puede haber varios espacios de nombres descomunales asociados con un inodo individual.

Si `size` se especifica como cero, estas llamadas devuelven el tamaño actual de la lista de nombres de atributos extendidos (y dejan `list` sin cambios). Esto puede utilizarse para determinar el tamaño del búfer que debe ser suministrado en una llamada posterior. (Pero, tenga en cuenta que hay una posibilidad de que el conjunto de atributos extendidos puede cambiar entre las dos llamadas, de modo que todavía es necesario comprobar el estado de retorno de la segunda llamada.)

### Ejemplo

El `list` de nombres es devuelto como una matriz sin orden de cadenas de caracteres null-terminated (los nombres atributos están separados por bytes null ('\0')), como este:

```
user.name1\0system.name1\0user.name2\0
```

Los sistemas de archivos que implementan `POSIX` ACLs usando atributos extendidos pueden devolver un `list` como este:

```
system.posix_acl_access\0system.posix_acl_default\0
```

## Valor de retorno

En caso de éxito, se devuelve un número no negativo que indica el tamaño de la lista de nombres de atributos extendidos. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`E2BIG`

: El tamaño de la lista de nombres de atributos extendidos es mayor que el tamaño máximo permitido; la lista no puede ser recuperada. Esto puede suceder en los sistemas de archivos que soportan un número ilimitado de atributos extendidos por archivo, tales como `XFS`, por ejemplo. `BUGS`.

`ENOTSUP`

: Los atributos extendidos no son compatibles con el sistema de archivos, o están deshabilitados.

`ERANGE`

: El `size` del buffer `list` es demasiado pequeño para mantener el resultado.

Además, también pueden ocurrir los errores documentados en `stat(2)`.

## Estándares

Linux.

## Historia

Linux 2.4, glibc 2.3.

## Fallos

Como se indica en `xattr(7)`, el `VFS` impone un límite de 64 kB en el tamaño de la lista de nombres de atributos extendidos devuelta por `listxattr()`. Si el tamaño total de nombres de atributos adjuntos a un archivo excede este límite, ya no es posible recuperar la lista de nombres de atributos.

## Ejemplos

El siguiente programa demuestra el uso de `listxattr()` y `getxattr(2)`. Para el archivo cuyo nombre de ruta se proporciona como un argumento de línea de comandos, enumera todos los atributos de archivo extendidos y sus valores.

Para mantener el código simple, el programa asume que las claves de atributo y los valores son constantes durante la ejecución del programa. Un programa de producción debe esperar y manejar cambios durante la ejecución del programa. Por ejemplo, el número de bytes requeridos para las teclas de atributo podría aumentar entre las dos llamadas a `listxattr()`. Una aplicación podría manejar esta posibilidad usando un bucle que retrata la llamada (tal vez hasta un número máximo predeterminado de intentos) con un búfer más grande cada vez que falla con el error `ERANGE`. Las llamadas a `getxattr(2)` podrían manejarse de forma similar.

La siguiente salida fue grabada por primera vez creando un archivo, estableciendo algunos atributos de archivo extendidos, y luego enumerando los atributos con el programa de ejemplo.

### Producto de ejemplo

```
$ touch /tmp/foo;
$ setfattr -n user.fred -v chocolate /tmp/foo;
$ setfattr -n user.frieda -v bar /tmp/foo;
$ setfattr -n user.empty /tmp/foo;
$ ./listxattr /tmp/foo;
user.fred: chocolate
user.frieda: bar
user.empty: <no value>
```

### Fuente del programa (listxattr.c)

```
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/xattr.h>
int
main(int argc, char *argv[])
{

    char     *buf, *key, *val;

    ssize_t  buflen, keylen, vallen;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s path\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    /*

     * Determine the length of the buffer needed.

     */

    buflen = listxattr(argv[1], NULL, 0);

    if (buflen == -1) {

        perror("listxattr");

        exit(EXIT_FAILURE);

    }

    if (buflen == 0) {

        printf("%s has no attributes.\n", argv[1]);

        exit(EXIT_SUCCESS);

    }

    /*

     * Allocate the buffer.

     */

    buf = malloc(buflen);

    if (buf == NULL) {

        perror("malloc");

        exit(EXIT_FAILURE);

    }

    /*

     * Copy the list of attribute keys to the buffer.

     */

    buflen = listxattr(argv[1], buf, buflen);

    if (buflen == -1) {

        perror("listxattr");

        exit(EXIT_FAILURE);

    }

    /*

     * Loop over the list of zero terminated strings with the

     * attribute keys.  Use the remaining buffer length to determine

     * the end of the list.

     */

    key = buf;

    while (buflen > 0) {

        /*

         * Output attribute key.

         */

        printf("%s: ", key);

        /*

         * Determine length of the value.

         */

        vallen = getxattr(argv[1], key, NULL, 0);

        if (vallen == -1)

            perror("getxattr");

        if (vallen > 0) {

            /*

             * Allocate value buffer.

             * One extra byte is needed to append 0x00.

             */

            val = malloc(vallen + 1);

            if (val == NULL) {

                perror("malloc");

                exit(EXIT_FAILURE);

            }

            /*

             * Copy value to buffer.

             */

            vallen = getxattr(argv[1], key, val, vallen);

            if (vallen == -1) {

                perror("getxattr");

            } else {

                /*

                 * Output attribute value.

                 */

                val[vallen] = 0;

                printf("%s", val);

            }

            free(val);

        } else if (vallen == 0) {

            printf("<no value>");

        }

        printf("\n");

        /*

         * Forward to next attribute key.

         */

        keylen = strlen(key) + 1;

        buflen -= keylen;

        key += keylen;

    }

    free(buf);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`getfattr(1)`, `setfattr(1)`, `getxattr(2)`, `open(2)`, `removexattr(2)`, `setxattr(2)`, `stat(2)`, `symlink(7)`, `xattr(7)`
