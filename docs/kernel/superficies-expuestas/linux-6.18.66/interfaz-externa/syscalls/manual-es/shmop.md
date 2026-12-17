# shmop(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shmop.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/shmop.2`; SHA-256 `1c376f673064d641ae01367cb9066e32a86fccb0e7e089ce185d9dcef8fea000`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`shmat, shmdt` - Sistema V operaciones de memoria compartida

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/shm.h>
```

```
void *shmat(int shmid, const void *_Nullable shmaddr, int shmflg);
int shmdt(const void *shmaddr);
```

## Descripción

### `shmat()`

`shmat()` adjunta el segmento de memoria compartido del Sistema V identificado por `shmid` al espacio de dirección del proceso invocante. La dirección de fijación es especificada por `shmaddr` con uno de los siguientes criterios:

•

: Si `shmaddr` es `NULL`, el sistema elige una dirección alineada a la página adecuada (no usada) para adjuntar el segmento.

•

: Si `shmaddr` no es `NULL` y `SHM_RND` se especifica en `shmflg`, el agregado se produce en la dirección igual a `shmaddr` redondeada al múltiplo más cercano de `SHMLBA`.

•

: De lo contrario, `shmaddr` debe ser una dirección alineada a la página en la que se produce el agregado.

Además de `SHM_RND`, las siguientes indicadores pueden ser especificadas en el argumento `shmflg` bit-mask:

`SHM_EXEC` (Linux-specific; desde Linux 2.6.9)

: Permitir que el contenido del segmento sea ejecutado. El callador debe haber realizado el permiso en el segmento.

`SHM_RDONLY`

: Adjuntar el segmento para el acceso sólo lectura. El proceso debe haber leído el permiso para el segmento. Si esta indicador no está especificada, el segmento se adjunta para el acceso de lectura y escritura, y el proceso debe haber leído y escrito permiso para el segmento. No hay noción de un segmento de memoria compartido sólo por escrito.

`SHM_REMAP` (Linux-specific)

: Esta indicador especifica que la asignación del segmento debe reemplazar cualquier asignación existente en el rango que comience a `shmaddr` y continúe por el tamaño del segmento. (Normalmente, un error `EINVAL` resultaría si una asignación ya existe en este rango de direcciones.) En este caso, `shmaddr` no debe ser `NULL`.

El valor `brk(2)` del proceso invocante no se altera por el agregado. El segmento se desprendirá automáticamente en la salida del proceso. El mismo segmento puede ser apegado como lectura y como lectura-escritura, y más de una vez, en el espacio de dirección del proceso.

Una exitosa llamada `shmat()` actualiza a los miembros de la estructura `shmid_ds` (ver `shmctl(2)`) asociada al segmento de memoria compartido como sigue:

•

: `shm_atime` se establece a la hora actual.

•

: `shm_lpid` se establece en el proceso-ID del proceso invocante.

•

: `shm_nattch` es incrementado por uno.

### `shmdt()`

`shmdt()` desprende el segmento de memoria compartido ubicado en la dirección especificada por `shmaddr` desde el espacio de dirección del proceso invocante. El segmento a-ser-detached debe estar conectado actualmente con `shmaddr` igual al valor de retorno por la llamada adjuntando `shmat()`.

En una exitosa llamada `shmdt()`, el sistema actualiza a los miembros de la estructura `shmid_ds` asociada al segmento de memoria compartido de la siguiente manera:

•

: `shm_dtime` se establece a la hora actual.

•

: `shm_lpid` se establece en el proceso-ID del proceso invocante.

•

: `shm_nattch` es decrementado por uno. Si se convierte en 0 y el segmento está marcado para la eliminación, el segmento se elimina.

## Valor de retorno

En caso de éxito, `shmat()` devuelve la dirección del segmento de memoria compartida adjunto; en error, `(void `) -1 es devuelto, y errno* se establece para indicar el error.

En caso de éxito, `shmdt()` devuelve 0; en el error -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`shmat()` puede fallar con uno de los siguientes errores:

`EACCES`

: El proceso invocante no tiene los permisos necesarios para el tipo de adjuntado solicitado, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su `IPC` espacio de nombres.

`EIDRM`

: `shmid` apunta a un identificador eliminado.

`EINVAL`

: Valor `shmid` inválido; valor `shmaddr` no alineado (es decir, no alineado a página y sin especificar `SHM_RND`) o inválido; no se puede asociar el segmento en `shmaddr`; o se especificó `SHM_REMAP` y `shmaddr` era `NULL`.

`ENOMEM`

: No podía asignar la memoria para el descriptor o para las tablas de página.

`shmdt()` puede fallar con uno de los siguientes errores:

`EINVAL`

: No hay segmento de memoria compartido a `shmaddr`; o, `shmaddr` no está alineado en un límite de página.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`2001, SVr4.

En SVID 3 (o quizá antes), el tipo del argumento `shmaddr` cambió de `char *` a `const void *` y el tipo devuelto por `shmat()` pasó de `char *` a `void *`.

`POSIX.1`-2024 cambió el código de error de `(void `) -1* a `SHM_FAILED`.

