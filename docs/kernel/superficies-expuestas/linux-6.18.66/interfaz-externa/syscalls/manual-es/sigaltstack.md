# sigaltstack(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigaltstack.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo completo por asistente, 21-12-2026 (CD-20261221-094). Revisión semántica humana pendiente.** Traducción inicial automática del 17-12-2026; cotejada y rectificada frente al original roff, conservando los bloques literales. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original. [Registro del cotejo](auditoria-semantica/cotejo-directo-094.md).

Autoría: Copyright 2001-2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigaltstack.2`; SHA-256 `bff55b5a71e701bf4b718090ba4870df8e9b4a6608f66241088ddd5ac8b59e62`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sigaltstack` — establecer y/u obtener el contexto de la pila de señales

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
int sigaltstack(const stack_t *_Nullable restrict ss,
                stack_t *_Nullable restrict old_ss);
```

Requisitos de macros de comprobación de características de glibc (véase `feature_test_macros(7)`):

`sigaltstack()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

## Descripción

`sigaltstack()` permite que un hilo defina una nueva pila de señales alternativa y/u obtenga el estado de una pila de señales alternativa existente. Se utiliza una pila de señales alternativa durante la ejecución de un manejador de señales si se solicitó al establecer dicho manejador (véase `sigaction(2)`).

La secuencia normal para utilizar una pila de señales alternativa es la siguiente:

1. Asignar un área de memoria que se utilizará para la pila de señales alternativa.
2. Utilizar `sigaltstack()` para informar al sistema de la existencia y ubicación de la pila de señales alternativa.
3. Al establecer un manejador de señales mediante `sigaction(2)`, informar al sistema de que debe ejecutarse en la pila de señales alternativa, especificando el indicador `SA_ONSTACK`.

El argumento `ss` se utiliza para especificar una nueva pila de señales alternativa, mientras que `old_ss` se utiliza para obtener información sobre la pila de señales establecida en ese momento. Si solo interesa realizar una de estas tareas, el otro argumento puede especificarse como `NULL`.

El tipo `stack_t`, utilizado para declarar el tipo de los argumentos de esta función, se define del siguiente modo:

```
typedef struct {

    void  *ss_sp;     /* Base address of stack */

    int    ss_flags;  /* Flags */

    size_t ss_size;   /* Number of bytes in stack */
} stack_t;
```

Para establecer una nueva pila de señales alternativa, los campos de esta estructura se configuran como sigue:

`ss.ss_flags`

: Este campo contiene 0 o el siguiente indicador:

`SS_AUTODISARM` (desde Linux 4.7)

: Elimina la configuración de la pila de señales alternativa al entrar en el manejador de señales. Cuando el manejador retorna, se restaura la configuración anterior de la pila de señales alternativa.

: Este indicador se añadió para que fuera seguro transferir la ejecución fuera del manejador de señales mediante `swapcontext(3)`. Sin este indicador, una señal manejada posteriormente corromperá el estado del manejador de señales cuyo contexto se abandonó. En los núcleos que no admiten este indicador, `sigaltstack()` falla con el error `EINVAL` cuando se proporciona dicho indicador.

`ss.ss_sp`

: Este campo especifica la dirección inicial de la pila. Cuando se invoca un manejador de señales en la pila alternativa, el núcleo alinea automáticamente la dirección indicada en `ss.ss_sp` a un límite de dirección adecuado para la arquitectura de hardware subyacente.

`ss.ss_size`

: Este campo especifica el tamaño de la pila. La constante `SIGSTKSZ` se define con un valor suficientemente grande para cubrir los requisitos habituales de tamaño de una pila de señales alternativa, y la constante `MINSIGSTKSZ` define el tamaño mínimo necesario para ejecutar un manejador de señales.

Para deshabilitar una pila existente, especifique `SS_DISABLE` en `ss.ss_flags`. En este caso, el núcleo ignora cualquier otro indicador en `ss.ss_flags` y los restantes campos de `ss`.

Si `old_ss` no es `NULL`, se utiliza para devolver información sobre la pila de señales alternativa que estaba vigente antes de la llamada a `sigaltstack()`. Los campos `old_ss.ss_sp` y `old_ss.ss_size` devuelven la dirección inicial y el tamaño de esa pila. El campo `old_ss.ss_flags` puede devolver cualquiera de los valores siguientes:

`SS_ONSTACK`

: El hilo se está ejecutando actualmente en la pila de señales alternativa. (Téngase en cuenta que no se puede cambiar la pila de señales alternativa mientras el hilo se esté ejecutando en ella.)

`SS_DISABLE`

: La pila de señales alternativa está deshabilitada en ese momento.

: Como alternativa, se devuelve este valor si el hilo está ejecutándose en una pila de señales alternativa que se estableció con el indicador `SS_AUTODISARM`. En ese caso, es seguro transferir la ejecución fuera del manejador de señales mediante `swapcontext(3)`. También es posible establecer una pila de señales alternativa diferente mediante otra llamada a `sigaltstack()`.

`SS_AUTODISARM`

: La pila de señales alternativa se ha marcado para desarmarse automáticamente, según se ha descrito anteriormente.

Especificando `ss` como `NULL` y un valor no nulo para `old_ss`, se puede obtener la configuración vigente de la pila de señales alternativa sin modificarla.

## Valor de retorno

`sigaltstack()` devuelve 0 si tiene éxito, o -1 si falla, y en este último caso establece `errno` para indicar el error.

