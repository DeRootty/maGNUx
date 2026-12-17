# semget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/semget.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/semget.2`; SHA-256 `9f2a90b71b437f78bf98ef1ef3dfce00f2fa33aa51aa710234fdcd1758ee1e83`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`semget` - conseguir un identificador de sistema V semaphore

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/sem.h>
```

`int semget(key_t` *key***, int***nsems***, int** *semflg***);**

## Descripción

La llamada al sistema `semget()` devuelve el identificador del sistema V semaphore asociado con el argumento `key`. Puede ser utilizado para obtener el identificador de un conjunto de semaforo creado previamente (cuando `semflg` es cero y `key` no tiene el valor `IPC_PRIVATE`), o para crear un nuevo conjunto.

Se crea un nuevo conjunto de `nsems` semaphores si `key` tiene el valor `IPC_PRIVATE` o si no existe un conjunto de semaforas asociado a `key` y `IPC_CREAT` se especifica en `semflg`.

Si `semflg` especifica tanto `IPC_CREAT` como `IPC_EXCL` y un conjunto de semaforas ya existe para `key`, entonces `semget()` falla con `errno` configurado a `EEXIST`. (Esto es análogo al efecto de la combinación `O_CREAT | O_EXCL` para `open(2)`.)

Al crearse, los bits menos significativos 9 del argumento `semflg` definen los permisos (para propietario, grupo y otros) para el conjunto de semaforas. Estos bits tienen el mismo formato, y el mismo significado, como el argumento `mode` de `open(2)` (aunque los permisos de ejecución no son significativos para semafores, y los permisos de escritura significan permiso para alterar los valores de semaforo).

Al crear un nuevo conjunto de semaforas, `semget()` inicializa la estructura de datos asociada del conjunto, `semid_ds` (ver `semctl(2)`), como sigue:

•

: `sem_perm.cuid` y `sem_perm.uid` se establecen a la identificación efectiva del usuario del proceso invocante.

•

: `sem_perm.cgid` y `sem_perm.gid` se establecen al grupo efectivo ID del proceso invocante.

•

: Los bits menos significativos 9 de `sem_perm.mode` se fijan en los bits menos significativos 9 de `semflg`.

•

: `sem_nsems` se establece en el valor de `nsems`.

•

: `sem_otime` se establece a 0.

•

: `sem_ctime` se establece a la hora actual.

El argumento `nsems` puede ser 0 (a no importa) cuando no se crea un conjunto de semaforas. De lo contrario, `nsems` debe ser mayor que 0 y menor o igual al número máximo de semaforas por semaforo conjunto (`SEMMSL`).

Si el conjunto de semaforas ya existe, los permisos se verifican.

## Valor de retorno

En caso de éxito, `semget()` devuelve el identificador de conjunto de semaforas (un entero no negativo). En el fallo, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Existe un conjunto de semaforas para `key`, pero el proceso invocante no tiene permiso para acceder al set, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres `IPC`.

`EEXIST`

: `IPC_CREAT` y `IPC_EXCL` fueron especificados en `semflg`, pero ya existe un conjunto de semaforas para `key`.

`EINVAL`

: `nsems` es menos que 0 o superior al límite en el número de semaforas por semaforo (`SEMMSL`).

`EINVAL`

: Ya existe un conjunto de semaforas correspondiente a `key`, pero `nsems` es mayor que el número de semaforas en ese conjunto.

`ENOENT`

: No existe ningún conjunto de semaforas para `key` y `semflg` no especificaron `IPC_CREAT`.

`ENOMEM`

: Se debe crear un conjunto de semaforas pero el sistema no tiene suficiente memoria para la nueva estructura de datos.

`ENOSPC`

: Se debe crear un conjunto de semaforas, pero se superaría el límite del sistema para el número máximo de semaforos (`SEMMNI`), o el número máximo de semaforros (`SEMMNS`).

## Estándares

`POSIX.1`-2024.

## Historia

SVr4, `POSIX.1`2001.

## Notas

`IPC_PRIVATE` no es un campo de indicador sino un tipo `key_t`. Si este valor especial se utiliza para `key`, la llamada al sistema ignora todo pero los bits menos significativos 9 de `semflg` y crea un nuevo conjunto de semaforas (en éxito).

### Iniciación de la semafora

Los valores de las semaforas en un conjunto creado recientemente son indeterminados. (`POSIX.1`-2001 y `POSIX.1`-2008 son explícitas en este punto, aunque `POSIX.1`-2008 observa que una versión futura de la norma puede requerir una aplicación para inicializar los semaforos a 0.) Aunque Linux, como muchas otras implementaciones, inicializa los valores de semaforo a 0, una aplicación portátil no puede confiar en esto: debe inicializar explícitamente el semaforas a los valores deseados.

La inicialización se puede hacer utilizando `semctl(2)` `SETVAL` o `SETALL` operación. Donde varios pares no saben quién será el primero en inicializar el conjunto, comprobando para un nozero `sem_otime` en la estructura de datos asociada recuperada por una operación `semctl(2)` `IPC_STAT` puede ser utilizado para evitar carreras.

### Límites de semaforo

Los siguientes límites de los recursos de conjunto de semaforas afectan a la llamada `semget()`:

`SEMMNI`

: Limite a nivel de sistema en el número de conjuntos de semaforo. Antes de Linux 3.19, el valor predeterminado de este límite era 128. Desde Linux 3.19, el valor predeterminado es 32,000. En Linux, este límite puede ser leído y modificado a través del cuarto campo de `/proc/sys/kernel/sem`.

`SEMMSL`

: Número máximo de semaforres por semaphore ID. Antes de Linux 3.19, el valor predeterminado de este límite fue 250. Desde Linux 3.19, el valor predeterminado es 32,000. En Linux, este límite se puede leer y modificar a través del primer campo de `/proc/sys/kernel/sem`.

`SEMMNS`

: Limite a nivel de todo el sistema sobre el número de semaforas: dependiente de políticas (en Linux, este límite se puede leer y modificar a través del segundo campo de `/proc/sys/kernel/sem`). Tenga en cuenta que el número de semaforas a nivel de todo el sistema también está limitado por el producto de `SEMMSL` y `SEMMNI`.

## Fallos

La elección de nombre `IPC_PRIVATE` fue quizás desafortunada, `IPC_NEW` mostraría más claramente su función.

## Ejemplos

El programa que se muestra a continuación utiliza `semget()` para crear un nuevo conjunto de semaforas o recuperar el ID de un conjunto existente. Genera el `key` para `semget()` utilizando `ftok(3)`. Los dos primeros argumentos de línea de comandos se utilizan como los argumentos `pathname` y `proj_id` para `ftok(3)`. El tercer argumento de línea de comandos es un entero que especifica el argumento `nsems` para `semget()`. Las opciones de línea de comandos se pueden utilizar para especificar los indicadores `IPC_CREAT` (`-c`) y `IPC_EXCL` (`-x`) para la llamada a `semget()`. El uso de este programa se muestra a continuación.

Primero creamos dos archivos que se utilizarán para generar claves utilizando `ftok(3)`, crear dos conjuntos de semaforo utilizando esos archivos, y luego enumerar los conjuntos usando `ipcs(1)`:

```
$ touch mykey mykey2;
$ ./t_semget -c mykey p 1;
ID = 9
$ ./t_semget -c mykey2 p 2;
ID = 10
$ ipcs -s;
------ Semaphore Arrays --------
key        semid      owner      perms      nsems
0x7004136d 9          mtk        600        1
0x70041368 10         mtk        600        2
```

A continuación, demostramos que cuando `semctl(2)` se da el mismo `key` (como generado por los mismos argumentos a `ftok(3)`), devuelve el ID del conjunto de semaforas ya existente:

```
$ ./t_semget -c mykey p 1;
ID = 9
```

Finalmente, demostramos el tipo de colisión que puede ocurrir cuando `ftok(3)` se da diferentes argumentos `pathname` que tienen el mismo número de inodo:

```
$ ln mykey link;
$ ls -i1 link mykey;
2233197 link
2233197 mykey
$ ./t_semget link p 1;       # Generates same key as 'mykey'
ID = 9
```

### Código fuente del programa

```
/* t_semget.c

   Licensed under GNU General Public License v2 or later.
*/
#include <stdio.h>
#include <stdlib.h>
#include <sys/ipc.h>
#include <sys/sem.h>
#include <unistd.h>
static void
usage(const char *pname)
{

    fprintf(stderr, "Usage: %s [-cx] pathname proj-id num-sems\n",

            pname);

    fprintf(stderr, "    -c           Use IPC_CREAT flag\n");

    fprintf(stderr, "    -x           Use IPC_EXCL flag\n");

    exit(EXIT_FAILURE);
}
int
main(int argc, char *argv[])
{

    int    semid, nsems, flags, opt;

    key_t  key;

    flags = 0;

    while ((opt = getopt(argc, argv, "cx")) != -1) {

        switch (opt) {

        case 'c': flags |= IPC_CREAT;   break;

        case 'x': flags |= IPC_EXCL;    break;

        default:  usage(argv[0]);

        }

    }

    if (argc != optind + 3)

        usage(argv[0]);

    key = ftok(argv[optind], argv[optind + 1][0]);

    if (key == -1) {

        perror("ftok");

        exit(EXIT_FAILURE);

    }

    nsems = atoi(argv[optind + 2]);

    semid = semget(key, nsems, flags | 0600);

    if (semid == -1) {

        perror("semget");

        exit(EXIT_FAILURE);

    }

    printf("ID = %d\n", semid);

    exit(EXIT_SUCCESS);
}
```

## Véase también

`semctl(2)`, `semop(2)`, `ftok(3)`, `capabilities(7)`, `sem_overview(7)`, `sysvipc(7)`
