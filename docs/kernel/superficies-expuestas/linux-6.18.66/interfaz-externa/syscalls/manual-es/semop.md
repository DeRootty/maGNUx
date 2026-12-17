# semop(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/semop.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/semop.2`; SHA-256 `94e7317f94ae97580ce0744a17a02b3403cf9dd67eb4115f1a661524bcbb9c98`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`semop, semtimedop` - Operaciones de semaforo del sistema V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/sem.h>
```

```
int semop(int semid, struct sembuf *sops, size_t nsops);
int semtimedop(int semid, struct sembuf *sops, size_t nsops,
               const struct timespec *_Nullable timeout);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`semtimedop()`:

```


    _GNU_SOURCE
```

## Descripción

Cada semaforo en un conjunto de semaforas del Sistema V tiene los siguientes valores asociados:

```
unsigned short  semval;   /* semaphore value */
unsigned short  semzcnt;  /* # waiting for zero */
unsigned short  semncnt;  /* # waiting for increase */
pid_t           sempid;   /* PID of process that last

                             modified the semaphore value */
```

`semop()` realiza operaciones en semaforres seleccionados en el conjunto indicado por `semid`. Cada uno de los elementos `nsops` en el array apuntado por `sops` es una estructura que especifica una operación a realizar en un solo semaforo. Los elementos de esta estructura son de tipo struct sembuf, que contiene los siguientes miembros:

```
unsigned short sem_num;  /* semaphore number */
short          sem_op;   /* semaphore operation */
short          sem_flg;  /* operation flags */
```

Las indicadores reconocidas en `sem_flg` son `IPC_NOWAIT` y `SEM_UNDO`. Si una operación especifica `SEM_UNDO`, se deshacerá automáticamente cuando el proceso termine.

El conjunto de operaciones contenidos en `sops` se realiza en orden de matriz, y `atomically`, es decir, las operaciones se realizan ya sea como unidad completa, o no en absoluto. El comportamiento de la llamada al sistema si no todas las operaciones pueden realizarse inmediatamente depende de la presencia de el indicador `IPC_NOWAIT` en los campos individuales `sem_flg`, como se indica a continuación.

Cada operación se realiza en el semaforo `sem_num`-th del conjunto semaforo, donde se numera la primera semafora del conjunto 0. Existen tres tipos de operación, distinguidos por el valor de `sem_op`.

Si `sem_op` es un entero positivo, la operación añade este valor al valor semaforo (`semval`). Además, si `SEM_UNDO` se especifica para esta operación, el sistema resta el valor `sem_op` del valor de ajuste semaforo (`semadj`) para esta semafora. Esta operación siempre puede proceder, nunca obliga a esperar un hilo. El proceso invocante debe tener un permiso de alteración en el semaphore.

Si `sem_op` es cero, el proceso debe haber leído el permiso en el conjunto de semaforas. Esta es una operación "espera-for-zero": si `semval` es cero, la operación puede proceder inmediatamente. De lo contrario, si `IPC_NOWAIT` se especifica en `sem_flg`, `semop()` falla con `errno` set a `EAGAIN` (y ninguna de las operaciones en `sops` se realiza). De lo contrario, `semzcnt` (el recuento de hilos esperando hasta que el valor de este semáforo se convierta en cero) se incrementa por uno y el hilo duerme hasta que uno de los siguientes ocurre:

•

: `semval` se convierte en 0, en cuyo momento se decrementa el valor de `semzcnt`.

•

: El conjunto de semaforas se elimina: `semop()` falla, con `errno` set a `EIDRM`.

•

: El hilo invocante capta una señal: el valor de `semzcnt` es decrementado y `semop()` falla, con `errno` set a `EINTR`.

Si `sem_op` es menos de cero, el proceso debe tener un permiso alterado en el conjunto de semáforos. `semval` es mayor o igual al valor absoluto `sem_op`, la operación puede proceder inmediatamente: el valor absoluto de `sem_op` se restringe de `semval`, y, si `SEM_UNDO` se especifica para esta operación, el sistema añade el valor absoluto de `sem_op` a la adaptación de la semafora (`semadj`) valor para este semaforo. Si el valor absoluto de `sem_op` es mayor que `semval`, y `IPC_NOWAIT` se especifica en `sem_flg`, `semop()` falla, con `errno` set a `EAGAIN` (y ninguna de las operaciones en `sops` se realiza). De lo contrario, `semncnt` (el contador de hilos que espera para aumentar el valor de este semaforo) se incrementa por uno y los siguientes sueños de ros hasta que se produzca uno de los siguientes

