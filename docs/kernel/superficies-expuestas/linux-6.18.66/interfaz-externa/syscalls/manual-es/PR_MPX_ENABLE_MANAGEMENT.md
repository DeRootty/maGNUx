# PR_MPX_ENABLE_MANAGEMENT(2const) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/PR_MPX_ENABLE_MANAGEMENT.2const) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2014, Dave Hansen <dave.hansen@linux.intel.com>; Copyright 2014, Intel Corp.; Copyright 2015, Michael Kerrisk <mtk.manpages@gmail.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2const/PR_MPX_ENABLE_MANAGEMENT.2const`; SHA-256 `6f27fc88b6aeffdb3b7b4828e54087fc006918e82c93914a2cea1fbc07e8509c`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`PR_MPX_ENABLE_MANAGEMENT, PR_MPX_DISABLE_MANAGEMENT` - habilitar o desactivar la gestión del núcleo de eXtensions de Protección de Memoria (`MPX`)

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

Activar o deshabilitar la gestión del núcleo de eXtensions de Protección de la Memoria (`MPX`) atados tablas.

`MPX` es un mecanismo asistido por hardware para realizar controles de límites en punteros. Se compone de un conjunto de registros que almacenan información de límites y un conjunto de prefijos de instrucción especiales que le dicen a `CPU` en las instrucciones que debe hacer cumplimiento de límites. Hay un número limitado de estos registros y cuando hay más punteros que los registros, su contenido debe ser "espilado" en un conjunto de tablas. Estas tablas se llaman "mesas de límites" y el control de operaciones `MPX` `prctl()` si el núcleo administra su asignación y liberación.

Cuando la gestión está habilitada, el núcleo se encargará de la asignación y la liberación de las tablas de límites. Lo hace mediante la captura de las excepciones #BR que dan como resultado el primer uso de tablas de límites perdidos y en lugar de entregar la excepción al espacio de usuario, asigna la tabla y popula el directorio de límites con la ubicación de la nueva tabla. Para la liberación, el kernel comprueba si las tablas de límites están presentes para la memoria que no se asigna, y las libera.

Antes de habilitar `MPX` administración utilizando `PR_MPX_ENABLE_MANAGEMENT`, la aplicación debe haber asignado primero un búfer de espacio-usuario para el directorio de límites y colocado la ubicación de ese directorio en el registro `bndcfgu`.

Estas llamadas fallan si el `CPU` o el kernel no soporta `MPX`. El soporte de kernel para `MPX` está habilitado a través de la opción de configuración `CONFIG_X86_INTEL_MPX`. Puede comprobar si el `CPU` admite `MPX` buscando el bit `mpx` `CPUID`, como con el siguiente comando:

```
cat /proc/cpuinfo | grep ' mpx '
```

Un hilo no puede cambiar o salir de largo (64-bit) mientras que `MPX` está habilitado.

Todos los hilos en un proceso se ven afectados por estas llamadas.

El niño de un `fork(2)` hereda el estado de `MPX` administración. Durante `execve(2)`, `MPX` administración se reinicia a un estado como si `PR_MPX_DISABLE_MANAGEMENT` hubiera sido llamado.

## Valor de retorno

En caso de éxito, 0 es devuelto. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`ENXIO`

: El núcleo o el `CPU` no admite la gestión `MPX`. Compruebe que el kernel y procesador tienen `MPX` soporte.

## Estándares

Ninguno.

## Historia

Linux 3.19. Removido en Linux 5.4. Sólo en x86.

Debido a la falta de soporte de cadena de herramientas, `PR_MPX_ENABLE_MANAGEMENT` y `PR_MPX_DISABLE_MANAGEMENT` no son compatibles en Linux 5.4 y más tarde.

## Véase también

`prctl(2)`

Para más información sobre Intel `MPX`, consulte el archivo fuente del núcleo `Documentation/x86/intel_mpx.rst`.
