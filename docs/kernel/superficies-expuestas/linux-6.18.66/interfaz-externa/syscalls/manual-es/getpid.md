# getpid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getpid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1993, Rickard E. Faith <faith@cs.unc.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/getpid.2`; SHA-256 `86568323c256d0ccb10789b9972eb35c16c590ca60e21d3b9dfcab48e5d079ee`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getpid, getppid` - conseguir identificación de procesos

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

`getpid()` devuelve el proceso ID (`PID`) del proceso invocante. (Esto es usado a menudo por rutinas que generan nombres de archivo temporales únicos.)

`getppid()` devuelve el ID de proceso del padre del proceso invocante. Esto será el ID del proceso que creó este proceso utilizando `fork()`, o, si ese proceso ya ha terminado, el ID del proceso al que se ha reencarnado este proceso (ya sea `init(1)` o un proceso "subreaper" definido a través de la operación `prctl(2)` `PR_SET_CHILD_SUBREAPER`).

## Errores

Estas funciones siempre tienen éxito.

## Versiones

En Alfa, en lugar de un par de `getpid()` y `getppid()` llamadas de sistema, un solo `getxpid()` sistema llamada se proporciona, que devuelve un par de `PID` y padres `PID`. El glibc `getpid()` y `getppid()` las funciones de envoltura transparentemente se ocupan de esto. `syscall(2)` para detalles sobre el registro de mapas.

## Estándares

`POSIX.1`-2024.

## Historia

4.3BSD, SVr4, `POSIX.1`-1988.

### Diferencias de biblioteca/canal C

De glibc 2.3.4 hasta e incluyendo glibc 2.24, la función de envoltura de glibc `getpid()` PIDs en caché, con el objetivo de evitar llamadas adicionales del sistema cuando un proceso llama `getpid()` Normalmente, este caché era invisible, pero su correcto funcionamiento dependía del apoyo en las funciones de envoltura para `fork(2)`, `vfork(2)`, y `clone(2)`: si una aplicación pasa por alto los envoltorios glibc para estas llamadas al sistema utilizando `syscall(2)`, entonces una llamada a `getpid()` en el niño devolvería el valor equivocado (para ser preciso: devolvería el `PID` del proceso padre). Además, hubo casos en los que `getpid()` podría devolver el valor equivocado incluso cuando invocando `clone(2)` a través de la función de envoltorio glibc. (Para una discusión de uno de estos casos, ver `BUGS` en `clone(2)`.) Además, la complejidad del código de calibching había sido la fuente de años.

Debido a los problemas mencionados, ya que glibc 2.25, se elimina el `PID` cache: llamadas a `getpid()` siempre invocan la llamada al sistema real, en lugar de devolver un valor caché.

## Notas

Si el padre del destinatario está en un espacio de nombres `PID` diferente (ver `pid_namespaces(7)`), `getppid()` devuelve 0.

Desde una perspectiva del núcleo, el `PID` (que es compartido por todos los hilos en un proceso multitelecho) es a veces también conocido como el grupo de hilo ID (`TGID`). Esto contrasta con el ID de hilo del núcleo (`TID`), que es único para cada hilo. Para más detalles, consulte `gettid(2)` y la discusión de el indicador `CLONE_THREAD` en `clone(2)`.

## Véase también

`clone(2)`, `fork(2)`, `gettid(2)`, `kill(2)`, `exec(3)`, `mkstemp(3)`, `tempnam(3)`, `tmpfile(3)`, `tmpnam(3)`, `credentials(7)`, `pid_namespaces(7)`
