# modify_ldt(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/modify_ldt.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1995, Michael Chastain <mec@shell.portal.com>; Copyright 2015, Andrew Lutomirski <luto@kernel.org>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/modify_ldt.2`; SHA-256 `8ac1e74826f4f06067e1f432c87ba17b9b08205fa95fa343200fefa49402e083`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`modify_ldt` - obtener o establecer una entrada de la LDT por proceso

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

Nota: glibc no proporciona envoltorio para `modify_ldt()`, por lo que debe utilizarse `syscall(2)`.

## Descripción

`modify_ldt()` lee o escribe la tabla local de descriptores (LDT) de un proceso. La LDT es un array de descriptores de segmento que puede referenciar el código de usuario. Linux permite a los procesos configurar una LDT por proceso (en realidad por espacio de memoria, mm). Para más información, consúltense el Intel Software Developer's Manual o el AMD Architecture Programming Manual.

Cuando `func` es 0, `modify_ldt()` lee el `LDT` en la memoria apuntada por `ptr`. El número de bytes leídos es el menor de `bytecount` y el tamaño real de la `LDT`, aunque el kernel puede actuar como si la LDT estuviese rellenada con bytes cero adicionales al final. En caso de éxito, `modify_ldt()` devolverá el número de bytes leído.

Cuando `func` es 1 o `0x11`, `modify_ldt()` modifica la entrada `LDT` indicada por `ptr->entry_number`. `ptr` apunta a una estructura `user_desc` y `bytecount` debe ser igual al tamaño de esa estructura.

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

El campo `contents` es el tipo de segmento (datos, datos de expansión descendente, código no conforme o código conforme). Los otros campos coinciden con sus descripciones en el manual `CPU`, aunque `modify_ldt()` no puede establecer el bit "accesado" definido por hardware descrito en el manual `CPU`.

Una estructura `user_desc` se considera vacía si `read_exec_only` y `seg_not_present` valen 1 y todos los demás campos son 0. Una entrada LDT puede borrarse asignándole una `user_desc` vacía o, si `func` es 1, poniendo a 0 tanto `base` como `limit` (el campo se denomina `base_addr` en la estructura de la sinopsis).

Un segmento de código conforme (es decir, uno con `contents==3`) será rechazado si `func` es 1 o si `seg_not_present` es 0.

Cuando `func` es 2, `modify_ldt()` leerá ceros. Parece un vestigio de Linux 2.4.

## Valor de retorno

En caso de éxito, `modify_ldt()` devuelve el número real de bytes leídos (para lectura) o 0 (para escribir). En el fallo, `modify_ldt()` devuelve -1 y establece `errno` para indicar el error.

## Errores

`EFAULT`

: `ptr` apunta fuera del espacio de direcciones.

`EINVAL`

: `ptr` es 0, o `func` es 1 y `bytecount` no es igual al tamaño de la estructura `user_desc`, o `func` es 1 o `0x11` y la nueva entrada `LDT` tiene valores inválidos.

`ENOSYS`

: `func` no es 0, 1, 2, ni `0x11`.

## Estándares

Linux.

## Notas

No debería usarse `modify_ldt()` para almacenamiento local de hilo, porque ralentiza los cambios de contexto y admite un número limitado de hilos. Las bibliotecas de hilos deberían utilizar `set_thread_area(2)` o `arch_prctl(2)` en su lugar, salvo en kernels extremadamente antiguos sin estas llamadas.

El uso habitual de `modify_ldt()` es ejecutar código legado de 16 bits o código segmentado de 32 bits. No obstante, no todos los kernels permiten instalar segmentos de 16 bits.

Incluso en kernels de 64 bits, `modify_ldt()` no puede crear un segmento de código de modo largo (64 bits). El campo no documentado `lm` de `user_desc` no es útil y, pese a su nombre, no genera un segmento de modo largo.

## Fallos

En kernels de 64 bits anteriores a Linux 3.19, activar el bit `lm` de `user_desc` impide considerar vacío el descriptor. El bit no existe en las cabeceras de 32 bits, pero esos kernels defectuosos lo tienen en cuenta incluso si se activa desde un proceso de 32 bits.

## Véase también

`arch_prctl(2)`, `set_thread_area(2)`, `vm86(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
