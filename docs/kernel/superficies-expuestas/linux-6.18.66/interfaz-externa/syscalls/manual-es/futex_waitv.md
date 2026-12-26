# futex_waitv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/futex_waitv.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-056.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [MIT](licencias/MIT.txt)

Fuente exacta: `man/man2/futex_waitv.2`; SHA-256 `9e09adfbc1848842d28625e15845315c8cdd37837efae69eddc56acdd4356d2a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`futex_waitv` - esperar una operación `FUTEX_WAKE` en un vector de futex

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/futex.h>  /* Definition of FUTEX* constants */
#include <sys/syscall.h>  /* Definition of SYS_* constants */
#include <unistd.h>
#include <time.h>
```

```
long syscall(unsigned int n;
             SYS_futex_waitv, struct futex_waitv waiters[n],
             unsigned int n, unsigned int flags,
             const struct timespec *_Nullable timeout, clockid_t clockid);
```

```
#include <linux/futex.h>
```

```
struct futex_waitv {
	u64  val;         /* Expected value at uaddr */
	u64  uaddr;       /* User address to wait on */
	u32  flags;       /* Flags for this waiter */
	u32  __reserved;  /* Align to u64 */
};
```

## Descripción

`futex_waitv()` implementa la operación `FUTEX_WAIT_MULTIPLE`. Equivale a realizar de forma síncrona, atómica y en paralelo una espera de tipo `FUTEX_WAIT(2const)` o `FUTEX_WAIT_PRIVATE` sobre un máximo de `FUTEX_WAITV_MAX` palabras futex. Véase `futex(7)` para una introducción a los futex, `futex(2)` para la interfaz general y `FUTEX_WAIT(2const)` para los detalles de la espera.

Para cada entrada `i` del vector `waiters`, la llamada comprueba que la palabra futex situada en la dirección indicada por `waiters[i].uaddr` aún contiene el valor esperado `waiters[i].val`. Si todos los valores coinciden, el hilo se bloquea hasta que una operación `FUTEX_WAKE(2const)` lo despierte en cualquiera de esas palabras. La llamada devuelve el índice de una de las entradas cuya palabra provocó el despertar.

Cuando el hilo se bloquea, queda a la espera en todas las palabras futex del vector. Si al comprobar los valores hay al menos uno que no coincide con su correspondiente `waiters[i].val`, la llamada falla de inmediato con `EAGAIN`.

Si `timeout` es `NULL`, la espera no tiene límite de tiempo. En caso contrario, `*timeout` especifica un instante límite absoluto según el reloj indicado por `clockid`. El intervalo se redondea hacia arriba a la resolución del reloj del sistema, de modo que el plazo nunca vence antes del instante especificado.

Se admiten los relojes `CLOCK_MONOTONIC` y `CLOCK_REALTIME`.

Cada estructura `struct futex_waitv` identifica una palabra que se va a vigilar. Sus campos son análogos a los argumentos de `FUTEX_WAIT(2const)`. El campo `.__reserved` debe valer `0`. El campo `.flags` de cada entrada debe incluir exactamente un indicador de tamaño, que puede combinarse con otros indicadores mediante una operación OR bit a bit. El argumento global `flags` de la llamada debe valer `0`.

`FUTEX2_SIZE_U32`

: El valor esperado `.val` y las palabras en la dirección indicada por `.uaddr` se interpretan como enteros sin signo de 32 bits.

`FUTEX2_SIZE_U8`

`FUTEX2_SIZE_U16`

`FUTEX2_SIZE_U64`

: Estos indicadores están definidos, pero la operación no admite esos tamaños y devuelve el error `EINVAL`.

`FUTEX2_NUMA`

: A la palabra futex le sigue otra palabra del mismo tamaño. La dirección de `.uaddr` corresponde a un vector `uintN_t[2]` en lugar de a un único `uintN_t`. El segundo elemento, que el manual denota por `.uaddr[1]`, es la palabra NUMA. Puede contener `FUTEX_NO_NODE` (todos los bits a uno) o el número de un nodo NUMA.

: Si la palabra NUMA contiene `FUTEX_NO_NODE`, el núcleo escribe en ella el número del nodo del procesador que ejecuta la llamada. Salvo en caso de `EINVAL` o `EFAULT`, esta regla se aplica a todas las entradas cuyo campo `.flags` incluye `FUTEX2_NUMA`.

: El núcleo sitúa cada futex en el nodo indicado por su palabra NUMA. Si se omite este indicador, el núcleo elige un nodo al azar.

`FUTEX2_PRIVATE`

: Por defecto, el futex es compartido, como en `FUTEX_WAIT(2const)`, y varios procesos pueden acceder a él. Con este indicador se espera sobre una palabra futex privada, como en `FUTEX_WAIT_PRIVATE`. Todos los que la utilizan deben compartir el mismo mapa de memoria virtual, lo que normalmente significa que pertenecen al mismo proceso. Los futex privados son más rápidos que los compartidos.

Para asignar una dirección a `.uaddr`, el programa debe convertir el puntero al tipo `uintptr_t`.

## Valor de retorno

En caso de éxito, la llamada devuelve el índice de una entrada cualquiera de `waiters` correspondiente a un futex que haya provocado un despertar. El índice devuelto no permite deducir qué ha ocurrido con las demás entradas.

En caso de error, devuelve `-1` y establece `errno` para indicar la causa.

## Errores

`EFAULT`

: `waiters` apunta fuera del espacio de direcciones accesible.

`EFAULT`

: `timeout` es distinto de `NULL` y apunta fuera del espacio de direcciones accesible.

`EFAULT`

: Algún campo `waiters[i].uaddr` indica una dirección fuera del espacio de direcciones accesible.

`EINVAL`