## Errores

`EFAULT`

: Alguno de los argumentos `ss` u `old_ss` no es `NULL` y apunta a un área fuera del espacio de direcciones del proceso.

`EINVAL`

: `ss` no es `NULL` y el campo `ss_flags` contiene un indicador no válido.

`ENOMEM`

: El tamaño especificado para la nueva pila de señales alternativa, `ss.ss_size`, era inferior a `MINSIGSTKSZ`.

`EPERM`

: Se intentó cambiar la pila de señales alternativa mientras estaba activa (es decir, el hilo ya se estaba ejecutando en la pila de señales alternativa vigente).

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

| Interfaz | Atributo | Valor |
| --- | --- | --- |
| `sigaltstack()` | Seguridad en entornos multihilo | MT-Safe |

## Estándares

POSIX.1-2024.

`SS_AUTODISARM` es una extensión de Linux.

## Historia

POSIX.1-2001, SUSv2, SVr4.

## Notas

El uso más habitual de una pila de señales alternativa consiste en manejar la señal `SIGSEGV` que se genera si se agota el espacio disponible para la pila estándar: en ese caso, no puede invocarse un manejador de `SIGSEGV` en la pila estándar; si se desea manejarla, debe utilizarse una pila de señales alternativa.

Establecer una pila de señales alternativa resulta útil si un hilo prevé que podría agotar su pila estándar. Esto puede suceder, por ejemplo, porque la pila crezca tanto que se encuentre con el área de memoria dinámica (heap) que crece hacia arriba, o porque alcance un límite establecido mediante una llamada a `setrlimit(RLIMIT_STACK, &rlim)`. Si se agota la pila estándar, el núcleo envía al hilo una señal `SIGSEGV`. En esas circunstancias, la única forma de capturar esta señal es hacerlo en una pila de señales alternativa.

En la mayoría de las arquitecturas de hardware admitidas por Linux, las pilas crecen hacia abajo. `sigaltstack()` tiene en cuenta automáticamente la dirección de crecimiento de la pila.

Las funciones llamadas desde un manejador de señales que se ejecute en una pila de señales alternativa también utilizarán esa pila. (Esto se aplica igualmente a cualquier manejador invocado para otras señales mientras el hilo se esté ejecutando en la pila de señales alternativa.) A diferencia de lo que sucede con la pila estándar, el sistema no amplía automáticamente la pila de señales alternativa. Rebasar el tamaño asignado a la pila de señales alternativa producirá resultados impredecibles.

Una llamada satisfactoria a `execve(2)` elimina cualquier pila de señales alternativa existente. Un proceso hijo creado mediante `fork(2)` hereda una copia de la configuración de la pila de señales alternativa de su proceso padre. Lo mismo sucede con un proceso hijo creado mediante `clone(2)`, salvo si los indicadores de clonación incluyen `CLONE_VM` y no incluyen `CLONE_VFORK`; en ese caso, toda pila de señales alternativa establecida en el padre se deshabilita en el proceso hijo.

`sigaltstack()` sustituye a la antigua llamada `sigstack()`. Por compatibilidad con versiones anteriores, glibc también proporciona `sigstack()`. Todas las aplicaciones nuevas deberían escribirse utilizando `sigaltstack()`.

### Historia

4.2BSD disponía de la llamada al sistema `sigstack()`. Utilizaba una estructura ligeramente diferente y tenía como principal inconveniente que el llamante debía conocer la dirección de crecimiento de la pila.

## Fallos

En Linux 2.2 y anteriores, el único indicador que se podía especificar en `ss.sa_flags` era `SS_DISABLE`. En el periodo previo a la publicación del núcleo Linux 2.4, se introdujo un cambio para que `sigaltstack()` admitiera `ss.ss_flags==SS_ONSTACK` con el mismo significado que `ss.ss_flags==0` (es decir, incluir `SS_ONSTACK` en `ss.ss_flags` no tiene efecto). En otras implementaciones, y según POSIX.1, `SS_ONSTACK` aparece únicamente como un indicador devuelto en `old_ss.ss_flags`. En Linux nunca es necesario especificar `SS_ONSTACK` en `ss.ss_flags` y, de hecho, debe evitarse hacerlo por motivos de portabilidad: varios otros sistemas devuelven un error si se especifica `SS_ONSTACK` en `ss.ss_flags`.

## Ejemplos

El siguiente fragmento de código demuestra el uso de `sigaltstack()` (y `sigaction(2)`) para instalar una pila de señales alternativa para que la utilice un manejador de la señal `SIGSEGV`:

```
stack_t ss;
ss.ss_sp = malloc(SIGSTKSZ);
if (ss.ss_sp == NULL) {

    perror("malloc");

    exit(EXIT_FAILURE);
}
ss.ss_size = SIGSTKSZ;
ss.ss_flags = 0;
if (sigaltstack(&ss, NULL) == -1) {

    perror("sigaltstack");

    exit(EXIT_FAILURE);
}
sa.sa_flags = SA_ONSTACK;
sa.sa_handler = handler();      /* Address of a signal handler */
sigemptyset(&sa.sa_mask);
if (sigaction(SIGSEGV, &sa, NULL) == -1) {

    perror("sigaction");

    exit(EXIT_FAILURE);
}
```

## Véase también

`execve(2)`, `setrlimit(2)`, `sigaction(2)`, `siglongjmp(3)`, `sigsetjmp(3)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
