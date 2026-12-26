# set_thread_area(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/set_thread_area.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-025.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003, Free Software Foundation, Inc.; Copyright 2015, Andrew Lutomirski <luto@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/set_thread_area.2`; SHA-256 `47d861ff2498cb4803b422815f39f42f6ad933d47eeca2ea98c92aa2e279ff15`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 3.

## Nombre

`get_thread_area`, `set_thread_area` — manipular la información del almacenamiento local de hilo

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

**Nota.** glibc no proporciona funciones envoltorio para estas llamadas al sistema, por lo que es necesario usar `syscall(2)`.

## Descripción

Estas llamadas proporcionan soporte específico de cada arquitectura para implementar el almacenamiento local de hilo (TLS). Actualmente, `set_thread_area()` está disponible en m68k, MIPS, C-SKY y x86 (variantes de 32 y 64 bits). `get_thread_area()` está disponible en m68k y x86.

En m68k, MIPS y C-SKY, `set_thread_area()` permite guardar un puntero arbitrario en la estructura de datos del núcleo asociada al hilo invocante. El puntero se pasa en `tp` en m68k y en `addr` en MIPS y C-SKY. El original indica que después se puede recuperar mediante `get_thread_area()`. Véase también el apartado Notas sobre la obtención del puntero de hilo en MIPS.

> Nota editorial. El párrafo anterior agrupa tres arquitecturas, pero la sinopsis y la lista de disponibilidad solo incluyen `get_thread_area()` para m68k y x86.

En x86, Linux reserva tres entradas de la tabla global de descriptores (GDT) para el almacenamiento local de hilo. Para más información sobre la GDT, véanse el *Intel Software Developer’s Manual* o el *AMD Architecture Programming Manual*.

En x86, ambas llamadas reciben como argumento un puntero a una estructura del siguiente tipo.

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

`get_thread_area()` lee la entrada de la GDT indicada por `u_info->entry_number` y rellena los demás campos de `u_info`.

`set_thread_area()` establece una entrada TLS en la GDT. La posición del vector TLS corresponde al valor de `u_info->entry_number` proporcionado por el usuario. Si el valor está dentro de los límites, `set_thread_area()` escribe el descriptor TLS al que apunta `u_info` en el vector TLS del hilo.

Cuando se pasa -1 en `entry_number`, `set_thread_area()` busca una entrada TLS libre. Si la encuentra, al retornar deja en `u_info->entry_number` el número de la entrada modificada.

Un descriptor `user_desc` se considera «vacío» si `read_exec_only` y `seg_not_present` valen 1 y todos los demás campos valen 0. Si se pasa un descriptor vacío a `set_thread_area()`, se borra la entrada TLS correspondiente. Véase Fallos para más detalles.

Desde Linux 3.19, `set_thread_area()` no permite escribir segmentos no presentes, segmentos de 16 bits ni segmentos de código, aunque sigue siendo posible borrar un segmento.

## Valor de retorno

En x86, ambas llamadas devuelven 0 en caso de éxito. Si fallan, devuelven -1 y establecen `errno` para indicar el error.

En C-SKY, MIPS y m68k, `set_thread_area()` siempre devuelve 0. En m68k, `get_thread_area()` devuelve el valor del puntero al área del hilo establecido previamente mediante `set_thread_area()`.

## Errores

- `EFAULT`. `u_info` es un puntero inválido.
- `EINVAL`. `u_info->entry_number` está fuera de los límites.
- `ENOSYS`. Se invocó `get_thread_area()` o `set_thread_area()` como llamada al sistema de 64 bits.
- `ESRCH`. `set_thread_area()` no pudo localizar una entrada TLS libre.

## Estándares

Linux.

## Historia

`set_thread_area()`

: Linux 2.5.29.

`get_thread_area()`

: Linux 2.5.32.

## Notas

Por lo general, estas llamadas están destinadas exclusivamente a las bibliotecas de hilos.

En x86, `arch_prctl(2)` puede interferir con `set_thread_area()`. Véase `arch_prctl(2)` para más detalles. Esto no suele plantear problemas porque normalmente solo los programas de 64 bits utilizan `arch_prctl(2)`.

En MIPS se puede obtener el valor actual del puntero al área del hilo mediante la siguiente instrucción.

```
rdhwr dest, $29
```

Esta instrucción genera una excepción que atiende el núcleo.

## Fallos

En los núcleos de 64 bits anteriores a Linux 3.19, si uno de los bits de relleno de `user_desc` estaba activado, el descriptor no se consideraba vacío (véase `modify_ldt(2)`). Por ello, la única forma fiable de borrar una entrada TLS consiste en poner a cero toda la estructura `user_desc` con `memset(3)`, incluidos los bits de relleno, y activar después los bits `read_exec_only` y `seg_not_present`. En Linux 3.19, una estructura `user_desc` con todos los campos a cero salvo `entry_number` también se interpreta como una solicitud de borrado de una entrada TLS. Los núcleos anteriores se comportaban de otra manera.

Antes de Linux 3.19, los registros de segmento DS y ES no debían hacer referencia a entradas TLS.

## Véase también

`arch_prctl(2)`, `modify_ldt(2)`, `ptrace(2)` (`PTRACE_GET_THREAD_AREA` y `PTRACE_SET_THREAD_AREA`)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
