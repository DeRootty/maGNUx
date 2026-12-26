# pipe(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/pipe.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005-2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/pipe.2`; SHA-256 `5487e60b12c4bc629dd4299c7778278a76a563c8f402648a14e737b6b9f4b6ef`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`pipe, pipe2` - crear una tubería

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

`pipe()` crea una tubería, un canal de datos unidireccional que se puede utilizar para la comunicación entre procesos. El array `pipefd` devuelve dos descriptores de archivo que se refieren a los extremos de la tubería. `pipefd[0]` se refiere al extremo de lectura y `pipefd[1]` al extremo de escritura. El kernel almacena en un búfer los datos escritos por el extremo de escritura hasta que se leen por el extremo de lectura. Para más detalles, consulte `pipe(7)`.

Si `flags` es 0, entonces `pipe2()` es el mismo que `pipe()`. Los siguientes valores pueden combinarse mediante OR bit a bit en `flags` para obtener diferentes comportamientos:

`O_CLOEXEC`

: Establece el indicador de close-on-exec (`FD_CLOEXEC`) en los dos nuevos descriptores de archivos. Vea la descripción de la misma indicador en `open(2)` por razones por las que esto puede ser útil.

`O_DIRECT` (desde Linux 3.4)

: Crea una tubería que realiza E/S en modo «paquete». Cada `write(2)` en la tubería se trata como un paquete separado, y cada `read(2)` lee un paquete a la vez. Tenga en cuenta los siguientes puntos:

•

: Las escrituras de más de `PIPE_BUF` bytes (ver `pipe(7)`) se dividirán en múltiples paquetes. La constante `PIPE_BUF` se define en `<limits.h>`.

•

: Si un `read(2)` especifica un tamaño de búfer que es más pequeño que el siguiente paquete, entonces se lee el número solicitado de bytes, y se descartan los bytes sobrantes del paquete. Especificar un tamaño de búfer de `PIPE_BUF` será suficiente para leer los paquetes más grandes posibles (ver el punto anterior).

•

: No se admiten paquetes de longitud cero. (Una llamada a `read(2)` con tamaño de búfer cero no realiza ninguna operación y devuelve 0.)

: Los núcleos más antiguos que no soportan esta indicador lo indicarán a través de un error `EINVAL`.

: Desde Linux 4.5, es posible cambiar la configuración `O_DIRECT` de un descriptor de archivo de la tubería utilizando `fcntl(2)`.

`O_NONBLOCK`

: Establecer el indicador de estado de archivo `O_NONBLOCK` en las descripciones de archivos abiertas a las que se refieren los nuevos descriptores de archivo. Usar este indicador evita llamadas adicionales a `fcntl(2)` para obtener el mismo resultado.

`O_NOTIFICATION_PIPE`

: Desde Linux 5.8, el mecanismo general de notificación se construye sobre las tuberías: el kernel inserta mensajes de notificación mediante splice en tuberías abiertas desde espacio de usuario. El propietario debe indicar al kernel qué fuentes de eventos observar; también se pueden aplicar filtros para seleccionar qué subeventos deben introducirse en la tubería.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, `errno` se establece para indicar el error, y `pipefd` se deja sin cambios.

En Linux (y otros sistemas), `pipe()` no modifica `pipefd` en fallo. Un requisito de estandarización de este comportamiento se agregó en `POSIX.1`-2008 `TC2`. La llamada al sistema `pipe2()` específica de Linux no modifica `pipefd` en fallo.

## Errores

`EFAULT`

: `pipefd` no es válido.

`EINVAL`

: (`pipe2()`) Valor inválido en `flags`.

`EMFILE`

: Se ha alcanzado el límite por proceso del número de descriptores de archivo abiertos.

`ENFILE`

: Se ha alcanzado el límite de todo el sistema en el número total de archivos abiertos.

`ENFILE`

: Se ha alcanzado el límite duro del usuario en memoria que se puede asignar para tuberías y el invocante no tiene privilegios; véase `pipe(7)`.

`ENOPKG`

: (`pipe2()`) se pasó `O_NOTIFICATION_PIPE` en `flags` y el soporte para notificaciones (`CONFIG_WATCH_QUEUE`) no se compiló en el núcleo.

## Versiones

La ABI System V permite en algunas arquitecturas usar más de un registro para devolver varios valores. Varias arquitecturas (Alpha, IA-64, MIPS, SuperH y SPARC/SPARC64) aprovechan esta característica para implementar la syscall `pipe()` de forma funcional: no recibe argumentos y, en caso de éxito, devuelve un par de descriptores de archivo. El envoltorio `pipe()` de glibc gestiona esta diferencia de forma transparente. Véase `syscall(2)` para información sobre los registros empleados para almacenar el segundo descriptor.

## Estándares

`POSIX.1`-2024.

## Historia

`pipe()`

: `POSIX.1`-2001.

`pipe2()`

: `POSIX.1`-2024. Linux 2.6.27, glibc 2.9.

## Ejemplos

El programa siguiente crea una tubería y después llama a `fork(2)` para crear un proceso hijo; este hereda un conjunto duplicado de descriptores de archivo que se refieren a la misma tubería. Tras `fork(2)`, cada proceso cierra los descriptores que no necesita para la tubería (véase `pipe(7)`). El padre escribe en la tubería la cadena del argumento de línea de comandos del programa; el hijo la lee de la tubería byte a byte y la reproduce en la salida estándar.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
