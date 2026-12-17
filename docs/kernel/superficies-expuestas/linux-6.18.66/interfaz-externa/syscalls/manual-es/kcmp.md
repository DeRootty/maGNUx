# kcmp(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/kcmp.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@openvz.org>; Copyright 2012-2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/kcmp.2`; SHA-256 `5d73aaf4c21be7af8c97db0b89b748f5eb2349a2ce57f1ef73de1b122bc649a7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`kcmp` - comparar dos procesos para determinar si comparten un recurso del núcleo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/kcmp.h>       /* Definition of KCMP_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_kcmp, pid_t pid1, pid_t pid2, int type,
            unsigned long idx1, unsigned long idx2);
```

`Note`: glibc no proporciona envoltura para `kcmp()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `kcmp()` puede utilizarse para comprobar si los dos procesos identificados por `pid1` y `pid2` comparten un recurso del núcleo como memoria virtual, descriptores de archivos, etc.

La autorización para emplear `kcmp()` se rige por ptrace modo de acceso `PTRACE_MODE_READ_REALCREDS` cheques contra `pid1` y `pid2`; ver `ptrace(2)`.

El argumento `type` especifica qué recurso se va a comparar en los dos procesos. Tiene uno de los siguientes valores:

`KCMP_FILE`

: Compruebe si un descriptor de archivos `idx1` en el proceso `pid1` se refiere a la misma descripción de archivo abierta (ver `open(2)`) como descriptor de archivos `idx2` en el proceso `pid2`. La existencia de dos descriptores de archivos que se refieren a la misma descripción de archivos abierto puede ocurrir como resultado de `dup(2)` (y similar) `fork(2)`, o descriptores de archivo que pasan a través de un dominio socket (ver `unix(7)`).

`KCMP_FILES`

: Compruebe si los procesos comparten el mismo conjunto de descriptores de archivos abiertos. Los argumentos `idx1` y `idx2` son ignorados. Vea la discusión de el indicador `CLONE_FILES` en `clone(2)`.

`KCMP_FS`

: Compruebe si los procesos comparten la misma información del sistema de archivos (es decir, máscara de creación de modos de archivo, directorio de trabajo y raíz del sistema de archivos). Los argumentos `idx1` y `idx2` son ignorados. Ver la discusión de el indicador `CLONE_FS` en `clone(2)`.

`KCMP_IO`

: Compruebe si los procesos comparten el contexto I/O. Los argumentos `idx1` y `idx2` son ignorados. Vea la discusión de el indicador `CLONE_IO` en `clone(2)`.

`KCMP_SIGHAND`

: Compruebe si los procesos comparten la misma tabla de las disposiciones de señal. Los argumentos `idx1` y `idx2` son ignorados. Vea la discusión de el indicador `CLONE_SIGHAND` en `clone(2)`.

`KCMP_SYSVSEM`

: Compruebe si los procesos comparten la misma lista de operaciones de deshacer de System V semaphore. Los argumentos `idx1` y `idx2` son ignorados. Vea la discusión de el indicador `CLONE_SYSVSEM` en `clone(2)`.

`KCMP_VM`

: Compruebe si los procesos comparten el mismo espacio de dirección. Los argumentos `idx1` y `idx2` son ignorados. Vea la discusión de el indicador `CLONE_VM` en `clone(2)`.

`KCMP_EPOLL_TFD` (desde Linux 4.13)

: Compruebe si el descriptor de archivos `idx1` del proceso `pid1` está presente en la instancia `epoll(7)` descrita por `idx2` del proceso `pid2`. El argumento `idx2` es un puntero a una estructura donde se describe el archivo de destino. Esta estructura tiene el formulario:

```
struct kcmp_epoll_slot {

    __u32 efd;

    __u32 tfd;

    __u64 toff;
};
```

Dentro de esta estructura, `efd` es un descriptor de archivos epoll devuelto desde `epoll_create(2)`, `tfd` es un número descriptor de archivo de destino, y `toff` es un archivo de destino offset contado desde cero. Varios objetivos diferentes pueden estar registrados con el mismo número de descriptor de archivos y establecer un offset específico ayuda a investigar cada uno de ellos.

Note que `kcmp()` no está protegido contra falsos positivos que pueden ocurrir si los procesos están en marcha actualmente. Uno debe detener los procesos enviando `SIGSTOP` (ver `signal(7)`) antes de la inspección con esta llamada al sistema para obtener resultados significativos.

## Valor de retorno

El valor de retorno de una exitosa llamada a `kcmp()` es simplemente el resultado de la comparación aritmética de punteros del núcleo (cuando el núcleo compara los recursos, utiliza sus direcciones de memoria).

La forma más fácil de explicar es considerar un ejemplo. Supongamos que `v1` y `v2` son las direcciones de recursos apropiados, entonces el valor de retorno es uno de los siguientes:

`0`

: `v1` es igual a `v2`; en otras palabras, los dos procesos comparten el recurso.

`1`

