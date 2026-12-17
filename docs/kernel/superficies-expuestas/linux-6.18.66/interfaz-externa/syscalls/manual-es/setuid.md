# setuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1994, Graeme W. Wilford <G.Wilford@ee.surrey.ac.uk>; Copyright 2010-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setuid.2`; SHA-256 `9967d763eb88face6ac89b0e0c536b2a0711f063bdc9fd15f167d65790625e5b`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 1.

## Nombre

`setuid` - Establecer la identidad del usuario

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int setuid(uid_t uid);
```

## Descripción

`setuid()` establece el ID de usuario eficaz del proceso invocante. Si el proceso invocante es privilegiado (más precisamente: si el proceso tiene la capacidad `CAP_SETUID` en su espacio de nombres de usuario), el verdadero `UID` y guardado set-user-ID también se establecen.

Bajo Linux, `setuid()` se implementa como la versión `POSIX` con la función `_POSIX_SAVED_IDS`. Esto permite un programa set-user-ID (excepto root) para dejar caer todos sus privilegios de usuario, hacer algún trabajo no privatizado, y luego reiniciar el ID de usuario eficaz original de una manera segura.

Si el usuario es root o el programa es set-user-ID-root, se debe tener cuidado especial: `setuid()` revisa el ID de usuario eficaz del caller y si es el superusuario, todos los ID de usuario relacionados con el proceso se establecen a `uid`. Después de esto ha ocurrido, es imposible que el programa recupere privilegios de raíz.

Así, un programa de usuario-ID-root que desea dejar temporalmente los privilegios de raíz, asumir la identidad de un usuario no privilegiado, y luego recuperar privilegios de raíz después no puede utilizar `setuid()`. Usted puede lograr esto con `seteuid(2)`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

`Note`: hay casos en los que `setuid()` puede fallar incluso cuando el callador es `UID` 0; es un grave error de seguridad para omitir la comprobación para un retorno de fallos de `setuid()`.

## Errores

`EAGAIN`

: La llamada cambiaría el verdadero `UID` del callador (es decir, `uid` no coincide con el verdadero `UID` del callador), pero hubo un fallo temporal al asignar las estructuras de datos necesarias del núcleo.

`EAGAIN`

: `uid` no coincide con el ID de usuario real del caller y esta llamada traería el número de procesos pertenecientes al ID de usuario real `uid` sobre el límite de recursos `RLIMIT_NPROC` del caller. Desde Linux 3.1, este caso de error ya no se produce (pero aplicaciones robustas deben verificar este error); vea la descripción de `EAGAIN` en `execve(2)`.

`EINVAL`

: El ID de usuario especificado en `uid` no es válido en este espacio de nombres de usuario.

`EPERM`

: El usuario no es privilegiado (Linux: no tiene la capacidad `CAP_SETUID` en su espacio de nombres de usuario) y `uid` no coincide con el verdadero `UID` o guarda set-user-ID del proceso invocante.

## Versiones

### Diferencias de biblioteca/canal C

A nivel del núcleo, los IDs de usuario y los IDs de grupo son un atributo per-thread. Sin embargo, `POSIX` requiere que todos los hilos en un proceso compartan las mismas credenciales. La implementación `NPTL` de hilo maneja los requisitos `POSIX` proporcionando funciones de envolver para las diversas llamadas al sistema que cambian el proceso UIDs y GIDs. Estas funciones de envolturación (incluyendo la de `setuid()`) emplean una técnica de hilo de ros de señal para asegurar que cambian las credenciales Para más información, consulte `nptl(7)`.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`2001, SVr4.

No es compatible con la llamada 4.4BSD, que establece todos los IDs reales, guardados y efectivos de los usuarios.

La llamada original del sistema Linux `setuid()` solo soportaba 16-bit IDs de usuario. Posteriormente, Linux 2.4 agregó `setuid32()` soportando 32-bit IDs. La función glibc `setuid()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

## Notas

Linux tiene el concepto de ID de usuario del sistema de archivos, normalmente igual al ID de usuario eficaz. `setuid()` call también establece el ID de usuario del sistema de archivos del proceso invocante. `setfsuid(2)`.

Si `uid` es diferente de la antigua `UID` efectiva, el proceso se prohibirá de dejar los vertederos centrales.

## Véase también

`getuid(2)`, `seteuid(2)`, `setfsuid(2)`, `setreuid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`