•

: `semval` se vuelve mayor o igual al valor absoluto de `sem_op`: la operación ahora procede, como se describe anteriormente.

•

: El conjunto de semaforas se retira del sistema: `semop()` falla, con `errno` set a `EIDRM`.

•

: El hilo invocante capta una señal: el valor de `semncnt` es decrementado y `semop()` falla, con `errno` set a `EINTR`.

Al finalizar con éxito, el valor `sempid` para cada semaforo especificado en el array apuntado por `sops` se establece en el ID de proceso del callador. Además, el `sem_otime` se establece en el momento actual.

### `semtimedop()`

`semtimedop()` se comporta de forma idéntica a `semop()` excepto que en aquellos casos en los que el hilo invocante dormiría, la duración de ese sueño se limita por la cantidad de tiempo transcurrido especificado por la estructura `timespec` cuya dirección se transmite en el argumento `timeout`. (Este intervalo de sueño se redondeará hasta la granularidad del reloj del sistema, y los retrasos de programación del núcleo significan que el intervalo puede sobrecorrirse por una pequeña cantidad.) Si se ha alcanzado el límite de tiempo especificado, `semtimedop()` fallas con `errno` establecido `EAGAIN` (y ninguna de las operaciones en `sops` se realiza). Si el `timeout` argumentación `NULL`Entonces `semtimedop()` se comporta exactamente como `semop()`.

Tenga en cuenta que si `semtimedop()` es interrumpido por una señal, causando que la llamada falla con el error `EINTR`, los contenidos de `timeout` se dejan sin cambios.

## Valor de retorno

En caso de éxito, `semop()` y `semtimedop()` volver 0. En el fallo, vuelven -1, y se ponen `errno` para indicar el error.

## Errores

`E2BIG`

: El argumento `nsops` es mayor que `SEMOPM`, el número máximo de operaciones permitidas por llamada al sistema.

`EACCES`

: El proceso invocante no tiene los permisos necesarios para realizar las operaciones de semaforo especificadas, y no tiene la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su `IPC` espacio de nombres.

`EAGAIN`

: Una operación no podía proceder inmediatamente y `IPC_NOWAIT` fue especificado en `sem_flg` o el plazo especificado en `timeout` vencido.

`EFAULT`

: Una dirección especificada en el `sops` o en el argumento `timeout` no es accesible.

`EFBIG`

: Para algunas operaciones el valor de `sem_num` es inferior a 0 o superior o igual al número de semaforas en el conjunto.

`EIDRM`

: El conjunto de semáforos fue eliminado.

`EINTR`

: Mientras se bloquea en esta llamada al sistema, el hilo cogió una señal; ver `signal(7)`.

`EINVAL`

: El conjunto de semaforas no existe, o `semid` es menos de cero, o `nsops` tiene un valor no positivo.

`ENOMEM`

: El `sem_flg` de alguna operación especificado `SEM_UNDO` y el sistema no tiene suficiente memoria para asignar la estructura de deshacer.

`ERANGE`

: Para alguna operación `sem_op+semval` es mayor que `SEMVMX`, el valor máximo dependiente de la implementación para `semval`.

## Estándares

`POSIX.1`-2024.

## Historia

`semop()`

: SVr4, `POSIX.1`2001.

`semtimedop()`

: SVr4, Linux 2.5.52 (backported into Linux 2.4.22), glibc 2.3.3.

## Notas

Las estructuras `sem_undo` de un proceso no son heredadas por el niño producido por `fork(2)`, pero son heredadas a través de una llamada al sistema `execve(2)`.

`semop()` nunca se reinicia automáticamente después de ser interrumpido por un manipulador de señal, independientemente de la configuración de el indicador `SA_RESTART` al establecer un manipulador de señal.

