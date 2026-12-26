# sigpending(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigpending.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`sigpending()`:

```


    _POSIX_C_SOURCE
```

## Descripción

`sigpending()` devuelve el conjunto de señales pendientes de entrega al hilo invocante (es decir, las señales generadas mientras estaban bloqueadas). La máscara de señales pendientes se devuelve en `set`.

## Valor de retorno

`sigpending()` devuelve 0 en el éxito. En el fallo, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `set` apunta a memoria que no forma parte válida del espacio de direcciones del proceso.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

### Diferencias entre la biblioteca C y el kernel

La llamada al sistema original de Linux se denominaba `sigpending()`. Sin embargo, con la incorporación de señales en tiempo real en Linux 2.2, el argumento `sigset_t` de tamaño fijo de 32 bits admitido por esa llamada dejó de ser suficiente. Se añadió una nueva llamada al sistema, `rt_sigpending()`, para admitir un tipo `sigset_t` ampliado. La nueva llamada recibe un segundo argumento, `size_t sigsetsize`, que especifica el tamaño en bytes del conjunto de señales de `set`. La función envoltorio `sigpending()` de glibc oculta estos detalles e invoca transparentemente `rt_sigpending()` cuando el kernel la proporciona.

## Notas

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

Si una señal está bloqueada y tiene una disposición de "ignorado", no se añade a la máscara de señales pendientes cuando se genera.

El conjunto de señales que está pendiente para un hilo es la unión del conjunto de señales que está pendiente para ese hilo y el conjunto de señales que está pendiente para el proceso en su conjunto; véase `signal(7)`.

Un proceso hijo creado mediante `fork(2)` tiene inicialmente un conjunto de señales pendientes vacío; ese conjunto se conserva tras `execve(2)`.

## Fallos

Hasta e incluyendo glibc 2.2.1, hay un error en la función de envoltura para `sigpending()` que significa que la información sobre las señales pendientes en tiempo real no se devuelve correctamente.

## Véase también

`kill(2)`, `sigaction(2)`, `signal(2)`, `sigprocmask(2)`, `sigsuspend(2)`, `sigsetops(3)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
