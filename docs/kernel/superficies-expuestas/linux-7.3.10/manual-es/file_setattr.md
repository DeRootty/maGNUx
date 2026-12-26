# file_setattr(2) — establecer atributos de archivos del sistema de archivos

> [Diferencial man-pages](../man-pages.md) · [Original roff de man-pages 6.21](original/file_setattr.2) · [Licencia](LICENSES/Linux-man-pages-copyleft.txt)

Copyright, los autores del proyecto Linux man-pages. SPDX-License-Identifier: Linux-man-pages-copyleft. Traducción técnica española no oficial (23-12-2026); original SHA-256 `c048d2893b691135f2a2cf73a7e5ac557d5b8be226580625f9b971af09976277`. Se preserva el código del ejemplo, incluidos comentarios y mensajes. No se ha compilado ni ejecutado; revisión humana pendiente.

## Sinopsis

```c
#include <linux/fcntl.h> /* constantes AT_* */
#include <linux/fs.h>    /* constantes FS_XFLAG_* */
#include <sys/syscall.h> /* constantes SYS_* */
#include <unistd.h>

long syscall(SYS_file_setattr, int dirfd, const char *path,
             const struct file_attr *fattr, sizeof(struct file_attr),
             unsigned int flags);
```

## Descripción

La llamada file_setattr() establece los atributos del archivo especificado por path. Los argumentos dirfd, path, flags y tamaño se comportan igual que en [file_getattr(2)](file_getattr.md).

fattr contiene los atributos que hay que establecer. Los programas deben utilizar file_getattr(2) para inicializar fattr antes de llamar a file_setattr().

## Valor de retorno

En caso de éxito se devuelve cero. En caso de error se devuelve -1 y errno indica el error.

## Errores

Los mismos que en file_getattr(2), y además:

| Error | Condición |
|---|---|
| E2BIG | El tamaño indica una versión que el kernel no admite (es mayor que el esperado) y los nuevos campos no son cero. |
| EINVAL | Combinación de parámetros de fattr no válida para ese tipo de archivo o sistema de archivos. |
| EPERM | El llamante carece de los permisos necesarios para cambiar los atributos. |
| EROFS | El archivo se encuentra en un sistema de archivos de solo lectura. |

## Historia

Linux 6.17.

## Notas

Esta llamada está diseñada para ser extensible. El tamaño permite a los programas indicar la versión de file_attr que utilizan para que el kernel admita versiones antiguas y nuevas simultáneamente. Si el tamaño es inferior al esperado, se consideran cero los campos ausentes (sin efecto). Si el tamaño es superior al esperado, el kernel comprueba que todos los campos que desconoce sean cero; en caso contrario falla con E2BIG.

## Ejemplos

El siguiente programa muestra el uso de file_setattr() para establecer FS_XFLAG_NODUMP en un archivo.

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
	int               dfd;
	struct file_attr  fa;

	if (argc != 2) {
		fprintf(stderr, "Usage: %s <filename>\n", argv[0]);
		exit(EXIT_FAILURE);
	}

	dfd = open(argv[1], O_RDONLY);
	if (dfd == -1)
		err(EXIT_FAILURE, "open");

	if (-1 == syscall(SYS_file_getattr, dfd, "", &fa,
	                  sizeof(struct file_attr), AT_EMPTY_PATH))
	{
		err(EXIT_FAILURE, "file_getattr");
	}

	printf("Current flags: 0x%w64x\n", fa.fa_xflags);

	fa.fa_xflags |= FS_XFLAG_NODUMP;

	if (-1 == syscall(SYS_file_setattr, dfd, "", &fa,
	                  sizeof(struct file_attr), AT_EMPTY_PATH))
	{
		err(EXIT_FAILURE, "file_setattr");
	}

	if (-1 == syscall(SYS_file_getattr, dfd, "", &fa,
	                  sizeof(struct file_attr), AT_EMPTY_PATH))
	{
		err(EXIT_FAILURE, "file_getattr");
	}

	if (fa.fa_xflags & FS_XFLAG_NODUMP)
		printf("flags 0x%w64x (NODUMP flag is set)\n", fa.fa_xflags);

	exit(EXIT_SUCCESS);
}
```

## Véase también

[file_getattr(2)](file_getattr.md), ioctl(2), ioctl_fs(2), openat(2), file_attr(2type), path_resolution(7), ioctl_xfs_fssetxattr(2).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](../README.md)

<!-- magnux:navigation:end -->
