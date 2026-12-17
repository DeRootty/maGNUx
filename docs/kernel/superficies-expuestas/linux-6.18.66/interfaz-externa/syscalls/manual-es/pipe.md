# pipe(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pipe.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005-2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pipe.2`; SHA-256 `5487e60b12c4bc629dd4299c7778278a76a563c8f402648a14e737b6b9f4b6ef`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`pipe, pipe2` - crear tubo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int pipe(int pipefd[2]);
```

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <fcntl.h>              /* Definition of O_* constants */
#include <unistd.h>
```

```
int pipe2(int pipefd[2], int flags);
```

```
/* On Alpha, IA-64, MIPS, SuperH, and SPARC/SPARC64, pipe() has the

   following prototype; see VERSIONS */
```

```
#include <unistd.h>
```

```
struct fd_pair {
    long fd[2];
};
struct fd_pair pipe(void);
```

## Descripción

`pipe()` crea una tubería, un canal de datos unidireccional que se puede utilizar para la comunicación entre procesos. `pipefd` se utiliza para devolver dos descriptores de archivos que se refieren a los extremos de la tubería. `pipefd[0]` se refiere al final de lectura de la tubería. `pipefd[1]` se refiere al final de la tubería. Los datos escritos al final de la tubería se amortiguan por el núcleo hasta que se lee desde el extremo de la tubería. Para más detalles, consulte `pipe(7)`.

Si `flags` es 0, entonces `pipe2()` es el mismo que `pipe()`. Los siguientes valores pueden ser combinado mediante OR bit a bit en `flags` para obtener diferentes comportamientos:

`O_CLOEXEC`

: Establece el indicador de close-on-exec (`FD_CLOEXEC`) en los dos nuevos descriptores de archivos. Vea la descripción de la misma indicador en `open(2)` por razones por las que esto puede ser útil.

`O_DIRECT` (desde Linux 3.4)

: Cree una tubería que realice I/O en modo "paquete". Cada `write(2)` a la tubería se trata como un paquete separado, y `read(2)`s de la tubería leerán un paquete a la vez. Tenga en cuenta los siguientes puntos:

•

: Las escrituras de más de `PIPE_BUF` bytes (ver `pipe(7)`) se dividirán en múltiples paquetes. La constante `PIPE_BUF` se define en `<limits.h>`.

•

: Si un `read(2)` especifica un tamaño de búfer que es más pequeño que el siguiente paquete, entonces se lee el número solicitado de bytes, y se descartan los bytes sobrantes del paquete. Especificar un tamaño de búfer de `PIPE_BUF` será suficiente para leer los paquetes más grandes posibles (ver el punto anterior).

•

: No se admiten paquetes de longitud cero. (A `read(2)` que especifica un tamaño de buffer de cero es un no-op, y devuelve 0.)

: Los núcleos más antiguos que no soportan esta indicador lo indicarán a través de un error `EINVAL`.

: Desde Linux 4.5, es posible cambiar la configuración `O_DIRECT` de un descriptor de ficheros de tubo utilizando `fcntl(2)`.

`O_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en las descripciones de archivos abiertas a las que se refieren los nuevos descriptores de archivo. Usar esta indicador guarda llamadas adicionales a `fcntl(2)` para lograr el mismo resultado.

`O_NOTIFICATION_PIPE`

: Desde Linux 5.8, el mecanismo de notificación general se construye en la parte superior de la tubería donde los empalmes del núcleo notifican mensajes en tuberías abiertas por espacio de usuario. El propietario de la tubería tiene que indicar al núcleo qué fuentes de eventos para observar y filtros también se pueden aplicar para seleccionar qué subevents deben ser colocados en la tubería.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, `errno` se establece para indicar el error, y `pipefd` se deja sin cambios.

En Linux (y otros sistemas), `pipe()` no modifica `pipefd` en fallo. Un requisito de estandarización de este comportamiento se agregó en `POSIX.1`-2008 `TC2`. La llamada al sistema `pipe2()` específica de Linux no modifica `pipefd` en fallo.

## Errores

`EFAULT`

: `pipefd` no es válido.

`EINVAL`

: (`pipe2()`) Valor inválido en `flags`.

`EMFILE`

: Se ha alcanzado el límite de procesamiento por número de descriptores de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite duro del usuario en memoria que se puede asignar para tuberías y el callador no es privilegiado; véase `pipe(7)`.

`ENOPKG`

: (`pipe2()`) `O_NOTIFICATION_PIPE` fue aprobada en `flags` y el soporte para notificaciones (`CONFIG_WATCH_QUEUE`) no se compiló en el núcleo.

## Versiones

El Sistema V `ABI` en algunas arquitecturas permite el uso de más de un registro para devolver múltiples valores; varias arquitecturas (nombre, Alpha, IA-64, `MIPS`, SuperH, y `SPARC`/`SPARC64`) (ab) usan esta función para implementar la llamada al sistema `pipe()` de una manera funcional: la llamada no toma ningún argumento y devuelve un par de descriptores de archivo. La función glibc `pipe()` wrapper se ocupa de manera transparente de esto. Vea `syscall(2)` para información sobre registros utilizados para almacenar el segundo descriptor de archivos.

## Estándares

`POSIX.1`-2024.

## Historia

`pipe()`

: `POSIX.1`-2001.

`pipe2()`

: `POSIX.1`-2024. Linux 2.6.27, glibc 2.9.

## Ejemplos

El siguiente programa crea una tubería, y luego `fork(2)`s para crear un proceso infantil; el niño hereda un conjunto duplicado de descriptores de archivos que se refieren a la misma tubería. Después de la `fork(2)`, cada proceso cierra el archivo descriptores que no necesita para la tubería (ver `pipe(7)`). El padre escribe la cadena contenida en el argumento de línea de comando del programa a la tubería, y el niño lee esta cadena por un tiempo

### Código fuente del programa

```
#include <err.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int    pipefd[2];

    char   buf;

    pid_t  cpid;

    if (argc != 2) {

        fprintf(stderr, "Usage: %s <string>\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    if (pipe(pipefd) == -1)

        err(EXIT_FAILURE, "pipe");

    cpid = fork();

    if (cpid == -1)

        err(EXIT_FAILURE, "fork");

    if (cpid == 0) {    /* Child reads from pipe */

        if (close(pipefd[1]) == -1)  /* Close unused write end */

            err(EXIT_FAILURE, "close");

        while (read(pipefd[0], &buf, 1) > 0) {

            if (write(STDOUT_FILENO, &buf, 1) != 1)

                err(EXIT_FAILURE, "write");

        }

        if (write(STDOUT_FILENO, "\n", 1) != 1)

            err(EXIT_FAILURE, "write");

        if (close(pipefd[0]) == -1)

            err(EXIT_FAILURE, "close");

        _exit(EXIT_SUCCESS);

    } else {            /* Parent writes argv[1] to pipe */

        if (close(pipefd[0]) == -1)  /* Close unused read end */

            err(EXIT_FAILURE, "close");

        if (write(pipefd[1], argv[1], strlen(argv[1])) != strlen(argv[1]))

            err(EXIT_FAILURE, "write");

        if (close(pipefd[1]) == -1)  /* Reader will see EOF */

            err(EXIT_FAILURE, "close");

        if (wait(NULL) == -1)        /* Wait for child */

            err(EXIT_FAILURE, "wait");

        exit(EXIT_SUCCESS);

    }
}
```

## Véase también

`fork(2)`, `read(2)`, `socketpair(2)`, `splice(2)`, `tee(2)`, `vmsplice(2)`, `write(2)`, `popen(3)`, `pipe(7)`
