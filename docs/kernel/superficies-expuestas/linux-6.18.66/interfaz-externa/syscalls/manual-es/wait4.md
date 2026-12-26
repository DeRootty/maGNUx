# wait4(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/wait4.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Thomas Koenig <ig25@rz.uni-karlsruhe.de>; Copyright 2004, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/wait4.2`; SHA-256 `71d93221ce9d5a31e6f5b007a12ec41183795dc56ef559ad69c03641087bde12`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`wait3, wait4` - esperar un cambio de estado de un proceso, al estilo BSD

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/wait.h>
```

```
pid_t wait3(int *_Nullable wstatus, int options,
            struct rusage *_Nullable rusage);
pid_t wait4(pid_t pid, int *_Nullable wstatus, int options,
            struct rusage *_Nullable rusage);
```

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`wait3()`:

```


    Since glibc 2.26:

        _DEFAULT_SOURCE

            || (_XOPEN_SOURCE >= 500 &&

                ! (_POSIX_C_SOURCE >= 200112L

                   || _XOPEN_SOURCE >= 600))

    From glibc 2.19 to glibc 2.25:

        _DEFAULT_SOURCE || _XOPEN_SOURCE >= 500

    glibc 2.19 and earlier:

        _BSD_SOURCE || _XOPEN_SOURCE >= 500
```

`wait4()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    glibc 2.19 and earlier:

        _BSD_SOURCE
```

## Descripción

Estas funciones no son estándar; en nuevos programas, el uso de `waitpid(2)` o `waitid(2)` es preferible.

Las llamadas `wait3()` y `wait4()` son similares a `waitpid(2)`, pero también devuelven información sobre el uso de recursos del proceso hijo en la estructura apuntada por `rusage`.

Aparte del uso del argumento `rusage`, la siguiente llamada `wait3()`:

```
wait3(wstatus, options, rusage);
```

equivale a:

```
waitpid(-1, wstatus, options);
```

De igual manera, la siguiente llamada `wait4()`:

```
wait4(pid, wstatus, options, rusage);
```

equivale a:

```
waitpid(pid, wstatus, options);
```

En otras palabras, `wait3()` espera por cualquier proceso hijo, mientras que `wait4()` permite seleccionar el proceso hijo o los procesos hijos por los que se espera. Vea `wait(2)` para más detalles.

Si `rusage` no es `NULL`, la estructura `struct rusage` a la que apunta se rellena con información de contabilización de recursos del proceso hijo. Ver `getrusage(2)` para más detalles.

## Valor de retorno

Igual que en `waitpid(2)`.

## Errores

Igual que en `waitpid(2)`.

## Estándares

Ninguno.

## Historia

4.3BSD.

SUSv1 incluyó una especificación de `wait3()`; SUSv2 incluyó `wait3()`, pero la marcó `LEGACY`; SUSv3 la quitó.

Hoy en día no se exige incluir `<sys/time.h>`, pero hacerlo aumenta la portabilidad. (En efecto, `<sys/resource.h>` define la estructura `rusage` con campos de tipo `struct timeval` definidos en `<sys/time.h>`).

### Diferencias entre la biblioteca C y el kernel

En Linux, `wait3()` es una función de biblioteca implementada sobre la llamada al sistema `wait4()`.

## Véase también

`fork(2)`, `getrusage(2)`, `sigaction(2)`, `signal(2)`, `wait(2)`, `signal(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
