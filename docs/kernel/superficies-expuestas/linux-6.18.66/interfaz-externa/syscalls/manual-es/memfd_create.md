# memfd_create(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/memfd_create.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y pruebas de sellado](auditoria-semantica/cotejo-directo-067.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright 2014, David Herrmann <dh.herrmann@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/memfd_create.2`; SHA-256 `0460566981b17925a43b01b943a5ff40d93851476dc02c0550a0daed31cc7962`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`memfd_create` - crear un archivo anónimo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <sys/mman.h>
```

```
int memfd_create(const char *name, unsigned int flags);
```

## Descripción

`memfd_create()` crea un archivo anónimo y devuelve un descriptor que hace referencia a él. Se comporta como un archivo ordinario y permite, entre otras operaciones, modificarlo, truncarlo y mapearlo en memoria. Reside en RAM y su almacenamiento es volátil. Se libera automáticamente cuando desaparece la última referencia al archivo. Todas las páginas que lo respaldan utilizan memoria anónima. Por eso, los archivos creados con `memfd_create()` tienen la misma semántica que otras asignaciones de memoria anónima, como las que se obtienen mediante `mmap(2)` con `MAP_ANONYMOUS`.

El tamaño inicial del archivo es 0. Después de la llamada, se debe establecer el tamaño con `ftruncate(2)`. También se puede llenar el archivo mediante llamadas a `write(2)` o funciones similares.

El nombre indicado en `name` se utiliza como nombre de archivo y aparece en el destino del enlace simbólico correspondiente del directorio `/proc/self/fd/`. El nombre mostrado lleva siempre el prefijo `memfd:` y solo sirve para depurar. El nombre no influye en el comportamiento del descriptor, por lo que varios archivos pueden tener el mismo nombre sin efectos secundarios.

Para modificar el comportamiento de `memfd_create()` se pueden combinar en `flags` los siguientes valores mediante una operación OR bit a bit.

`MFD_CLOEXEC`

: Activa en el nuevo descriptor el indicador `FD_CLOEXEC` de cierre al ejecutar un nuevo programa. Para conocer su utilidad, véase la descripción de `O_CLOEXEC` en `open(2)`.

`MFD_ALLOW_SEALING`

: Permite aplicar sellos al archivo. Véanse las operaciones `F_ADD_SEALS` y `F_GET_SEALS` de `fcntl(2)` y el apartado «Notas». El conjunto inicial de sellos está vacío. Si se omite este indicador, el archivo empieza con el sello `F_SEAL_SEAL`, que impide añadir otros sellos.

`MFD_HUGETLB` (desde Linux 4.14)

: Crea el archivo anónimo en el sistema de archivos hugetlbfs con páginas enormes. Para más información sobre hugetlbfs, véase `Documentation/admin-guide/mm/hugetlbpage.rst` en las fuentes de Linux. Desde Linux 4.16 se pueden combinar `MFD_HUGETLB` y `MFD_ALLOW_SEALING` en `flags`.

`MFD_HUGE_2MB`

`MFD_HUGE_1GB`

...

: En sistemas que admiten varios tamaños de página hugetlb, estos indicadores se combinan con `MFD_HUGETLB` para seleccionar tamaños alternativos de 2 MB, 1 GB, etc., respectivamente. La cabecera `<linux/memfd.h>` contiene las definiciones de los tamaños de página enorme conocidos.

: Para codificar tamaños de página enorme que no figuren en la cabecera, véase la explicación de las constantes de nombre similar en `mmap(2)`.

Los bits de `flags` que no se utilicen deben valer 0.

`memfd_create()` devuelve un nuevo descriptor que permite hacer referencia al archivo. El descriptor se abre para lectura y escritura (`O_RDWR`) y tiene activado `O_LARGEFILE`.

Al descriptor creado por `memfd_create()` se le aplican las reglas habituales de `fork(2)` y `execve(2)`. El proceso hijo creado por `fork(2)` hereda una copia del descriptor que hace referencia al mismo archivo. El descriptor se conserva al ejecutar `execve(2)`, salvo que se haya activado el indicador de cierre al ejecutar un nuevo programa.

## Valor de retorno

En caso de éxito, `memfd_create()` devuelve un nuevo descriptor de archivo. En caso de error, devuelve -1 y establece `errno` para indicar la causa.

## Errores

`EFAULT`

: La dirección indicada en `name` apunta a una zona de memoria no válida.

`EINVAL`

: `flags` contiene bits desconocidos.

`EINVAL`

: El nombre indicado en `name` es demasiado largo. El límite es de 249 bytes, sin contar el byte nulo final.

`EINVAL`

: Se especificaron a la vez `MFD_HUGETLB` y `MFD_ALLOW_SEALING` en `flags`.

> **Nota de cotejo.** El original enumera esta causa sin indicar la versión. En «Descripción» señala que la combinación se admite desde Linux 4.16. Véase la [prueba del lote 067](auditoria-semantica/cotejo-directo-067.md).

`EMFILE`

: Se ha alcanzado el límite de descriptores de archivo abiertos por proceso.

`ENFILE`

: Se ha alcanzado el límite del sistema para el número total de archivos abiertos.

`ENOMEM`

: No había suficiente memoria para crear un nuevo archivo anónimo.

`EPERM`

: Se especificó `MFD_HUGETLB`, pero el proceso que llama carece de la capacidad `CAP_IPC_LOCK` y tampoco pertenece al grupo `hugetlb_shm_group`. Véase la descripción de `/proc/sys/vm/hugetlb_shm_group` en `proc_sys_vm(5)`.

## Estándares

Linux.

## Historia

Linux 3.17, glibc 2.27.

## Notas

`memfd_create()` ofrece una alternativa sencilla a montar manualmente un sistema de archivos `tmpfs(5)` y crear y abrir en él un archivo. Su finalidad principal es crear archivos y obtener los descriptores correspondientes para usarlos con las interfaces de sellado de archivos de `fcntl(2)`.

También se puede usar `memfd_create()` sin sellar el archivo. Por eso el sellado está deshabilitado salvo que se solicite expresamente mediante `MFD_ALLOW_SEALING`. En particular, cuando no se pretende enlazar el archivo resultante al sistema de archivos, se puede recurrir a `memfd_create()` como alternativa a crear archivos en `tmp` o a usar `open(2)` con `O_TMPFILE`.

### Sellado de archivos

Sin sellado, los procesos que se comunican mediante memoria compartida deben confiar entre sí o tomar precauciones ante posibles manipulaciones de la región compartida por parte de un proceso en el que no confíen. Por ejemplo, ese proceso podría cambiar los datos en cualquier momento o reducir el tamaño de la región.

En el primer caso, los datos pueden cambiar entre la comprobación y el uso, lo que da lugar a una condición de carrera (TOCTOU). Lo habitual es copiar los datos de la región compartida antes de comprobarlos y utilizarlos. En el segundo caso, el proceso local puede recibir `SIGBUS` al intentar acceder a una posición que ya no existe en la región compartida. Para tratar esta situación se necesita un manejador de `SIGBUS`.

Estas precauciones complican el código que utiliza memoria compartida. El sellado permite eliminar esa complejidad adicional al garantizar que el otro proceso no pueda efectuar las modificaciones prohibidas por los sellos.

El siguiente ejemplo muestra cómo se utiliza el mecanismo de sellado.

1. El primer proceso crea un archivo de `tmpfs(5)` con `memfd_create()`. La llamada devuelve el descriptor que se utilizará en los pasos siguientes.

2. El primer proceso fija el tamaño del archivo con `ftruncate(2)`, lo mapea con `mmap(2)` y escribe los datos deseados en la memoria compartida.

3. El primer proceso utiliza la operación `F_ADD_SEALS` de `fcntl(2)` para aplicar uno o más sellos que restrinjan las modificaciones posteriores del archivo. Para aplicar `F_SEAL_WRITE`, primero debe desmapear el mapeo compartido con permiso de escritura del paso anterior. Una alternativa de efecto similar es `F_SEAL_FUTURE_WRITE`, que impide escribir mediante `write(2)` y crear nuevos mapeos compartidos con permiso de escritura mediante `mmap(2)`, pero permite seguir escribiendo a través de los mapeos compartidos con ese permiso que ya existían.

4. Un segundo proceso obtiene un descriptor del archivo de `tmpfs(5)` y lo mapea. Hay varias posibilidades.

   - El proceso que llamó a `memfd_create()` transfiere el descriptor al segundo proceso mediante un socket de dominio UNIX (véanse `unix(7)` y `cmsg(3)`). El segundo proceso mapea el archivo con `mmap(2)`.
   - El segundo proceso se crea mediante `fork(2)` y hereda automáticamente el descriptor y el mapeo. En este caso y en el siguiente, el original presupone una relación de confianza entre ambos procesos porque se ejecutan con el mismo identificador de usuario. En esas circunstancias, normalmente no haría falta sellar el archivo.
   - El segundo proceso abre `/proc/<pid>/fd/<fd>`. Aquí `<pid>` es el PID del primer proceso, el que llamó a `memfd_create()`, y `<fd>` es el número del descriptor que devolvió esa llamada en dicho proceso. El segundo proceso mapea después el archivo con `mmap(2)`.

5. El segundo proceso consulta la máscara de bits de los sellos aplicados al archivo mediante la operación `F_GET_SEALS` de `fcntl(2)`. Puede examinar la máscara para conocer las restricciones que afectan a las modificaciones del archivo. Si lo desea, puede añadir más sellos para imponer restricciones adicionales, siempre que aún no se haya aplicado `F_SEAL_SEAL`.

## Ejemplos

Los dos programas siguientes ilustran el uso de `memfd_create()` y de la interfaz de sellado de archivos.

El primer programa, `t_memfd_create.c`, crea un archivo de `tmpfs(5)` con `memfd_create()`, fija su tamaño, lo mapea en memoria y, opcionalmente, le aplica sellos. Admite hasta tres argumentos en la línea de órdenes. Los dos primeros son obligatorios e indican el nombre que se asociará al archivo y su tamaño, respectivamente. El tercer argumento es opcional y consiste en una cadena de caracteres que identifica los sellos que se aplicarán al archivo.

> **Nota de cotejo.** Aunque el original describe el mapeo, el código de ejemplo omite expresamente las instrucciones para mapear el archivo y escribir los datos.

El segundo programa, `t_get_seals.c`, permite abrir un archivo ya creado con `memfd_create()` y consultar los sellos que se le han aplicado.

La siguiente sesión de shell muestra cómo utilizar estos programas. Primero se crea un archivo de `tmpfs(5)` y se le aplican algunos sellos.

```
$ ./t_memfd_create my_memfd_file 4096 sw &
[1] 11775
PID: 11775; fd: 3; /proc/11775/fd/3
```

En este punto, `t_memfd_create` sigue ejecutándose en segundo plano. Otro programa puede obtener un descriptor del archivo creado por `memfd_create()` abriendo la entrada de `/proc/<pid>/fd/` correspondiente al descriptor devuelto por la llamada. Con esa ruta se examina el destino del enlace simbólico y se utiliza `t_get_seals` para consultar los sellos aplicados al archivo.

```
$ readlink /proc/11775/fd/3;
/memfd:my_memfd_file (deleted)
$ ./t_get_seals /proc/11775/fd/3;
Existing seals: WRITE SHRINK
```

### Código fuente de `t_memfd_create.c`

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <unistd.h>
int
main(int argc, char *argv[])
{

    int           fd;

    char          *name, *seals_arg;

    ssize_t       size;

    unsigned int  seals;

    if (argc < 3) {

        fprintf(stderr, "%s name size [seals]\n", argv[0]);

        fprintf(stderr, "\t'seals' can contain any of the "

                "following characters:\n");

        fprintf(stderr, "\t\tg - F_SEAL_GROW\n");

        fprintf(stderr, "\t\ts - F_SEAL_SHRINK\n");

        fprintf(stderr, "\t\tw - F_SEAL_WRITE\n");

        fprintf(stderr, "\t\tW - F_SEAL_FUTURE_WRITE\n");

        fprintf(stderr, "\t\tS - F_SEAL_SEAL\n");

        exit(EXIT_FAILURE);

    }

    name = argv[1];

    size = atoi(argv[2]);

    seals_arg = argv[3];

    /* Create an anonymous file in tmpfs; allow seals to be

       placed on the file.  */

    fd = memfd_create(name, MFD_ALLOW_SEALING);

    if (fd == -1)

        err(EXIT_FAILURE, "memfd_create");

    /* Size the file as specified on the command line.  */

    if (ftruncate(fd, size) == -1)

        err(EXIT_FAILURE, "truncate");

    printf("PID: %jd; fd: %d; /proc/%jd/fd/%d\n",

           (intmax_t) getpid(), fd, (intmax_t) getpid(), fd);

    /* Code to map the file and populate the mapping with data

       omitted.  */

    /* If a 'seals' command-line argument was supplied, set some

       seals on the file.  */

    if (seals_arg != NULL) {

        seals = 0;

        if (strchr(seals_arg, 'g') != NULL)

            seals |= F_SEAL_GROW;

        if (strchr(seals_arg, 's') != NULL)

            seals |= F_SEAL_SHRINK;

        if (strchr(seals_arg, 'w') != NULL)

            seals |= F_SEAL_WRITE;

        if (strchr(seals_arg, 'W') != NULL)

            seals |= F_SEAL_FUTURE_WRITE;

        if (strchr(seals_arg, 'S') != NULL)

            seals |= F_SEAL_SEAL;

        if (fcntl(fd, F_ADD_SEALS, seals) == -1)

            err(EXIT_FAILURE, "fcntl");

    }

    /* Keep running, so that the file created by memfd_create()

       continues to exist.  */

    pause();

    exit(EXIT_SUCCESS);
}
```

