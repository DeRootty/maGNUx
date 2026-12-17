# eventfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/eventfd.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2008, Michael Kerrisk <tk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/eventfd.2`; SHA-256 `930949b511a032c5a3fef3354e62dfa7a5d404b461e285e2c928c2e479bbee92`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 6.

## Nombre

`eventfd` - crear un descriptor de archivos para la notificación de eventos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/eventfd.h>
```

```
int eventfd(unsigned int initval, int flags);
```

## Descripción

`eventfd()` crea un "objeto de eventos" que puede ser utilizado como un mecanismo de espera/notificación de eventos por aplicaciones de espacio-usuario, y por el kernel para notificar aplicaciones de espacio-usuario de eventos. 64-bit integer (inteligente)`uint64_t`) contador que se mantiene por el núcleo. Este contador se inicializa con el valor especificado en el argumento `initval`.

Como su valor de retorno, `eventfd()` devuelve un nuevo descriptor de archivos que puede ser utilizado para referirse al objeto eventfd.

Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para cambiar el comportamiento de `eventfd()`:

`EFD_CLOEXEC` (desde Linux 2.6.27)

: Establece el indicador de acceso cercano a la página web (`FD_CLOEXEC`) en el nuevo descriptor de archivos. Vea la descripción de el indicador `O_CLOEXEC` en `open(2)` por razones de por qué puede ser útil.

`EFD_NONBLOCK` (desde Linux 2.6.27)

: Establecer el indicador de estado de archivo `O_NONBLOCK` en la descripción de archivo abierta (ver `open(2)`) a la que se refiere el nuevo descriptor de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`EFD_SEMAPHORE` (desde Linux 2.6.30)

: Proporcione semántica similar a semáfora para lecturas del nuevo descriptor de archivos.

Hasta Linux 2.6.26, el argumento `flags` no se utiliza, y debe ser especificado como cero.

Las siguientes operaciones se pueden realizar en el descriptor de archivos devuelto por `eventfd()`:

`read(2)`

: Cada `read(2)` de éxito devuelve un 8-byte integer. A `read(2)` falla con el error `EINVAL` si el tamaño del búfer suministrado es menor que 8 bytes.

: El valor de retorno por `read(2)` está en orden de byte host, es decir, el orden de byte nativo para los enteros en la máquina de acogida.

: La semántica de `read(2)` depende de si el contador de eventfd tiene actualmente un valor no cero y si el indicador `EFD_SEMAPHORE` se especificó al crear el descriptor de archivo eventfd:

•

: Si `EFD_SEMAPHORE` no fue especificado y el contador de eventfd tiene un valor no cero, entonces un `read(2)` devuelve 8 bytes que contiene ese valor, y el valor del contador se restablece a cero.

•

: Si `EFD_SEMAPHORE` fue especificado y el contador de eventfd tiene un valor no cero, entonces un `read(2)` devuelve 8 bytes que contiene el valor 1, y el valor del contador es decrementado por 1.

•

: Si el contador de eventfd es cero en el momento de la llamada a `read(2)`, entonces la llamada se bloquea hasta que el contador se convierte en nocero (a qué hora, el `read(2)` procede como se describe anteriormente) o falla con el error `EAGAIN` si el descriptor de archivo se ha hecho sin bloqueo.

`write(2)`

: A `write(2)` llamada añade el 8- valor entero de byte suministrado en su buffer al contador. El valor máximo que puede ser almacenado en el contador es el mayor sin señalización 64- valor bit menos 1 (es decir, 0xfffffffffffffffe). Si la adición causaría que el valor del contador supere el máximo, entonces el `write(2)` o bloques hasta una `read(2)` se realiza en el descriptor de archivo, o falla con el error `EAGAIN` si el archivo Descriptor ha sido hecho sin bloqueo.

: A `write(2)` falla con el error `EINVAL` si el tamaño del búfer suministrado es menor que 8 bytes, o si se intenta escribir el valor 0xffffffffffffffff.

`poll(2)`

`select(2)`

(y similar)

: El descriptor de archivos devueltos soporta `poll(2)` (y analógicamente `epoll(7)`) y `select(2)`, como sigue:

•

: El descriptor de archivo es legible (el `select(2)` `readfds` argumentación; `poll(2)` `POLLIN` indicador) si el contador tiene un valor mayor que 0.

•

: El descriptor de archivo es writable (el `select(2)` `writefds` argumentación; `poll(2)` `POLLOUT` indicador) si es posible escribir un valor de al menos "1"sin bloquear.

•

: Si se detectó un desbordamiento del valor contador, `select(2)` indica que el descriptor de archivos es legible y receptible, y `poll(2)` devuelve un evento `POLLERR`. Como se ha indicado anteriormente, `write(2)` nunca puede desbordar el contador. Sin embargo, puede ocurrir un desbordamiento si 2^64 eventfd "postes de señalización" fueron realizados por el subsistema `KAIO`, prácticamente improbible, pero prácticamente imposible. Si se ha producido un desbordamiento, `read(2)` devolverá ese valor máximo `uint64_t` (es decir, 0xffffffffffffffff).

: El descriptor de archivos eventfd también admite las otras API de multixing descriptor de archivos: `pselect(2)` y `ppoll(2)`.

`close(2)`

: Cuando el descriptor de archivo ya no es necesario, debe cerrarse. Cuando todos los descriptores de archivos asociados con el mismo objeto eventfd han sido cerrados, los recursos para objeto son liberados por el núcleo.

Una copia del descriptor de archivos creado por `eventfd()` es heredado por el niño producido por `fork(2)`. El descriptor de archivo duplicado está asociado con el mismo objeto eventfd. Los descriptores de archivos creados por `eventfd()` se conservan a través de `execve(2)`, a menos que se haya fijado el indicador de close-on-exec.

## Valor de retorno

En caso de éxito, `eventfd()` devuelve un nuevo descriptor de archivo eventfd. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EINVAL`

