# times(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/times.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1992, Drew Eckhardt <drew@cs.colorado.edu>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/times.2`; SHA-256 `739aebca460acc683f3a18f3fce27112939cb214f98f190f1420fcb13b8e2955`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 12; segmentos con conservación literal por fragmentos: 0.

## Nombre

`times` - obtener los tiempos de proceso

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/times.h>
```

```
clock_t times(struct tms *buf);
```

## Descripción

`times()` almacena los tiempos actuales del proceso en la estructura `struct tms` a la que apunta `buf`. La estructura `struct tms` se define en `<sys/times.h>`:

```
struct tms {

    clock_t tms_utime;  /* user time */

    clock_t tms_stime;  /* system time */

    clock_t tms_cutime; /* user time of children */

    clock_t tms_cstime; /* system time of children */
};
```

El campo `tms_utime` contiene el tiempo `CPU` que se dedica a ejecutar instrucciones del proceso invocante. El campo `tms_stime` contiene el tiempo `CPU` que se pasa ejecutando dentro del núcleo mientras realiza tareas en nombre del proceso invocante.

El campo `tms_cutime` contiene la suma de los valores `tms_utime` y `tms_cutime` de todos los procesos hijo terminados por los que se ha esperado. `tms_cstime` contiene la suma de sus valores `tms_stime` y `tms_cstime`.

Los tiempos de los procesos hijo terminados (y sus descendientes) se añaden cuando `wait(2)` o `waitpid(2)` devuelve su identificador de proceso. En particular, nunca se contabilizan los tiempos de los procesos nieto por los que sus padres no esperaron.

Todos los tiempos notificados se expresan en ticks de reloj.

## Valor de retorno

`times()` devuelve el número de ticks de reloj transcurridos desde un punto arbitrario del pasado. El valor de retorno puede desbordar el intervalo representable por el tipo `clock_t`. En caso de error, `(clock_t) -1` es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `tms` apunta fuera del espacio de direcciones del proceso.

## Versiones

En Linux, el argumento `buf` se puede especificar como `NULL`, con el resultado de que `times()` simplemente devuelve un resultado de la función. Sin embargo, `POSIX` no especifica este comportamiento, y la mayoría de las implementaciones `UNIX` requieren un valor no-`NULL` para `buf`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

En POSIX.1-1996 se menciona como obsolescente el símbolo `CLK_TCK` (definido en `<time.h>`). Actualmente es obsoleto.

Antes de Linux 2.6.9, si la disposición de `SIGCHLD` se establece a `SIG_IGN`, entonces los tiempos de los procesos hijo terminados se incluyen automáticamente en los campos `tms_cstime` y `tms_cutime`, aunque `POSIX.1`-2001 dice que esto debe suceder solo si el proceso invocante espera a sus hijos mediante `wait(2)`. Esta no conformidad se rectifica en Linux 2.6.9 y más tarde.

En Linux, el “punto arbitrario del pasado” del que se mide el valor de retorno de `times()` ha variado en versiones del kernel. En Linux 2.4 y anteriormente, este punto es el momento en que se ha arrancado el sistema. Desde Linux 2.6, este punto es `(2^32/HZ) - 300` segundos antes del tiempo de arranque del sistema. Esta variabilidad en las versiones del kernel (y en las implementaciones `UNIX`), combinada con el hecho de que el valor de retorno puede rebosar el rango de `clock_t`, significa que una aplicación portátil sería prudente para evitar usar este valor. Para medir cambios en el tiempo transcurrido, use `clock_gettime(2)` en lugar.

SVr1-3 devuelve `long` y los miembros de la estructura son de tipo `time_t` aunque almacenan ticks de reloj, no segundos desde la época. V7 usó `long` para los miembros de la estructura, porque no tenía ningún tipo `time_t` todavía.

## Notas

El número de ticks de reloj por segundo se puede obtener utilizando:

```
sysconf(_SC_CLK_TCK);
```

Tenga en cuenta que `clock(3)` también devuelve un valor de tipo `clock_t`, pero este valor se mide en unidades de `CLOCKS_PER_SEC`, no los ticks de reloj usados por `times()`.

## Fallos

Una limitación de las convenciones de llamadas al sistema de Linux en algunas arquitecturas (en particular i386) significa que en Linux 2.6 hay una pequeña ventana de tiempo (41 segundos) poco después de arrancar cuando `times()` puede regresar -1, indicando falsamente que se produjo un error. El mismo problema puede ocurrir cuando el valor de retorno se desborda al rebasar el máximo representable en `clock_t`.

## Véase también

`time(1)`, `getrusage(2)`, `wait(2)`, `clock(3)`, `sysconf(3)`, `time(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
