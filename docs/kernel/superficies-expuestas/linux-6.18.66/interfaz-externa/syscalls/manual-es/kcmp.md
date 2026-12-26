# kcmp(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/kcmp.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-036.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2012, Cyrill Gorcunov <gorcunov@openvz.org>; Copyright 2012-2016, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/kcmp.2`; SHA-256 `5d73aaf4c21be7af8c97db0b89b748f5eb2349a2ce57f1ef73de1b122bc649a7`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.


## Nombre

`kcmp` — comparar dos procesos para determinar si comparten un recurso del núcleo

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

**Nota:** glibc no proporciona un envoltorio para `kcmp()`, por lo que es necesario utilizar `syscall(2)`.

## Descripción

La llamada al sistema `kcmp()` puede utilizarse para comprobar si los dos procesos identificados por `pid1` y `pid2` comparten un recurso del núcleo, como memoria virtual, descriptores de fichero, etc.

El permiso para utilizar `kcmp()` está regido por las comprobaciones del modo de acceso de ptrace `PTRACE_MODE_READ_REALCREDS` respecto de ambos procesos, `pid1` y `pid2`; véase `ptrace(2)`.

El argumento `type` especifica qué recurso se va a comparar en los dos procesos. Tiene uno de los valores siguientes:

- `KCMP_FILE`: comprueba si el descriptor de fichero `idx1` del proceso `pid1` hace referencia a la misma descripción de fichero abierto (véase `open(2)`) que el descriptor de fichero `idx2` del proceso `pid2`. Pueden existir dos descriptores que hagan referencia a la misma descripción de fichero abierto como resultado de `dup(2)` (y llamadas similares), de `fork(2)` o de la transferencia de descriptores de fichero mediante un socket de dominio (véase `unix(7)`).
- `KCMP_FILES`: comprueba si los procesos comparten el mismo conjunto de descriptores de fichero abiertos. Se ignoran `idx1` e `idx2`. Véase el indicador `CLONE_FILES` en `clone(2)`.
- `KCMP_FS`: comprueba si los procesos comparten la misma información del sistema de archivos (es decir, la máscara de creación del modo de ficheros, el directorio de trabajo y la raíz del sistema de archivos). Se ignoran `idx1` e `idx2`. Véase el indicador `CLONE_FS` en `clone(2)`.
- `KCMP_IO`: comprueba si los procesos comparten el contexto de E/S. Se ignoran `idx1` e `idx2`. Véase el indicador `CLONE_IO` en `clone(2)`.
- `KCMP_SIGHAND`: comprueba si los procesos comparten la misma tabla de disposiciones de señales. Se ignoran `idx1` e `idx2`. Véase el indicador `CLONE_SIGHAND` en `clone(2)`.
- `KCMP_SYSVSEM`: comprueba si los procesos comparten la misma lista de operaciones de deshacer de semáforos System V. Se ignoran `idx1` e `idx2`. Véase el indicador `CLONE_SYSVSEM` en `clone(2)`.
- `KCMP_VM`: comprueba si los procesos comparten el mismo espacio de direcciones. Se ignoran `idx1` e `idx2`. Véase el indicador `CLONE_VM` en `clone(2)`.
- `KCMP_EPOLL_TFD` (desde Linux 4.13): comprueba si el descriptor de fichero `idx1` del proceso `pid1` está presente en la instancia de `epoll(7)` descrita por `idx2` del proceso `pid2`. El argumento `idx2` es un puntero a una estructura que describe el fichero objetivo. La estructura tiene la forma siguiente:

```
struct kcmp_epoll_slot {

    __u32 efd;

    __u32 tfd;

    __u64 toff;
};
```

Dentro de esta estructura, `efd` es un descriptor de fichero epoll devuelto por `epoll_create(2)`, `tfd` es el número del descriptor de fichero objetivo y `toff` es un desplazamiento del fichero objetivo contado desde cero. Pueden registrarse varios objetivos distintos con el mismo número de descriptor de fichero; especificar un desplazamiento concreto ayuda a examinar cada uno de ellos.

Téngase en cuenta que `kcmp()` no está protegido frente a falsos positivos que pueden producirse si los procesos están ejecutándose. Para obtener resultados significativos con esta llamada al sistema, deberían detenerse los procesos mediante el envío de `SIGSTOP` (véase `signal(7)`) antes de la inspección.

## Valor de retorno

El valor de retorno de una llamada a `kcmp()` satisfactoria es simplemente el resultado de la comparación aritmética de punteros del núcleo (cuando este compara recursos, utiliza sus direcciones de memoria).

La forma más sencilla de explicarlo es mediante un ejemplo. Supongamos que `v1` y `v2` son las direcciones de los recursos correspondientes; entonces el valor de retorno es uno de los siguientes:

- 0: `v1` es igual a `v2`; es decir, los dos procesos comparten el recurso.
- 1: `v1` es menor que `v2`.
- 2: `v1` es mayor que `v2`.
- 3: `v1` no es igual a `v2`, pero no se dispone de información sobre su orden.

En caso de error, se devuelve -1 y se establece `errno` para indicar el error.

`kcmp()` se diseñó para devolver valores adecuados para la ordenación. Esto resulta especialmente práctico si se necesita comparar muchos descriptores de fichero.

## Errores

- `EBADF`: `type` es `KCMP_FILE` y `fd1` o `fd2` no es un descriptor de fichero abierto.
- `EFAULT`: la estructura de ranura epoll direccionada por `idx2` se encuentra fuera del espacio de direcciones del usuario.
- `EINVAL`: `type` es inválido.
- `ENOENT`: el fichero objetivo no está presente en la instancia de `epoll(7)`.
- `EPERM`: permisos insuficientes para inspeccionar los recursos del proceso. Se requiere la capacidad `CAP_SYS_PTRACE` para inspeccionar procesos que no son propios. También pueden aplicarse otras restricciones de ptrace, como `CONFIG_SECURITY_YAMA`, que limita `kcmp()` a procesos hijos cuando `/proc/sys/kernel/yama/ptrace_scope` es 2; véase `ptrace(2)`.
- `ESRCH`: el proceso `pid1` o `pid2` no existe.

## Estándares

Linux.

## Historia

Linux 3.5.

Antes de Linux 5.12, esta llamada al sistema solo está disponible si el núcleo se configura con `CONFIG_CHECKPOINT_RESTORE`, puesto que la finalidad original de la llamada era la funcionalidad de creación de puntos de control y restauración en espacio de usuario (CRIU). (La alternativa habría sido exponer información adecuada de los procesos mediante el sistema de archivos `proc(5)`; se consideró inadecuado por motivos de seguridad). Desde Linux 5.12, esta llamada también está disponible si el núcleo se configura con `CONFIG_KCMP`.

## Notas

Véase `clone(2)` para información de contexto sobre los recursos compartidos a los que se refiere esta página.

## Ejemplos

El programa siguiente utiliza `kcmp()` para comprobar si pares de descriptores de fichero hacen referencia a la misma descripción de fichero abierto. El programa comprueba diferentes casos de pares de descriptores de fichero, tal como se describe en su salida. Un ejemplo de ejecución del programa es el siguiente:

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