## Notas

Después de `fork(2)`, el niño hereda los segmentos de memoria compartidos adjuntos.

Después de un `execve(2)`, todos los segmentos de memoria compartidos adjuntos se separan del proceso.

En `_exit(3)`, todos los segmentos de memoria compartidos adjuntos se desprevendieron del proceso.

Utilizar `shmat()` con `shmaddr` igual a `NULL` es la forma preferida y portátil de adjuntar un segmento de memoria compartido. Tenga en cuenta que el segmento de memoria compartido adjunto de esta manera puede ser anexado a diferentes direcciones en diferentes procesos. Por lo tanto, cualquier puntero mantenido dentro de la memoria compartida debe ser hecho relativo (típicamente a la dirección de inicio del segmento), en lugar de absoluto.

En Linux, es posible adjuntar un segmento de memoria compartido incluso si ya está marcado para ser eliminado. Sin embargo, `POSIX.1` no especifica este comportamiento y muchas otras implementaciones no lo apoyan.

El parámetro siguiente del sistema afecta a `shmat()`:

`SHMLBA`

: Segmento de la dirección de límite bajo múltiple. Al especificar explícitamente una dirección adjunta en una llamada a `shmat()`, el callador debe asegurarse de que la dirección es un múltiplo de este valor. Esto es necesario en algunas arquitecturas, para asegurar bien `CPU` rendimiento de caché o para asegurar que diferentes agregados del mismo segmento tengan puntos de vista coherentes dentro del `CPU` Cache. `SHMLBA` es normalmente un número múltiple del tamaño de la página del sistema. (En muchas arquitecturas de Linux, `SHMLBA` es el mismo que el tamaño de la página del sistema.)

La implementación no impone un límite intrínseco por proceso sobre el número de segmentos de memoria compartidos (`SHMSEG`).

## Ejemplos

Los dos programas que se muestran a continuación intercambian una cadena usando un segmento de memoria compartido. A continuación se proporcionan más detalles sobre los programas. En primer lugar, se muestra una sesión de shell que demuestra su uso.

En una ventana terminal, ejecutamos el programa "reader", que crea un segmento de memoria compartido del Sistema V y un conjunto de semaforo del Sistema V. El programa imprime los IDs de los objetos creados, y luego espera que el semáforo cambie el valor.

```
$ ./svshm_string_read;
shmid = 1114194
semid = 15
```

En otra ventana de terminal, ejecutamos el programa "escritor".El programa "escritor" toma tres argumentos de línea de comandos: los IDs del segmento de memoria compartido y conjunto de semaforas creados por el "lector", y una cadena. Se adjunta el segmento de memoria compartida existente, copia la cadena a la memoria compartida, y modifica el valor de semaforo.

```
$ ./svshm_string_write 1114194 15 'Hello, world';
```

Volviendo al terminal donde se ejecuta el "leido", vemos que el programa ha dejado de esperar el semáforo y ha impreso la cuerda que fue copiada en el segmento de memoria compartida por el escritor:

```
Hello, world
```

### Fuente del programa: `svshm_string`.h

El siguiente fichero de cabecera está incluido por los programas "reader" y "writer":

```
/* svshm_string.h

   Licensed under GNU General Public License v2 or later.
*/
#ifndef SVSHM_STRING_H
#define SVSHM_STRING_H
#include <err.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/sem.h>
union semun {                   /* Used in calls to semctl() */

    int                 val;

    struct semid_ds     *buf;

    unsigned short      *array;
#if defined(__linux__)

    struct seminfo      *__buf;
#endif
};
#define MEM_SIZE 4096
#endif  // include guard
```

