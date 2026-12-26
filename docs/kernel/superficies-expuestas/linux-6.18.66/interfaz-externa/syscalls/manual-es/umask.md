# umask(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/umask.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006-2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/umask.2`; SHA-256 `58b832af74b32b6c9746c3e857b845e5b3046771729d9daf7f23ea806e3ee91d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`umask` - establecer la máscara de modo de creación de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/stat.h>
```

```
mode_t umask(mode_t mask);
```

## Descripción

`umask()` establece la máscara de creación de modo de archivo del proceso invocante (umask) a `mask & 0777` (es decir, sólo se utilizan los bits de permiso de archivo de `mask`) y devuelve el valor anterior de la máscara.

El umask es utilizado por `open(2)`, `mkdir(2)`, y otras llamadas al sistema que crean archivos para modificar los permisos colocados en archivos o directorios recién creados. En concreto, se desactivan en el argumento `mode` de `open(2)` y `mkdir(2)` los bits de permiso establecidos en la umask.

Alternativamente, si el directorio padre tiene una ACL predeterminada (véase `acl(5)`), se ignora la umask, se hereda esa ACL, se establecen los bits de permiso a partir de la ACL heredada y se desactivan los bits de permiso ausentes en el argumento `mode`. Por ejemplo, la siguiente ACL predeterminada equivale a una umask de 022:

```
u::rwx,g::r-x,o::r-x
```

Combinando el efecto de este predeterminado `ACL` con un argumento `mode` de 0666 (`rw-rw-rw-`), los permisos de archivo resultantes serían 0644 (`rw-r--r--`).

Las constantes que deberían utilizarse para especificar `mask` se describen en `inode(7)`.

El valor predeterminado típico del proceso umask es `S_IWGRP | S_IWOTH` (octal 022). En el caso habitual donde se especifica el argumento `mode` a `open(2)` como:

```
S_IRUSR | S_IWUSR | S_IRGRP | S_IWGRP | S_IROTH | S_IWOTH
```

(octal 0666) al crear un nuevo archivo, los permisos en el archivo resultante serán:

```
S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH
```

(porque `0666 & ~022 = 0644`; es decir, `rw-r--r--`).

## Valor de retorno

Esta llamada al sistema siempre tiene éxito y el valor anterior de la máscara es devuelto.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Notas

Un proceso hijo creado mediante `fork(2)` hereda la umask de su padre. `execve(2)` no modifica la umask.

No es posible utilizar `umask()` para consultar la umask de un proceso sin cambiarla al mismo tiempo. Sería necesaria una segunda llamada a `umask()` para restablecerla. La falta de atomicidad de estos dos pasos puede provocar condiciones de carrera en programas multihilo.

Desde Linux 4.7, la umask de cualquier proceso se puede consultar mediante el campo `Umask` de `/proc/<pid>/status`. Consultar dicho campo en `/proc/self/status` permite a un proceso recuperar su umask sin modificarla al mismo tiempo.

La umask también afecta a los permisos asignados a los objetos IPC POSIX (`mq_open(3)`, `sem_open(3)`, `shm_open(3)`), las FIFO (`mkfifo(3)`) y los sockets de dominio UNIX (`unix(7)`) creados por el proceso. No afecta a los permisos asignados a los objetos IPC System V creados por el proceso mediante `msgget(2)`, `semget(2)` y `shmget(2)`.

## Véase también

`chmod(2)`, `mkdir(2)`, `open(2)`, `stat(2)`, `acl(5)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
