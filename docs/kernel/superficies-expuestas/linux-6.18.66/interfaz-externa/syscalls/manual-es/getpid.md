# getpid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getpid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getpid.2`; SHA-256 `86568323c256d0ccb10789b9972eb35c16c590ca60e21d3b9dfcab48e5d079ee`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getpid, getppid` - obtener identificadores de proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
pid_t getpid(void);
pid_t getppid(void);
```

## Descripción

`getpid()` devuelve el identificador de proceso (`PID`) del proceso invocante. (Esto es usado a menudo por rutinas que generan nombres de archivo temporales únicos.)

`getppid()` devuelve el ID de proceso del padre del proceso invocante. Esto será el ID del proceso que creó este proceso utilizando `fork()`, o, si ese proceso ya ha terminado, el ID del proceso al que ha sido reasignado como hijo el proceso invocante (ya sea `init(1)` o un proceso "subreaper" definido a través de la operación `prctl(2)` `PR_SET_CHILD_SUBREAPER`).

## Errores

Estas funciones siempre tienen éxito.

## Versiones

En la arquitectura Alpha, en lugar de las dos llamadas al sistema `getpid()` y `getppid()`, se proporciona una sola llamada `getxpid()` que devuelve el par formado por el PID propio y el PID del padre. Las funciones envoltorio `getpid()` y `getppid()` de glibc gestionan esta diferencia de forma transparente. Véase `syscall(2)` para los detalles de la asignación de registros.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

### Diferencias entre la biblioteca C y el kernel

Desde glibc 2.3.4 hasta glibc 2.24 inclusive, la función envoltorio `getpid()` de glibc almacenaba los PID en caché para evitar llamadas al sistema adicionales cuando un proceso invocaba repetidamente `getpid()`. Normalmente esta caché era transparente, pero su funcionamiento correcto dependía del soporte en los envoltorios de `fork(2)`, `vfork(2)` y `clone(2)`: si una aplicación los eludía usando `syscall(2)`, una llamada a `getpid()` en el hijo devolvía un valor incorrecto (concretamente, el PID del padre). También hubo casos en que `getpid()` podía devolver un valor incorrecto incluso invocando `clone(2)` mediante el envoltorio de glibc (véase la sección FALLOS de `clone(2)`). Además, la complejidad del código de caché había sido fuente de varios errores en glibc a lo largo de los años.

Debido a estos problemas, desde glibc 2.25 se ha eliminado la caché de PID: las llamadas a `getpid()` invocan siempre la llamada real al sistema en lugar de devolver un valor almacenado en caché.

## Notas

Si el padre del invocante está en un espacio de nombres `PID` diferente (ver `pid_namespaces(7)`), `getppid()` devuelve 0.

Desde el punto de vista del kernel, el PID (compartido por todos los hilos de un proceso multihilo) se conoce también a veces como identificador de grupo de hilos (TGID). Esto contrasta con el identificador de hilo del kernel (TID), que es único para cada hilo. Para más detalles, consulte `gettid(2)` y la discusión de el indicador `CLONE_THREAD` en `clone(2)`.

## Véase también

`clone(2)`, `fork(2)`, `gettid(2)`, `kill(2)`, `exec(3)`, `mkstemp(3)`, `tempnam(3)`, `tmpfile(3)`, `tmpnam(3)`, `credentials(7)`, `pid_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
