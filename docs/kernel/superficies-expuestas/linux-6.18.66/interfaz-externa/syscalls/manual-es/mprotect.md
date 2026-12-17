# mprotect(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mprotect.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`mprotect()` cambia las protecciones de acceso para las páginas de memoria del proceso de convocatoria que contienen cualquier parte del rango de dirección en el intervalo [`addr`, `addr`+`size`-1]. `addr` debe alinearse a un límite de página.

Si el proceso invocante intenta acceder a la memoria de una manera que viola las protecciones, el núcleo genera una señal `SIGSEGV` para el proceso.

`prot` es una combinación de las siguientes indicadores de acceso: `PROT_NONE` o un bitwise OR de los otros valores en la siguiente lista:

`PROT_NONE`

: La memoria no puede ser accedida en absoluto.

`PROT_READ`

: La memoria puede leerse.

`PROT_WRITE`

: La memoria puede ser modificada.

`PROT_EXEC`

: La memoria puede ser ejecutada.

`PROT_SEM` (desde Linux 2.5.7)

: La memoria se puede utilizar para operaciones atómicas. Esta indicador se introdujo como parte de la implementación `futex(2)` (para garantizar la capacidad de realizar operaciones atómicas requeridas por comandos como `FUTEX_WAIT`), pero no se utiliza actualmente en ninguna arquitectura.

`PROT_SAO` (desde Linux 2.6.26)

: La memoria debe tener un fuerte acceso ordenando. Esta característica es específica para la arquitectura PowerPC (versión 2.06 de la especificación de arquitectura añade la función `SAO` `CPU`, y está disponible en `POWER` 7 o PowerPC A2, por ejemplo).

Además (ya que Linux 2.6.0), `prot` puede tener una de las siguientes indicadores:

`PROT_GROWSUP`

: Aplicar el modo de protección hasta el final de una asignación que crece hacia arriba. (Se crean tales asignaciones para el área de la pila en arquitecturas, por ejemplo, HP-`PARISC`, que tienen una pila de crecimiento ascendente.)

`PROT_GROWSDOWN`

: Aplicar el modo de protección hasta el comienzo de una asignación que crece hacia abajo (que debe ser un segmento de pila o un segmento mapeado con el conjunto de indicador `MAP_GROWSDOWN`).

Como `mprotect()`, `pkey_mprotect()` cambia la protección en las páginas especificadas por `addr` y `size`. El argumento `pkey` especifica la clave de protección (ver `pkeys(7)`) para asignar a la memoria. La clave de protección debe ser asignada con `pkey_alloc(2)` antes de que se apruebe a `pkey_mprotect()`. Para un ejemplo del uso de esta llamada al sistema, consulte `pkeys(7)`.

## Valor de retorno

En caso de éxito, `mprotect()` y `pkey_mprotect()` devolver cero. En caso de error, estos sistemas llaman a devolver -1, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: La memoria no puede ser dada el acceso especificado. Esto puede suceder, por ejemplo, si `mmap(2)` un archivo al que tiene acceso sólo lectura, entonces pídale a `mprotect()` que lo marque `PROT_WRITE`.

`EINVAL`

: `addr` no es un puntero válido, o no un múltiplo del tamaño de la página del sistema.

`EINVAL`

: (`pkey_mprotect()`) `pkey` no se ha asignado a `pkey_alloc(2)`

`EINVAL`

: Tanto `PROT_GROWSUP` como `PROT_GROWSDOWN` fueron especificados en `prot`.

`EINVAL`

: Banderas inválidas especificadas en `prot`.

`EINVAL`

: (Arquitectura dePowerPC) `PROT_SAO` se especificó en `prot`, pero no está disponible la función de hardware `SAO`.

`ENOMEM`

: No se pueden asignar estructuras internas del núcleo.

`ENOMEM`

: Las direcciones en el rango [`addr`, `addr`+`size`-1] son inválidas para el espacio de dirección del proceso, o especifican una o más páginas que no se mapean. (Antes de Linux 2.4.19, el error `EFAULT` fue producido incorrectamente para estos casos).

`ENOMEM`

: Cambiar la protección de una región de memoria daría lugar al número total de asignaciones con atributos distintos (por ejemplo, lectura versus protección de lectura/escritura) que exceden el máximo permitido. (Por ejemplo, la protección de un rango `PROT_READ` en medio de una región actualmente protegida como `PROT_READ|PROT_WRITE` daría lugar a tres asignaciones: dos cartografías de lectura/escritura en cada extremo y una cartografía de sólo lectura en el centro).

## Versiones

`POSIX` dice que el comportamiento de `mprotect()` no es especificado si se aplica a una región de memoria que no se obtuvo a través de `mmap(2)`.

En Linux, siempre es posible llamar a `mprotect()` en cualquier dirección en el espacio de dirección de un proceso (excepto en el área de kernel vsyscall). En particular, puede utilizarse para cambiar las asignaciones de código existentes a ser writable.

Si `PROT_EXEC` tiene un efecto diferente a `PROT_READ` depende de la arquitectura de procesadores, versión del kernel y estado de proceso. Si `READ_IMPLIES_EXEC` se establece en los indicadores de personalidad del proceso (ver `personality(2)`), especificar `PROT_READ` añadirá implícitamente `PROT_EXEC`.

En algunas arquitecturas de hardware (por ejemplo, i386), `PROT_WRITE` implica `PROT_READ`.

`POSIX.1` dice que una implementación puede permitir acceso distinto al especificado en `prot`, pero al mínimo puede permitir el acceso a la escritura sólo si `PROT_WRITE` ha sido establecido, y no debe permitir ningún acceso si `PROT_NONE` ha sido establecido.

Las aplicaciones deben tener cuidado al mezclar el uso de `mprotect()` y `pkey_mprotect()`. En x86, cuando `mprotect()` se utiliza con `prot` configurado a `PROT_EXEC` a pkey puede ser asignado y establecido en la memoria implícitamente por el núcleo, pero sólo cuando el pkey era 0 anteriormente.

En sistemas que no soportan las claves de protección en hardware, `pkey_mprotect()` puede ser utilizado todavía, pero `pkey` debe ser establecido a -1. Cuando se llama así, la operación de `pkey_mprotect()` es equivalente a `mprotect()`.

## Estándares

`mprotect()`

: `POSIX.1`-2024.

`pkey_mprotect()`

: Linux.

## Historia

`mprotect()`

: SVr4, SUSv1, `POSIX.1`1996.

`pkey_mprotect()`

: Linux 4.9, glibc 2.27.

## Notas

## Ejemplos

El programa que aparece a continuación muestra el uso de `mprotect()`. El programa asigna cuatro páginas de memoria, hace que la tercera de estas páginas sea sólo lectura, y luego ejecuta un bucle que camina hacia arriba a través de la región asignada modificando bytes.

Un ejemplo de lo que podríamos ver al ejecutar el programa es el siguiente:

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
