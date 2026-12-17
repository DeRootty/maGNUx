# wait4(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/wait4.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Thomas Koenig <ig25@rz.uni-karlsruhe.de>; Copyright 2004, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/wait4.2`; SHA-256 `71d93221ce9d5a31e6f5b007a12ec41183795dc56ef559ad69c03641087bde12`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`wait3, wait4` - esperar el proceso para cambiar el estado, `BSD` estilo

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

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

Las llamadas `wait3()` y `wait4()` son similares a `waitpid(2)`, pero también devuelven información sobre el uso de recursos sobre el niño en la estructura señalada por `rusage`.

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

En otras palabras, `wait3()` espera de cualquier niño, mientras que `wait4()` puede ser utilizado para seleccionar un niño específico, o niños, en los que esperar. Vea `wait(2)` para más detalles.

Si `rusage` no es `NULL`, el struct rusoge a que apunta se llenará con información contable sobre el niño. Ver `getrusage(2)` para más detalles.

## Valor de retorno

En cuanto a `waitpid(2)`.

## Errores

En cuanto a `waitpid(2)`.

## Estándares

Ninguno.

## Historia

4.3BSD.

SUSv1 incluyó una especificación de `wait3()`; SUSv2 incluyo `wait3()`, pero la marcó `LEGACY`; SUSv3 la quitó.

Incluyendo `<sys/time.h>` no se requiere en estos días, pero aumenta la portabilidad. (Endeado, `<sys/resource.h>` define la estructura `rusage` con campos de tipo struct timeval definidos en `<sys/time.h>`.)

### Diferencias de biblioteca/canal C

En Linux, `wait3()` es una función de biblioteca implementada en la parte superior de la llamada al sistema `wait4()`.

## Véase también

`fork(2)`, `getrusage(2)`, `sigaction(2)`, `signal(2)`, `wait(2)`, `signal(7)`
