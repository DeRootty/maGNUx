# setfsgid(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/setfsgid.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Thomas K. Dyas <tdyas@eden.rutgers.edu>; Copyright 2019, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/setfsgid.2`; SHA-256 `6f08bea76b19023fbce19934a0b0a3772da0ea38e1d813a94e94a6d3ad043283`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`setfsgid` - establecer la identidad de grupo utilizada en las comprobaciones del sistema de archivos

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/fsuid.h>
```

```
[[deprecated]] int setfsgid(gid_t fsgid);
```

## Descripción

En Linux, un proceso tiene un identificador de grupo del sistema de archivos (FSGID) y un identificador de grupo efectivo (EGID). El primero, específico de Linux, se utiliza para comprobar permisos al acceder a objetos del sistema de archivos; el segundo se utiliza en otras clases de comprobaciones de permisos (véase `credentials(7)`).

Normalmente, el FSGID de un proceso tiene el mismo valor que su EGID. Cada vez que cambia el EGID, el kernel cambia también el FSGID para igualarlo al nuevo EGID. Un proceso puede hacer que ambos valores difieran utilizando `setfsgid()` para cambiar el FSGID al valor indicado en `fsgid`.

`setfsgid()` solo tendrá éxito si el invocante es el superusuario o si `fsgid` coincide con su identificador de grupo real, identificador de grupo efectivo, set-group-ID guardado o identificador de usuario actual del sistema de archivos.

**Nota de cotejo:** el original roff dice literalmente «filesystem user ID» al final de esta enumeración, pese a tratarse de una llamada que opera sobre identificadores de grupo. Se conserva esa lectura del original; esta condición concreta requiere verificación en el código del kernel antes de utilizarla como criterio de autorización.

## Valor de retorno

Tanto si tiene éxito como si falla, esta llamada devuelve el FSGID anterior del invocante.

## Estándares

Linux.

## Historia

Linux 1.2.

### Diferencias entre la biblioteca C y el kernel

En glibc 2.15 y versiones anteriores, si la función envoltorio determina que el argumento no puede pasarse al kernel sin truncamiento de entero (porque el kernel antiguo no admite identificadores de grupo de 32 bits), devuelve -1 y establece `errno` a `EINVAL` sin intentar la llamada al sistema.

## Notas

El concepto de FSGID y la llamada al sistema `setfsgid()` se introdujeron por motivos históricos que ya no son aplicables a los kernels Linux modernos. Véase `setfsuid(2)` para entender por qué hoy no es necesario utilizar `setfsuid(2)` ni `setfsgid()`.

La llamada original del sistema Linux `setfsgid()` solo admitía identificadores de grupo de 16 bits. Posteriormente, Linux 2.4 añadió `setfsgid32()`, que admite identificadores de 32 bits. La función envoltorio `setfsgid()` de glibc se ocupa de manera transparente de la variación entre versiones del kernel.

## Fallos

No se devuelve al invocante ninguna indicación de error; como las llamadas exitosas y fallidas devuelven el mismo valor, es imposible determinar directamente si la llamada tuvo éxito. El invocante debe examinar el valor de retorno de otra llamada, por ejemplo `setfsgid(-1)` (que siempre fallará), para averiguar si una llamada anterior a `setfsgid()` cambió el FSGID. La fuente señala que, como mínimo, debería devolverse `EPERM` cuando la llamada falla porque el invocante carece de la capacidad `CAP_SETGID`.

## Véase también

`kill(2)`, `setfsuid(2)`, `capabilities(7)`, `credentials(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
