# membarrier(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/membarrier.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`Note`: glibc no proporciona envoltura para `membarrier()`, necesitando el uso de `syscall(2)`.

## Descripción

La llamada al sistema `membarrier()` ayuda a reducir las instrucciones de la barrera de memoria requeridas para ordenar accesos de memoria en sistemas multi-core. Sin embargo, esta llamada al sistema es más pesada que una barrera de memoria, por lo que utilizarlo eficazmente no es tan simple como reemplazar las barreras de memoria con esta llamada al sistema, pero requiere comprensión de los detalles a continuación.

Es necesario hacer uso de barreras de memoria teniendo en cuenta que una barrera de memoria siempre necesita ser igualada con sus contrapartes de la barrera de memoria, o que el modelo de memoria de la arquitectura no requiere las barreras que coinciden.

Hay casos en los que un lado de las barreras de juego (que nos referiremos como "lado rápido") se ejecuta mucho más a menudo que el otro (que nos referiremos como "lado lento"). Este es un objetivo principal para el uso de `membarrier()`. La idea clave es reemplazar, para estas barreras de coincidencia, las barreras de memoria de lado rápido por simples barreras de compilador, por ejemplo:

```
asm volatile ("" : : : "memory")
```

y reemplazar las barreras de memoria de la cara lenta por llamadas a `membarrier()`.

Esto añadirá sobrecarga al lado lento, y eliminará la sobrecarga del lado rápido, lo que dará lugar a un aumento general de rendimiento mientras el lado lento sea poco frecuente que la sobrecarga de las llamadas `membarrier()` no supere el rendimiento en el lado rápido.

El argumento `cmd` es uno de los siguientes:

`MEMBARRIER_CMD_QUERY` (desde Linux 4.3)

: Consultar el conjunto de comandos soportados. El valor de retorno de la llamada es una máscara de comandos soportados. `MEMBARRIER_CMD_QUERY`, que tiene el valor 0, no está incluido en esta máscara de bits. Este comando siempre es compatible (en los kernels donde se proporciona `membarrier()`).

`MEMBARRIER_CMD_GLOBAL` (desde Linux 4.16)

: Asegúrese de que todos los hilos de todos los procesos en el sistema pasan a través de un estado donde todos los accesos de memoria a direcciones de usuario-espacio coinciden con el orden del programa entre entrada y regreso de la llamada `membarrier()` sistema. Todos los hilos en el sistema son dirigidos por este comando.

`MEMBARRIER_CMD_GLOBAL_EXPEDITED` (desde Linux 4.16)

: Ejecute una barrera de memoria en todos los hilos de funcionamiento de todos los procesos que previamente se registraron con `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`.

: Al regresar de la llamada al sistema, el hilo invocante tiene una garantía de que todos los hilos de funcionamiento han pasado a través de un estado donde todos los accesos de memoria a direcciones de usuario-espacio coinciden con el orden del programa entre entrada y regreso de la llamada al sistema (los hilos no corrientes son de facto en tal estado). Esta garantía se proporciona sólo para los hilos de procesos que anteriormente se registraron con `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`.

: Dado que el registro es sobre la intención de recibir las barreras, es válido invocar `MEMBARRIER_CMD_GLOBAL_EXPEDITED` de un proceso que no ha empleado `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`.

: Los comandos "expedidos" completan más rápido que los no-expedidos; nunca bloquean, pero tienen la desventaja de causar sobrecarga adicional.

`MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED` (desde Linux 4.16)

: Registrar la intención del proceso de recibir `MEMBARRIER_CMD_GLOBAL_EXPEDITED` barreras de memoria.

`MEMBARRIER_CMD_PRIVATE_EXPEDITED` (desde Linux 4.14)

: Ejecute una barrera de memoria en cada hilo de funcionamiento perteneciente al mismo proceso que el hilo invocante.

: Al regresar de la llamada al sistema, el hilo invocante tiene una garantía de que todos sus hermanos de hilos de funcionamiento han pasado por un estado donde todos los accesos de memoria a direcciones de usuario-espacio coinciden con el orden del programa entre entrada y regreso de la llamada al sistema (los hilos no corrientes son de facto en tal estado). Esta garantía se proporciona sólo para los hilos en el mismo proceso que el hilo invocante.

: Los comandos "expedidos" completan más rápido que los no-expedidos; nunca bloquean, pero tienen la desventaja de causar sobrecarga adicional.

: Un proceso debe registrar su intención de utilizar el comando privado acelerado antes de utilizarlo.

`MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED` (desde Linux 4.14)

: Registrar la intención del proceso de usar `MEMBARRIER_CMD_PRIVATE_EXPEDITED`.

`MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE` (desde Linux 4.16)

: Además de proporcionar las garantías de pedido de memoria descritas en `MEMBARRIER_CMD_PRIVATE_EXPEDITED`, a su regreso del sistema, el llamado hilo tiene una garantía de que todos sus hermanos de hilos de ejecución han ejecutado una instrucción de serialización de núcleo. Esta garantía se proporciona sólo para los hilos en el mismo proceso que el hilo invocante.

: Los comandos "expedidos" completan más rápido que los no-expedidos, nunca bloquean, pero tienen la desventaja de causar sobrecarga adicional.

