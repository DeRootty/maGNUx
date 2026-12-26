# membarrier(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/membarrier.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y discrepancias sobre el registro y `flags`](auditoria-semantica/cotejo-directo-066.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/membarrier.2`; SHA-256 `a4f208e3f7c33532c173ea3d120b67872c184548b9b7a655a2e77119e14ada70`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`membarrier` - emitir barreras de memoria en un conjunto de hilos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/membarrier.h> /* Definition of MEMBARRIER_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_membarrier, int cmd, unsigned int flags, int cpu_id);
```

glibc no proporciona una función que encapsule `membarrier()`, por lo que es necesario usar `syscall(2)`.

## Descripción

La llamada al sistema `membarrier()` permite reducir el coste de las instrucciones de barrera de memoria necesarias para ordenar los accesos a memoria en sistemas multinúcleo. La llamada en sí cuesta más que una barrera de memoria. Para aprovecharla hay que entender en qué circunstancias conviene sustituir las barreras, como se explica a continuación.

Cada barrera de memoria debe tener sus correspondientes barreras en los demás puntos de sincronización, salvo que el modelo de memoria de la arquitectura permita prescindir de ellas.

A veces, una de las dos rutas que contienen barreras correspondientes se ejecuta con mucha más frecuencia que la otra. Las denominaremos «ruta rápida» y «ruta lenta», respectivamente. Este caso se presta especialmente al uso de `membarrier()`. La idea es sustituir las barreras de memoria de la ruta rápida por simples barreras del compilador, como la siguiente.

```
asm volatile ("" : : : "memory")
```

En la ruta lenta se sustituyen las barreras de memoria por llamadas a `membarrier()`.

Así se reduce el coste de la ruta rápida y aumenta el de la lenta. El rendimiento global mejora siempre que la ruta lenta se ejecute con tan poca frecuencia que el coste adicional de las llamadas a `membarrier()` sea inferior al ahorro en la ruta rápida.

El argumento `cmd` admite los comandos siguientes.

`MEMBARRIER_CMD_QUERY` (desde Linux 4.3)

: Devuelve una máscara de bits que identifica los comandos admitidos. El propio `MEMBARRIER_CMD_QUERY` vale 0 y queda fuera de la máscara. Todos los núcleos que ofrecen `membarrier()` admiten esta consulta.

`MEMBARRIER_CMD_GLOBAL` (desde Linux 4.16)

: Abarca todos los hilos de todos los procesos del sistema. Garantiza que, entre la entrada en `membarrier()` y su retorno, cada hilo pasa por un estado en el que todos sus accesos a direcciones del espacio de usuario respetan el orden del programa.

`MEMBARRIER_CMD_GLOBAL_EXPEDITED` (desde Linux 4.16)

: Ejecuta una barrera de memoria en todos los hilos en ejecución de los procesos registrados previamente mediante `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`.

: Al retornar la llamada, el hilo que la efectuó tiene la garantía de que, durante la llamada, cada uno de esos hilos pasó por un estado en el que todos sus accesos a direcciones del espacio de usuario respetaban el orden del programa. Los hilos que no están en ejecución ya se encuentran de hecho en ese estado. La garantía solo cubre los hilos de los procesos registrados con `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`.

: El registro indica la intención de recibir barreras. Por tanto, un proceso puede emitir `MEMBARRIER_CMD_GLOBAL_EXPEDITED` aunque él mismo no se haya registrado con `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`.

: Los comandos acelerados terminan antes que los ordinarios y nunca se bloquean, aunque añaden sobrecarga.

`MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED` (desde Linux 4.16)

: Registra la intención del proceso de recibir barreras de memoria `MEMBARRIER_CMD_GLOBAL_EXPEDITED`.

`MEMBARRIER_CMD_PRIVATE_EXPEDITED` (desde Linux 4.14)

: Ejecuta una barrera de memoria en cada hilo en ejecución del proceso al que pertenece el hilo que llama.

: Al retornar la llamada, el hilo que la efectuó tiene la garantía de que, durante la llamada, todos los demás hilos en ejecución de su proceso pasaron por un estado en el que todos sus accesos a direcciones del espacio de usuario respetaban el orden del programa. Los hilos que no están en ejecución ya se encuentran de hecho en ese estado. La garantía se limita a los hilos del mismo proceso.

: Los comandos acelerados terminan antes que los ordinarios y nunca se bloquean, aunque añaden sobrecarga.

: El proceso debe registrar de antemano su intención de usar este comando privado acelerado.

`MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED` (desde Linux 4.14)

: Registra la intención del proceso de usar `MEMBARRIER_CMD_PRIVATE_EXPEDITED`.

`MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE` (desde Linux 4.16)

: Además de las garantías de ordenación de memoria de `MEMBARRIER_CMD_PRIVATE_EXPEDITED`, al retornar la llamada se garantiza al hilo que la efectuó que todos los demás hilos en ejecución de su proceso han ejecutado una instrucción que serializa la ejecución en el núcleo del procesador. La garantía se limita a los hilos del mismo proceso.

: Los comandos acelerados terminan antes que los ordinarios y nunca se bloquean, aunque añaden sobrecarga.

: El proceso debe registrar de antemano su intención de usar esta variante de sincronización del núcleo del procesador.

`MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_SYNC_CORE` (desde Linux 4.16)

: Registra la intención del proceso de usar `MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE`.

`MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ` (desde Linux 5.10)

: Si `flags` vale 0, al retornar la llamada se garantiza al hilo que la efectuó que se han reiniciado las secciones críticas rseq que estuvieran ejecutando los demás hilos en ejecución de su proceso. Si `flags` vale `MEMBARRIER_CMD_FLAG_CPU`, la operación se limita a la CPU indicada por `cpu_id`. La garantía solo cubre los hilos del mismo proceso.

: La barrera `RSEQ` solo está disponible en la variante privada acelerada.

: El proceso debe registrar de antemano su intención de utilizar este comando.

`MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_RSEQ` (desde Linux 5.10)

: Registra la intención del proceso de usar `MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ`.

`MEMBARRIER_CMD_SHARED` (desde Linux 4.3)

: Es un alias de `MEMBARRIER_CMD_GLOBAL` que se conserva por compatibilidad con versiones anteriores de las cabeceras.

El argumento `flags` debe valer 0, salvo para `MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ`, que admite tanto 0 como `MEMBARRIER_CMD_FLAG_CPU`.

Se ignora `cpu_id` salvo cuando `flags` vale `MEMBARRIER_CMD_FLAG_CPU`. En ese caso, `cpu_id` debe identificar la CPU a la que se dirige el comando.

Se garantiza que todos los accesos a memoria que cada hilo afectado efectúa en el orden del programa quedan ordenados con respecto a `membarrier()`.

En la tabla, `barrier()` representa una barrera del compilador que obliga a respetar el orden del programa en los accesos a memoria a ambos lados de la barrera. `smp_mb()` representa una barrera de memoria explícita que impone una ordenación completa entre ambos lados. Para cada pareja de operaciones, O indica que se garantiza la ordenación y X que no se garantiza.

| Operación | `barrier()` | `smp_mb()` | `membarrier()` |
| --- | --- | --- | --- |
| `barrier()` | X | X | O |
| `smp_mb()` | X | O | O |
| `membarrier()` | O | O | O |

## Valor de retorno

En caso de éxito, `MEMBARRIER_CMD_QUERY` devuelve una máscara de bits de los comandos admitidos. Las operaciones `MEMBARRIER_CMD_GLOBAL`, `MEMBARRIER_CMD_GLOBAL_EXPEDITED`, `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`, `MEMBARRIER_CMD_PRIVATE_EXPEDITED`, `MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED`, `MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE` y `MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_SYNC_CORE` devuelven cero. En caso de error, la llamada devuelve -1 y establece `errno` para indicar la causa.

Según el original, para un comando dado con `flags` igual a 0 se garantiza que la llamada devolverá siempre el mismo valor hasta el siguiente reinicio del sistema. Las llamadas posteriores con los mismos argumentos darán el mismo resultado. De ahí que el original considere necesario gestionar los errores solo en la primera llamada a `membarrier()` con `flags` igual a 0.

> **Nota de cotejo.** El registro previo puede cambiar el resultado con los mismos argumentos. Véanse las [pruebas del lote 066](auditoria-semantica/cotejo-directo-066.md).

## Errores

`EINVAL`

: `cmd` no es válido, `flags` es distinto de cero, `MEMBARRIER_CMD_GLOBAL` está deshabilitado porque se ha configurado el parámetro de CPU `nohz_full`, o la arquitectura no implementa `MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE` y `MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_SYNC_CORE`.

> **Nota de cotejo.** La descripción de `MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ` admite expresamente `MEMBARRIER_CMD_FLAG_CPU`. La enumeración de causas de `EINVAL` del original omite esta excepción.

`ENOSYS`

: Este núcleo no implementa la llamada al sistema `membarrier()`.

`EPERM`

: El proceso actual utilizó un comando privado acelerado sin haberse registrado antes.

## Estándares

Linux.

## Historia

Linux 4.3.

Antes de Linux 5.10 se utilizaba el siguiente prototipo.

```
int membarrier(int cmd, int flags);
```

## Notas

Las arquitecturas con modelos de memoria de ordenación débil incluyen instrucciones de barrera de memoria. Una barrera ordena los accesos a memoria anteriores y posteriores a ella con respecto a las barreras correspondientes de otros núcleos del procesador. Por ejemplo, una barrera de lectura puede ordenar las lecturas anteriores y posteriores a ella con respecto a las escrituras ordenadas mediante barreras de escritura.

El orden del programa es el orden en que aparecen las instrucciones en el código ensamblador del programa.

Entre las aplicaciones de `membarrier()` se encuentran las implementaciones de bibliotecas Read-Copy-Update y los recolectores de basura.

## Ejemplos

Supongamos una aplicación multihilo que ejecuta `fast_path()` con mucha frecuencia y `slow_path()` en contadas ocasiones. El siguiente código para x86 se puede transformar mediante `membarrier()`.

```
#include <stdlib.h>
static volatile int a, b;
static void
fast_path(int *read_b)
{

    a = 1;

    asm volatile ("mfence" : : : "memory");

    *read_b = b;
}
static void
slow_path(int *read_a)
{

    b = 1;

    asm volatile ("mfence" : : : "memory");

    *read_a = a;
}
int
main(void)
{

    int read_a, read_b;

    /*

     * Real applications would call fast_path() and slow_path()

     * from different threads.  Call those from main() to keep

     * this example short.

     */

    slow_path(&read_a);

    fast_path(&read_b);

    /*

     * read_b == 0 implies read_a == 1 and

     * read_a == 0 implies read_b == 1.

     */

    if (read_b == 0 && read_a == 0)

        abort();

    exit(EXIT_SUCCESS);
}
```

Tras aplicar la transformación, el código queda así.

```
#define _GNU_SOURCE
#include <stdlib.h>
#include <stdio.h>
#include <unistd.h>
#include <sys/syscall.h>
#include <linux/membarrier.h>
static volatile int a, b;
static int
membarrier(int cmd, unsigned int flags, int cpu_id)
{

    return syscall(__NR_membarrier, cmd, flags, cpu_id);
}
static int
init_membarrier(void)
{

    int ret;

    /* Check that membarrier() is supported.  */

    ret = membarrier(MEMBARRIER_CMD_QUERY, 0, 0);

    if (ret < 0) {

        perror("membarrier");

        return -1;

    }

    if (!(ret & MEMBARRIER_CMD_GLOBAL)) {

        fprintf(stderr,

            "membarrier does not support MEMBARRIER_CMD_GLOBAL\n");

        return -1;

    }

    return 0;
}
static void
fast_path(int *read_b)
{

    a = 1;

    asm volatile ("" : : : "memory");

    *read_b = b;
}
static void
slow_path(int *read_a)
{

    b = 1;

    membarrier(MEMBARRIER_CMD_GLOBAL, 0, 0);

    *read_a = a;
}
int
main(int argc, char *argv[])
{

    int read_a, read_b;

    if (init_membarrier())

        exit(EXIT_FAILURE);

    /*

     * Real applications would call fast_path() and slow_path()

     * from different threads.  Call those from main() to keep

     * this example short.

     */

    slow_path(&read_a);

    fast_path(&read_b);

    /*

     * read_b == 0 implies read_a == 1 and

     * read_a == 0 implies read_b == 1.

     */

    if (read_b == 0 && read_a == 0)

        abort();

    exit(EXIT_SUCCESS);
}
```

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