### Fuente del programa: `svshm_string_read`.c

El programa "reader" crea un segmento de memoria compartido y un conjunto de semaforas que contiene un semaforo. Luego adjunta el objeto de memoria compartido en su espacio de dirección e inicializa el valor de semaforo a 1. Finalmente, el programa espera que el valor de semaforo se convierta en 0, y después imprime la cadena que ha sido copiada en el segmento de memoria compartido por el "escritor".

```
/* svshm_string_read.c

   Licensed under GNU General Public License v2 or later.
*/
#include <err.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ipc.h>
#include <sys/sem.h>
#include <sys/shm.h>
#include "svshm_string.h"
int
main(void)
{

    int            semid, shmid;

    char           *addr;

    union semun    arg, dummy;

    struct sembuf  sop;

    /* Create shared memory and semaphore set containing one

       semaphore.  */

    shmid = shmget(IPC_PRIVATE, MEM_SIZE, IPC_CREAT | 0600);

    if (shmid == -1)

        err(EXIT_FAILURE, "shmget");

    semid = semget(IPC_PRIVATE, 1, IPC_CREAT | 0600);

    if (semid == -1)

        err(EXIT_FAILURE, "semget");

    /* Attach shared memory into our address space.  */

    addr = shmat(shmid, NULL, SHM_RDONLY);

    if (addr == (void *) -1)

        err(EXIT_FAILURE, "shmat");

    /* Initialize semaphore 0 in set with value 1.  */

    arg.val = 1;

    if (semctl(semid, 0, SETVAL, arg) == -1)

        err(EXIT_FAILURE, "semctl");

    printf("shmid = %d\n", shmid);

    printf("semid = %d\n", semid);

    /* Wait for semaphore value to become 0.  */

    sop.sem_num = 0;

    sop.sem_op = 0;

    sop.sem_flg = 0;

    if (semop(semid, &sop, 1) == -1)

        err(EXIT_FAILURE, "semop");

    /* Print the string from shared memory.  */

    printf("%s\n", addr);

    /* Remove shared memory and semaphore set.  */

    if (shmctl(shmid, IPC_RMID, NULL) == -1)

        err(EXIT_FAILURE, "shmctl");

    if (semctl(semid, 0, IPC_RMID, dummy) == -1)

        err(EXIT_FAILURE, "semctl");

    exit(EXIT_SUCCESS);
}
```

### Fuente del programa: `svshm_string_write`.c

El programa de escritores toma tres argumentos de línea de comandos: los IDs del segmento de memoria compartido y conjunto de semaforas que ya han sido creados por el "reader", y una cadena. Se adjunta el segmento de memoria compartido en su espacio de dirección, y luego decree el valor semaforo a 0 para informar al "reader" que ahora puede examinar el contenido de la memoria compartida.

```
/* svshm_string_write.c

   Licensed under GNU General Public License v2 or later.
*/
#include <err.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/sem.h>
#include <sys/shm.h>
#include "svshm_string.h"
int
main(int argc, char *argv[])
{

    int            semid, shmid;

    char           *addr;

    size_t         size;

    struct sembuf  sop;

    if (argc != 4) {

        fprintf(stderr, "Usage: %s shmid semid string\n", argv[0]);

        exit(EXIT_FAILURE);

    }

    size = strlen(argv[3]) + 1;  /* +1 to include trailing '\0' */

    if (size > MEM_SIZE) {

        fprintf(stderr, "String is too big!\n");

        exit(EXIT_FAILURE);

    }

    /* Get object IDs from command-line.  */

    shmid = atoi(argv[1]);

    semid = atoi(argv[2]);

    /* Attach shared memory into our address space and copy string

       (including trailing null byte) into memory.  */

    addr = shmat(shmid, NULL, 0);

    if (addr == (void *) -1)

        err(EXIT_FAILURE, "shmat");

    memcpy(addr, argv[3], size);

    /* Decrement semaphore to 0.  */

    sop.sem_num = 0;

    sop.sem_op = -1;

    sop.sem_flg = 0;

    if (semop(semid, &sop, 1) == -1)

        err(EXIT_FAILURE, "semop");

    exit(EXIT_SUCCESS);
}
```

## Véase también

`brk(2)`, `mmap(2)`, `shmctl(2)`, `shmget(2)`, `capabilities(7)`, `shm_overview(7)`, `sysvipc(7)`