### Código fuente de `t_get_seals.c`

```
#define _GNU_SOURCE
#include <err.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
int
main(int argc, char *argv[])
{

    int           fd;

    unsigned int  seals;

    if (argc != 2) {

        fprintf(stderr, "%s /proc/PID/fd/FD\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    fd = open(argv[1], O_RDWR);

    if (fd == -1)

        err(EXIT_FAILURE, "open");

    seals = fcntl(fd, F_GET_SEALS);

    if (seals == -1)

        err(EXIT_FAILURE, "fcntl");

    printf("Existing seals:");

    if (seals & F_SEAL_SEAL)

        printf(" SEAL");

    if (seals & F_SEAL_GROW)

        printf(" GROW");

    if (seals & F_SEAL_WRITE)

        printf(" WRITE");

    if (seals & F_SEAL_FUTURE_WRITE)

        printf(" FUTURE_WRITE");

    if (seals & F_SEAL_SHRINK)

        printf(" SHRINK");

    printf("\n");

    /* Code to map the file and access the contents of the

       resulting mapping omitted.  */

    exit(EXIT_SUCCESS);
}
```

## Véase también

`fcntl(2)`, `ftruncate(2)`, `memfd_secret(2)`, `mmap(2)`, `shmget(2)`, `shm_open(3)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
