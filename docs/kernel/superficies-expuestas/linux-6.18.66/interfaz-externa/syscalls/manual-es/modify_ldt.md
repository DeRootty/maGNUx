# modify_ldt(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/modify_ldt.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright 2015, Andrew Lutomirski <luto@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/modify_ldt.2`; SHA-256 `8ac1e74826f4f06067e1f432c87ba17b9b08205fa95fa343200fefa49402e083`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`modify_ldt` - conseguir o establecer un proceso por entrada `LDT`

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <asm/ldt.h>         /* Definition of struct user_desc */
#include <sys/syscall.h>     /* Definition of SYS_* constants */
#include <unistd.h>
```

```
int syscall(unsigned long bytecount;
            SYS_modify_ldt, int func, void ptr[bytecount],
            unsigned long bytecount);
```

`Note`: glibc no proporciona envoltura para `modify_ldt()`, necesitando el uso de `syscall(2)`.

## Descripción

`modify_ldt()` lee o escribe la tabla local descriptor (`LDT`) para un proceso. El `LDT` es una variedad de descriptores de segmento que pueden ser referenciados por código de usuario. Linux permite los procesos para configurar un proceso per-proceso (actualmente por-mm) `LDT`. Para más información sobre el `LDT`, consulte el Manual de Programación de Software Intel o el Manual de Programación `AMD` Arquitectura.

Cuando `func` es 0, `modify_ldt()` lee el `LDT` en la memoria apuntada por `ptr`. El número de bytes leídos es el menor de `bytecount` y el tamaño real de la `LDT`, aunque el núcleo puede actuar como si el `LDT` se acolcha con bytes adicionales de cero. En caso de éxito, `modify_ldt()` devolverá el número de bytes leído.

Cuando `func` es 1 o `0x11`, `modify_ldt()` modifica la entrada `LDT` indicada por `ptr->entry_number`. `ptr` puntos a una estructura `user_desc` y `bytecount` debe igualar el tamaño de esta estructura.

La estructura `user_desc` se define en `<asm/ldt.h>` como:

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
};
```

En Linux 2.4 y antes, esta estructura fue llamada `modify_ldt_ldt_s`.

El campo `contents` es el tipo de segmento (datos, datos de expansión, código no conforme o código de conformación). Los otros campos coinciden con sus descripciones en el manual `CPU`, aunque `modify_ldt()` no puede establecer el bit "accesado" definido por hardware descrito en el manual `CPU`.

A `user_desc` se considera "vacío" si `read_exec_only` y `seg_not_present` se fijan a 1 y todos los demás campos son 0. Una entrada `LDT` puede ser despejada mediante la colocación a un "vacío" `user_desc` o, si `func` es 1, estableciendo tanto `base` como `limit` a 0.

Un segmento de código de conformación (es decir, uno con `contents==3`) será rechazado si `func` es 1 o si `seg_not_present` es 0.

Cuando `func` es 2, `modify_ldt()` leerá ceros. Esto parece ser una sobra de Linux 2.4.

## Valor de retorno

En caso de éxito, `modify_ldt()` devuelve el número real de bytes leídos (para lectura) o 0 (para escribir). En el fallo, `modify_ldt()` devuelve -1 y establece `errno` para indicar el error.

## Errores

`EFAULT`

: `ptr` puntos fuera del espacio de dirección.

`EINVAL`

: `ptr` es 0, o `func` es 1 y `bytecount` no es igual al tamaño de la estructura `user_desc`, o `func` es 1 o `0x11` y la nueva entrada `LDT` tiene valores inválidos.

`ENOSYS`

: `func` no es 0, 1, 2, ni `0x11`.

## Estándares

Linux.

## Notas

`modify_ldt()` no debe ser utilizado para almacenamiento de hilo-local, ya que disminuye los interruptores de contexto y sólo admite un número limitado de hilos. Las bibliotecas de tracción deben utilizar `set_thread_area(2)` o `arch_prctl(2)` en lugar, excepto en los núcleos extremadamente viejos que no soportan esas llamadas al sistema.

El uso normal para `modify_ldt()` es ejecutar el código 16-bit o segmentado 32-bit. No todos los kernels permiten instalar segmentos 16-bit, sin embargo.

Incluso en los kernels 64-bit, `modify_ldt()` no puede ser utilizado para crear un largo modo (es decir, 64-bit) segmento de código. El campo indocumentado "lm" en `user_desc` no es útil, y, a pesar de su nombre, no resulta en un segmento de largo modo.

## Fallos

En 64-bit kernels antes de Linux 3.19, establecer el bit "lm" en `user_desc` evita que el descriptor sea considerado vacío. Tenga en cuenta que el bit "lm" no existe en los encabezados 32-bit, pero estos núcleos de buggy todavía notarán el bit incluso cuando se establece en un proceso 32-bit.

## Véase también

`arch_prctl(2)`, `set_thread_area(2)`, `vm86(2)`
