# getdents(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getdents.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2008-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getdents.2`; SHA-256 `7b2faf5c08e72a63e3b3cf7328aab409d8bfad85a78fb692dd104528feacb0a8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 0.

## Nombre

`getdents, getdents64` - conseguir entradas de directorio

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

`Note`: glibc no proporciona envoltura para `getdents()`, necesitando el uso de `syscall(2)`.

`Note`: No hay definición de `struct linux_dirent` en glibc; ver `NOTES`.

## Descripción

Estas no son las interfaces que te interesan. Mira a `readdir(3)` para la interfaz de biblioteca `POSIX`-conforming C.

### `getdents()`

El sistema llama `getdents()` lee varias estructuras `linux_dirent` del directorio a que se refiere el descriptor de fichero abierto `fd` en el buffer apuntado por `dirp`. El argumento `count` especifica el tamaño de ese búfer.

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

`d_ino` es un número de inodo. `d_off` es un valor específico del sistema de archivos sin significado específico para el espacio de usuario, aunque en los sistemas de archivos más antiguos solía ser la distancia desde el inicio del directorio hasta el inicio del siguiente `linux_dirent`; ver `readdir(3)`. `d_reclen` es el tamaño de todo este `linux_dirent`. `d_name` es un nombre de archivo null-terminated.

`d_type` es un byte al final de la estructura que indica el tipo de archivo. Contiene uno de los siguientes valores (definidos en `<dirent.h>`):

`DT_BLK`

: Este es un dispositivo de bloque.

`DT_CHR`

: Este es un dispositivo de carácter.

`DT_DIR`

: Este es un directorio.

`DT_FIFO`

: Esta es una tubería llamada (`FIFO`).

`DT_LNK`

: Este es un enlace simbólico.

`DT_REG`

: Este es un archivo regular.

`DT_SOCK`

: Esto es un dominio `UNIX` socket.

`DT_UNKNOWN`

: El tipo de archivo es desconocido.

El campo `d_type` se implementa desde Linux 2.6.4. Ocupa un espacio que anteriormente era un byte de relleno cero en la estructura `linux_dirent`. Por lo tanto, en los núcleos hasta e incluyendo Linux 2.6.3, tratando de acceder a este campo siempre proporciona el valor 0 (`DT_UNKNOWN`).

Actualmente, sólo algunos sistemas de archivos (entre ellos: Btrfs, ext2, ext3, y ext4) tienen soporte completo para devolver el tipo de archivo en `d_type`. Todas las aplicaciones deben manejar correctamente un retorno de `DT_UNKNOWN`.

### `getdents64()`

La llamada original del sistema Linux `getdents()` no se ocupó de grandes sistemas de archivos y grandes offsets de archivos. En consecuencia, Linux 2.4 agregó `getdents64()`, con tipos más amplios para los campos `d_ino` y `d_off`. Además, `getdents64()` admite un campo explícitamente `d_type`.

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

: El argumento apunta fuera del espacio de dirección del proceso invocante.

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

La llamada al sistema `getdents64()` acepta un argumento int no firmado `count` y supone que `count` no supera `INT_MAX`. La función de envoltura glibc establece `count` a `INT_MAX` si supera `INT_MAX`. glibc define una estructura `dirent64`, que es similar a `linux_dirent64` pero con un 256-byte `d_name`.

Probablemente, quieres usar `readdir(3)` en lugar de estas llamadas al sistema.

Estas llamadas supersede `readdir(2)`.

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
