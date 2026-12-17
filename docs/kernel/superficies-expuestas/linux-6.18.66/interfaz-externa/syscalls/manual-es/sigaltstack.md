# sigaltstack(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigaltstack.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001-2017, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigaltstack.2`; SHA-256 `bff55b5a71e701bf4b718090ba4870df8e9b4a6608f66241088ddd5ac8b59e62`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 13; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sigaltstack` - set y/o conseguir contexto de pila de señal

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sigaltstack()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

## Descripción

`sigaltstack()` permite un hilo para definir una nueva pila de señal alternativa y/o recuperar el estado de una pila de señal alternativa existente. Una pila de señal alternativa se utiliza durante la ejecución de un controlador de señal si el establecimiento de ese manejador (ver `sigaction(2)`) lo solicitó.

La secuencia normal de eventos para usar una pila de señal alternativa es la siguiente:

1.

: Asignar un área de memoria para ser utilizado para la pila de señal alternativa.

2.

: Utilice `sigaltstack()` para informar al sistema de la existencia y ubicación de la pila de señal alternativa.

3.

: Al establecer un manipulador de señal utilizando `sigaction(2)`, informe al sistema que el manipulador de señal debe ejecutarse en la pila de señal alterna especificando el indicador `SA_ONSTACK`.

El argumento `ss` se utiliza para especificar una nueva pila de señal alternativa, mientras que el argumento `old_ss` se utiliza para recuperar información sobre la pila de señal establecida actualmente. Si estamos interesados en realizar sólo una de estas tareas, entonces el otro argumento se puede especificar como `NULL`.

El tipo `stack_t` utilizado para escribir los argumentos de esta función se define como sigue:

```
typedef struct {

    void  *ss_sp;     /* Base address of stack */

    int    ss_flags;  /* Flags */

    size_t ss_size;   /* Number of bytes in stack */
} stack_t;
```

Para establecer una nueva pila de señal alternativa, los campos de esta estructura se establecen de la siguiente manera:

`ss.ss_flags`

: Este campo contiene 0, o la siguiente indicador:

`SS_AUTODISARM` (desde Linux 4.7)

: Limpiar la configuración de la pila de señal alternativa en la entrada al controlador de señal. Cuando el controlador de señal regrese, se restablecen los ajustes de la pila de señal alterna anterior.

: Esta indicador fue agregada para que sea seguro cambiar de distancia del manipulador de señal con `swapcontext(3)`. Sin esta indicador, una señal posteriormente manejada corromperá el estado del manipulador de señal conmutado. En los núcleos donde esta indicador no está soportada, `sigaltstack()` falla con el error `EINVAL` cuando se suministra esta indicador.

`ss.ss_sp`

: Este campo especifica la dirección inicial de la pila. Cuando se invoca un manipulador de señal en la pila alternativa, el núcleo alinea automáticamente la dirección dada en `ss.ss_sp` a un límite de dirección adecuado para la arquitectura del hardware subyacente.

`ss.ss_size`

: Este campo especifica el tamaño de la pila. La constante `SIGSTKSZ` se define como lo suficientemente grande para cubrir los requisitos de tamaño habitual para una pila de señal alternativa, y la constante `MINSIGSTKSZ` define el tamaño mínimo requerido para ejecutar un manipulador de señal.

Para desactivar una pila existente, especifique `ss.ss_flags` como `SS_DISABLE`. En este caso, el kernel ignora cualquier otra indicador en `ss.ss_flags` y los campos restantes en `ss`.

Si `old_ss` no es `NULL`, entonces se utiliza para devolver información sobre la pila de señal alternativa que estaba en efecto antes de la llamada a `sigaltstack()`. Los campos `old_ss.ss_sp` y `old_ss.ss_size` devuelven la dirección de inicio y el tamaño de esa pila. La `old_ss.ss_flags` puede devolver cualquiera de los siguientes valores:

`SS_ONSTACK`

: El hilo está ejecutando actualmente en la pila de señal alternativa. (Nota que no es posible cambiar la pila de señal alternativa si el hilo está ejecutando actualmente en ella.)

`SS_DISABLE`

: La pila de señal alternativa está actualmente deshabilitada.

: Alternativamente, este valor se devuelve si el hilo está ejecutando actualmente en una pila de señal alternativa que se estableció utilizando el indicador `SS_AUTODISARM`. En este caso, es seguro alejarse del manipulador de señal con `swapcontext(3)`. También es posible configurar una pila de señal alternativa diferente utilizando una llamada adicional a `sigaltstack()`.

`SS_AUTODISARM`

: La pila de señal alternativa ha sido marcada para ser autodesarmada como se describe anteriormente.

Al especificar `ss` como `NULL`, y `old_ss` como valor no-`NULL`, se puede obtener la configuración actual para la pila de señal alterna sin cambiarlas.

