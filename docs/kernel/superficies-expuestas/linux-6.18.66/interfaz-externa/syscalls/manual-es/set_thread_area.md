# set_thread_area(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/set_thread_area.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright 2015, Andrew Lutomirski <luto@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/set_thread_area.2`; SHA-256 `47d861ff2498cb4803b422815f39f42f6ad933d47eeca2ea98c92aa2e279ff15`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`get_thread_area, set_thread_area` - manipular información de almacenamiento local

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/syscall.h>     /* Definition of SYS_* constants */
#include <unistd.h>
```

```
#if defined __i386__ || defined __x86_64__
# include <asm/ldt.h>        /* Definition of struct user_desc */
```

```
int syscall(SYS_get_thread_area, struct user_desc *u_info);
int syscall(SYS_set_thread_area, struct user_desc *u_info);
```

```
#elif defined __m68k__
```

```
int syscall(SYS_get_thread_area);
int syscall(SYS_set_thread_area, unsigned long tp);
```

```
#elif defined __mips__ || defined __csky__
```

```
int syscall(SYS_set_thread_area, unsigned long addr);
```

```
#endif
```

`Note`: glibc no proporciona envolturas para estas llamadas al sistema, lo que requiere el uso de `syscall(2)`.

## Descripción

Estas llamadas proporcionan soporte específico para una implementación de almacenamiento local de hilos. Actualmente, `set_thread_area()` está disponible en m68k, `MIPS`, C-`SKY`, y x86 (tanto 32-bit como 64-bit variantes); `get_thread_area()` está disponible en m68k y x86.

En el m68k, `MIPS` y C-`SKY`, `set_thread_area()` permite almacenar un puntero arbitrario (proporcionado en el `tp` argumento en m68k y en el `addr` argumentación sobre `MIPS` y C-`SKY`) en la estructura de datos del núcleo asociada con el hilo invocante; este puntero puede ser recuperado más tarde utilizando `get_thread_area()` (véase también `NOTES` para información sobre la obtención del puntero de hilo `MIPS`).

En x86, Linux dedica tres entradas globales descriptor (`GDT`) para almacenamiento de hilo local. Para más información sobre el `GDT`, consulte el Manual de Programación de Software Intel o el Manual de Programación `AMD` Arquitectura.

Ambos de estos llamados del sistema toman un argumento que es un puntero a una estructura del siguiente tipo:

```
struct user_desc {

    unsigned int  entry_number;

    unsigned int  base_addr;

    unsigned int  limit;

    unsigned int  seg_32bit:1;

    unsigned int  contents:2;

    unsigned int  read_exec_only:1;

    unsigned int  limit_in_pages:1;

    unsigned int  seg_not_present:1;

    unsigned int  useable:1;
#ifdef __x86_64__

    unsigned int  lm:1;
#endif
};
```

`get_thread_area()` lee la entrada `GDT` indicada por `u_info->entry_number` y llena el resto de los campos en `u_info`.

`set_thread_area()` establece una entrada `TLS` en el `GDT`.

La entrada `TLS` array establecida por `set_thread_area()` corresponde al valor de `u_info->entry_number` pasado por el usuario. Si este valor está en límites, `set_thread_area()` escribe el descriptor `TLS` apuntado por `u_info` en el array `TLS` del hilo.

Cuando `set_thread_area()` se pasa un `entry_number` de -1, busca una entrada gratuita `TLS`. Si `set_thread_area()` encuentra una entrada gratuita `TLS`, el valor de `u_info->entry_number` se establece a su regreso para mostrar qué entrada fue cambiada.

A `user_desc` se considera "vacío" si `read_exec_only` y `seg_not_present` se han fijado 1 y todos los demás campos son 0. Si un descriptor "vacío" se pasa a `set_thread_area()`, el correspondiente `TLS` la entrada será limpiada. `BUGS` para más detalles.

Puesto que Linux 3.19, `set_thread_area()` no puede ser utilizado para escribir segmentos no presentes, segmentos 16-bit, o segmentos de código, aunque la limpieza de un segmento es todavía aceptable.

## Valor de retorno

En x86, estos sistemas llaman a devolver 0 sobre el éxito, y -1 en el fallo, con `errno` set para indicar el error.

En C-`SKY`, `MIPS` y m68k, `set_thread_area()` siempre regresa 0. En m68k, `get_thread_area()` devuelve el valor puntero de la zona de hilo (previamente fijado a través de `set_thread_area()`).

## Errores

`EFAULT`

: `u_info` es un puntero inválido.

`EINVAL`

: `u_info->entry_number` está fuera de límites.

`ENOSYS`

: `get_thread_area()` o `set_thread_area()` fue invocado como una llamada al sistema 64-bit.

`ESRCH`

: (`set_thread_area()`) No se puede localizar una entrada gratuita `TLS`.

## Estándares

Linux.

## Historia

`set_thread_area()`

: Linux 2.5.29.

`get_thread_area()`

: Linux 2.5.32.

## Notas

Estas llamadas al sistema son generalmente destinadas a utilizar sólo por las bibliotecas de hilo.

`arch_prctl(2)` puede interferir con `set_thread_area()` en x86. Ver `arch_prctl(2)` para más detalles. Esto no es normalmente un problema, ya que `arch_prctl(2)` es utilizado normalmente sólo por programas 64-bit.

En `MIPS`, el valor actual del puntero de área de hilo se puede obtener utilizando la instrucción:

```
rdhwr dest, $29
```

Esta instrucción trampas y es manejada por el núcleo.

## Fallos

Encendida 64-bit kernels antes de Linux 3.19, uno de los pedacitos de relleno en `user_desc`, si se establece, evitaría que el descriptor fuera considerado vacío (ver `modify_ldt(2)`). Como resultado, la única manera confiable de limpiar una `TLS` entrada es para utilizar `memset(3)` a cero todo el `user_desc` estructura, incluyendo pedacitos de relleno, y luego para establecer el `read_exec_only` y `seg_not_present` - ¡Pechos! En Linux 3.19, a `user_desc` que consiste enteramente de ceros excepto `entry_number` también se interpretará como una solicitud para limpiar una entrada `TLS`, pero esto se comporta de manera diferente en los núcleos antiguos.

Antes de Linux 3.19, los registros de segmentos DS y ES no deben hacer referencia a `TLS`s.

## Véase también

`arch_prctl(2)`, `modify_ldt(2)`, `ptrace(2)` (`PTRACE_GET_THREAD_AREA` y `PTRACE_SET_THREAD_AREA`)
