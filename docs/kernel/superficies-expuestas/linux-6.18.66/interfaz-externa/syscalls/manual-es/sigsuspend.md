# sigsuspend(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/sigsuspend.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`sigsuspend()`:

```


    _POSIX_C_SOURCE
```

## Descripción

`sigsuspend()` reemplaza temporalmente la máscara de señal del hilo invocante con la máscara dada por `mask` y luego suspende el hilo hasta la entrega de una señal cuya acción es invocar un manipulador de señal o terminar un proceso.

Si la señal termina el proceso, entonces `sigsuspend()` no regresa. Si la señal es capturada, entonces `sigsuspend()` regresa después de que el manipulador de señal regrese, y la máscara de señal se restaura al estado antes de la llamada a `sigsuspend()`.

No es posible bloquear `SIGKILL` o `SIGSTOP`; especificar estas señales en `mask`, no tiene efecto en la máscara de señal del hilo.

## Valor de retorno

`sigsuspend()` siempre regresa -1, con `errno` set para indicar el error (normalmente, `EINTR`).

## Errores

`EFAULT`

: `mask` apunta a la memoria que no es una parte válida del espacio de dirección de proceso.

`EINTR`

: La llamada fue interrumpida por una señal; `signal(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001.

### Diferencias de biblioteca/canal C

La llamada original del sistema Linux fue nombrada `sigsuspend()`. Sin embargo, con la adición de señales en tiempo real en Linux 2.2, el tamaño fijo, 32-bito `sigset_t` tipo apoyado por esa llamada al sistema ya no era adecuado para su propósito. `rt_sigsuspend()`, se añadió para apoyar una ampliación `sigset_t` La nueva llamada al sistema toma un segundo argumento, `size_t sigsetsize`, que especifica el tamaño en bytes de la señal fijada en `mask`. Este argumento es actualmente necesario para tener el valor `sizeof(sigset_t)` (o el error `EINVAL` resultados). La función glibc `sigsuspend()` wrapper esconde estos detalles de nosotros, llamando transparentemente a `rt_sigsuspend()` cuando el kernel lo proporciona.

## Notas

Normalmente, `sigsuspend()` se utiliza en conjunto con `sigprocmask(2)` para evitar la entrega de una señal durante la ejecución de una sección de código crítico. El callador bloquea primero las señales con `sigprocmask(2)`. Cuando el código crítico ha completado, el callador entonces espera las señales llamando a `sigsuspend()` con la máscara de señal que fue devuelto por `sigprocmask(2)` (en el argumento `oldset`).

Vea `sigsetops(3)` para más detalles sobre la manipulación de conjuntos de señales.

## Véase también

`kill(2)`, `pause(2)`, `sigaction(2)`, `signal(2)`, `sigprocmask(2)`, `sigwaitinfo(2)`, `sigsetops(3)`, `sigwait(3)`, `signal(7)`