: Se especificó un valor no compatible en `flags`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENODEV`

: No podía montar (interno) dispositivo anónimo de inodo.

`ENOMEM`

: No había suficiente memoria para crear un nuevo descriptor de archivos eventfd.

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| eventfd () | Seguridad de los panes | MT-Safe |

## Versiones

### Diferencias de biblioteca/canal C

Hay dos llamadas subyacentes del sistema Linux: `eventfd()` y el más reciente `eventfd2()`. La llamada anterior del sistema no implementa un argumento `flags`. Esta última llamada al sistema implementa los valores `flags` descritos anteriormente. La función de envoltura glibc utilizará `eventfd2()` donde está disponible.

### Características adicionales de glibc

La biblioteca `GNU` C define un tipo adicional, y dos funciones que intentan abstractar algunos de los detalles de la lectura y escritura en un descriptor de archivo eventfd:

```
typedef uint64_t eventfd_t;
int eventfd_read(int fd, eventfd_t *value);
int eventfd_write(int fd, eventfd_t value);
```

Las funciones realizan las operaciones de lectura y escritura en un descriptor de archivo eventfd, devolviendo 0 si el número correcto de bytes fue transferido, o -1 de otra manera.

## Estándares

Linux, `GNU`.

## Historia

`eventfd()`

: Linux 2.6.22, glibc 2.8.

`eventfd2()`

: Linux 2.6.27 (ver `VERSIONS`). Desde glibc 2.9, el envoltorio `eventfd()` empleará la llamada al sistema `eventfd2()`, si es compatible con el núcleo.

## Notas

Las aplicaciones pueden utilizar un descriptor de archivos eventfd en lugar de una tubería (ver `pipe(2)`) en todos los casos en que se utiliza una tubería simplemente para señalizar eventos. La cabeza superior del kernel de un descriptor de archivo eventfd es mucho menor que la de una tubería, y sólo se requiere un descriptor de archivo (ver los dos necesarios para una tubería).

Cuando se utiliza en el núcleo, un descriptor de archivos eventfd puede proporcionar un puente del núcleo al espacio de usuario, permitiendo, por ejemplo, funcionalidades como `KAIO` (kernel `AIO`) para indicar a un descriptor de archivos que alguna operación está completa.

Un punto clave sobre un descriptor de archivos eventfd es que puede ser monitoreado como cualquier otro descriptor de archivos usando `select(2)`, `poll(2)`, o `epoll(7)`Esto significa que una aplicación puede monitorear simultáneamente la preparación de archivos "tradicionales" y la preparación de otros mecanismos del núcleo que soportan la interfaz de eventfd. (Sin la interfaz de evento. `eventfd()` interfaz, estos mecanismos no podrían ser multiplexados a través de `select(2)`, `poll(2)`, o `epoll(7)`.)

El valor actual de un contador de eventfd se puede ver a través de la entrada para el descriptor de archivo correspondiente en el proceso `/proc/`pid`/fdinfo` directorio. `proc(5)` para más detalles.

## Ejemplos

El siguiente programa crea un descriptor de archivos eventfd y luego tene para crear un proceso infantil. Mientras el padre duerme brevemente, el niño escribe cada uno de los enteros suministrados en los argumentos de línea de comandos del programa al descriptor de archivos eventfd. Cuando el padre ha terminado de dormir, se lee desde el descriptor de archivo eventfd.

La siguiente sesión de shell muestra una muestra del programa:

```
$ ./a.out 1 2 4 7 14
Child writing 1 to efd
Child writing 2 to efd
Child writing 4 to efd
Child writing 7 to efd
Child writing 14 to efd
Child completed write loop
Parent about to read
Parent read 28 (0x1c) from efd
```

### Código fuente del programa

```
#include <err.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/eventfd.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int       efd;

    uint64_t  u;

    ssize_t   s;

    if (argc < 2) {

        fprintf(stderr, "Usage: %s <num>...\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    efd = eventfd(0, 0);

    if (efd == -1)

        err(EXIT_FAILURE, "eventfd");

    switch (fork()) {

    case 0:

        for (size_t j = 1; j < argc; j++) {

            printf("Child writing %s to efd\n", argv[j]);

            u = strtoull(argv[j], NULL, 0);

                    /* strtoull() allows various bases */

            s = write(efd, &u, sizeof(uint64_t));

            if (s != sizeof(uint64_t))

                err(EXIT_FAILURE, "write");

        }

        printf("Child completed write loop\n");

        exit(EXIT_SUCCESS);

    default:

        sleep(2);

        printf("Parent about to read\n");

        s = read(efd, &u, sizeof(uint64_t));

        if (s != sizeof(uint64_t))

            err(EXIT_FAILURE, "read");

        printf("Parent read %w64u (%#w64x) from efd\n", u, u);

        exit(EXIT_SUCCESS);

    case -1:

        err(EXIT_FAILURE, "fork");

    }
}
```

## Véase también

`futex(2)`, `pipe(2)`, `poll(2)`, `read(2)`, `select(2)`, `signalfd(2)`, `timerfd_create(2)`, `write(2)`, `epoll(7)`, `sem_overview(7)`
