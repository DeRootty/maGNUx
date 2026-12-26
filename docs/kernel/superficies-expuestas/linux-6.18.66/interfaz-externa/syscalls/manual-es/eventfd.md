# eventfd(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/eventfd.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-051.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2008, Michael Kerrisk <tk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/eventfd.2`; SHA-256 `930949b511a032c5a3fef3354e62dfa7a5d404b461e285e2c928c2e479bbee92`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 6.

## Nombre

`eventfd` - crear un descriptor de archivo para notificar eventos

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

`eventfd()` crea un «objeto eventfd» que las aplicaciones de espacio de usuario pueden utilizar para esperar y notificar eventos. El núcleo también puede usarlo para notificar eventos a esas aplicaciones. El objeto contiene un contador entero de 64 bits sin signo (`uint64_t`) que mantiene el núcleo. El contador se inicializa con el valor del argumento `initval`.

`eventfd()` devuelve un nuevo descriptor de archivo que permite hacer referencia al objeto eventfd.

Para modificar el comportamiento de `eventfd()` se pueden combinar en `flags` los siguientes valores mediante el OR bit a bit.

| Indicador | Efecto |
|---|---|
| `EFD_CLOEXEC` (desde Linux 2.6.27) | Activa en el nuevo descriptor el indicador de cierre al ejecutar otro programa (`FD_CLOEXEC`). La descripción de `O_CLOEXEC` en `open(2)` explica su utilidad. |
| `EFD_NONBLOCK` (desde Linux 2.6.27) | Activa el indicador de estado `O_NONBLOCK` en la descripción de archivo abierto a la que apunta el nuevo descriptor (véase `open(2)`). Ahorra las llamadas adicionales a `fcntl(2)` necesarias para obtener el mismo resultado. |
| `EFD_SEMAPHORE` (desde Linux 2.6.30) | Da a las lecturas del nuevo descriptor un comportamiento similar al de un semáforo, según se detalla más adelante. |

Hasta Linux 2.6.26 inclusive, el argumento `flags` no se utilizaba y debía valer cero.

Se pueden realizar las siguientes operaciones sobre el descriptor que devuelve `eventfd()`.

**`read(2)`**

Cada lectura correcta entrega un entero de 8 bytes. Si el búfer proporcionado tiene menos de 8 bytes, `read(2)` falla con `EINVAL`. El entero se entrega en el orden de bytes nativo de la máquina.

El comportamiento de `read(2)` depende del valor del contador y de si se especificó `EFD_SEMAPHORE` al crear el descriptor.

- Si el contador es distinto de cero y se omitió `EFD_SEMAPHORE`, la lectura entrega 8 bytes con el valor del contador y lo pone a cero.
- Si el contador es distinto de cero y se especificó `EFD_SEMAPHORE`, la lectura entrega 8 bytes con el valor 1 y reduce el contador en una unidad.
- Si el contador vale cero al llamar a `read(2)`, la llamada se bloquea hasta que el contador deje de valer cero y entonces procede como se acaba de describir. Si el descriptor está en modo no bloqueante, la llamada falla con `EAGAIN`.

**`write(2)`**

`write(2)` suma al contador el entero de 8 bytes proporcionado en el búfer. El valor máximo que se puede almacenar de este modo es el mayor entero sin signo de 64 bits menos 1, es decir, `0xfffffffffffffffe`. Si la suma superase ese máximo, `write(2)` se bloquea hasta que se realiza una lectura con `read(2)` sobre el descriptor o falla con `EAGAIN` si el descriptor está en modo no bloqueante.

`write(2)` falla con `EINVAL` si el búfer proporcionado tiene menos de 8 bytes o si se intenta escribir el valor `0xffffffffffffffff`.

**`poll(2)`, `select(2)` y operaciones similares**

El descriptor admite `poll(2)`, de forma análoga `epoll(7)`, y también `select(2)`.

- Está listo para lectura si el contador es mayor que 0. Así se indica en `readfds` de `select(2)` y mediante `POLLIN` en `poll(2)`.
- Está listo para escritura si se puede escribir un valor de al menos 1 sin bloquearse. Así se indica en `writefds` de `select(2)` y mediante `POLLOUT` en `poll(2)`.
- Si se detecta un desbordamiento del contador, `select(2)` señala que el descriptor está listo tanto para lectura como para escritura y `poll(2)` devuelve un evento `POLLERR`. Como se ha indicado, `write(2)` nunca puede desbordar el contador. Sin embargo, podría desbordarse si el subsistema KAIO realizara 2⁶⁴ notificaciones de eventfd, algo teóricamente posible pero improbable en la práctica. Tras un desbordamiento, `read(2)` entrega el valor máximo de `uint64_t`, es decir, `0xffffffffffffffff`.

