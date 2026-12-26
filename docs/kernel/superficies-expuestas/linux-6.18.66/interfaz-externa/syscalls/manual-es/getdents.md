# getdents(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getdents.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-035.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getdents.2`; SHA-256 `7b2faf5c08e72a63e3b3cf7328aab409d8bfad85a78fb692dd104528feacb0a8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getdents, getdents64` — obtener entradas de directorio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
long syscall(SYS_getdents, unsigned int fd, struct linux_dirent *dirp,
             unsigned int count);
```

```
#define _GNU_SOURCE           /* See feature_test_macros(7) */
#include <dirent.h>
```

```
ssize_t getdents64(size_t count;
                   int fd, void dirp[count], size_t count);
```

**Nota:** glibc no proporciona un envoltorio para `getdents()`, por lo que es necesario utilizar `syscall(2)`.

**Nota:** glibc no define `struct linux_dirent`; véase el apartado Notas.

## Descripción

Estas no son las interfaces que le interesan. Consulte `readdir(3)` para conocer la interfaz de la biblioteca C conforme a POSIX.

### `getdents()`

La llamada al sistema `getdents()` lee varias estructuras `linux_dirent` del directorio al que se refiere el descriptor de fichero abierto `fd` y las deposita en el búfer al que apunta `dirp`. El argumento `count` especifica el tamaño de ese búfer.

La estructura `linux_dirent` se declara como sigue:

```
struct linux_dirent {

    unsigned long  d_ino;     /* Inode number */

    unsigned long  d_off;     /* Not an offset; see below */

    unsigned short d_reclen;  /* Length of this linux_dirent */

    char           d_name[];  /* Filename (null-terminated) */

                      /* length is actually (d_reclen - 2 -

                         offsetof(struct linux_dirent, d_name)) */

    /*

    char           pad;       // Zero padding byte

    char           d_type;    // File type (only since Linux

                              // 2.6.4); offset is (d_reclen - 1)

    */
}
```

`d_ino` es un número de inodo. `d_off` es un valor específico del sistema de archivos sin significado específico para el espacio de usuario, aunque en los sistemas de archivos más antiguos solía ser la distancia desde el inicio del directorio hasta el inicio del siguiente `linux_dirent`; ver `readdir(3)`. `d_reclen` es el tamaño de todo este `linux_dirent`. `d_name` es un nombre de archivo terminado en nulo.

`d_type` es un byte al final de la estructura que indica el tipo de archivo. Contiene uno de los siguientes valores (definidos en `<dirent.h>`):

`DT_BLK`

: Este es un dispositivo de bloque.

`DT_CHR`

: Este es un dispositivo de carácter.

`DT_DIR`

: Este es un directorio.

`DT_FIFO`

: Es una tubería con nombre (FIFO).

`DT_LNK`

: Este es un enlace simbólico.

`DT_REG`

: Este es un archivo regular.

`DT_SOCK`

: Es un socket del dominio UNIX.

`DT_UNKNOWN`

: El tipo de archivo es desconocido.

El campo `d_type` está implementado desde Linux 2.6.4. Ocupa el espacio que antes correspondía a un byte de relleno puesto a cero en la estructura `linux_dirent`. Por tanto, en los núcleos hasta Linux 2.6.3 inclusive, acceder a este campo siempre proporciona el valor 0 (`DT_UNKNOWN`).

Actualmente, sólo algunos sistemas de archivos (entre ellos: Btrfs, ext2, ext3, y ext4) tienen soporte completo para devolver el tipo de archivo en `d_type`. Todas las aplicaciones deben manejar correctamente un retorno de `DT_UNKNOWN`.

### `getdents64()`

La llamada al sistema original de Linux `getdents()` no admitía sistemas de archivos grandes ni desplazamientos de archivo grandes. Por ello, Linux 2.4 incorporó `getdents64()`, con tipos de mayor anchura para los campos `d_ino` y `d_off`. Además, `getdents64()` admite un campo `d_type` explícito.

La llamada al sistema `getdents64()` es como `getdents()`, excepto que su segundo argumento es un puntero a un búfer que contiene estructuras del siguiente tipo:

```
struct linux_dirent64 {

