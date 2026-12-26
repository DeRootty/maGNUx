# semop(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/semop.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra cotejada directamente por el asistente (21-12-2026).** Véase [lote CD-20261221-087](auditoria-semantica/cotejo-directo-087.md). Revisión humana y validación de comportamiento en el núcleo Linux 6.18.66 pendientes. No es documentación oficial. Para decisiones de autorización o ABI debe contrastarse el original.

Autoría: Copyright 1993, Giorgio Ciucci <giorgio@crcc.it>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/semop.2`; SHA-256 `94e7317f94ae97580ce0744a17a02b3403cf9dd67eb4115f1a661524bcbb9c98`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 3.

## Nombre

`semop`, `semtimedop` — operaciones sobre semáforos de System V

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`).

## Sinopsis

```
#include <sys/sem.h>
```

```
int semop(int semid, struct sembuf *sops, size_t nsops);
int semtimedop(int semid, struct sembuf *sops, size_t nsops,
               const struct timespec *_Nullable timeout);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`semtimedop()`:

```


    _GNU_SOURCE
```

## Descripción

Cada semáforo de un conjunto de semáforos de System V tiene asociados los siguientes valores:

```
unsigned short  semval;   /* semaphore value */
unsigned short  semzcnt;  /* # waiting for zero */
unsigned short  semncnt;  /* # waiting for increase */
pid_t           sempid;   /* PID of process that last

                             modified the semaphore value */
