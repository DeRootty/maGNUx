# getpriority(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/getpriority.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1980-1991, The Regents of the University of California.; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/getpriority.2`; SHA-256 `40a9e4f1533610b88c24d0fdbb59301875b186c53f8e2d70619a52157f6564b5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`getpriority, setpriority` - obtener o establecer la prioridad de planificación de programas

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

La prioridad de planificación del proceso, grupo de procesos o usuario indicado mediante `which` y `who` se obtiene con `getpriority()` y se establece con `setpriority()`. El atributo del proceso al que se refieren estas llamadas al sistema es el mismo (también denominado valor nice) al que se refiere `nice(2)`.

`which` es uno de `PRIO_PROCESS`, `PRIO_PGRP` o `PRIO_USER`, y `who` se interpreta en función de `which` (identificador de proceso para `PRIO_PROCESS`, identificador de grupo de procesos para `PRIO_PGRP` e identificador de usuario para `PRIO_USER`). Un valor cero para `who` designa, respectivamente, el proceso invocante, el grupo de procesos del invocante o el identificador real de usuario del invocante.

El argumento `prio` toma un valor entre -20 y 19 (pero véase Notas): -20 representa la prioridad máxima y 19 la mínima. Los intentos de establecer valores fuera del intervalo se limitan silenciosamente a sus extremos. La prioridad predeterminada es 0; los valores menores otorgan al proceso una prioridad de planificación mayor.

`getpriority()` devuelve la prioridad más alta (el valor numérico menor) de cualquiera de los procesos especificados. `setpriority()` establece las prioridades de todos los procesos especificados al valor indicado.

Tradicionalmente, solo un proceso privilegiado podía reducir el valor nice (es decir, establecer una prioridad mayor). Desde Linux 2.6.12, sin embargo, un proceso no privilegiado puede reducir el valor nice de un proceso objetivo que tenga un límite blando `RLIMIT_NICE` adecuado; véase `getrlimit(2)`.

## Valor de retorno

En caso de éxito, según el original, `getpriority()` devuelve el valor nice del hilo invocante, que puede ser negativo. En caso de error devuelve -1 y establece `errno` para indicar el error.

Como una llamada a `getpriority()` que tenga éxito puede devolver legítimamente -1, es necesario poner `errno` a cero antes de llamarla y después comprobar `errno` para determinar si -1 representa un error o un valor legítimo.

`setpriority()` devuelve 0 en caso de éxito. Si falla, devuelve -1 y establece `errno` para indicar el error.

> **Reserva de cotejo:** el apartado de retorno del original menciona el hilo invocante, pero su descripción establece que la consulta devuelve la prioridad máxima (valor nice mínimo) de los procesos especificados por `which` y `who`. No debe generalizarse la frase del retorno al conjunto de consultas sin contrastar ambas secciones.

## Errores

`EACCES`

: El invocante intentó establecer un valor nice menor (es decir, una prioridad de proceso mayor), pero carecía del privilegio necesario (en Linux, de la capacidad `CAP_SYS_NICE`).

`EINVAL`

: `which` no era uno de `PRIO_PROCESS`, `PRIO_PGRP`, o `PRIO_USER`.

`EPERM`

: Se localizó un proceso, pero su identificador efectivo de usuario no coincidía ni con el identificador efectivo ni con el real del invocante, y no se disponía del privilegio necesario (en Linux, la capacidad `CAP_SYS_NICE`). Véase, no obstante, Historia.

`ESRCH`

: No se ha localizado ningún proceso utilizando los valores `which` y `who` especificados.

## Estándares

`POSIX.1`-2024.

## Historia

4.2BSD, SVr4, SUSv1, `POSIX.1`-2001 `XSI`.

Los detalles de la condición de `EPERM` dependen del sistema. La descripción anterior es la que establece POSIX.1-2001 y parece aplicarse en todos los sistemas similares a System V. Los núcleos Linux anteriores a 2.6.12 exigían que el identificador de usuario real o efectivo del invocante coincidiera con el real del proceso `who` (en lugar de su identificador efectivo). Linux 2.6.12 y posteriores exigen que el identificador de usuario efectivo del invocante coincida con el real o efectivo del proceso `who`. Todos los sistemas similares a BSD (SunOS 4.1.3, Ultrix 4.2, 4.3BSD, FreeBSD 4.3, OpenBSD-2.5, ...) se comportan del mismo modo que Linux 2.6.12 y posteriores.

## Notas

Para más información sobre el valor nice, véase `sched(7)`.

**Nota:** la incorporación de la función «autogroup» en Linux 2.6.38 significa que el valor nice ya no tiene su efecto tradicional en muchas circunstancias. Véase `sched(7)` para más detalles.

El proceso hijo creado por `fork(2)` hereda el valor nice de su padre. El valor nice se conserva al ejecutar `execve(2)`.

### Diferencias entre la biblioteca C y el núcleo

La llamada al sistema getpriority devuelve los valores nice transformados al intervalo 40..1, ya que un valor de retorno negativo se interpretaría como un error. La función envoltorio de glibc para `getpriority()` realiza la conversión inversa según la fórmula `unice = 20 - knice` (por tanto, el intervalo 40..1 devuelto por el núcleo corresponde al intervalo -20..19 visible en el espacio de usuario).

## Fallos

Según POSIX, el valor nice es una configuración por proceso. Sin embargo, en la implementación actual de hilos POSIX de Linux/NPTL, el valor nice es un atributo por hilo: distintos hilos de un mismo proceso pueden tener valores nice diferentes. Las aplicaciones portables deben evitar depender de ese comportamiento de Linux, que en el futuro podría modificarse para ajustarse al estándar.

## Véase también

`nice(1)`, `renice(1)`, `fork(2)`, `capabilities(7)`, `sched(7)`

`Documentation/scheduler/sched-nice-design.rst` en el árbol fuente del núcleo Linux (desde Linux 2.6.23)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