Un valor de ajuste de semaforo (`semadj`) es un integer per-proceso, per-semaphore que es la suma negociada de todas las operaciones realizadas en una semafora especificando el indicador `SEM_UNDO`. Cada proceso tiene una lista de valores `semadj`, un valor para cada semaforo en el que ha operado utilizando `SEM_UNDO`. Cuando un proceso termina, cada uno de sus valores per-semaphore `semadj` se añade al semaforo correspondiente, deshacer así el efecto de las operaciones de ese proceso en el semaforo (pero véase `BUGS` abajo). Cuando el valor de un semaforo se establece directamente utilizando la solicitud `SETVAL` o `SETALL` a `semctl(2)`, los valores correspondientes `semadj` en todos los procesos se despejan. La indicador `clone(2)` `CLONE_SYSVSEM` permite más de un proceso para compartir una lista `semadj`; véase `clone(2)` para más detalles.

Los valores `semval`, `sempid`, `semzcnt`, y `semnct` para un semaforo pueden recuperarse usando las llamadas `semctl(2)` apropiadas.

### Límites de semaforo

Los siguientes límites de los recursos de conjunto de semaforas afectan a la llamada `semop()`:

`SEMOPM`

: Número máximo de operaciones permitidas para una `semop()` llamada. Antes de Linux 3.19, el valor predeterminado de este límite era 32. Desde Linux 3.19, el valor predeterminado es 500. En Linux, este límite se puede leer y modificar a través del tercer campo `/proc/sys/kernel/sem`. `Note`: este límite no debe elevarse por encima 1000, debido al riesgo de que `semop()` falla debido a la fragmentación de memoria del núcleo al asignar memoria para copiar `sops` array.

`SEMVMX`

: Máxima valor permitido para `semval`: dependiente de la implementación (32767).

La implementación no tiene límites intrínsecos para el ajuste en el valor máximo de salida (`SEMAEM`), el número máximo de estructuras de desdo (`SEMMNU`) y el número máximo de parámetros de sistema de entradas desdo por proceso.

## Fallos

Cuando un proceso termina, su conjunto de estructuras asociadas `semadj` se utiliza para deshacer el efecto de todas las operaciones semáforas que realizó con el indicador `SEM_UNDO`. Esto plantea una dificultad: si uno (o más) de estos ajustes semáforos resultaría en un intento de disminuir el valor de un semáforo por debajo de cero, ¿qué debería hacer una implementación? Un posible enfoque sería bloquear hasta que todos los ajustes semáforos podrían realizar. Esto es indeseable, ya que podría obligar a la terminación del proceso a bloquear por períodos arbitrarios largos. Otra posibilidad es que tales ajustes semáforos podrían ser ignorados en conjunto (algo similar a fallar cuando `IPC_NOWAIT` se especifica para una operación semáfora). Linux adopta un tercer enfoque: disminuir el valor semáforo en la medida de lo posible (es decir, a cero) y permitir la terminación del proceso proceder inmediatamente.

En Linux 2.6.x, x <= 10, hay un error que en algunas circunstancias impide un hilo que está esperando un valor semáforo para convertirse en cero de ser despertado cuando el valor se convierte en cero. Este error se fija en Linux 2.6.11.

## Ejemplos

El siguiente segmento de código utiliza `semop()` para esperar atópicamente el valor de semaphore 0 para convertirse en cero, y luego aumentar el valor de semaforo por uno.

```
struct sembuf sops[2];
int semid;
/* Code to set semid omitted */
sops[0].sem_num = 0;        /* Operate on semaphore 0 */
sops[0].sem_op = 0;         /* Wait for value to equal 0 */
sops[0].sem_flg = 0;
sops[1].sem_num = 0;        /* Operate on semaphore 0 */
sops[1].sem_op = 1;         /* Increment value by one */
sops[1].sem_flg = 0;
if (semop(semid, sops, 2) == -1) {

    perror("semop");

    exit(EXIT_FAILURE);
}
```

Otro ejemplo del uso de `semop()` se puede encontrar en `shmop(2)`.

## Véase también

`clone(2)`, `semctl(2)`, `semget(2)`, `sigaction(2)`, `capabilities(7)`, `sem_overview(7)`, `sysvipc(7)`, `time(7)`
