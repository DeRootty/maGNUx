# file_getattr(2) — obtener atributos de archivos del sistema de archivos

> [Diferencial man-pages](../man-pages.md) · [Original roff de man-pages 6.21](original/file_getattr.2) · [Licencia](LICENSES/Linux-man-pages-copyleft.txt)

Copyright, los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción técnica española no oficial (23-12-2026); original SHA-256 `1f75797c9465c52f06008f1fc76b3513bd06142cae395dcdeb12af8f1de4dcac`. Se preserva el código del ejemplo, incluidos comentarios y mensajes. No se ha compilado ni ejecutado; revisión humana pendiente.

## Sinopsis

```c
#include <linux/fcntl.h> /* constantes AT_* */
#include <linux/fs.h>    /* constantes FS_XFLAG_* */
#include <sys/syscall.h> /* constantes SYS_* */
#include <unistd.h>

long syscall(SYS_file_getattr, int dirfd, const char *path,
             struct file_attr *fattr, sizeof(struct file_attr),
             unsigned int flags);
```

La sinopsis documenta el uso de syscall(2), no un prototipo de envoltorio propio de libc.

## Descripción

La llamada file_getattr() recupera atributos del archivo del sistema de archivos especificado por path. Los argumentos dirfd y path tienen el mismo comportamiento que en openat(2), con la diferencia de que path puede ser NULL, lo que significa una cadena vacía.

fattr apunta a una estructura file_attr que se rellenará con los atributos, descrita en [file_attr(2type)](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/file_attr.md). El argumento de tamaño indica el tamaño de dicha estructura y su versión; siempre debe especificarse como sizeof(struct file_attr).

flags contiene un OR bit a bit de cero o más de las constantes siguientes:

- AT_EMPTY_PATH: si path es una cadena vacía, operar sobre el archivo referenciado por dirfd. En este caso dirfd puede referirse a cualquier tipo de archivo, no solo un directorio.
- AT_SYMLINK_NOFOLLOW: si path es un enlace simbólico, no seguirlo; obtener los atributos de su propio inodo.

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y errno indica el error.

## Errores

| Error | Condición |
|---|---|
| E2BIG | El tamaño es demasiado grande (mayor que PAGE_SIZE). |
| EACCES | Se deniega el permiso de búsqueda en alguno de los directorios del prefijo de path. |
| EBADF | path es relativa y dirfd no es AT_FDCWD ni un descriptor de archivo válido. |
| EBADF | path es una cadena vacía y se especificó AT_EMPTY_PATH, pero dirfd no es AT_FDCWD ni un descriptor válido. |
| EFAULT | path o fattr es un puntero no válido. |
| EINVAL | Se especificaron flags desconocidos. |
| EINVAL | El tamaño es inferior a FILE_ATTR_SIZE_VER0. |
| ELOOP | Se encontraron demasiados enlaces simbólicos al resolver path. |
| ENAMETOOLONG | path es demasiado larga. |
| ENOENT | Un componente de path no existe. |
| ENOENT | path es una cadena vacía y no se especificó AT_EMPTY_PATH en flags. |
| ENOMEM | No había memoria suficiente disponible en el kernel. |
| ENOTDIR | Un componente del prefijo de path no es un directorio. |
| ENOTDIR | path es relativa y dirfd referencia un archivo que no es un directorio. |
| EOPNOTSUPP | El sistema de archivos no admite obtener atributos sobre este tipo de inodo. |

## Historia

Linux 6.17.

## Notas

La llamada está diseñada para ser extensible. El argumento de tamaño permite que las aplicaciones de espacio de usuario indiquen la versión de file_attr que utilizan y que el kernel admita simultáneamente versiones antiguas y nuevas. Si el tamaño es inferior al que espera el kernel, solo se rellenan los campos que caben. Si es superior, los bytes adicionales se ponen a cero.

## Ejemplos

El programa muestra la recuperación y presentación de atributos mediante file_getattr().

```c
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <linux/fs.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/syscall.h>
#include <unistd.h>

int
main(int argc, char *argv[])
{
	struct file_attr  fa;

	if (argc != 2) {
		fprintf(stderr, "Usage: %s <filename>\n", argv[0]);
		exit(EXIT_FAILURE);
	}

	if (-1 == syscall(SYS_file_getattr, AT_FDCWD, argv[1], &fa,
	                  sizeof(struct file_attr), 0))
	{
		err(EXIT_FAILURE, "file_getattr");
	}

	printf("File attributes:\n");
	printf("  xflags:     0x%w64x\n", fa.fa_xflags);
	printf("  extsize:    %w32u\n", fa.fa_extsize);
	printf("  nextents:   %w32u\n", fa.fa_nextents);
	printf("  projid:     %w32u\n", fa.fa_projid);
	printf("  cowextsize: %w32u\n", fa.fa_cowextsize);

	/*
	 * Try setting NODUMP flag with chattr +d ./foo to see
	 * the difference.
	 */
	if (fa.fa_xflags & FS_XFLAG_NODUMP)
		printf("  NODUMP flag is set\n");

	exit(EXIT_SUCCESS);
}
```

## Véase también

[file_setattr(2)](file_setattr.md), file_attr(2type), ioctl(2), ioctl_fs(2), openat(2), ioctl_xfs_fssetxattr(2).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](../README.md)

<!-- magnux:navigation:end -->
