# setsid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setsid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/setsid.2`; SHA-256 `631bb1390174b0fb79bd359a5edd513c08c78d1a8bd24f42b3210896fcf9969f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setsid` — crea una sesión y establece el ID del grupo de procesos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
pid_t setsid(void);
```

## Descripción

`setsid()` crea una nueva sesión si el proceso invocante no es líder de un grupo de procesos. El invocante se convierte en líder de la nueva sesión (su ID de sesión coincide con su PID) y también en líder de un grupo de procesos nuevo dentro de dicha sesión (el ID de su grupo de procesos coincide con su PID).

El proceso invocante será el único proceso del nuevo grupo de procesos y de la nueva sesión.

Inicialmente, la nueva sesión no tiene terminal de control. Para más detalles de cómo una sesión adquiere una terminal de control, consulte `credentials(7)`.

## Valor de retorno

En caso de éxito se devuelve el (nuevo) ID de sesión del proceso invocante. En caso de error se devuelve `(pid_t) -1` y se establece `errno` para indicarlo.

## Errores

`EPERM`

: El ID del grupo de procesos de algún proceso coincide con el PID del invocante. Por tanto, en particular, `setsid()` falla si el invocante ya es líder de un grupo de procesos.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4.

## Notas

Un proceso hijo creado mediante `fork(2)` hereda el ID de sesión de su padre. El ID de sesión se conserva tras `execve(2)`.

Un líder de grupo de procesos es aquel cuyo ID de grupo de procesos coincide con su PID. Impedir que el líder de un grupo de procesos llame a `setsid()` evita que se sitúe en una sesión nueva mientras otros procesos del grupo permanecen en la sesión original; esa situación rompería la jerarquía estricta de dos niveles de sesiones y grupos de procesos. Para garantizar que `setsid()` tenga éxito, llámese a `fork(2)` y hágase que el padre termine mediante `_exit(3)`, mientras que el hijo (que por definición no puede ser líder de un grupo de procesos) llama a `setsid()`.

Si una sesión tiene un terminal de control, el indicador `CLOCAL` de ese terminal no está establecido y se produce una desconexión del terminal (hangup), se envía una señal `SIGHUP` al líder de sesión.

Si termina un proceso que es líder de sesión, se envía una señal `SIGHUP` a cada proceso del grupo de procesos en primer plano del terminal de control.

## Véase también

`setsid(1)`, `getsid(2)`, `setpgid(2)`, `setpgrp(2)`, `tcgetsid(3)`, `credentials(7)`, `sched(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
