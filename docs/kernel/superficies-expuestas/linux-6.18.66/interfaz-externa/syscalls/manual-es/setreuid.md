# setreuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setreuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1983-1991, The Regents of the University of California.; Copyright 2009-2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [BSD-4-Clause-UC](licencias/BSD-4-Clause-UC.txt)

Fuente exacta: `man/man2/setreuid.2`; SHA-256 `b11767f7a0e989cb5256c750d542c81ca98d79813fa8823f6bd80c4a8f2f5301`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`setreuid, setregid` - establecer los identificadores real o efectivo (o ambos) de usuario o grupo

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

Requisitos de macros de prueba de características para glibc (véase `feature_test_macros(7)`):

`setreuid()`, `setregid()`:

```


    _XOPEN_SOURCE >= 500

        || /* Since glibc 2.19: */ _DEFAULT_SOURCE

        || /* glibc <= 2.19: */ _BSD_SOURCE
```

## Descripción

`setreuid()` establece los UID real y efectivo del proceso invocante.

Proveer un valor de -1 para el ID de usuario real o efectivo obliga al sistema a dejar ese ID sin cambios.

Los procesos no privilegiados solo pueden establecer el UID efectivo al valor del UID real, efectivo o guardado.

Los usuarios no privilegiados solo pueden establecer el UID real al valor del UID real o efectivo.

Si se establece el UID real (es decir, `ruid` no es -1) o el UID efectivo se establece a un valor distinto del UID real anterior, el UID guardado (saved set-user-ID) se establece al nuevo UID efectivo.

De manera completamente análoga, `setregid()` establece los GID real y efectivo del proceso invocante, y todo lo anterior es aplicable sustituyendo «usuario» por «grupo».

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

**Nota:** hay casos en que `setreuid()` puede fallar incluso cuando el invocante tiene UID 0; omitir la comprobación de un retorno de fallo de `setreuid()` constituye un grave error de seguridad.

## Errores

`EAGAIN`

: La llamada cambiaría el UID real del invocante (es decir, `ruid` no coincide con su UID real), pero hubo un fallo temporal al asignar las estructuras de datos necesarias del kernel.

`EAGAIN`

: `ruid` no coincide con el UID real del invocante y la llamada haría que el número de procesos con UID real `ruid` superase el límite de recursos `RLIMIT_NPROC` del invocante. Desde Linux 3.1 ya no se produce este caso de error (pero las aplicaciones robustas deberían comprobarlo); véase la descripción de `EAGAIN` en `execve(2)`.

`EINVAL`

: Uno o más identificadores de usuario o grupo de destino no son válidos en este espacio de nombres de usuario.

`EPERM`

: El proceso invocante no tiene privilegios (en Linux, carece de la capacidad necesaria en su espacio de nombres de usuario: `CAP_SETUID` para `setreuid()` o `CAP_SETGID` para `setregid()`) y se especificó un cambio distinto de: (i) intercambiar el identificador de usuario (grupo) efectivo con el real; (ii) establecer uno al valor del otro; o (iii) establecer el identificador efectivo al valor del UID (GID) guardado.

## Versiones

POSIX.1 no especifica todos los cambios de UID que Linux permite a un proceso no privilegiado. Para `setreuid()`, el UID efectivo puede igualarse al UID real o guardado, y no se especifica si los procesos no privilegiados pueden establecer el UID real al valor del UID real, efectivo o guardado. Para `setregid()`, el GID real puede cambiarse al GID guardado y el GID efectivo puede cambiarse al GID real o guardado. Los detalles precisos de los cambios permitidos varían entre implementaciones.

`POSIX.1` no hace ninguna especificación sobre el efecto de estas llamadas en el set-user-ID guardado y set-group-ID guardado.

## Estándares

`POSIX.1`-2024.

## Historia

`POSIX.1`-2001, 4.3BSD (primero aparecido en 4.2BSD).

Es posible establecer el UID (GID) efectivo al UID (GID) guardado desde Linux 1.1.37 (1.1.38), respectivamente.

Las llamadas al sistema originales `setreuid()` y `setregid()` de Linux solo admitían identificadores de usuario y grupo de 16 bits. Linux 2.4 añadió `setreuid32()` y `setregid32()` para admitir identificadores de 32 bits. Las funciones envoltorio de glibc `setreuid()` y `setregid()` gestionan transparentemente estas variaciones entre versiones del kernel.

### Diferencias entre la biblioteca C y el kernel

En el kernel, los identificadores de usuario y grupo son atributos de cada hilo. Sin embargo, POSIX exige que todos los hilos de un proceso compartan las mismas credenciales. NPTL satisface ese requisito mediante funciones envoltorio para las distintas llamadas al sistema que modifican los UID y GID de los procesos. Dichos envoltorios (incluidos los de `setreuid()` y `setregid()`) utilizan una técnica basada en señales para garantizar que cuando un hilo cambia sus credenciales, todos los demás hilos del proceso también las cambien. Véase `nptl(7)`.

## Véase también

`getgid(2)`, `getuid(2)`, `seteuid(2)`, `setgid(2)`, `setresuid(2)`, `setuid(2)`, `capabilities(7)`, `credentials(7)`, `user_namespaces(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
