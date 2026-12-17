# umask(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/umask.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006-2008, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/umask.2`; SHA-256 `58b832af74b32b6c9746c3e857b845e5b3046771729d9daf7f23ea806e3ee91d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 2.

## Nombre

`umask` - configuración de modo de archivo máscara de creación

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

`umask()` establece la máscara de creación de modo de archivo del proceso invocante (umask) a `mask` &gt; 0777 (es decir, sólo se utilizan los bits de permiso de archivo de `mask`) y devuelve el valor anterior de la máscara.

El umask es utilizado por `open(2)`, `mkdir(2)`, y otras llamadas al sistema que crean archivos para modificar los permisos colocados en archivos o directorios recién creados. Específicamente, los permisos en el umask se apagan desde el argumento `mode` a `open(2)` y `mkdir(2)`.

Alternativamente, si el directorio padre tiene un valor predeterminado `ACL` (ver `acl(5)`), se ignora el umask, se hereda el valor por defecto `ACL`, se fijan los bits de permiso basados en el `ACL` heredado, y los bits de permiso ausentes en el argumento `mode` se apagan. Por ejemplo, el siguiente default `ACL` es equivalente a un umask de 022:

```
u::rwx,g::r-x,o::r-x
```

Combinando el efecto de este predeterminado `ACL` con un argumento `mode` de 0666 (rw-rw-rw-rw-), los permisos de archivo resultantes serían 0644 (rw-r--r--).

Las constantes que deben utilizarse para especificar `mask` se describen en `inode(7)`.

El valor predeterminado típico del proceso umask es `S_IWGRP` TEN `S_IWOTH` (octal 022). En el caso habitual donde se especifica el argumento `mode` a `open(2)` como:

```
S_IRUSR | S_IWUSR | S_IRGRP | S_IWGRP | S_IROTH | S_IWOTH
```

(octal 0666) al crear un nuevo archivo, los permisos en el archivo resultante serán:

```
S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH
```

(porque 0666 & ~022 = 0644; es decir, rw-r-r-).

## Valor de retorno

Esta llamada al sistema siempre tiene éxito y el valor anterior de la máscara es devuelto.

## Estándares

`POSIX.1`-2008.

## Historia

`POSIX.1`-2001, SVr4, 4.3BSD.

## Notas

Un proceso de niño creado a través de `fork(2)` hereda el umask de su padre. El umask se deja sin cambios por `execve(2)`.

Es imposible utilizar `umask()` para buscar el umask de un proceso sin cambiarlo al mismo tiempo. Una segunda llamada a `umask()` sería entonces necesaria para restaurar el umask. La nonatomía de estos dos pasos proporciona el potencial de las razas en programas multiteleados.

Desde Linux 4.7, el umask de cualquier proceso puede ser visto a través del campo `Umask` de `/proc/`pid`/status`. Inspeccionando este campo en `/proc/self/status` permite un proceso para recuperar su umask sin al mismo tiempo cambiarlo.

El ajuste de umask también afecta los permisos asignados a `POSIX` `IPC` objetos (objetos)`mq_open(3)`, `sem_open(3)`, `shm_open(3)`, FIFOs ( )`mkfifo(3)`), y `UNIX` dominio sockets (`unix(7)`) creado por el proceso. El umask no afecta los permisos asignados al Sistema V `IPC` objetos creados por el proceso (utilizando `msgget(2)`, `semget(2)`, `shmget(2)`).

## Véase también

`chmod(2)`, `mkdir(2)`, `open(2)`, `stat(2)`, `acl(5)`
