# setsid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setsid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/setsid.2`; SHA-256 `631bb1390174b0fb79bd359a5edd513c08c78d1a8bd24f42b3210896fcf9969f`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setsid` - crea una sesión y establece el grupo de proceso ID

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

`setsid()` crea una nueva sesión si el proceso de convocatoria no es un líder del grupo de procesos. El proceso de convocatoria es el líder de la nueva sesión (es decir, su ID de sesión se hace igual que su ID de proceso).El proceso de convocatoria también se convierte en el líder del grupo de procesos de un nuevo grupo de proceso en la sesión (es decir, su ID de grupo de proceso se hace igual que su ID de proceso).

El proceso de convocatoria será el único proceso en el nuevo grupo de procesos y en el nuevo período de sesiones.

Inicialmente, la nueva sesión no tiene terminal de control. Para más detalles de cómo una sesión adquiere una terminal de control, consulte `credentials(7)`.

## Valor de retorno

En cuanto al éxito, se devuelve el (nueva) ID de sesión del proceso de convocatoria. En caso de error, `(pid_t) -1` es devuelto, y `errno` se establece para indicar el error.

## Errores

`EPERM`

: El grupo de proceso ID de cualquier proceso es igual a `PID` del proceso de convocatoria. Así, en particular, `setsid()` falla si el proceso invocante ya es un líder del grupo de procesos.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`2001, SVr4.

## Notas

Un niño creado a través de `fork(2)` hereda el ID de sesión de su padre. El ID de sesión se conserva a través de `execve(2)`.

Un líder del grupo de procesos es un proceso cuyo grupo de procesos ID iguala su `PID`. Dejar a un líder del grupo de procesos llamar `setsid()` impide la posibilidad de que un líder del grupo de procesos se sitúe en una nueva sesión mientras que otros procesos en el grupo de procesos permanecen en la sesión original; tal escenario rompería la estricta jerarquía de dos niveles de sesiones y grupos de procesos. Para estar seguro de que `setsid()` tendrá éxito, llame a `fork(2)` y tenga el padre `_exit(3)`, mientras que el niño (que por definición no puede ser líder del grupo de procesos) llama a `setsid()`.

Si una sesión tiene una terminal controladora, y el indicador `CLOCAL` para esa terminal no está fijada, y se produce una suspensión terminal, entonces el líder de la sesión se envía una señal `SIGHUP`.

Si un proceso que es un líder de sesión termina, entonces se envía una señal `SIGHUP` a cada proceso en el grupo de proceso de primer plano de la terminal controladora.

## Véase también

`setsid(1)`, `getsid(2)`, `setpgid(2)`, `setpgrp(2)`, `tcgetsid(3)`, `credentials(7)`, `sched(7)`