## Valor de retorno

`sigaltstack()` devuelve 0 en el éxito, o -1 en el fracaso con `errno` set para indicar el error.

## Errores

`EFAULT`

: Ya sea `ss` o `old_ss` no es `NULL` y apunta a una zona fuera del espacio de dirección del proceso.

`EINVAL`

: `ss` no es `NULL` y el campo `ss_flags` contiene un indicador inválida.

`ENOMEM`

: El tamaño especificado de la nueva pila de señal alternativa `ss.ss_size` era inferior a `MINSIGSTKSZ`.

`EPERM`

: Se intentó cambiar la pila de señal alternativa mientras estaba activa (es decir, el hilo ya estaba ejecutando en la pila de señal alternativa actual).

## Atributos

Para una explicación de los términos utilizados en esta sección, véase `attributes(7)`.

|  |  |  |
| --- | --- | --- |
| `Interface` | `Attribute` | `Value` |
| () | Seguridad de los panes | MT-Safe |

## Estándares

`POSIX.1`-2024.

`SS_AUTODISARM` es una extensión Linux.

## Historia

`POSIX.1`2001, SUSv2, SVr4.

## Notas

El uso más común de una pila de señal alternativa es manejar la señal `SIGSEGV` que se genera si el espacio disponible para la pila estándar está agotado: en este caso, un manipulador de señal para `SIGSEGV` no puede ser invocado en la pila estándar; si queremos manejarla, debemos utilizar una pila de señal alternativa.

Estableciendo una pila de señal alternativa es útil si un hilo espera que pueda agotar su pila estándar. Esto puede ocurrir, por ejemplo, porque la pila crece tan grande que encuentra el montón ascendente, o alcanza un límite establecido por una llamada a `setrlimit(RLIMIT_STACK, &rlim)`. Si la pila estándar está agotada, el núcleo envía el hilo una señal `SIGSEGV`. En estas circunstancias la única manera de capturar esta señal está en una pila de señal alternativa.

En la mayoría de las arquitecturas de hardware soportadas por Linux, las pilas crecen hacia abajo. `sigaltstack()` automáticamente tiene en cuenta la dirección del crecimiento de las pilas.

Las funciones llamadas desde un manipulador de señal ejecutando en una pila de señal alternativa también utilizarán la pila de señal alternativa. (Esto también se aplica a cualquier controlador invocado para otras señales mientras el hilo está ejecutando en la pila de señal alternativa.) A diferencia de la pila estándar, el sistema no extiende automáticamente la pila de señal alternativa. El funcionamiento del tamaño asignado de la pila de señal alternativa llevará a resultados impredecibles.

Una llamada exitosa a `execve(2)` elimina cualquier pila de señal alternativa existente. Un proceso de niño creado a través de `fork(2)` hereda una copia de la configuración de la pila de señal alternativa de su padre. Lo mismo también es cierto para un proceso de niño creado utilizando `clone(2)`, a menos que los indicadores de clones incluyan `CLONE_VM` y no incluya `CLONE_VFORK`, en cuyo caso cualquier pila de señal alternativa que se estableció en el padre está deshabilitado en el proceso del niño.

`sigaltstack()` supera la llamada `sigstack()` más antigua. Para compatibilidad con retroceso, glibc también proporciona `sigstack()`. Todas las nuevas aplicaciones deben ser escritas usando `sigaltstack()`.

### Historia

4.2BSD tenía una llamada al sistema `sigstack()`. Usaba una estructura ligeramente diferente, y tenía la mayor desventaja que el callador tenía que saber la dirección del crecimiento de la pila.

## Fallos

En Linux 2.2 y antes, la única indicador que se puede especificar en `ss.sa_flags` Estaba en el `SS_DISABLE`. En el camino hasta la liberación de Linux 2.4 kernel, se hizo un cambio para permitir `sigaltstack()` permitir `ss.ss_flags==SS_ONSTACK` con el mismo significado que `ss.ss_flags==0` (es decir, la inclusión de `SS_ONSTACK` in in ingles `ss.ss_flags` es un no-op). En otras implementaciones, y según `POSIX.1`, `SS_ONSTACK` aparece sólo como un indicador notificada `old_ss.ss_flags`. En Linux, no hay necesidad de especificar `SS_ONSTACK` en `ss.ss_flags`, y de hecho debe evitarse por motivos de portabilidad: varios otros sistemas dan un error si `SS_ONSTACK` se especifica en `ss.ss_flags`.

## Ejemplos

El siguiente segmento de código muestra el uso de `sigaltstack()` (y `sigaction(2)`) para instalar una pila de señal alternativa que es empleada por un manipulador para la señal `SIGSEGV`:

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
