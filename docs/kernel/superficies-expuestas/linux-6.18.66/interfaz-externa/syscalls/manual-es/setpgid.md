# setpgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setpgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, Regents of the University of California.; Copyright 2007, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/setpgid.2`; SHA-256 `c721ce9975228328b1ff1e64dfd79de36abd05a5be4aafac6fc8a37b3662c18e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 2.

## Nombre

`setpgid, getpgid, setpgrp, getpgrp` - grupo de proceso de configuración/get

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

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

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

Todas estas interfaces están disponibles en Linux, y se utilizan para obtener y establecer el grupo de proceso ID (`PGID`) de un proceso. Las formas preferidas, `POSIX.1`-especificadas de hacer esto son: `getpgrp`(void), para recuperar el proceso invocante `PGID`; y `setpgid()`, para establecer un proceso `PGID`.

`setpgid()` establece el `PGID` del proceso especificado por `pid` a `pgid`. Si `pid` es cero, entonces se utiliza el ID del proceso invocante. Si `pgid` es cero, entonces el `PGID` del proceso especificado por `pid` se hace el mismo que su ID de proceso. Si `setpgid()` se utiliza para trasladar un proceso de un grupo de proceso a otro (como lo hacen algunos proyectiles al crear oleoductos), ambos grupos de procesos deben formar parte de la misma sesión (ver `setsid(2)` y `credentials(7)`).En este caso, el `pgid` especifica un grupo de proceso existente a unirse y el ID de sesión de ese grupo debe coincidir con el ID de sesión del proceso de unión.

La versión `POSIX.1` de `getpgrp()`, que no tiene argumentos, devuelve el `PGID` del proceso invocante.

`getpgid()` devuelve el `PGID` del proceso especificado por `pid`. Si `pid` es cero, se utiliza el ID de proceso del proceso invocante. (Retender el `PGID` de un proceso que no sea el callador es raramente necesario, y el `POSIX.1` `getpgrp()` es preferido para esa tarea.)

El sistema V-style `setpgrp()`, que no tiene argumentos, es equivalente a `setpgid(0, 0)`.

La llamada `BSD`-specific `setpgrp()`, que toma argumentos `pid` y `pgid`, es una función de envoltura que llama

```
setpgid(pid, pgid)
```

Dado que glibc 2.19, la función `BSD`-specific `setpgrp()` ya no está expuesta por `<unistd.h>`; las llamadas deben ser reemplazadas por la llamada `setpgid()` mostrada arriba.

La llamada `BSD`-specific `getpgrp()`, que toma un solo argumento `pid`, es una función de envoltura que llama

```
getpgid(pid)
```

Como glibc 2.19, la función `BSD`-specific `getpgrp()` ya no está expuesta por `<unistd.h>`; las llamadas deben ser reemplazadas por llamadas a `POSIX.1` `getpgrp()` que no toma argumentos (si la intención es obtener el llamador `PGID`), o con la llamada `getpgid()` mostrada arriba.

## Valor de retorno

En caso de éxito, `setpgid()` y `setpgrp()` devolver cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

El `POSIX.1` `getpgrp()` siempre devuelve el `PGID` del callador.

`getpgid()`, y `BSD`-specific `getpgrp()` devuelven un grupo de proceso sobre el éxito. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EACCES`

: Se intentó cambiar el grupo de proceso de identificación de uno de los niños del proceso de convocatoria y el niño ya había realizado un `execve(2)` (`setpgid()`, `setpgrp()`).

`EINVAL`

: `pgid` es menos que 0 (`setpgid()`, `setpgrp()`).

`EPERM`

: Se intentó trasladar un proceso a un grupo de procesos en una sesión diferente, o cambiar el grupo de proceso ID de uno de los niños del proceso de convocatoria y el niño estaba en una sesión diferente, o cambiar el grupo de proceso ID de un líder de sesión (`setpgid()`, `setpgrp()`).

`EPERM`

: El grupo de proceso de destino no existe. (`setpgid()`, `setpgrp()`).

`ESRCH`

: Para `getpgid()`: `pid` no coincide con ningún proceso.Para `setpgid()`: `pid` no es el proceso invocante y no es un niño del proceso invocante.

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

: `POSIX.1`-2001. Obsoleted in `POSIX.1`-2008. Removed in `POSIX.1`-2024.

`setpgrp()` (2 args)

`getpgrp()` (1 arg)

: 4.2BSD.

## Notas

Un niño creado a través de `fork(2)` hereda el grupo de procesos de su padre ID. El `PGID` se conserva a través de un `execve(2)`.

Cada grupo de procesos es miembro de una sesión y cada proceso es miembro del período de sesiones del cual es miembro su grupo de procesos. (Ver `credentials(7)`.)

Una sesión puede tener una terminal controladora. En cualquier momento, uno (y sólo uno) de los grupos de procesos en la sesión puede ser el grupo de proceso de primer plano para el terminal; los grupos de procesos restantes están en el fondo. Si se genera una señal desde el terminal (por ejemplo, escribiendo la tecla de interrupción para generar `SIGINT`), esa señal se envía al grupo de proceso de primer plano. (Ver `termios(3type)` para una descripción de los caracteres que generan señales.) Sólo el grupo de proceso del primer plano puede `read(2)` desde el terminal; si un grupo de proceso de fondo trata de `read(2)` desde el terminal, el grupo se envía una señal `SIGTTIN`, que la suspende. Las funciones `tcgetpgrp(3)` y `tcsetpgrp(3)` se utilizan para obtener/configurar el grupo de proceso de primer plano de la terminal controladora.

Las llamadas `setpgid()` y `getpgrp()` son utilizadas por programas como `bash(1)` para crear grupos de procesos para implementar el control de trabajo de shell.

Si la terminación de un proceso hace que un grupo de proceso se hunda, y si se detiene algún miembro del grupo de proceso recién huérfano, entonces se detiene un `SIGHUP` señal seguida por una `SIGCONT` Se enviará señal a cada proceso en el grupo de proceso recién huérfano. Un grupo de proceso huérfano es uno en el que el padre de cada miembro del grupo de proceso es también miembro del grupo de proceso o es miembro de un grupo de proceso en una sesión diferente (véase también `credentials(7)`).

## Véase también

`getuid(2)`, `setsid(2)`, `tcgetpgrp(3)`, `tcsetpgrp(3)`, `termios(3type)`, `termios(7)`, `credentials(7)`
