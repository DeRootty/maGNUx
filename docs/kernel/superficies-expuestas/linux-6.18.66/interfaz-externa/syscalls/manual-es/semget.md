# semget(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/semget.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-040.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright 2020, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/semget.2`; SHA-256 `9f2a90b71b437f78bf98ef1ef3dfce00f2fa33aa51aa710234fdcd1758ee1e83`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 1.

## Nombre

`semget` - obtener el identificador de un conjunto de semáforos System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/sem.h>
```

`int semget(key_t key, int nsems, int semflg);`

## Descripción

`semget()` devuelve el identificador del conjunto de semáforos System V asociado a `key`. Permite obtener el identificador de un conjunto ya creado (cuando `semflg` vale cero y `key` es distinto de `IPC_PRIVATE`) o crear uno nuevo.

Se crea un conjunto de `nsems` semáforos si `key` vale `IPC_PRIVATE` o si se cumplen ambas condiciones siguientes.

- No existe ningún conjunto asociado a `key`.
- Se ha especificado `IPC_CREAT` en `semflg`.

Si `semflg` incluye tanto `IPC_CREAT` como `IPC_EXCL` y ya existe un conjunto para `key`, `semget()` falla y establece `errno` en `EEXIST`. El efecto es análogo al de `O_CREAT | O_EXCL` en `open(2)`.

Al crear el conjunto, los 9 bits menos significativos de `semflg` definen los permisos del propietario, del grupo y de los demás usuarios. Tienen el mismo formato y significado que el argumento `mode` de `open(2)`, con dos salvedades. Los permisos de ejecución carecen de significado para los semáforos y los de escritura permiten modificar sus valores.

Al crear un conjunto, `semget()` inicializa su estructura de datos `semid_ds` (véase `semctl(2)`) de la siguiente forma.

- `sem_perm.cuid` y `sem_perm.uid` reciben el ID efectivo de usuario del proceso invocante.
- `sem_perm.cgid` y `sem_perm.gid` reciben el ID efectivo de grupo del proceso invocante.
- Los 9 bits menos significativos de `sem_perm.mode` reciben los 9 bits menos significativos de `semflg`.
- `sem_nsems` recibe el valor de `nsems`.
- `sem_otime` se fija en 0.
- `sem_ctime` se fija en la hora actual.

Cuando no se crea un conjunto, `nsems` puede valer 0 para indicar que la cantidad es indiferente. Al crear un conjunto, `nsems` debe ser mayor que 0 y menor o igual que el máximo de semáforos por conjunto (`SEMMSL`).

Si el conjunto ya existe, se comprueban los permisos.

## Valor de retorno

En caso de éxito, `semget()` devuelve el identificador del conjunto de semáforos (un entero no negativo). En caso de fallo, devuelve -1 y establece `errno` para indicar el error.

## Errores

- `EACCES`. Existe un conjunto para `key`, pero el proceso invocante carece tanto de permiso para acceder a él como de la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que rige su espacio de nombres IPC.
- `EEXIST`. Se especificaron `IPC_CREAT` e `IPC_EXCL` en `semflg` y ya existe un conjunto para `key`.
- `EINVAL`. `nsems` es menor que 0 o supera el límite de semáforos por conjunto (`SEMMSL`).
- `EINVAL`. Ya existe un conjunto para `key`, pero `nsems` supera el número de semáforos de ese conjunto.
- `ENOENT`. No existe ningún conjunto para `key` y no se especificó `IPC_CREAT` en `semflg`.
- `ENOMEM`. Hay que crear un conjunto, pero el sistema carece de memoria suficiente para la nueva estructura de datos.
- `ENOSPC`. Crear el conjunto supondría superar el límite global de conjuntos de semáforos (`SEMMNI`) o el de semáforos en todo el sistema (`SEMMNS`).

## Estándares

POSIX.1-2024.

## Historia

SVr4, POSIX.1-2001.

## Notas

`IPC_PRIVATE` es un valor especial de tipo `key_t`, no un indicador. Si se usa como `key`, la llamada al sistema solo tiene en cuenta los 9 bits menos significativos de `semflg` y, si tiene éxito, crea un conjunto nuevo.

### Inicialización de los semáforos

Los valores de los semáforos de un conjunto recién creado son indeterminados. POSIX.1-2001 y POSIX.1-2008 lo indican expresamente, aunque POSIX.1-2008 señala que una versión futura de la norma podría exigir que la implementación los inicialice a 0. Linux, como muchas otras implementaciones, inicializa esos valores a 0. Una aplicación portable no puede darlo por supuesto y debería inicializar explícitamente los semáforos con los valores deseados.

La inicialización puede hacerse con las operaciones `SETVAL` o `SETALL` de `semctl(2)`. Si varios participantes desconocen quién inicializará primero el conjunto, pueden evitar condiciones de carrera comprobando que `sem_otime` sea distinto de cero en la estructura asociada obtenida mediante la operación `IPC_STAT` de `semctl(2)`.

### Límites de los semáforos

Los siguientes límites de recursos afectan a `semget()`.

- `SEMMNI`. Límite del número de conjuntos de semáforos en todo el sistema. Antes de Linux 3.19 su valor predeterminado era 128. Desde Linux 3.19 es 32 000. En Linux se puede consultar y modificar en el cuarto campo de `/proc/sys/kernel/sem`.
- `SEMMSL`. Número máximo de semáforos por identificador de conjunto. Antes de Linux 3.19 su valor predeterminado era 250. Desde Linux 3.19 es 32 000. En Linux se puede consultar y modificar en el primer campo de `/proc/sys/kernel/sem`.
- `SEMMNS`. Límite del número de semáforos en todo el sistema. Depende de la política aplicada y en Linux se puede consultar y modificar en el segundo campo de `/proc/sys/kernel/sem`. El producto de `SEMMSL` por `SEMMNI` también limita el número total de semáforos del sistema.

## Fallos

Quizá el nombre `IPC_PRIVATE` no fuese el más acertado. `IPC_NEW` expresaría su función con mayor claridad.

## Ejemplos

El programa siguiente utiliza `semget()` para crear un conjunto de semáforos u obtener el identificador de uno existente. Genera la clave `key` para `semget()` mediante `ftok(3)`. Los dos primeros argumentos de la línea de órdenes se usan como `pathname` y `proj_id` de `ftok(3)`. El tercero es un entero que especifica `nsems` para `semget()`. Las opciones `-c` y `-x` permiten especificar los indicadores `IPC_CREAT` e `IPC_EXCL`, respectivamente, en la llamada a `semget()`.

Primero creamos dos ficheros para generar claves con `ftok(3)`, creamos dos conjuntos de semáforos a partir de esos ficheros y los enumeramos con `ipcs(1)`.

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

A continuación se muestra que, al pasar a `semctl(2)` la misma clave `key` (generada con los mismos argumentos de `ftok(3)`), se obtiene el identificador del conjunto existente.

```
$ ./t_semget -c mykey p 1;
ID = 9
```

Por último se muestra la colisión que puede producirse al pasar a `ftok(3)` argumentos `pathname` distintos que corresponden al mismo número de inodo.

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

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