: `v1` es menos que `v2`.

`2`

: `v1` es mayor que `v2`.

`3`

: `v1` no es igual a `v2`, pero la información de pedido no está disponible.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

`kcmp()` fue diseñado para devolver valores adecuados para la clasificación. Esto es particularmente útil si se necesita comparar un gran número de descriptores de archivos.

## Errores

`EBADF`

: `type` es `KCMP_FILE` y `fd1` o `fd2` no es un descriptor de fichero abierto.

`EFAULT`

: La ranura epoll dirigida por `idx2` está fuera del espacio de dirección del usuario.

`EINVAL`

: `type` es inválido.

`ENOENT`

: El archivo de destino no está presente en `epoll(7)` instance.

`EPERM`

: La capacidad `CAP_SYS_PTRACE` es necesaria para inspeccionar los procesos que no posee. También se pueden aplicar otras limitaciones ptrace, como `CONFIG_SECURITY_YAMA`, que, cuando `/proc/sys/kernel/yama/ptrace_scope` es 2, limita `kcmp()` a procesos infantiles, véase `ptrace(2)`.

`ESRCH`

: El proceso `pid1` o `pid2` no existe.

## Estándares

Linux.

## Historia

Linux 3.5.

Antes de Linux 5.12, esta llamada al sistema está disponible sólo si el núcleo está configurado `CONFIG_CHECKPOINT_RESTORE`, ya que el propósito original de la llamada al sistema era el punto de control/restore en el espacio de usuario (`CRIU`) característica. (La alternativa a esta llamada al sistema habría sido exponer información de proceso adecuada a través de la `proc(5)` filesystem; esto se consideró inadecuado por razones de seguridad.) Desde Linux 5.12, esta llamada al sistema también está disponible si el núcleo está configurado `CONFIG_KCMP`.

## Notas

Vea `clone(2)` para obtener información de antecedentes sobre los recursos compartidos a que se hace referencia en esta página.

## Ejemplos

El programa a continuación utiliza `kcmp()` para probar si pares de descriptores de archivos se refieren a la misma descripción de archivo abierto. El programa prueba diferentes casos para los pares descriptores de archivos, como se describe en la salida del programa. Un ejemplo de ejecución del programa es el siguiente:

```
$ ./a.out;
Parent PID is 1144
Parent opened file on FD 3
PID of child of fork() is 1145
	Compare duplicate FDs from different processes:
		kcmp(1145, 1144, KCMP_FILE, 3, 3) ==> same
Child opened file on FD 4
	Compare FDs from distinct open()s in same process:
		kcmp(1145, 1145, KCMP_FILE, 3, 4) ==> different
Child duplicated FD 3 to create FD 5
	Compare duplicated FDs in same process:
		kcmp(1145, 1145, KCMP_FILE, 3, 5) ==> same
```

### Código fuente del programa

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <linux/kcmp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>
static int
kcmp(pid_t pid1, pid_t pid2, int type,

     unsigned long idx1, unsigned long idx2)
{

    return syscall(SYS_kcmp, pid1, pid2, type, idx1, idx2);
}
static void
test_kcmp(char *msg, pid_t pid1, pid_t pid2, int fd_a, int fd_b)
{

    printf("\t%s\n", msg);

    printf("\t\tkcmp(%jd, %jd, KCMP_FILE, %d, %d) ==> %s\n",

           (intmax_t) pid1, (intmax_t) pid2, fd_a, fd_b,

           (kcmp(pid1, pid2, KCMP_FILE, fd_a, fd_b) == 0) ?

                        "same" : "different");
}
int
main(void)
{

    int                fd1, fd2, fd3;

    static const char  pathname[] = "/tmp/kcmp.test";

    fd1 = open(pathname, O_CREAT | O_RDWR, 0600);

    if (fd1 == -1)

        err(EXIT_FAILURE, "open");

    printf("Parent PID is %jd\n", (intmax_t) getpid());

    printf("Parent opened file on FD %d\n\n", fd1);

    switch (fork()) {

    case -1:

        err(EXIT_FAILURE, "fork");

    case 0:

        printf("PID of child of fork() is %jd\n", (intmax_t) getpid());

        test_kcmp("Compare duplicate FDs from different processes:",

                  getpid(), getppid(), fd1, fd1);

        fd2 = open(pathname, O_CREAT | O_RDWR, 0600);

        if (fd2 == -1)

            err(EXIT_FAILURE, "open");

        printf("Child opened file on FD %d\n", fd2);

        test_kcmp("Compare FDs from distinct open()s in same process:",

                  getpid(), getpid(), fd1, fd2);

        fd3 = dup(fd1);

        if (fd3 == -1)

            err(EXIT_FAILURE, "dup");

        printf("Child duplicated FD %d to create FD %d\n", fd1, fd3);

        test_kcmp("Compare duplicated FDs in same process:",

                  getpid(), getpid(), fd1, fd3);

        break;

    default:

        wait(NULL);

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`clone(2)`, `unshare(2)`
