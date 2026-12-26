# sigsuspend(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigsuspend.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2005, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/sigsuspend.2`; SHA-256 `2ee62a986129a982052fe6f98e21f805fc573609e1f0a84d2afbaf502aaa254a`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`sigsuspend, rt_sigsuspend` - esperar una señal

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <signal.h>
```

```
int sigsuspend(const sigset_t *mask);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`sigsuspend()`:

```


    _POSIX_C_SOURCE
```

## Descripción

`sigsuspend()` sustituye temporalmente la máscara de señales del hilo invocante por la indicada en `mask` y suspende el hilo hasta que se entrega una señal cuya acción es invocar un manejador de señales o terminar un proceso.

Si la señal termina el proceso, `sigsuspend()` no retorna. Si la señal se captura, retorna después de que retorne el manejador y se restablece la máscara de señales al estado anterior a la llamada a `sigsuspend()`.

No es posible bloquear `SIGKILL` o `SIGSTOP`; especificar estas señales en `mask`, no tiene efecto en la máscara de señal del hilo.

## Valor de retorno

`sigsuspend()` siempre devuelve -1 y establece `errno` para indicar el error (normalmente `EINTR`).

## Errores

`EFAULT`

: `mask` apunta a memoria que no forma parte válida del espacio de direcciones del proceso.

`EINTR`

: La llamada fue interrumpida por una señal; `signal(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

### Diferencias entre la biblioteca C y el kernel

La llamada al sistema original de Linux se denominaba `sigsuspend()`. Con la incorporación de señales en tiempo real en Linux 2.2, el tipo `sigset_t` de tamaño fijo de 32 bits admitido por esa llamada dejó de ser suficiente. Se añadió `rt_sigsuspend()` para admitir un tipo `sigset_t` ampliado. La nueva llamada recibe un segundo argumento, `size_t sigsetsize`, que especifica el tamaño en bytes del conjunto de señales en `mask`. Actualmente se exige que ese argumento tenga el valor `sizeof(sigset_t)` (de lo contrario se produce `EINVAL`). La función envoltorio `sigsuspend()` de glibc oculta estos detalles e invoca transparentemente `rt_sigsuspend()` cuando el kernel la proporciona.

## Notas

Normalmente, `sigsuspend()` se utiliza junto con `sigprocmask(2)` para evitar la entrega de una señal durante la ejecución de una sección crítica de código. El invocante bloquea primero las señales con `sigprocmask(2)`. Una vez terminada la sección crítica, espera las señales invocando `sigsuspend()` con la máscara devuelta por `sigprocmask(2)` en el argumento `oldset`.

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

## Véase también

`kill(2)`, `pause(2)`, `sigaction(2)`, `signal(2)`, `sigprocmask(2)`, `sigwaitinfo(2)`, `sigsetops(3)`, `sigwait(3)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
