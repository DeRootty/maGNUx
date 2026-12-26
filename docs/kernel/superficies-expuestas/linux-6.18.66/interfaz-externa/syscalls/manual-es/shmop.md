# shmop(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/shmop.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-092](auditoria-semantica/cotejo-directo-092.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/shmop.2`; SHA-256 `1c376f673064d641ae01367cb9066e32a86fccb0e7e089ce185d9dcef8fea000`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`shmat`, `shmdt` — operaciones sobre memoria compartida de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <sys/shm.h>
```

```
void *shmat(int shmid, const void *_Nullable shmaddr, int shmflg);
int shmdt(const void *shmaddr);
```

## Descripción

### shmat()

`shmat()` adjunta el segmento de memoria compartida de System V identificado por `shmid` al espacio de direcciones del proceso invocante. La dirección en la que se adjunta se especifica mediante `shmaddr` según uno de los criterios siguientes:

- Si `shmaddr` es NULL, el sistema elige una dirección adecuada (no utilizada) y alineada a página en la que adjuntar el segmento.
- Si `shmaddr` no es NULL y se especifica `SHM_RND` en `shmflg`, el segmento se adjunta en la dirección igual a `shmaddr` redondeada hacia abajo al múltiplo más próximo de `SHMLBA`.
- En caso contrario, `shmaddr` debe ser una dirección alineada a página en la que se adjuntará el segmento.

Además de `SHM_RND`, se pueden especificar los siguientes indicadores en el argumento de máscara de bits `shmflg`:

`SHM_EXEC` (específico de Linux; desde Linux 2.6.9)

: Permite ejecutar el contenido del segmento. El invocante debe tener permiso de ejecución sobre el segmento.

`SHM_RDONLY`

: Adjunta el segmento para acceso de solo lectura. El proceso debe tener permiso de lectura sobre el segmento. Si no se especifica este indicador, se adjunta el segmento para acceso de lectura y escritura, y el proceso debe tener permisos de lectura y escritura sobre él. No existe la noción de un segmento de memoria compartida de solo escritura.

`SHM_REMAP` (específico de Linux)

: Este indicador especifica que el mapeo del segmento debe sustituir cualquier mapeo existente en el intervalo que comienza en `shmaddr` y se extiende a lo largo del tamaño del segmento. (Normalmente se produciría un error `EINVAL` si ya existiera un mapeo en ese intervalo de direcciones). En este caso, `shmaddr` no debe ser NULL.

El valor de `brk(2)` del proceso invocante no se altera al adjuntar el segmento. El segmento se separará automáticamente al terminar el proceso. Se puede adjuntar un mismo segmento tanto para lectura como para lectura y escritura, y más de una vez, en el espacio de direcciones del proceso.

Una llamada a `shmat()` que termina con éxito actualiza los miembros de la estructura `shmid_ds` (véase `shmctl(2)`) asociada con el segmento de memoria compartida del siguiente modo:

- `shm_atime` se establece a la hora actual.
- `shm_lpid` se establece al ID del proceso invocante.
- `shm_nattch` se incrementa en uno.

### shmdt()

`shmdt()` separa del espacio de direcciones del proceso invocante el segmento de memoria compartida situado en la dirección especificada por `shmaddr`. El segmento que se va a separar debe estar actualmente adjuntado, con `shmaddr` igual al valor que devolvió la llamada a `shmat()` con la que se adjuntó.

Si la llamada a `shmdt()` termina con éxito, el sistema actualiza los miembros de la estructura `shmid_ds` asociada con el segmento de memoria compartida del siguiente modo:

- `shm_dtime` se establece a la hora actual.
- `shm_lpid` se establece al ID del proceso invocante.
- `shm_nattch` se decrementa en uno. Si pasa a valer 0 y el segmento está marcado para su eliminación, el segmento se elimina.

## Valor de retorno

En caso de éxito, `shmat()` devuelve la dirección del segmento de memoria compartida que se ha adjuntado; en caso de error, devuelve `(void *) -1` y establece `errno` para indicar el error.

En caso de éxito, `shmdt()` devuelve 0; en caso de error, devuelve -1 y establece `errno` para indicar el error.

## Errores

`shmat()` puede fallar con uno de los siguientes errores:

`EACCES`

: El proceso invocante no tiene los permisos requeridos para el tipo de adjunción solicitado ni posee la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres IPC.

`EIDRM`

: `shmid` hace referencia a un identificador eliminado.

`EINVAL`

: Valor de `shmid` no válido; valor de `shmaddr` no alineado (es decir, no alineado a página sin que se haya especificado `SHM_RND`) o no válido; no es posible adjuntar el segmento en `shmaddr`; o se especificó `SHM_REMAP` y `shmaddr` era NULL.

`ENOMEM`

: No se pudo asignar memoria para el descriptor o para las tablas de páginas.

`shmdt()` puede fallar con uno de los siguientes errores:

`EINVAL`

: No hay ningún segmento de memoria compartida adjuntado en `shmaddr`, o bien `shmaddr` no está alineado a un límite de página.

## Estándares

POSIX.1-2008.

## Historia

POSIX.1-2001, SVr4.

En SVID 3 (o quizá antes), el tipo del argumento `shmaddr` cambió de `char *` a `const void *`, y el tipo devuelto por `shmat()` cambió de `char *` a `void *`.

POSIX.1-2024 cambió el código de error de `(void *) -1` a `SHM_FAILED`.

## Notas

Después de un `fork(2)`, el proceso hijo hereda los segmentos de memoria compartida adjuntados.

Después de un `execve(2)`, se separan del proceso todos los segmentos de memoria compartida adjuntados.

Al efectuar `_exit(3)`, se separan del proceso todos los segmentos de memoria compartida adjuntados.

Utilizar `shmat()` con `shmaddr` igual a NULL es la forma preferida y portable de adjuntar un segmento de memoria compartida. Hay que tener presente que el segmento adjuntado de este modo puede estar adjuntado en direcciones distintas en procesos diferentes. Por tanto, todos los punteros que se mantengan dentro de la propia memoria compartida deben ser relativos (normalmente a la dirección inicial del segmento), en lugar de absolutos.

En Linux es posible adjuntar un segmento de memoria compartida incluso si ya está marcado para su eliminación. Sin embargo, POSIX.1 no especifica ese comportamiento y muchas otras implementaciones no lo admiten.

El parámetro del sistema siguiente afecta a `shmat()`:

`SHMLBA`

: Múltiplo de alineación de la dirección del límite inferior del segmento. Al especificar explícitamente una dirección en la que adjuntar un segmento mediante una llamada a `shmat()`, el invocante debe asegurarse de que la dirección sea un múltiplo de este valor. Esto es necesario en algunas arquitecturas, ya sea para garantizar un buen rendimiento de la caché de la CPU o para garantizar que las distintas vinculaciones de un mismo segmento tengan vistas coherentes dentro de la caché de la CPU. `SHMLBA` es normalmente algún múltiplo del tamaño de página del sistema. (En muchas arquitecturas de Linux, `SHMLBA` coincide con el tamaño de página del sistema).

La implementación no impone un límite intrínseco por proceso sobre el número de segmentos de memoria compartida (`SHMSEG`).

## Ejemplos

Los dos programas que se muestran más abajo intercambian una cadena utilizando un segmento de memoria compartida. Más adelante se ofrecen detalles adicionales sobre los programas. Primero se muestra una sesión del intérprete de órdenes para demostrar su uso.

En una ventana de terminal ejecutamos el programa «lector», que crea un segmento de memoria compartida de System V y un conjunto de semáforos de System V. El programa imprime los identificadores de los objetos creados y luego espera a que cambie el valor del semáforo.

```
$ ./svshm_string_read;
shmid = 1114194
semid = 15
```

En otra ventana de terminal ejecutamos el programa «escritor». Este programa recibe tres argumentos de línea de órdenes: los identificadores del segmento de memoria compartida y del conjunto de semáforos creados por el lector, y una cadena. Adjunta el segmento de memoria compartida existente, copia la cadena a la memoria compartida y modifica el valor del semáforo.

```
$ ./svshm_string_write 1114194 15 'Hello, world';
```

Al volver al terminal en el que se está ejecutando el lector, vemos que el programa ha dejado de esperar al semáforo y ha impreso la cadena que el escritor copió al segmento de memoria compartida:

```
Hello, world
```

### Código fuente del programa: svshm_string.h

Los programas lector y escritor incluyen el siguiente archivo de cabecera:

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

### Código fuente del programa: svshm_string_read.c

El programa lector crea un segmento de memoria compartida y un conjunto de semáforos que contiene un semáforo. A continuación adjunta el objeto de memoria compartida a su espacio de direcciones e inicializa el valor del semáforo a 1. Por último, el programa espera a que el valor del semáforo sea 0 y después imprime la cadena que el escritor ha copiado al segmento de memoria compartida.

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

### Código fuente del programa: svshm_string_write.c

El programa escritor recibe tres argumentos de línea de órdenes: los identificadores del segmento de memoria compartida y del conjunto de semáforos que ya ha creado el lector, y una cadena. Adjunta el segmento de memoria compartida a su espacio de direcciones y después decrementa el valor del semáforo hasta 0 para indicar al lector que ya puede examinar el contenido de la memoria compartida.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
