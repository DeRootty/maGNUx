# setresuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setresuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1997, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2005-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setresuid.2`; SHA-256 `bc58cd784dff5b25b98228d5743dd28d81a6310721ffa7259820b42a0ca74e3e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setresuid, setresgid` - establecer los identificadores real, efectivo y guardado de usuario o grupo

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <unistd.h>
```

```
int setresuid(uid_t ruid, uid_t euid, uid_t suid);
int setresgid(gid_t rgid, gid_t egid, gid_t sgid);
```

## Descripción

`setresuid()` establece el UID real, el UID efectivo y el UID guardado (saved set-user-ID) del proceso invocante.

Un proceso no privilegiado puede cambiar su UID real, efectivo y guardado, cada uno a uno de estos valores: el UID real, efectivo o guardado actual.

Un proceso privilegiado (en Linux, uno con la capacidad `CAP_SETUID`) puede establecer su UID real, efectivo y guardado a valores arbitrarios.

Si uno de los argumentos es igual a -1, el valor correspondiente no se cambia.

Independientemente de los cambios en el UID real, efectivo y guardado, el UID del sistema de archivos siempre se establece al mismo valor que el UID efectivo (posiblemente nuevo).

De forma completamente análoga, `setresgid()` establece el GID real, efectivo y guardado (saved set-group-ID) del invocante, y siempre modifica el GID del sistema de archivos para igualarlo al GID efectivo, con las mismas restricciones para procesos no privilegiados.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

**Nota:** hay casos en que `setresuid()` puede fallar incluso cuando el invocante tiene UID 0; omitir la comprobación de un retorno de fallo de `setresuid()` constituye un grave error de seguridad.

## Errores

`EAGAIN`

: La llamada cambiaría el UID real del invocante (es decir, `ruid` no coincide con su UID real), pero hubo un fallo temporal al asignar las estructuras de datos necesarias del kernel.

`EAGAIN`

: `ruid` no coincide con el UID real del invocante y la llamada haría que el número de procesos con UID real `ruid` superase el límite de recursos `RLIMIT_NPROC` del invocante. Desde Linux 3.1 ya no se produce este caso de error (pero las aplicaciones robustas deberían comprobarlo); véase la descripción de `EAGAIN` en `execve(2)`.

`EINVAL`

: Uno o más identificadores de usuario o grupo de destino no son válidos en este espacio de nombres de usuario.

`EPERM`

: El proceso invocante no es privilegiado (no tenía la capacidad necesaria en su espacio de nombres de usuario) y trató de cambiar los IDs a valores que no están permitidos. Para `setresuid()`, la capacidad necesaria es `CAP_SETUID`; para `setresgid()`, es `CAP_SETGID`.

## Versiones

### Diferencias entre la biblioteca C y el kernel

En el kernel, los identificadores de usuario y grupo son atributos de cada hilo. Sin embargo, POSIX exige que todos los hilos de un proceso compartan las mismas credenciales. NPTL satisface ese requisito mediante funciones envoltorio para las distintas llamadas al sistema que modifican los UID y GID de los procesos. Dichos envoltorios (incluidos los de `setresuid()` y `setresgid()`) utilizan una técnica basada en señales para garantizar que cuando un hilo cambia sus credenciales, todos los demás hilos del proceso también las cambien. Véase `nptl(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2024. Linux 2.1.44, glibc 2.3.2. HP-UX, FreeBSD.

Las llamadas al sistema originales `setresuid()` y `setresgid()` de Linux solo admitían identificadores de usuario y grupo de 16 bits. Linux 2.4 añadió `setresuid32()` y `setresgid32()` para admitir identificadores de 32 bits. Las funciones envoltorio de glibc `setresuid()` y `setresgid()` gestionan transparentemente estas variaciones entre versiones del kernel.

## Véase también

`getresuid(2)`, `getuid(2)`, `setfsgid(2)`, `setfsuid(2)`, `setreuid(2)`, `setuid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