```

`semop()` realiza operaciones sobre determinados semáforos del conjunto indicado por `semid`. Cada uno de los `nsops` elementos de la matriz a la que apunta `sops` es una estructura que especifica una operación que se realizará sobre un único semáforo. Los elementos son de tipo `struct sembuf`, que contiene los miembros siguientes:

```
unsigned short sem_num;  /* semaphore number */
short          sem_op;   /* semaphore operation */
short          sem_flg;  /* operation flags */
```

Los indicadores reconocidos en `sem_flg` son `IPC_NOWAIT` y `SEM_UNDO`. Si una operación especifica `SEM_UNDO`, se deshará automáticamente cuando el proceso termine.

El conjunto de operaciones contenido en `sops` se realiza *en el orden de la matriz* y *atómicamente*, es decir, las operaciones se realizan como una unidad completa o no se realiza ninguna. Si no es posible realizar inmediatamente todas las operaciones, el comportamiento de la llamada al sistema depende de la presencia del indicador `IPC_NOWAIT` en cada uno de los campos `sem_flg`, como se describe a continuación.

Cada operación se realiza sobre el semáforo de índice `sem_num` del conjunto; el primer semáforo del conjunto se numera con 0. Hay tres tipos de operación, que se distinguen por el valor de `sem_op`.

Si `sem_op` es un entero positivo, la operación suma dicho valor al valor del semáforo (`semval`). Además, si se especifica `SEM_UNDO` para esta operación, el sistema resta el valor de `sem_op` del valor de ajuste del semáforo (`semadj`) correspondiente a este semáforo. Esta operación siempre puede proseguir: nunca obliga a un hilo a esperar. El proceso invocante debe tener permiso de modificación sobre el conjunto de semáforos.

Si `sem_op` es cero, el proceso debe tener permiso de lectura sobre el conjunto de semáforos. Se trata de una operación de «espera hasta cero»: si `semval` es cero, la operación puede proseguir inmediatamente. De no ser así, si se especifica `IPC_NOWAIT` en `sem_flg`, `semop()` falla con `errno` establecido a `EAGAIN` (y no se realiza ninguna de las operaciones de `sops`). En caso contrario, se incrementa en uno `semzcnt` (el contador de hilos que esperan a que el valor de este semáforo sea cero) y el hilo permanece dormido hasta que se produce una de las situaciones siguientes:

- `semval` pasa a valer 0, momento en que se decrementa el valor de `semzcnt`.
- Se elimina el conjunto de semáforos: `semop()` falla con `errno` establecido a `EIDRM`.
- El hilo invocante captura una señal: se decrementa el valor de `semzcnt` y `semop()` falla con `errno` establecido a `EINTR`.

Si `sem_op` es menor que cero, el proceso debe tener permiso de modificación sobre el conjunto de semáforos. Si `semval` es mayor o igual que el valor absoluto de `sem_op`, la operación puede proseguir inmediatamente: se resta el valor absoluto de `sem_op` de `semval` y, si se especifica `SEM_UNDO` para esta operación, el sistema suma el valor absoluto de `sem_op` al valor de ajuste del semáforo (`semadj`) correspondiente a este semáforo. Si el valor absoluto de `sem_op` es mayor que `semval` y se especifica `IPC_NOWAIT` en `sem_flg`, `semop()` falla con `errno` establecido a `EAGAIN` (y no se realiza ninguna de las operaciones de `sops`). En caso contrario, se incrementa en uno `semncnt` (el contador de hilos que esperan a que aumente el valor de este semáforo) y el hilo permanece dormido hasta que se produce una de las situaciones siguientes:

- `semval` pasa a ser mayor o igual que el valor absoluto de `sem_op`: la operación prosigue entonces como se ha descrito anteriormente.
- Se elimina del sistema el conjunto de semáforos: `semop()` falla con `errno` establecido a `EIDRM`.
- El hilo invocante captura una señal: se decrementa el valor de `semncnt` y `semop()` falla con `errno` establecido a `EINTR`.

Al completarse con éxito la llamada, el valor de `sempid` de cada semáforo especificado en la matriz a la que apunta `sops` se establece al ID de proceso del invocante. Además, `sem_otime` se establece a la hora actual.

### semtimedop()

`semtimedop()` se comporta de manera idéntica a `semop()`, salvo que, cuando el hilo invocante tendría que dormir, la duración de esa espera queda limitada por el intervalo de tiempo transcurrido especificado por la estructura `timespec` cuya dirección se pasa en el argumento `timeout`. (Este intervalo de espera se redondea hacia arriba a la granularidad del reloj del sistema, y las demoras de planificación del núcleo pueden hacer que el intervalo se exceda ligeramente). Si se alcanza el límite de tiempo especificado, `semtimedop()` falla con `errno` establecido a `EAGAIN` (y no se realiza ninguna de las operaciones de `sops`). Si el argumento `timeout` es NULL, `semtimedop()` se comporta exactamente como `semop()`.

Obsérvese que, si una señal interrumpe `semtimedop()` y hace que la llamada falle con el error `EINTR`, el contenido de `timeout` permanece inalterado.

## Valor de retorno

En caso de éxito, `semop()` y `semtimedop()` devuelven 0. En caso de fallo devuelven -1 y establecen `errno` para indicar el error.

## Errores

`E2BIG`

: El argumento `nsops` es mayor que `SEMOPM`, el número máximo de operaciones permitidas por llamada al sistema.

`EACCES`

: El proceso invocante no tiene los permisos necesarios para realizar las operaciones de semáforo especificadas ni posee la capacidad `CAP_IPC_OWNER` en el espacio de nombres de usuario que gobierna su espacio de nombres IPC.

`EAGAIN`

: Una operación no podía proseguir inmediatamente y, o bien se especificó `IPC_NOWAIT` en `sem_flg`, o bien expiró el límite de tiempo especificado en `timeout`.

`EFAULT`

: No se puede acceder a una dirección especificada en el argumento `sops` o en el argumento `timeout`.

`EFBIG`

: Para alguna operación, el valor de `sem_num` es menor que 0 o mayor o igual que el número de semáforos del conjunto.

`EIDRM`

: Se eliminó el conjunto de semáforos.

`EINTR`

: Mientras estaba bloqueado en esta llamada al sistema, el hilo capturó una señal; véase `signal(7)`.

`EINVAL`

: El conjunto de semáforos no existe, `semid` es menor que cero o `nsops` tiene un valor no positivo.

`ENOMEM`

: El campo `sem_flg` de alguna operación especificó `SEM_UNDO` y el sistema no tiene memoria suficiente para asignar la estructura de deshacer.

`ERANGE`

: Para alguna operación, `sem_op+semval` es mayor que `SEMVMX`, el valor máximo de `semval` dependiente de la implementación.

## Estándares

POSIX.1-2024.

## Historia

`semop()`

: SVr4, POSIX.1-2001.

`semtimedop()`

: SVr4, Linux 2.5.52 (incorporado retrospectivamente a Linux 2.4.22), glibc 2.3.3.

## Notas

Las estructuras `sem_undo` de un proceso no son heredadas por el proceso hijo creado mediante `fork(2)`, pero se conservan a través de una llamada al sistema `execve(2)`.

`semop()` nunca se reinicia automáticamente tras ser interrumpida por un manejador de señales, independientemente de cómo se haya configurado el indicador `SA_RESTART` al establecer dicho manejador.

Un valor de ajuste de semáforo (`semadj`) es un entero por proceso y por semáforo, igual a la suma con signo invertido de todas las operaciones realizadas sobre un semáforo que especificaron el indicador `SEM_UNDO`. Cada proceso tiene una lista de valores `semadj`: un valor por cada semáforo sobre el que ha operado utilizando `SEM_UNDO`. Cuando un proceso termina, cada uno de sus valores `semadj` particulares de cada semáforo se suma al semáforo correspondiente, deshaciendo así el efecto de las operaciones de ese proceso sobre el semáforo (pero véase FALLOS más abajo). Cuando se establece directamente el valor de un semáforo mediante la petición `SETVAL` o `SETALL` de `semctl(2)`, se borran los valores `semadj` correspondientes en todos los procesos. El indicador `CLONE_SYSVSEM` de `clone(2)` permite que más de un proceso comparta una lista `semadj`; véase `clone(2)` para más detalles.

Los valores `semval`, `sempid`, `semzcnt` y `semnct` de un semáforo se pueden recuperar mediante las llamadas adecuadas a `semctl(2)`. (El original escribe `semnct` en este párrafo; en la descripción y en la declaración anterior aparece `semncnt`).

### Límites de los semáforos

Los siguientes límites de los recursos de conjuntos de semáforos afectan a la llamada `semop()`:

`SEMOPM`

: Número máximo de operaciones permitidas en una llamada a `semop()`. Antes de Linux 3.19, el valor predeterminado de este límite era 32. Desde Linux 3.19, el valor predeterminado es 500. En Linux se puede leer y modificar este límite mediante el tercer campo de `/proc/sys/kernel/sem`. *Nota:* este límite no debería elevarse por encima de 1000, debido al riesgo de fallo de `semop()` por fragmentación de la memoria del núcleo al asignar memoria para copiar la matriz `sops`.

`SEMVMX`

: Valor máximo permitido para `semval`: depende de la implementación (32767).

La implementación no tiene límites intrínsecos para los parámetros del sistema correspondientes al valor máximo del ajuste al terminar (`SEMAEM`), al número máximo de estructuras de deshacer en todo el sistema (`SEMMNU`) y al número máximo de entradas de deshacer por proceso.

## Fallos

Cuando un proceso termina, su conjunto de estructuras `semadj` asociadas se utiliza para deshacer el efecto de todas las operaciones de semáforo que realizó con el indicador `SEM_UNDO`. Esto plantea una dificultad: si uno o más de esos ajustes de semáforo dieran lugar a un intento de disminuir el valor de un semáforo por debajo de cero, ¿qué debería hacer una implementación? Una posibilidad sería bloquear hasta que se pudiesen realizar todos los ajustes de semáforo. Sin embargo, esto no es deseable, ya que podría obligar a que la terminación de un proceso se bloquee durante períodos arbitrariamente largos. Otra posibilidad sería ignorar por completo esos ajustes de semáforo (de manera en cierto modo análoga al fallo cuando se especifica `IPC_NOWAIT` en una operación de semáforo). Linux adopta un tercer enfoque: disminuye el valor del semáforo tanto como sea posible (es decir, hasta cero) y permite que la terminación del proceso prosiga inmediatamente.

En Linux 2.6.x, con x <= 10, hay un fallo que, en determinadas circunstancias, impide que se despierte un hilo que espera a que el valor de un semáforo sea cero cuando dicho valor se hace efectivamente cero. Este fallo se corrigió en Linux 2.6.11.

## Ejemplos

El siguiente fragmento de código utiliza `semop()` para esperar a que el valor del semáforo 0 sea cero y después incrementar en uno el valor de dicho semáforo, de forma atómica.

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

Se puede encontrar otro ejemplo de uso de `semop()` en `shmop(2)`.

## Véase también

`clone(2)`, `semctl(2)`, `semget(2)`, `sigaction(2)`, `capabilities(7)`, `sem_overview(7)`, `sysvipc(7)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
