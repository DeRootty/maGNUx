# arch_prctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/arch_prctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Andi Kleen <andi@firstfloor.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/arch_prctl.2`; SHA-256 `e2001ec74324239cf86eac6d819980bc23206beceaa09f14b674e9044fa848da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`arch_prctl` - establecer estado de hilo específico de arquitectura

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/prctl.h>        /* Definition of ARCH_* constants */
#include <sys/syscall.h>      /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(SYS_arch_prctl, int op, unsigned long addr);
int syscall(SYS_arch_prctl, int op, unsigned long *addr);
```

`Note`: glibc no proporciona envoltura para `arch_prctl()`, necesitando el uso de `syscall(2)`.

## Descripción

`arch_prctl()` establece proceso de arquitectura o estado de hilo. `op` selecciona una operación y pasa el argumento `addr` a ella; `addr` se interpreta como un largo no firmado para las operaciones de "set", o como un *unsigned long **, para las operaciones "get".

Las funciones de x86 y x86-64 son:

`ARCH_SET_CPUID` (desde Linux 4.12)

: Activar (`addr != 0`) o desactivar (`addr == 0`) la instrucción `cpuid` para el hilo invocante. La instrucción está habilitada por defecto. Si está deshabilitada, cualquier ejecución de una instrucción `cpuid` generará una señal `SIGSEGV`. Esta función se puede utilizar para emular los resultados `cpuid` que difieren de lo que el hardware subyacente habría producido (por ejemplo, en un entorno de paravirtualización).

: El ajuste `ARCH_SET_CPUID` se conserva a través de `fork(2)` y `clone(2)` pero se reinicia al valor predeterminado (es decir, `cpuid` habilitado) en `execve(2)`.

`ARCH_GET_CPUID` (desde Linux 4.12)

: Devuelve el ajuste de el indicador manipulada por `ARCH_SET_CPUID` como resultado de la llamada al sistema (1 para habilitado, 0 para discapacitados). `addr` es ignorado.

Las subfunciones para x86-64 son solamente:

`ARCH_SET_FS`

: Establecer la base 64-bit para el registro `FS` a `addr`.

`ARCH_GET_FS`

: Devuelve el valor base 64-bit para el registro `FS` del hilo invocante en el largo no firmado apuntado a `addr`.

`ARCH_SET_GS`

: Establecer la base 64-bit para el registro `GS` a `addr`.

`ARCH_GET_GS`

: Devuelve el valor base 64-bit para el registro `GS` del hilo invocante en el largo no firmado apuntado a `addr`.

## Valor de retorno

En caso de éxito, `arch_prctl()` devuelve 0; en error, -1 es devuelto, y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: `addr` apunta a una dirección sin editar o está fuera del espacio de dirección de proceso.

`EINVAL`

: `op` no es una operación válida.

`ENODEV`

: `ARCH_SET_CPUID` fue solicitado, pero el hardware subyacente no soporta `CPUID` defectuoso.

`EPERM`

: `addr` está fuera del espacio de dirección de proceso.

## Estándares

Linux/x86-64.

## Notas

`arch_prctl()` solo se admite en programas Linux/x86-64 para 64-bit actualmente.

La base 64-bit cambia cuando se carga un nuevo selector de segmento 32-bit.

`ARCH_SET_GS` está deshabilitado en algunos núcleos.

Los conmutadores de texto para 64-bit de las bases de segmento son bastante caros. Como optimización, si se utiliza una dirección 32-bit `TLS` base, `arch_prctl()` puede utilizar una entrada `TLS` real como si se hubiera llamado `set_thread_area(2)`, en lugar de manipular el registro de base de segmento directamente. La memoria en el primer 2 GB de espacio de dirección se puede asignar utilizando `mmap(2)` con el indicador `MAP_32BIT`.

Debido a la optimización mencionada, el uso de `arch_prctl()` y `set_thread_area(2)` en el mismo hilo es peligroso, ya que pueden sobreescribir las entradas `TLS`.

`FS` puede ser utilizado ya por la biblioteca de hilo. Los programas que utilizan `ARCH_SET_FS` directamente son muy probables de estrellarse.

## Véase también

`mmap(2)`, `modify_ldt(2)`, `prctl(2)`, `set_thread_area(2)`

`AMD` `X86`-64 Manual del programador