: Algún campo `waiters[i].uaddr` indica una dirección que no cumple la alineación exigida por el tamaño `FUTEX2_SIZE_*` especificado.

`EINVAL`

: El argumento global `flags` es distinto de `0`.

`EINVAL`

: El número de entradas `n` está fuera del intervalo cerrado `[1, FUTEX_WAITV_MAX]`.

`EINVAL`

: `timeout` es distinto de `NULL` y `clockid` no identifica un reloj válido.

`EINVAL`

: El valor de `*timeout` no está normalizado. El instante es anterior al origen del reloj o `tv_nsec` está fuera del intervalo cerrado `[0, 999'999'999]`.

`EINVAL`

: Algún campo `waiters[i].flags` contiene un indicador desconocido.

`EINVAL`

: Algún campo `waiters[i].flags` no contiene exactamente un indicador de tamaño o especifica un tamaño no admitido.

`EINVAL`

: Algún campo `waiters[i].__reserved` es distinto de `0`.

`EINVAL`

: El valor esperado de alguna entrada, `waiters[i].val`, tiene bits a uno fuera del ancho permitido por el indicador de tamaño.

`EINVAL`

: Se ha indicado `FUTEX2_NUMA` en `waiters[i].flags` y la palabra NUMA, del mismo tamaño que la palabra futex, no puede representar el índice máximo posible de un dominio NUMA. El original pone como ejemplo `FUTEX2_SIZE_U8` con al menos 255 dominios NUMA posibles.

`EINVAL`

: Se ha indicado `FUTEX2_NUMA` en `waiters[i].flags` y el valor de la palabra NUMA supera el número máximo posible de nodo NUMA y es distinto de `FUTEX_NO_NODE`.

`ETIMEDOUT`

: El plazo venció antes de que se produjera un despertar en cualquiera de los futex.

`EAGAIN` o `EWOULDBLOCK`

: En el momento de la llamada, el valor de alguna palabra `.uaddr[0]` no coincidía con el valor esperado `.val`.

`EINTR`

: Una señal interrumpió la operación. Véase `signal(7)`.

> **Nota de la revisión.** En una de las entradas de `EINVAL`, el original llama `waiters[].value` al campo del valor esperado. Aquí se usa `val`, tal como figura en la declaración de `struct futex_waitv` y en el ejemplo.

## Estándares

Linux.

## Historia

Linux 5.16.

## Ejemplos

El programa siguiente ejecuta una operación de tiempo lineal en 10 hilos, muestra los resultados en tiempo real y espera como máximo un segundo por cada resultado nuevo. Los tres primeros hilos trabajan con los mismos datos y tardan lo mismo en completar la operación. El signo `!` identifica el futex que despertó al hilo en cada llamada a `futex_waitv()`.

```
$ ./futex_waitv
153	153	153	237	100	245	177	127	215	61
									122!
				200!
							254!
306	306!
		306!
						354!
								430!
			474!
					490!
futex_waitv: my_futex_waitv: Connection timed out
```

```
#include <err.h>
#include <errno.h>
#include <linux/futex.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdcountof.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/syscall.h>
#include <time.h>
#include <unistd.h>
static inline long
my_futex_wake_private(_Atomic uint32_t *uaddr, uint32_t val)
{
	return syscall(SYS_futex, uaddr, FUTEX_WAKE_PRIVATE, val);
}
static inline long
my_futex_waitv(unsigned int n;

               struct futex_waitv waiters[n], unsigned int n,

               unsigned int flags, const struct timespec *timeout,

               clockid_t clockid)
{
	return syscall(SYS_futex_waitv, waiters, n, flags, timeout, clockid);
}
void *
worker(void *arg)
{
	_Atomic uint32_t  *futex = arg;
	usleep(*futex * 10000);
	*futex *= 2;
	my_futex_wake_private(futex, 1);
	return NULL;
}
int
main(void)
{
	_Atomic uint32_t    futexes[10];
	uint8_t             init[countof(futexes)];
	struct futex_waitv  waiters[countof(futexes)] = {};
	if (getentropy(init, sizeof(init)))
		err(EXIT_FAILURE, "getentropy");
	init[0] = init[1] = init[2];
	for (int i = 0; i < countof(futexes); ++i) {
		printf("%w8u\t", init[i]);
		atomic_init(&futexes[i], init[i]);
		pthread_create(&(pthread_t){}, NULL, worker, &futexes[i]);
	}
	putchar('\n');
	for (int i = 0; i < countof(futexes); ++i) {
		waiters[i].val   = futexes[i];
		waiters[i].uaddr = (uintptr_t) &futexes[i];
		waiters[i].flags = FUTEX2_SIZE_U32 | FUTEX2_PRIVATE;
	}
	for (;;) {
		int              woke;
		struct timespec  timeout;
		clock_gettime(CLOCK_MONOTONIC, &timeout);
		timeout.tv_sec += 1;
		woke = my_futex_waitv(waiters, countof(futexes), 0, &timeout, CLOCK_MONOTONIC);
		if (woke == -1 && (errno != EAGAIN && errno != EWOULDBLOCK))
			err(EXIT_FAILURE, "my_futex_waitv");
		for (int i = 0; i < countof(futexes); ++i) {
			if (futexes[i] != waiters[i].val)
				printf("%w32u%s", futexes[i], i == woke ? "!" : "");
			putchar('\t');
		}
		putchar('\n');
		for (int i = 0; i < countof(futexes); ++i)
			waiters[i].val = futexes[i];
	}
}
```

## Véase también

`futex(2)`, `FUTEX_WAIT(2const)`, `FUTEX_WAKE(2const)`, `futex(7)`

Archivo del árbol de fuentes del núcleo `Documentation/userspace-api/futex2.rst`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
