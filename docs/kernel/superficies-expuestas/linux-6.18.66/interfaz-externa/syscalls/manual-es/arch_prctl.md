# arch_prctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/arch_prctl.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-025.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003, Andi Kleen <andi@firstfloor.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/arch_prctl.2`; SHA-256 `e2001ec74324239cf86eac6d819980bc23206beceaa09f14b674e9044fa848da`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`arch_prctl` — establecer el estado del hilo específico de la arquitectura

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

**Nota.** glibc no proporciona una función envoltorio para `arch_prctl()`, por lo que es necesario usar `syscall(2)`.

## Descripción

`arch_prctl()` establece el estado del proceso o del hilo específico de la arquitectura. `op` selecciona la operación a la que se pasa el argumento `addr`. En las operaciones de escritura, `addr` se interpreta como `unsigned long` y en las de consulta como `unsigned long *`.

### Operaciones para x86 y x86-64

`ARCH_SET_CPUID` (desde Linux 4.12) habilita (`addr != 0`) o deshabilita (`addr == 0`) la instrucción `cpuid` para el hilo invocante. Está habilitada por defecto. Si se deshabilita, cada intento de ejecutarla genera una señal `SIGSEGV`. Esta característica permite emular resultados de `cpuid` distintos de los que produciría el hardware subyacente, por ejemplo, en un entorno de paravirtualización.

El ajuste de `ARCH_SET_CPUID` se conserva tras `fork(2)` y `clone(2)`. Al ejecutar `execve(2)` se restablece el valor predeterminado, con `cpuid` habilitada.

`ARCH_GET_CPUID` (desde Linux 4.12) devuelve directamente como resultado de la llamada el estado del indicador que modifica `ARCH_SET_CPUID`. Devuelve 1 si la instrucción está habilitada y 0 si está deshabilitada. Se ignora `addr`.

### Operaciones exclusivas de x86-64

- `ARCH_SET_FS` establece en `addr` la base de 64 bits del registro `FS`.
- `ARCH_GET_FS` devuelve la base de 64 bits del registro `FS` del hilo invocante en el objeto de tipo `unsigned long` al que apunta `addr`.
- `ARCH_SET_GS` establece en `addr` la base de 64 bits del registro `GS`.
- `ARCH_GET_GS` devuelve la base de 64 bits del registro `GS` del hilo invocante en el objeto de tipo `unsigned long` al que apunta `addr`.

## Valor de retorno

En caso de éxito, `arch_prctl()` devuelve 0. En caso de error devuelve -1 y establece `errno` para indicar el error.

> Nota editorial. El original da aquí una regla general. En la descripción de `ARCH_GET_CPUID` especifica que la propia llamada devuelve 1 o 0 según el estado.

## Errores

- `EFAULT`. `addr` apunta a una dirección sin mapear o queda fuera del espacio de direcciones del proceso.
- `EINVAL`. `op` no es una operación válida.
- `ENODEV`. Se solicitó `ARCH_SET_CPUID`, pero el hardware subyacente no admite generar una excepción al ejecutar CPUID.
- `EPERM`. `addr` queda fuera del espacio de direcciones del proceso.

## Estándares

Linux/x86-64.

## Notas

Según este apartado del original, actualmente `arch_prctl()` solo está disponible en Linux/x86-64 para programas de 64 bits.

La base de 64 bits cambia al cargar un nuevo selector de segmento de 32 bits.

Algunos núcleos tienen deshabilitada la operación `ARCH_SET_GS`.

Los cambios de contexto con bases de segmento de 64 bits son bastante costosos. Como optimización, si se utiliza una dirección base TLS de 32 bits, `arch_prctl()` puede usar una entrada TLS real como si se hubiera llamado a `set_thread_area(2)`, en vez de manipular directamente el registro de base del segmento. Se puede asignar memoria en los primeros 2 GB del espacio de direcciones mediante `mmap(2)` con el indicador `MAP_32BIT`.

Debido a esa optimización, es peligroso utilizar `arch_prctl()` y `set_thread_area(2)` en el mismo hilo, ya que cada una puede sobrescribir las entradas TLS de la otra.

Es posible que la biblioteca de hilos ya esté usando `FS`. Es muy probable que los programas que utilizan directamente `ARCH_SET_FS` terminen de forma anómala.

## Véase también

`mmap(2)`, `modify_ldt(2)`, `prctl(2)`, `set_thread_area(2)`

*AMD X86-64 Programmer’s Manual*

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
