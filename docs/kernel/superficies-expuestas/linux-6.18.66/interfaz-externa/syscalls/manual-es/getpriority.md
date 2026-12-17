# getpriority(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getpriority.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1980-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getpriority.2`; SHA-256 `40a9e4f1533610b88c24d0fdbb59301875b186c53f8e2d70619a52157f6564b5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getpriority, setpriority` - prioridad de programación de programas de programación de inicio

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/resource.h>
```

```
int getpriority(int which, id_t who);
int setpriority(int which, id_t who, int prio);
```

## Descripción

La prioridad de programación del proceso, grupo de proceso o usuario, como indica `which` y `who` se obtiene con la llamada `getpriority()` y se establece con la llamada `setpriority()`. El atributo de proceso tratado por estas llamadas al sistema es el mismo atributo (también conocido como el valor "nice") que se trata por `nice(2)`.

El valor `which` es uno de `PRIO_PROCESS`, `PRIO_PGRP`, o `PRIO_USER`, y `who` se interpreta en relación a `which` (un identificador de proceso para `PRIO_PROCESS`, identificador de grupo de proceso para `PRIO_PGRP`, y un ID de usuario para `PRIO_USER`). Un valor cero para `who` denota (respectivamente) el proceso invocante, el grupo de proceso de identificación real,

El argumento `prio` es un valor en el rango -20 a 19 (pero véase `NOTES` abajo), con -20 siendo la prioridad más alta y 19 es la prioridad más baja. Los intentos de establecer una prioridad fuera de este rango se ajustan silenciosamente a la gama. La prioridad predeterminada es 0; los valores inferiores dan un proceso una prioridad más alta de programación.

La llamada `getpriority()` devuelve la máxima prioridad (valor numérico inferior) disfrutada por cualquiera de los procesos especificados. La llamada `setpriority()` establece las prioridades de todos los procesos especificados al valor especificado.

Tradicionalmente, sólo un proceso privilegiado podría reducir el buen valor (es decir, establecer una prioridad más alta). Sin embargo, puesto que Linux 2.6.12, un proceso no privilegiado puede disminuir el buen valor de un proceso objetivo que tiene un límite adecuado `RLIMIT_NICE` suave; ver `getrlimit(2)` para detalles.

## Valor de retorno

En caso de éxito, `getpriority()` devuelve el buen valor del hilo invocante, que puede ser un número negativo. En caso de error, devuelve -1 y establece `errno` para indicar el error.

Dado que una exitosa llamada a `getpriority()` puede devolver legítimamente el valor -1, es necesario aclarar `errno` antes de la llamada, entonces compruebe `errno` después para determinar si -1 es un error o un valor legítimo.

`setpriority()` devuelve 0 en el éxito. En el fallo, devuelve -1 y establece `errno` para indicar el error.

## Errores

`EACCES`

: El interlocutor intentó establecer un valor más bajo (es decir, una prioridad de proceso más alta), pero no tenía el privilegio requerido (en Linux: no tenía la capacidad `CAP_SYS_NICE`).

`EINVAL`

: `which` no era uno de `PRIO_PROCESS`, `PRIO_PGRP`, o `PRIO_USER`.

`EPERM`

: Se localizó un proceso, pero su ID de usuario eficaz no coincidió con el ID de usuario efectivo o real del caller, y no fue privilegiado (en Linux: no tenía la capacidad `CAP_SYS_NICE`). Pero vea `HISTORY` abajo.

`ESRCH`

: No se ha localizado ningún proceso utilizando los valores `which` y `who` especificados.

## Estándares

`POSIX.1`-2024.

## Historia

4.2BSD, SVr4, SUSv1, `POSIX.1`-2001 `XSI`.

Los detalles en la condición para `EPERM` depende del sistema. La descripción anterior es lo que `POSIX.1`-2001 dice, y parece ser seguido en todos los sistemas de sistema V. 2.6.12 requiere el ID de usuario real o efectivo del caller para que coincida con el usuario real del proceso `who` (en lugar de su ID de usuario eficaz). Linux 2.6.12 y luego requiere el ID de usuario eficaz del caller para que coincida con el ID de usuario real o efectivo del proceso `who`. Todos los sistemas `BSD`-like (SunOS 4.1.3, Ultrix 4.2, 4.3BSD, FreeBSD 4.3, OpenBSD-2.5, ...) se comportan de la misma manera que Linux 2.6.12 y más tarde.

## Notas

Para más detalles sobre el buen valor, consulte `sched(7)`.

`Note`: la adición de la función "autogrupo" en Linux 2.6.38 significa que el valor agradable ya no tiene su efecto tradicional en muchas circunstancias. Para más detalles, consulte `sched(7)`.

Un niño creado por `fork(2)` hereda el buen valor de su padre. El buen valor se conserva a través de `execve(2)`.

### Diferencias de biblioteca/canal C

La llamada al sistema de la principidad devuelve valores agradables traducidos al rango 40..1, ya que un valor negativo de retorno se interpretaría como un error. `getpriority()` traduce el valor de nuevo de acuerdo a la fórmula `unice = 20 - knice` (por eso, el 40..1 rango devuelto por el núcleo corresponde a la gama -20..19 como se ve por el espacio de usuario).

## Fallos

Según `POSIX`, el valor agradable es un ajuste por proceso. Sin embargo, bajo la implementación actual de Linux/`NPTL` de los hilos `POSIX`, el valor agradable es un atributo per-tele: diferentes hilos en el mismo proceso pueden tener diferentes valores agradables. Las aplicaciones portátiles deben evitar confiar en el comportamiento de Linux, que pueden ser hechos conformes estándares en el futuro.

## Véase también

`nice(1)`, `renice(1)`, `fork(2)`, `capabilities(7)`, `sched(7)`

`Documentation/scheduler/sched-nice-design.rst` en el árbol fuente del núcleo Linux (desde Linux 2.6.23)
