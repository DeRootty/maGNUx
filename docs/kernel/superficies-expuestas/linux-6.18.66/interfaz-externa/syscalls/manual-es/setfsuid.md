# setfsuid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setfsuid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright 2013-2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setfsuid.2`; SHA-256 `fe7decde3f2f2898885317e5ca8524363f09b5fe9b6f5798ab0a6c1dca69fa1d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 1.

## Nombre

`setfsuid` - establecer la identidad de usuario utilizada para comprobaciones del sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/fsuid.h>
```

```
[[deprecated]] int setfsuid(uid_t fsuid);
```

## Descripción

En Linux, un proceso tiene un identificador de usuario del sistema de archivos (FSUID) y un identificador de usuario efectivo (EUID). El primero, específico de Linux, se utiliza para comprobar permisos al acceder a objetos del sistema de archivos; el segundo se utiliza en otras clases de comprobaciones de permisos (véase `credentials(7)`).

Normalmente, el FSUID de un proceso equivale a su EUID. Cada vez que cambia el EUID, el kernel iguala el FSUID al nuevo EUID. Un proceso puede hacer que ambos valores difieran utilizando `setfsuid()` para cambiar su FSUID al valor indicado en `fsuid`.

Las llamadas explícitas a `setfsuid()` y `setfsgid(2)` se utilizaban normalmente solo en programas como el servidor NFS de Linux, que necesitaban cambiar los identificadores de usuario y grupo empleados para acceder a archivos, sin modificar los identificadores reales y efectivos correspondientes. Cambiar los identificadores de usuario ordinarios de un programa como el servidor NFS constituía una vulnerabilidad, al poder exponerlo a señales no deseadas. (Sin embargo, este problema es histórico; véase más abajo.)

`setfsuid()` solo tendrá éxito si el invocante es el superusuario o si `fsuid` coincide con su identificador de usuario real, identificador de usuario efectivo, set-user-ID guardado o identificador de usuario actual del sistema de archivos.

## Valor de retorno

Tanto si tiene éxito como si falla, esta llamada devuelve el FSUID anterior del invocante.

## Estándares

Linux.

## Historia

Linux 1.2.

Cuando se introdujo esta llamada, un proceso podía enviar señales a otro con el mismo EUID. Si un proceso privilegiado cambiaba su EUID para comprobar permisos de archivo, podía hacerse vulnerable a señales enviadas por otro proceso no privilegiado con el mismo identificador. Se añadió el FSUID para permitir que un proceso cambiara su identificador a efectos de comprobación de permisos de archivo sin quedar expuesto simultáneamente a señales no deseadas. Desde Linux 2.0, las comprobaciones de permisos para señales son diferentes (véase `kill(2)`), por lo que un proceso puede cambiar su EUID sin quedar expuesto a señales de procesos no deseados. Por tanto, `setfsuid()` ya no es necesaria y debe evitarse en aplicaciones nuevas, al igual que `setfsgid(2)`.

La llamada original del sistema Linux `setfsuid()` solo admitía identificadores de usuario de 16 bits. Posteriormente, Linux 2.4 añadió `setfsuid32()`, que admite identificadores de 32 bits. La función envoltorio `setfsuid()` de glibc se ocupa de manera transparente de la variación entre versiones del kernel.

### Diferencias entre la biblioteca C y el kernel

En glibc 2.15 y versiones anteriores, si la función envoltorio determina que el argumento no puede pasarse al kernel sin truncamiento de entero (porque el kernel antiguo no admite identificadores de usuario de 32 bits), devuelve -1 y establece `errno` a `EINVAL` sin intentar la llamada al sistema.

## Fallos

No se devuelve al invocante ninguna indicación de error. Como las llamadas exitosas y fallidas devuelven el mismo valor, es imposible determinar directamente si la llamada tuvo éxito. El invocante debe examinar el valor de retorno de otra llamada, por ejemplo `setfsuid(-1)` (que siempre fallará), para averiguar si una llamada anterior a `setfsuid()` cambió el FSUID. La fuente señala que, como mínimo, debería devolverse `EPERM` cuando la llamada falla porque el invocante carece de la capacidad `CAP_SETUID`.

## Véase también

`kill(2)`, `setfsgid(2)`, `capabilities(7)`, `credentials(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
