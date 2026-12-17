# setreuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setreuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright 2009-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/setreuid.2`; SHA-256 `b11767f7a0e989cb5256c750d542c81ca98d79813fa8823f6bd80c4a8f2f5301`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setreuid, setregid` - establecer real y/o efectivo usuario o grupo ID

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <unistd.h>
```

```
int setreuid(uid_t ruid, uid_t euid);
int setregid(gid_t rgid, gid_t egid);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`setreuid()`, `setregid()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

## Descripción

`setreuid()` establece IDs de usuario reales y eficaces del proceso invocante.

Proveer un valor de -1 para el ID de usuario real o efectivo obliga al sistema a dejar ese ID sin cambios.

Los procesos no privilegiados sólo pueden configurar el ID de usuario eficaz en el ID de usuario real, el ID de usuario eficaz o el ID de usuario guardado.

Los usuarios no privilegiados sólo pueden configurar el ID de usuario real al ID de usuario real o al ID de usuario eficaz.

Si se establece el ID de usuario real (es decir, `ruid` no es -1) o el ID de usuario eficaz se establece en un valor no igual al ID de usuario real anterior, el set-user-ID se establecerá en el nuevo ID de usuario eficaz.

Completamente analógicamente, `setregid()` establece ID de grupo real y efectivo del proceso invocante, y todo lo anterior sostiene con "grupo" en lugar de "usuario".

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

`Note`: hay casos en los que `setreuid()` puede fallar incluso cuando el callador es `UID` 0; es un grave error de seguridad para omitir la comprobación para un retorno de fallos de `setreuid()`.

## Errores

`EAGAIN`

: La llamada cambiaría el verdadero `UID` del callador (es decir, `ruid` no coincide con el verdadero `UID` del callador), pero hubo un fallo temporal al asignar las estructuras de datos necesarias del núcleo.

`EAGAIN`

: `ruid` no coincide con el verdadero `UID` del callador y esta llamada traería el número de procesos pertenecientes al verdadero ID de usuario `ruid` sobre el límite de recursos `RLIMIT_NPROC` del caller. Desde Linux 3.1, este caso de error ya no ocurre (pero las aplicaciones robustas deben comprobar por este error); vea la descripción de `EAGAIN` en `execve(2)`.

`EINVAL`

: Uno o más de los ID de usuario o grupo de destino no es válido en este espacio de nombres de usuario.

`EPERM`

: El proceso invocante no es privilegiado (en Linux, no tiene la capacidad necesaria en su espacio de nombres de usuario: `CAP_SETUID` en el caso de `setreuid()`, o `CAP_SETGID` en el caso de `setregid()`) y un cambio distinto de (i) intercambio del ID de usuario efectivo (grupo) con el ID de usuario real (grupo) guardado, o (ii) establecer uno al valor del otro o (iii) establecer el valor efectivo (grupo) ID de ID para establecer el ID especificado.

## Versiones

`POSIX.1` no especifica todos los cambios `UID` que Linux permite un proceso no privatizado.Para `setreuid()`, el ID de usuario eficaz puede ser hecho igual que el ID de usuario real o el ID de usuario guardado, y no es especificado si los procesos no privatizados pueden establecer el ID de usuario real, el ID de usuario efectivo o el ID de usuario guardado. Para `setregid()`, el ID de grupo real puede cambiarse al valor del set-group-ID guardado, y el ID de grupo efectivo puede cambiarse al valor del ID de grupo real o del conjunto-ID guardado. Los detalles precisos de lo que se permite cambiar el ID varían en las implementaciones.

`POSIX.1` no hace ninguna especificación sobre el efecto de estas llamadas en el set-user-ID guardado y set-group-ID guardado.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.3BSD (primero aparecido en 4.2BSD).

Es posible establecer el ID de usuario eficaz (grupo) al set-user-ID guardado (configurado-grupo-ID) ya que Linux 1.1.37 (1.1.38).

Las llamadas originales de Linux `setreuid()` y `setregid()` solo soportaban 16-bit IDs de usuario y grupo. Posteriormente, Linux 2.4 agregó `setreuid32()` y `setregid32()`, apoyando 32-bit IDs. Las funciones glibc `setreuid()` y `setregid()` envolvper transparentemente se ocupan de las variaciones en las versiones del kernel.

### Diferencias de biblioteca/canal C

A nivel del núcleo, los IDs de usuario y los IDs de grupo son un atributo per-thread. Sin embargo, `POSIX` requiere que todos los hilos en un proceso compartan las mismas credenciales. La implementación de hilo `NPTL` maneja los requisitos `POSIX` proporcionando funciones de envoltura para las diversas llamadas al sistema que cambian el proceso UIDs y GIDs. Estas funciones de envoltura (incluyendo las de `setreuid()` y `setregid()`) emplean una técnica basada en la señal para asegurar que cuando un hilo cambia las credenciales, todos los demás hilos del proceso también cambian sus credenciales. Para más información, consulte `nptl(7)`.

## Véase también

`getgid(2)`, `getuid(2)`, `seteuid(2)`, `setgid(2)`, `setresuid(2)`, `setuid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`
