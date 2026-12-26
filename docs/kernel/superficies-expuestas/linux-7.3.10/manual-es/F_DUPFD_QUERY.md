# F_DUPFD_QUERY(2const) — determinar si dos descriptores refieren la misma descripción de archivo abierta

> [Diferencial man-pages](../man-pages.md) · [Original roff de man-pages 6.21](original/F_DUPFD_QUERY.2const) · [Licencia](LICENSES/Linux-man-pages-copyleft.txt)

Copyright, los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción técnica española no oficial (23-12-2026); original SHA-256 `523fa68dd9923cc621765106a47c4e0bd58733e6d9cf90120c11f9b9a63b054a`. Se preserva el código del ejemplo, incluidos comentarios y mensajes. No se ha compilado ni ejecutado; revisión humana pendiente.

## Biblioteca

Biblioteca C estándar (libc, -lc).

## Sinopsis

```c
#define _GNU_SOURCE
#include <fcntl.h>

int fcntl(int fd, F_DUPFD_QUERY, int other);
```

## Descripción

Determina si los descriptores de archivo fd y other se refieren a la misma descripción de archivo abierta (véase open(2)).

## Valor de retorno

En caso de éxito devuelve 1 si ambos descriptores se refieren a la misma descripción de archivo abierta y 0 si no es así. En caso de error devuelve -1 y establece errno.

## Errores

Véase fcntl(2).

## Estándares

Linux.

## Historia

Linux 6.10.

## Notas

Esta operación es una expresión más específica y eficiente de la siguiente invocación a kcmp(2):

```c
pid_t  pid;

pid = getpid();
if (syscall(SYS_kcmp, pid, pid, KCMP_FILE, fd, other) == 0) {
    /* fd and other refer to the same open file description */
}
```

## Ejemplos

El siguiente programa comprueba si los flujos de salida estándar y error estándar se refieren a la misma descripción de archivo abierta (habitualmente, el terminal del usuario). Ejemplo de salida (literal):

```text
$ ./a.out
stdout and stderr refer to the same open file description
$ ./a.out 2>/dev/null
stdout and stderr refer to different open file descriptions
$ ./a.out >/dev/tty 2>/dev/null
stdout and stderr refer to different open file descriptions
```

### Código fuente del programa

```c
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int
main(void)
{
	int  ret;

	ret = fcntl(STDOUT_FILENO, F_DUPFD_QUERY, STDERR_FILENO);
	if (ret == -1)
		err(EXIT_FAILURE, "fcntl");

	printf("stdout and stderr refer to %s\n",
	       ret ? "the same file open file description"
	           : "different open file descriptions");
}
```

## Véase también

dup(2), fcntl(2), kcmp(2), open(2).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](../README.md)

<!-- magnux:navigation:end -->