El descriptor eventfd también admite las otras interfaces de multiplexación de descriptores de archivo, `pselect(2)` y `ppoll(2)`.

**`close(2)`**

El descriptor debe cerrarse cuando deje de ser necesario. Cuando se han cerrado todos los descriptores asociados al mismo objeto eventfd, el núcleo libera los recursos del objeto.

El proceso hijo creado por `fork(2)` hereda una copia del descriptor creado por `eventfd()`. El descriptor duplicado está asociado al mismo objeto eventfd. Los descriptores creados por `eventfd()` se conservan al ejecutar `execve(2)`, salvo que tengan activado el indicador de cierre al ejecutar otro programa.

## Valor de retorno

En caso de éxito, `eventfd()` devuelve un nuevo descriptor de archivo eventfd. En caso de error, devuelve `-1` y asigna a `errno` el valor que indica la causa.

## Errores

| Error | Causa |
|---|---|
| `EINVAL` | Se especificó un valor no admitido en `flags`. |
| `EMFILE` | Se ha alcanzado el límite de descriptores de archivo abiertos por proceso. |
| `ENFILE` | Se ha alcanzado el límite del sistema para el número total de archivos abiertos. |
| `ENODEV` | No se pudo montar el dispositivo interno de inodos anónimos. |
| `ENOMEM` | No había memoria suficiente para crear otro descriptor eventfd. |

## Atributos

Los términos de esta sección se explican en `attributes(7)`.

| Interfaz | Atributo | Valor |
|---|---|---|
| `eventfd()` | Seguridad entre hilos | `MT-Safe` |

## Versiones

### Diferencias entre la biblioteca de C y el núcleo

Linux ofrece dos llamadas al sistema subyacentes, `eventfd()` y la más reciente `eventfd2()`. La primera carece del argumento `flags` y la segunda admite los valores de `flags` descritos anteriormente. La función envoltorio de glibc utiliza `eventfd2()` cuando está disponible.

### Funciones adicionales de glibc

La biblioteca de C de GNU define un tipo adicional y dos funciones para simplificar algunos detalles de la lectura y la escritura en un descriptor eventfd.

```
typedef uint64_t eventfd_t;
int eventfd_read(int fd, eventfd_t *value);
int eventfd_write(int fd, eventfd_t value);
```

Estas funciones leen y escriben en un descriptor eventfd. Devuelven 0 si se transfirió el número correcto de bytes y `-1` en caso contrario.

## Estándares

Linux, GNU.

## Historia

- `eventfd()` se incorporó en Linux 2.6.22 y glibc 2.8.
- `eventfd2()` se incorporó en Linux 2.6.27 (véase **Versiones**). Desde glibc 2.9, la función envoltorio `eventfd()` emplea la llamada al sistema `eventfd2()` si el núcleo la admite.

## Notas

Las aplicaciones pueden utilizar un descriptor eventfd en lugar de una tubería (véase `pipe(2)`) siempre que la única finalidad de esta sea notificar eventos. El coste para el núcleo es mucho menor con eventfd y basta un descriptor de archivo, frente a los dos que requiere una tubería.

Desde el núcleo, un descriptor eventfd permite comunicar eventos al espacio de usuario. Por ejemplo, el subsistema de E/S asíncrona del núcleo (KAIO) puede indicar a través de un descriptor que una operación ha terminado.

Una propiedad fundamental de eventfd es que se puede vigilar el descriptor con `select(2)`, `poll(2)` o `epoll(7)` igual que cualquier otro descriptor de archivo. De esta forma, una aplicación puede observar simultáneamente la disponibilidad de archivos «tradicionales» y la de otros mecanismos del núcleo que admiten eventfd. Sin la interfaz `eventfd()`, estos mecanismos no podrían multiplexarse mediante `select(2)`, `poll(2)` o `epoll(7)`.

El valor actual del contador se puede consultar en la entrada del descriptor correspondiente dentro del directorio `/proc/pid/fdinfo` del proceso. Véase `proc(5)` para más detalles.

## Ejemplos

El programa siguiente crea un descriptor eventfd y llama a `fork()` para crear un proceso hijo. Mientras el padre duerme brevemente, el hijo escribe en el descriptor cada entero que se ha pasado al programa como argumento de la línea de órdenes. Al despertar, el padre lee del descriptor.

Esta sesión de intérprete de órdenes muestra una ejecución del programa.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
