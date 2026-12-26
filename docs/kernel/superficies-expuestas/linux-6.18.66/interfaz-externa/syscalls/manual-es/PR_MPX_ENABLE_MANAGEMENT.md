# PR_MPX_ENABLE_MANAGEMENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_MPX_ENABLE_MANAGEMENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Dave Hansen <dave.hansen@linux.intel.com>; Copyright 2014, Intel Corp.; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_MPX_ENABLE_MANAGEMENT.2const`; SHA-256 `6f27fc88b6aeffdb3b7b4828e54087fc006918e82c93914a2cea1fbc07e8509c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_MPX_ENABLE_MANAGEMENT, PR_MPX_DISABLE_MANAGEMENT` - activar o desactivar la gestión por el kernel de las extensiones de protección de memoria (MPX)

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/prctl.h>  /* Definition of PR_* constants */
#include <sys/prctl.h>
```

```
[[deprecated]] int prctl(PR_MPX_ENABLE_MANAGEMENT, 0L, 0L, 0L, 0L);
[[deprecated]] int prctl(PR_MPX_DISABLE_MANAGEMENT, 0L, 0L, 0L, 0L);
```

## Descripción

Activa o desactiva la gestión por el kernel de las tablas de límites de las extensiones de protección de memoria (MPX).

MPX es un mecanismo asistido por hardware que comprueba los límites de los punteros. Consta de registros que almacenan información de límites y de prefijos especiales que indican a la CPU en qué instrucciones debe aplicarlos. El número de registros es limitado; cuando hay más punteros que registros, su contenido debe volcarse en unas tablas, llamadas tablas de límites. Las operaciones MPX de `prctl()` controlan si el kernel gestiona su asignación y liberación.

Cuando la gestión está activada, el kernel se encarga de asignar y liberar las tablas de límites. Intercepta las excepciones #BR que resultan del primer uso de una tabla de límites ausente; en vez de entregar la excepción al espacio de usuario, asigna la tabla y rellena el directorio de límites con la ubicación de la nueva tabla. Para liberarlas, comprueba si existen tablas de límites para memoria no asignada y, si existen, las libera.

Antes de activar la gestión de MPX mediante `PR_MPX_ENABLE_MANAGEMENT`, la aplicación debe haber asignado un búfer en el espacio de usuario al directorio de límites y haber puesto la ubicación del directorio en el registro `bndcfgu`.

Estas llamadas fallan si el `CPU` o el kernel no soporta `MPX`. El soporte de kernel para `MPX` está habilitado a través de la opción de configuración `CONFIG_X86_INTEL_MPX`. Puede comprobar si el `CPU` admite `MPX` buscando el bit `mpx` `CPUID`, como con el siguiente comando:

```
cat /proc/cpuinfo | grep ' mpx '
```

Un hilo no puede entrar ni salir del modo largo (64 bits) mientras MPX está activado.

Todos los hilos en un proceso se ven afectados por estas llamadas.

El proceso hijo de `fork(2)` hereda el estado de la gestión de MPX. Durante `execve(2)`, se restablece dicha gestión como si se hubiera llamado a `PR_MPX_DISABLE_MANAGEMENT`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

`ENXIO`

: El kernel o la CPU no admite la gestión de MPX. Compruébese que ambos admiten MPX.

## Estándares

Ninguno.

## Historia

Linux 3.19. Eliminado en Linux 5.4. Solo en x86.

Debido a la falta de soporte de cadena de herramientas, `PR_MPX_ENABLE_MANAGEMENT` y `PR_MPX_DISABLE_MANAGEMENT` no se admiten en Linux 5.4 y posteriores.

## Véase también

`prctl(2)`

Para más información sobre Intel `MPX`, consulte el archivo fuente del núcleo `Documentation/x86/intel_mpx.rst`.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
