# setresuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setresuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1997, Andries E. Brouwer <aeb@cwi.nl>; Copyright 2005-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setresuid.2`; SHA-256 `bc58cd784dff5b25b98228d5743dd28d81a6310721ffa7259820b42a0ca74e3e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setresuid, setresgid` - establecer real, efectivo y guardado usuario o grupo ID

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

`setresuid()` establece el ID de usuario real, el ID de usuario eficaz, y el set-user-ID guardado del proceso invocante.

Un proceso no privilegiado puede cambiar su verdadero `UID`, eficaz `UID`, y guardado set-user-ID, cada uno a uno de: el actual real `UID`, el actual efectivo `UID`, o el actual set-user-ID guardado.

Un proceso privilegiado (en Linux, uno con la capacidad `CAP_SETUID`) puede establecer su verdadero `UID`, eficaz `UID`, y guardar el sistema-usuario-ID a valores arbitrarios.

Si uno de los argumentos es igual a -1, el valor correspondiente no se cambia.

Independientemente de los cambios que se hacen al verdadero `UID`, eficaz `UID`, y guardado set-user-ID, el sistema de archivos `UID` siempre se establece al mismo valor que el (posiblemente nuevo) eficaz `UID`.

Completamente analógicamente, `setresgid()` establece el verdadero `GID`, eficaz `GID`, y guarda conjunto-grupo-ID del proceso invocante (y siempre modifica el sistema de archivos `GID` para ser el mismo que el efectivo `GID`), con las mismas restricciones para procesos no privilegiados.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

`Note`: hay casos en los que `setresuid()` puede fallar incluso cuando el callador es `UID` 0; es un grave error de seguridad para omitir la comprobación para un retorno de fallos de `setresuid()`.

## Errores

`EAGAIN`

: La llamada cambiaría el verdadero `UID` del callador (es decir, `ruid` no coincide con el verdadero `UID` del callador), pero hubo un fallo temporal al asignar las estructuras de datos necesarias del núcleo.

`EAGAIN`

: `ruid` no coincide con el verdadero `UID` del callador y esta llamada traería el número de procesos pertenecientes al verdadero ID de usuario `ruid` sobre el límite de recursos `RLIMIT_NPROC` del caller. Desde Linux 3.1, este caso de error ya no ocurre (pero las aplicaciones robustas deben comprobar por este error); vea la descripción de `EAGAIN` en `execve(2)`.

`EINVAL`

: Uno o más de los ID de usuario o grupo de destino no es válido en este espacio de nombres de usuario.

`EPERM`

: El proceso de convocatoria no es privilegiado (no tenía la capacidad necesaria en su espacio de nombres de usuario) y trató de cambiar los IDs a valores que no están permitidos. Para `setresuid()`, la capacidad necesaria es `CAP_SETUID`; para `setresgid()`, es `CAP_SETGID`.

## Versiones

### Diferencias de biblioteca/canal C

A nivel del núcleo, los IDs de usuario y los IDs de grupo son un atributo per-thread. Sin embargo, `POSIX` requiere que todos los hilos en un proceso compartan las mismas credenciales. La implementación de hilo `NPTL` maneja los requisitos `POSIX` proporcionando funciones de envoltura para las diversas llamadas al sistema que cambian el proceso UIDs y GIDs. Estas funciones de envoltura (incluyendo las de `setresuid()` y `setresgid()`) emplean una técnica basada en la señal para asegurar que cuando un hilo cambia las credenciales, todos los demás hilos del proceso también cambian sus credenciales. Para más información, consulte `nptl(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2024. Linux 2.1.44, glibc 2.3.2. HP-UX, FreeBSD.

Las llamadas originales de Linux `setresuid()` y `setresgid()` solo soportaban 16-bit IDs de usuario y grupo. Posteriormente, Linux 2.4 agregó `setresuid32()` y `setresgid32()`, apoyando 32-bit IDs. Las funciones glibc `setresuid()` y `setresgid()` envolvper transparentemente se ocupan de las variaciones en las versiones del kernel.

## Véase también

`getresuid(2)`, `getuid(2)`, `setfsgid(2)`, `setfsuid(2)`, `setreuid(2)`, `setuid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`
