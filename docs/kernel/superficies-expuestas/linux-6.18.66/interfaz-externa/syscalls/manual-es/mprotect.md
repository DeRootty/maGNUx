# mprotect(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mprotect.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-042.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1995, Michael Shields <shields@tembel.org>; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/mprotect.2`; SHA-256 `1f3d731407e64134cec717734201484952b190405a975a6c660a7820218efb00`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`mprotect, pkey_mprotect` - establecer protección en una región de memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
int mprotect(size_t size;
             void addr[size], size_t size, int prot);
```

```
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include <sys/mman.h>
```

```
int pkey_mprotect(size_t size;
             void addr[size], size_t size, int prot, int pkey);
```

## Descripción

`mprotect()` cambia las protecciones de acceso de todas las páginas de memoria del proceso invocante que contengan alguna parte del intervalo cerrado `[addr, addr + size - 1]`. La dirección `addr` debe coincidir con el comienzo de una página.

Si el proceso intenta acceder a la memoria de una forma que infringe esas protecciones, el núcleo le envía la señal `SIGSEGV`.

El argumento `prot` puede ser `PROT_NONE` o el resultado de combinar mediante una operación OR bit a bit los demás indicadores de acceso de la lista siguiente.

`PROT_NONE`

: No se permite ningún acceso a la memoria.

`PROT_READ`

: Se puede leer la memoria.

`PROT_WRITE`

: Se puede modificar la memoria.

`PROT_EXEC`

: Se puede ejecutar el código contenido en la memoria.

`PROT_SEM` (desde Linux 2.5.7)

: Se pueden realizar operaciones atómicas sobre la memoria. Este indicador se introdujo al implementar `futex(2)` para garantizar que se pudieran realizar las operaciones atómicas que requieren órdenes como `FUTEX_WAIT`. Actualmente ninguna arquitectura utiliza el indicador.

`PROT_SAO` (desde Linux 2.6.26)

: Se solicita una ordenación estricta de los accesos a la memoria. Esta característica es específica de PowerPC. La versión 2.06 de la especificación de la arquitectura incorporó la función de procesador `SAO`, disponible, por ejemplo, en POWER 7 y PowerPC A2.

Desde Linux 2.6.0, `prot` puede incluir además uno de los dos indicadores siguientes.

`PROT_GROWSUP`

: Extiende la protección hasta el final de un mapeo que crece hacia direcciones superiores. En arquitecturas con pila ascendente, como HP-PARISC, se crean mapeos de este tipo para la pila.

`PROT_GROWSDOWN`

: Extiende la protección hasta el principio de un mapeo que crece hacia direcciones inferiores. Debe tratarse de un segmento de pila o de un segmento mapeado con el indicador `MAP_GROWSDOWN`.

Al igual que `mprotect()`, `pkey_mprotect()` cambia la protección de las páginas que indican `addr` y `size`. El argumento `pkey` especifica la clave de protección que se asignará a la memoria. Antes de pasar una clave a `pkey_mprotect()` hay que obtenerla mediante `pkey_alloc(2)`. Véase `pkeys(7)` para más información y un ejemplo de uso.

## Valor de retorno

En caso de éxito, `mprotect()` y `pkey_mprotect()` devuelven cero. En caso de error, devuelven `-1` y establecen `errno` para indicar la causa.

## Errores

`EACCES`

: No se pueden conceder los permisos solicitados. Por ejemplo, esto puede suceder si se mapea con `mmap(2)` un archivo al que solo se tiene acceso de lectura y después se solicita `PROT_WRITE` mediante `mprotect()`.

`EINVAL`

: `addr` es un puntero no válido o su valor no es múltiplo del tamaño de página del sistema.

`EINVAL`

: En `pkey_mprotect()`, la clave `pkey` no se obtuvo mediante `pkey_alloc(2)`.

`EINVAL`

: Se especificaron a la vez `PROT_GROWSUP` y `PROT_GROWSDOWN` en `prot`.

`EINVAL`

: Se indicaron opciones no válidas en `prot`.

`EINVAL`

: En PowerPC se especificó `PROT_SAO` en `prot`, pero el hardware carece de la función `SAO`.

`ENOMEM`

: El núcleo no pudo reservar memoria para sus estructuras internas.

`ENOMEM`

: El intervalo `[addr, addr + size - 1]` contiene direcciones no válidas en el espacio de direcciones del proceso o abarca una o más páginas sin mapear. Antes de Linux 2.4.19 se devolvía por error `EFAULT` en estos casos.

`ENOMEM`

: El cambio de protección haría que el número total de mapeos con atributos distintos superase el máximo permitido. Por ejemplo, aplicar `PROT_READ` a un tramo interior de una región con `PROT_READ|PROT_WRITE` generaría tres mapeos. El central sería de solo lectura y cada uno de los extremos conservaría los permisos de lectura y escritura.

## Versiones

POSIX deja sin especificar el comportamiento de `mprotect()` cuando se aplica a una región de memoria que no se obtuvo mediante `mmap(2)`.

Linux permite invocar `mprotect()` sobre cualquier dirección del espacio de direcciones del proceso salvo las del área `vsyscall` del núcleo. En particular, permite modificar mapeos de código existentes para que se pueda escribir en ellos.

Que `PROT_EXEC` tenga un efecto distinto de `PROT_READ` depende de la arquitectura del procesador, de la versión del núcleo y del estado del proceso. Si está activo el indicador de personalidad `READ_IMPLIES_EXEC` (véase `personality(2)`), especificar `PROT_READ` añade implícitamente `PROT_EXEC`.

En algunas arquitecturas, como i386, `PROT_WRITE` implica `PROT_READ`.

POSIX.1 permite que una implementación conceda accesos adicionales a los especificados en `prot`, con dos límites. Solo puede permitir la escritura si se ha indicado `PROT_WRITE` y debe impedir todo acceso si se ha indicado `PROT_NONE`.

Las aplicaciones deben actuar con cautela al combinar `mprotect()` y `pkey_mprotect()`. En x86, al llamar a `mprotect()` con `prot` igual a `PROT_EXEC`, el núcleo puede reservar una clave de protección y asignarla implícitamente a la memoria, pero solo si la clave anterior era `0`.

En sistemas sin soporte de hardware para claves de protección se puede utilizar `pkey_mprotect()` siempre que `pkey` valga `-1`. En ese caso, la operación equivale a `mprotect()`.

## Estándares

`mprotect()`

: `POSIX.1-2024`.

`pkey_mprotect()`

: Linux.

## Historia

`mprotect()`

: SVr4, SUSv1, `POSIX.1-1996`.

`pkey_mprotect()`

: Linux 4.9, glibc 2.27.

## Notas

## Ejemplos

El siguiente programa muestra cómo usar `mprotect()`. Reserva cuatro páginas de memoria, protege la tercera para que sea de solo lectura y recorre la región en orden ascendente de direcciones, modificando los bytes a su paso.

Una posible salida del programa es la siguiente.

```
$ ./a.out
Start of region:        0x804c000
Got SIGSEGV at address: 0x804e000
```

### Código fuente del programa

```
#include <err.h>
#include <malloc.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <unistd.h>
static char *buffer;
static void
handler(int sig, siginfo_t *si, void *unused)
{

    /* Note: calling printf() from a signal handler is not safe

       (and should not be done in production programs), since

       printf() is not async-signal-safe; see signal-safety(7).

       Nevertheless, we use printf() here as a simple way of

       showing that the handler was called.  */

    printf("Got SIGSEGV at address: %p\n", si->si_addr);

    exit(EXIT_FAILURE);
}
int
main(void)
{

    int               pagesize;

    struct sigaction  sa;

    sa.sa_flags = SA_SIGINFO;

    sigemptyset(&sa.sa_mask);

    sa.sa_sigaction = handler;

    if (sigaction(SIGSEGV, &sa, NULL) == -1)

        err(EXIT_FAILURE, "sigaction");

    pagesize = sysconf(_SC_PAGE_SIZE);

    if (pagesize == -1)

        err(EXIT_FAILURE, "sysconf");

    /* Allocate a buffer aligned on a page boundary;

       initial protection is PROT_READ | PROT_WRITE.  */

    buffer = memalign(pagesize, 4 * pagesize);

    if (buffer == NULL)

        err(EXIT_FAILURE, "memalign");

    printf("Start of region:        %p\n", buffer);

    if (mprotect(buffer + pagesize * 2, pagesize,

                 PROT_READ) == -1)

        err(EXIT_FAILURE, "mprotect");

    for (char *p = buffer ; ; )

        *(p++) = 'a';

    printf("Loop completed\n");     /* Should never happen */

    exit(EXIT_SUCCESS);
}
```

## Véase también

`mmap(2)`, `sysconf(3)`, `pkeys(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
