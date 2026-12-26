# setuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. La comparación contextual con el original, incluida la sinopsis y todas las secciones, se registra en el [cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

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

`setuid()` establece el UID efectivo del proceso invocante. Si el proceso es privilegiado (más precisamente, si tiene la capacidad `CAP_SETUID` en su espacio de nombres de usuario), también se establecen el UID real y el UID guardado (saved set-user-ID).

En Linux, `setuid()` se implementa como la versión POSIX con la característica `_POSIX_SAVED_IDS`. Esta permite que un programa set-user-ID (distinto de root) abandone todos sus privilegios de usuario, realice trabajo sin privilegios y luego recupere de manera segura su UID efectivo original.

Si el usuario es root o el programa es set-user-ID-root, hay que extremar la precaución: `setuid()` comprueba el UID efectivo del invocante y, si es el superusuario, establece todos los UID asociados al proceso a `uid`. Una vez hecho esto, el programa no puede recuperar los privilegios de root.

Por tanto, un programa set-user-ID-root que quiera abandonar temporalmente los privilegios de root, asumir la identidad de un usuario sin privilegios y después recuperar los privilegios de root no puede usar `setuid()`. Puede hacerlo con `seteuid(2)`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

**Nota:** hay casos en que `setuid()` puede fallar incluso si el invocante tiene UID 0; omitir la comprobación de un retorno de fallo de `setuid()` constituye un grave error de seguridad.

## Errores

`EAGAIN`

: La llamada cambiaría el UID real del invocante (es decir, `uid` no coincide con su UID real), pero hubo un fallo temporal al asignar las estructuras de datos necesarias del núcleo.

`EAGAIN`

: `uid` no coincide con el UID real del invocante y esta llamada haría que el número de procesos pertenecientes al UID real `uid` superase el límite de recursos `RLIMIT_NPROC` del invocante. Desde Linux 3.1 ya no se produce este caso de error (pero las aplicaciones robustas deberían comprobarlo); véase `EAGAIN` en `execve(2)`.

`EINVAL`

: El ID de usuario especificado en `uid` no es válido en este espacio de nombres de usuario.

`EPERM`

: El usuario no es privilegiado (Linux: no tiene la capacidad `CAP_SETUID` en su espacio de nombres de usuario) y `uid` no coincide con el UID real o el UID guardado (saved set-user-ID) del proceso invocante.

## Versiones

### Diferencias entre la biblioteca C y el kernel

En el kernel, los identificadores de usuario y de grupo son atributos de cada hilo. Sin embargo, POSIX exige que todos los hilos de un proceso compartan las mismas credenciales. La implementación de hilos NPTL satisface ese requisito proporcionando funciones envoltorio para las distintas llamadas al sistema que modifican los UID y GID de los procesos. Dichos envoltorios (incluido el de `setuid()`) emplean una técnica basada en señales para garantizar que cuando un hilo cambia sus credenciales, todos los demás hilos del proceso también cambien sus credenciales. Véase `nptl(7)` para más detalles.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, SVr4.

No es del todo compatible con la llamada 4.4BSD, que establece todos los IDs reales, guardados y efectivos de los usuarios.

La llamada original del sistema Linux `setuid()` solo soportaba 16-bit IDs de usuario. Posteriormente, Linux 2.4 agregó `setuid32()` soportando 32-bit IDs. La función glibc `setuid()` wrapper se ocupa de manera transparente de la variación entre versiones del kernel.

## Notas

Linux tiene el concepto de UID del sistema de archivos, normalmente igual al UID efectivo. La llamada `setuid()` también establece el UID del sistema de archivos del invocante. Véase `setfsuid(2)`.

Si `uid` difiere del UID efectivo anterior, se impedirá al proceso generar volcados de memoria (core dumps).

## Véase también

`getuid(2)`, `seteuid(2)`, `setfsuid(2)`, `setreuid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
