# futex_waitv(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/futex_waitv.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright, the authors of the Linux man-pages project. Licencia original: [MIT](licencias/MIT.txt)

Fuente exacta: `man/man2/futex_waitv.2`; SHA-256 `9e09adfbc1848842d28625e15845315c8cdd37837efae69eddc56acdd4356d2a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

futex_waitv - esperar a `FUTEX_WAKE` operación en un vector de futexes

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

Implementa la operación `FUTEX_WAIT_MULTIPLE`, análoga a una atómica sincrónica paralela `FUTEX_WAIT(2const)` o `FUTEX_WAIT_PRIVATE` en hasta `FUTEX_WAITV_MAX` futex palabras. Para una descripción general de futexes, vea `futex(7)`; para una descripción de la interfaz general, véase `futex(2)`; para minutiae general de futex esperando, vea la página anterior.

Esta operación prueba que los valores de futex palabras `waiters`[].`uaddr[0]` todavía contienen los valores esperados respectivos `waiters`[].`val`, y si es así, duerme esperando una operación `FUTEX_WAKE(2const)` en cualquiera de las palabras futex, y devuelve el índice de `a` camarero cuyo futex fue despertado.

Si el hilo comienza a dormir, se considera un camarero en todas las palabras dadas futex. Si alguno de los valores futex no coinciden con sus respectivos `waiters`[].`val`, la llamada falla inmediatamente con el error `EAGAIN`.

Si `timeout` es `NULL`, la llamada bloquea indefinidamente. De lo contrario, ``timeout especifica un plazo medido contra reloj de reloj de reloj de reloj de reloj de reloj*. Este intervalo se completará hasta la granularidad del reloj del sistema, y está garantizado que no expirará temprano.

Se admiten los siguientes relojes:

`CLOCK_MONOTONIC`

`CLOCK_REALTIME`

Las palabras de Futex para monitorear son dadas por `struct futex_waitv`, cuyos campos son análogos a los parámetros `FUTEX_WAIT(2const)`, excepto `.__reserved` debe ser 0 y `.flags` debe contener exactamente un indicador de tamaño, ORed con algunas otras indicadores.

`FUTEX2_SIZE_U32`

: `.val` y `.uaddr[]` son 32-bit enteros no asignados.

`FUTEX2_SIZE_U8`

`FUTEX2_SIZE_U16`

`FUTEX2_SIZE_U64`

: Estas se definen, pero no se admiten (`EINVAL`).

`FUTEX2_NUMA`

: El futex palabra es seguido por otra palabra del mismo tamaño (`.uaddr` puntos `uint`N`_t[2]` más que `uint`N`_t`. La palabra es dada por `.uaddr[1]`), que puede ser `FUTEX_NO_NODE` (todos los bits) o un `NUMA` Nodo número.

: Si la palabra `NUMA` es `FUTEX_NO_NODE`, el número de nodo del procesador en el que ejecuta la síscall está escrito a ella. (Excepto que en una condición `EINVAL` o `EFAULT`, esto sucede a todos los camareros cuyo `.flags` tienen `FUTEX2_NUMA` set.)

: Los futexes se colocan en el nodo `NUMA` dado por la palabra `NUMA`. Los futexes sin esta indicador se colocan en un nodo aleatorio.

`FUTEX2_PRIVATE`

: Por defecto, futex es compartido (como `FUTEX_WAIT(2const)`), y puede ser accedido por múltiples procesos; esta indicador espera en una palabra privada futex, donde todos los usuarios deben utilizar el mismo mapa de memoria virtual (como `FUTEX_WAIT_PRIVATE`; esto significa que son parte del mismo proceso). Privado futexes son más rápidos que los compartidos.

Los programas deben asignar a `.uaddr` lanzando un puntero a `uintptr_t`.

## Valor de retorno

Devuelve un índice a una entrada arbitraria en `waiters` correspondiente a algunos despertador-up futex. Esto no implica información sobre otros camareros.

En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `waiters` puntos fuera del espacio de dirección accesible.

`EFAULT`

: `timeout` no es `NULL` y puntos fuera del espacio de dirección accesible.

`EFAULT`

: Cualquier `waiters`[].`uaddr` puntos de campo fuera del espacio de dirección accesible.

`EINVAL`

: Cualquier campo `waiters`[].`uaddr` no apunta a un objeto válido, es decir, la dirección no se alinea adecuadamente para el especificado `FUTEX2_SIZE_`*****.**

`EINVAL`

: `flags` no era 0.

`EINVAL`

: `n` no estaba en el rango [`1`, `FUTEX_WAITV_MAX`].

`EINVAL`

: `timeout` no era `NULL` y `clockid` no era un reloj válido.

`EINVAL`

: ``timeout es denormal (antes de la epoca o `tv_nsec`* no en el rango [`0`, `999'999'999`]).

`EINVAL`

: Cualquier campo `waiters`[].`flags` contiene un indicador desconocida.

`EINVAL`

: Cualquier campo `waiters`[].`flags` no contiene exactamente un indicador de tamaño, o contiene una no soportada.

`EINVAL`

: Cualquier campo `waiters`[].`__reserved` no es 0.

`EINVAL`

: Cualquier campo `waiters`[].`value` tiene más bits que permitidos que los indicadores de tamaño.

`EINVAL`

: `FUTEX2_NUMA` fue establecido en `waiters`[].`flags`, y la palabra `NUMA` (que es el mismo tamaño que la palabra futex) es demasiado pequeña para contener el índice más alto posible de un dominio `NUMA` (por ejemplo, `FUTEX2_SIZE_U8` y hay al menos 255 posible `NUMA` dominios).

`EINVAL`

: `FUTEX2_NUMA` fue establecido en `waiters`[].`flags`, y la palabra `NUMA` es mayor que el máximo posible `NUMA` nodo y no `FUTEX_NO_NODE`.

`ETIMEDOUT`

: El tiempo transcurrido antes de que se despertara cualquier futex.

`EAGAIN` o `EWOULDBLOCK`

: El valor en `.uaddr[0]` no era igual al valor esperado `.val` en el momento de la llamada.

`EINTR`

: La operación fue interrumpida por una señal (ver `signal(7)`).

## Estándares

Linux.

## Historia

Linux 5.16.

## Ejemplos

El programa a continuación ejecuta una operación lineal en los hilos 10, mostrando los resultados en tiempo real, esperando a la mayoría 1 segundo por cada nuevo resultado. Los primeros 3 hilos operan en los mismos datos (completo en el mismo tiempo). `!` indica el futex que despertó cada `futex_waitv()`.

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

Archivo fuente de kernel `Documentation/userspace-api/futex2.rst`