    ino64_t        d_ino;    /* 64-bit inode number */

    loff_t         d_off;    /* Not an offset; see getdents() */

    unsigned short d_reclen; /* Size of this dirent */

    unsigned char  d_type;   /* File type */

    char           d_name[]; /* Filename (null-terminated) */
};
```

## Valor de retorno

En caso de éxito, se devuelve el número de bytes leídos. Al final del directorio, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EBADF`

: Descriptor de archivos inválido `fd`.

`EFAULT`

: El argumento apunta fuera del espacio de direcciones del proceso invocante.

`EINVAL`

: El búfer de resultados es demasiado pequeño.

`ENOENT`

: No hay tal directorio.

`ENOTDIR`

: El descriptor de archivos no se refiere a un directorio.

## Estándares

Ninguno.

## Historia

`getdents()`

: SVr4.

`getdents64()`

: glibc 2.30.

## Notas

glibc no proporciona un envoltorio para `getdents()`; llame a `getdents()` utilizando `syscall(2)`. En ese caso necesitará definir la estructura `linux_dirent` usted mismo.

La llamada al sistema `getdents64()` acepta un argumento `count` de tipo `unsigned int` y supone que `count` no supera `INT_MAX`. La función envoltorio de glibc fija `count` en `INT_MAX` si supera `INT_MAX`. glibc define una estructura `dirent64`, similar a `linux_dirent64`, pero con un campo `d_name` de 256 bytes.

Probablemente le convenga utilizar `readdir(3)` en lugar de estas llamadas al sistema.

Estas llamadas sustituyen a `readdir(2)`.

## Ejemplos

El programa que aparece a continuación muestra el uso de `getdents()`. La siguiente salida muestra un ejemplo de lo que vemos al ejecutar este programa en un directorio ext2:

```
$ ./a.out /testfs/
--------------- nread=120 ---------------
inode#    file type  d_reclen  d_off   d_name

       2  directory    16         12  .

       2  directory    16         24  ..

      11  directory    24         44  lost+found

      12  regular      16         56  a

  228929  directory    16         68  sub

   16353  directory    16         80  sub2

  130817  directory    16       4096  sub3
```

### Código fuente del programa

```
#define _GNU_SOURCE
#include <dirent.h>     /* Defines DT_* constants */
#include <err.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <unistd.h>
struct linux_dirent {

    unsigned long  d_ino;

    off_t          d_off;

    unsigned short d_reclen;

    char           d_name[];
};
#define BUF_SIZE 1024
int
main(int argc, char *argv[])
{

    int                  fd;

    char                 d_type;

    char                 buf[BUF_SIZE];

    long                 nread;

    struct linux_dirent  *d;

    fd = open(argc > 1 ? argv[1] : ".", O_RDONLY | O_DIRECTORY);

    if (fd == -1)

        err(EXIT_FAILURE, "open");

    for (;;) {

        nread = syscall(SYS_getdents, fd, buf, BUF_SIZE);

        if (nread == -1)

            err(EXIT_FAILURE, "getdents");

        if (nread == 0)

            break;

        printf("--------------- nread=%ld ---------------\n", nread);

        printf("inode#    file type  d_reclen  d_off   d_name\n");

        for (size_t bpos = 0; bpos < nread;) {

            d = (struct linux_dirent *) (buf + bpos);

            printf("%8lu  ", d->d_ino);

            d_type = *(buf + bpos + d->d_reclen - 1);

            printf("%-10s ", (d_type == DT_REG) ?  "regular" :

                             (d_type == DT_DIR) ?  "directory" :

                             (d_type == DT_FIFO) ? "FIFO" :

                             (d_type == DT_SOCK) ? "socket" :

                             (d_type == DT_LNK) ?  "symlink" :

                             (d_type == DT_BLK) ?  "block dev" :

                             (d_type == DT_CHR) ?  "char dev" : "???");

            printf("%4d %10jd  %s\n", d->d_reclen,

                   (intmax_t) d->d_off, d->d_name);

            bpos += d->d_reclen;

        }

    }

    exit(EXIT_SUCCESS);
}
```

## Véase también

`readdir(2)`, `readdir(3)`, `inode(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
