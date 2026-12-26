# F_CREATED_QUERY(2const) — determinar si se creó un archivo

> [Diferencial man-pages](../man-pages.md) · [Original roff de man-pages 6.21](original/F_CREATED_QUERY.2const) · [Licencia](LICENSES/Linux-man-pages-copyleft.txt)

Copyright, los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción técnica española no oficial (23-12-2026); original SHA-256 `6fb69aec4b89f400397c95ad23426831654134a95275d0918c591589128c1cf4`. Se preserva el código del ejemplo, incluidos comentarios y mensajes. No se ha compilado ni ejecutado; revisión humana pendiente.

## Biblioteca

Biblioteca C estándar (libc, -lc).

## Sinopsis

```c
#define _GNU_SOURCE
#include <fcntl.h>

int fcntl(int fd, F_CREATED_QUERY);
```

## Descripción

Una llamada a open(2) con O_CREAT puede crear un archivo si el archivo especificado todavía no existe. Si se creó, la operación F_CREATED_QUERY sobre el fd resultante devuelve 1. Es una propiedad de la descripción de archivo abierta, no del descriptor de archivo; por tanto, se conserva a través de los descriptores duplicados mediante dup(2).

## Valor de retorno

En caso de éxito devuelve 1 si el archivo se creó mediante esa descripción de archivo y 0 si ya existía. En caso de error devuelve -1 y establece errno.

## Errores

Véase fcntl(2).

## Estándares

Linux.

## Historia

Linux 6.12.

## Ejemplos

El programa intenta abrir repetidamente el archivo indicado en el primer argumento de la línea de comandos, pudiendo crearlo, imprime si lo creó realmente y sale si no lo creó. Ejemplo de salida (literal):

```text
$ ./a.out some-path
F_CREATED_QUERY: 1 (file was created)
F_CREATED_QUERY: 0 (file exists)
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
main(int argc, char *argv[])
{
	int  fd;
	int  q;

	if (argc != 2)
		errx(EXIT_FAILURE, "Usage: %s path\n", argv[0]);

	do {
		fd = open(argv[1], O_CREAT | O_RDONLY, 0644);
		if (fd == -1)
			err(EXIT_FAILURE, "open");

		q = fcntl(fd, F_CREATED_QUERY);
		if (q == -1)
			err(EXIT_FAILURE, "fcntl");

		printf("F_CREATED_QUERY: %d (file %s)\n", q,
		       q ? "was created" : "exists");

		close(fd);
	} while (q != 0);
}
```

## Véase también

creat(2), fcntl(2), open(2).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](../README.md)

<!-- magnux:navigation:end -->