: Un proceso debe registrar su intención de utilizar el comando central de sincronización acelerada privada antes de utilizarlo.

`MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_SYNC_CORE` (desde Linux 4.16)

: Registrar la intención del proceso de usar `MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE`.

`MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ` (desde Linux 5.10)

: Asegurar el hilo invocante, a su regreso de la llamada al sistema, que todos sus hermanos de hilo conductor tienen algunas secciones críticas rseq actualmente en funcionamiento si `flags` parámetro es 0; si `flags` parámetro es `MEMBARRIER_CMD_FLAG_CPU`, entonces esta operación se realiza sólo en `CPU` indicado por `cpu_id`. Esta garantía se proporciona sólo para los hilos en el mismo proceso que el hilo invocante.

: `RSEQ` membarrier sólo está disponible en el formulario "privado acelerado".

: Un proceso debe registrar su intención de utilizar el comando rseq acelerado privado antes de utilizarlo.

`MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_RSEQ` (desde Linux 5.10)

: Registrar la intención del proceso de usar `MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ`.

`MEMBARRIER_CMD_SHARED` (desde Linux 4.3)

: Este es un alias para `MEMBARRIER_CMD_GLOBAL` que existe para la compatibilidad con el encabezado hacia atrás.

El argumento `flags` debe ser especificado como 0 a menos que el comando sea `MEMBARRIER_CMD_PRIVATE_EXPEDITED_RSEQ`, en cuyo caso `flags` puede ser 0 o `MEMBARRIER_CMD_FLAG_CPU`.

El argumento `cpu_id` es ignorado a menos que `flags` sea `MEMBARRIER_CMD_FLAG_CPU`, en cuyo caso debe especificar el `CPU` apuntado por este comando membarrier.

Todos los accesos de memoria realizados en orden de programa de cada hilo objetivo están garantizados para ser ordenados con respecto a `membarrier()`.

Si utilizamos el semántico `barrier()` para representar una barrera compiladora que obliga a los accesos de memoria a realizar en el orden del programa a través de la barrera, y `smp_mb()` para representar barreras de memoria explícitas para ordenar la memoria completa a través de la barrera, tenemos la siguiente tabla de pedidos para cada par de `barrier()`, `membarrier()`, y `smp_mb()`. El pedido de pares se detalla (O: ordenado, X: no ordenado):

|  |  |  |  |
| --- | --- | --- | --- |
|  | `barrier()` | `smp_mb`() | `membarrier()` |
| `barrier()` | X | X | O |
| `smp_mb`() | X | O | O |
| `membarrier()` | O | O | O |

## Valor de retorno

En caso de éxito, la operación `MEMBARRIER_CMD_QUERY` devuelve una máscara de comandos soportados, y las operaciones `MEMBARRIER_CMD_GLOBAL`, `MEMBARRIER_CMD_GLOBAL_EXPEDITED`, `MEMBARRIER_CMD_REGISTER_GLOBAL_EXPEDITED`, `MEMBARRIER_CMD_PRIVATE_EXPEDITED`, `MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED`, `MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE`, y `MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_SYNC_CORE` devuelven cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

Para un comando dado, con `flags` set a 0, esta llamada al sistema está garantizada a devolver siempre el mismo valor hasta reiniciar. Otras llamadas con los mismos argumentos llevarán al mismo resultado. Por lo tanto, con `flags` set a 0, el manejo de errores se requiere sólo para la primera llamada a `membarrier()`.

## Errores

`EINVAL`

: `cmd` es inválido, o `flags` no es cero, o el comando `MEMBARRIER_CMD_GLOBAL` está deshabilitado porque se ha establecido el parámetro `nohz_full` `CPU`, o los comandos `MEMBARRIER_CMD_PRIVATE_EXPEDITED_SYNC_CORE` y `MEMBARRIER_CMD_REGISTER_PRIVATE_EXPEDITED_SYNC_CORE` no son implementados por la arquitectura.

`ENOSYS`

: La llamada al sistema `membarrier()` no es implementada por este núcleo.

`EPERM`

: El proceso actual no se registró antes de utilizar comandos acelerados privados.

## Estándares

Linux.

## Historia

Linux 4.3.

Antes de Linux 5.10, el prototipo era:

```
int membarrier(int cmd, int flags);
```

## Notas

Una instrucción de barrera de memoria es parte de la instrucción de arquitecturas con modelos de memoria de orden débil. Ordena accesos de memoria antes de la barrera y después de la barrera con respecto a las barreras de juego en otros núcleos. Por ejemplo, una cerca de carga puede ordenar cargas antes y después de esa cerca con respecto a las tiendas ordenadas por las cercas de la tienda.

Orden del programa es el orden en el que se ordenan instrucciones en el código de montaje del programa.

Ejemplos en los que `membarrier()` puede ser útil incluyen implementaciones de bibliotecas de lectura-Copy-Update y recolectores de basura.

## Ejemplos

Asumiendo una aplicación multiteleada donde "`fast_path`()" se ejecuta con mucha frecuencia, y donde "`slow_path`()" se ejecuta de forma infrecuente, el siguiente código (x86) se puede transformar utilizando `membarrier()`:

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

El código anterior se transforma en utilizar `membarrier()` se convierte en:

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
