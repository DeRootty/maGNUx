# sigpending(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigpending.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigpending.2`; SHA-256 `f6cb5cb4d44acd06738197fae053a782126fe9a2404a236441260831bbf906af`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sigpending, rt_sigpending` - examinar las señales pendientes

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
int sigpending(sigset_t *set);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sigpending()`:

```


    _POSIX_C_SOURCE
```

## Descripción

`sigpending()` devuelve el conjunto de señales que están pendientes para la entrega al hilo invocante (es decir, las señales que se han levantado mientras se bloquean). La máscara de señales pendientes se devuelve en `set`.

## Valor de retorno

`sigpending()` devuelve 0 en el éxito. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `set` apunta a la memoria que no es una parte válida del espacio de dirección de proceso.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

### Diferencias de biblioteca/canal C

La llamada original del sistema Linux fue nombrada `sigpending()`. Sin embargo, con la adición de señales en tiempo real en Linux 2.2, el tamaño fijo, 32-bito `sigset_t` argumentación apoyada por esa llamada al sistema ya no era adecuada para su propósito. `rt_sigpending()`, se añadió para apoyar una ampliación `sigset_t` La nueva llamada al sistema toma un segundo argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de la señal fijada en `set`. La función glibc `sigpending()` wrapper esconde estos detalles de nosotros, llamando transparentemente a `rt_sigpending()` cuando el kernel lo proporciona.

## Notas

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

Si una señal está bloqueada y tiene una disposición de "ignorado", no se añade a la máscara de señales pendientes cuando se genera.

El conjunto de señales que está pendiente para un hilo es la unión del conjunto de señales que está pendiente para ese hilo y el conjunto de señales que está pendiente para el proceso en su conjunto; véase `signal(7)`.

Un niño creado a través de `fork(2)` tiene un conjunto de señal pendiente vacío; el conjunto de señal pendiente se conserva a través de `execve(2)`.

## Fallos

Hasta e incluyendo glibc 2.2.1, hay un error en la función de envoltura para `sigpending()` que significa que la información sobre las señales pendientes en tiempo real no se devuelve correctamente.

## Véase también

`kill(2)`, `sigaction(2)`, `signal(2)`, `sigprocmask(2)`, `sigsuspend(2)`, `sigsetops(3)`, `signal(7)`
