# setpgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setpgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, Regents of the University of California.; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/setpgid.2`; SHA-256 `c721ce9975228328b1ff1e64dfd79de36abd05a5be4aafac6fc8a37b3662c18e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`setpgid, getpgid, setpgrp, getpgrp` - establecer/obtener el grupo de procesos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int setpgid(pid_t pid, pid_t pgid);
pid_t getpgid(pid_t pid);
```

```
pid_t getpgrp(void);                            /* POSIX.1 version */
[[deprecated]] pid_t getpgrp(pid_t pid);        /* BSD version */
```

```
int setpgrp(void);                              /* System V version */
[[deprecated]] int setpgrp(pid_t pid, pid_t pgid);  /* BSD version */
```

Requisitos de macros de prueba de características para glibc (ver `feature_test_macros(7)`):

`getpgid()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L
```

`setpgrp()` (`POSIX.1`):

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _SVID_SOURCE
```

`setpgrp()` (`BSD`), `getpgrp()` (`BSD`):

```


    [These are available only before glibc 2.19]

    _BSD_SOURCE &&

        ! (_POSIX_SOURCE || _POSIX_C_SOURCE || _XOPEN_SOURCE

            || _GNU_SOURCE || _SVID_SOURCE)
```

## Descripción

Todas estas interfaces están disponibles en Linux y se utilizan para obtener y establecer el identificador de grupo de procesos (PGID) de un proceso. Los métodos preferidos, especificados por POSIX.1, son `getpgrp(void)` para obtener el PGID del proceso invocante y `setpgid()` para establecer el PGID de un proceso.

`setpgid()` establece el `PGID` del proceso especificado por `pid` a `pgid`. Si `pid` es cero, entonces se utiliza el ID del proceso invocante. Si `pgid` es cero, entonces el `PGID` del proceso especificado por `pid` se hace el mismo que su ID de proceso. Si `setpgid()` se utiliza para trasladar un proceso de un grupo de proceso a otro (como hacen algunos intérpretes de órdenes al crear tuberías), ambos grupos de procesos deben formar parte de la misma sesión (ver `setsid(2)` y `credentials(7)`). En este caso, `pgid` especifica un grupo de procesos existente al que incorporarse y el identificador de sesión de ese grupo debe coincidir con el del proceso que se incorpora.

La versión `POSIX.1` de `getpgrp()`, que no tiene argumentos, devuelve el `PGID` del proceso invocante.

`getpgid()` devuelve el `PGID` del proceso especificado por `pid`. Si `pid` es cero, se utiliza el ID de proceso del proceso invocante. (Rara vez es necesario obtener el PGID de un proceso distinto del invocante; para esa tarea se prefiere `getpgrp()` de POSIX.1.)

La variante de System V de `setpgrp()`, que no tiene argumentos, es equivalente a `setpgid(0, 0)`.

La variante BSD de `setpgrp()`, que recibe los argumentos `pid` y `pgid`, es una función envoltorio que llama a

```
setpgid(pid, pgid)
```

Desde glibc 2.19, la variante BSD de `setpgrp()` ya no está expuesta por `<unistd.h>`; las llamadas deben ser reemplazadas por la llamada `setpgid()` mostrada arriba.

La variante BSD de `getpgrp()`, que recibe un único argumento `pid`, es una función envoltorio que llama a

```
getpgid(pid)
```

Desde glibc 2.19, la variante BSD de `getpgrp()` ya no está expuesta por `<unistd.h>`; debe sustituirse por llamadas a `getpgrp()` de POSIX.1, sin argumentos, si se desea obtener el PGID del invocante, o por la llamada a `getpgid()` mostrada arriba.

## Valor de retorno

En caso de éxito, `setpgid()` y `setpgrp()` devuelven cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

La variante POSIX.1 de `getpgrp()` siempre devuelve el PGID del invocante.

`getpgid()` y la variante BSD de `getpgrp()` devuelven un identificador de grupo de procesos si tienen éxito. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se intentó cambiar el PGID de un hijo del proceso invocante y el hijo ya había ejecutado `execve(2)` (`setpgid()`, `setpgrp()`).

`EINVAL`

: `pgid` es menos que 0 (`setpgid()`, `setpgrp()`).

`EPERM`

: Se intentó trasladar un proceso a un grupo de procesos en una sesión diferente, o cambiar el PGID de un hijo del proceso invocante que estaba en una sesión diferente, o cambiar el PGID de un líder de sesión (`setpgid()`, `setpgrp()`).

`EPERM`

: El grupo de proceso de destino no existe. (`setpgid()`, `setpgrp()`).

`ESRCH`

: Para `getpgid()`: `pid` no coincide con ningún proceso. Para `setpgid()`: `pid` no corresponde al proceso invocante ni a uno de sus hijos.

## Estándares

`getpgid()`

`setpgid()`

`getpgrp()` (sin args)

: `POSIX.1`-2024.

`setpgrp()`

`getpgrp()` (1 arg)

: Ninguno.

## Historia

`getpgid()`

`setpgid()`

`getpgrp()` (sin args)

: `POSIX.1`-2001.

`setpgrp()` (sin args)

: `POSIX.1`-2001. Declarada obsoleta en POSIX.1-2008. Eliminada en POSIX.1-2024.

`setpgrp()` (2 args)

`getpgrp()` (1 arg)

: 4.2BSD.

## Notas

Un proceso hijo creado mediante `fork(2)` hereda el PGID de su padre. El PGID se conserva tras `execve(2)`.

Cada grupo de procesos pertenece a una sesión, y cada proceso pertenece a la sesión de su grupo de procesos. (Ver `credentials(7)`.)

Una sesión puede tener un terminal de control. En cada instante, uno y solo uno de los grupos de procesos de la sesión puede ser el grupo en primer plano del terminal; los restantes están en segundo plano. Si el terminal genera una señal (por ejemplo, al pulsar la tecla de interrupción para generar `SIGINT`), se envía al grupo en primer plano. (Véase `termios(3type)` para los caracteres que generan señales.) Solo el grupo en primer plano puede leer del terminal mediante `read(2)`; si un grupo en segundo plano intenta hacerlo, se le envía una señal `SIGTTIN` que lo suspende. `tcgetpgrp(3)` y `tcsetpgrp(3)` obtienen y establecen el grupo en primer plano del terminal de control.

Las llamadas `setpgid()` y `getpgrp()` son utilizadas por programas como `bash(1)` para crear grupos de procesos para implementar el control de trabajos del intérprete de órdenes.

Si la terminación de un proceso deja huérfano a un grupo de procesos y algún miembro de ese grupo recién huérfano está detenido, se envía una señal `SIGHUP` seguida de una señal `SIGCONT` a cada proceso del grupo. Un grupo de proceso huérfano es uno en el que el padre de cada miembro del grupo de proceso es también miembro del grupo de proceso o es miembro de un grupo de proceso en una sesión diferente (véase también `credentials(7)`).

## Véase también

`getuid(2)`, `setsid(2)`, `tcgetpgrp(3)`, `tcsetpgrp(3)`, `termios(3type)`, `termios(7)`, `credentials(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
