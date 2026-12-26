# get_kernel_syms(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/get_kernel_syms.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/get_kernel_syms.2`; SHA-256 `4e10f9a3857d04268d32176484f495de783b610df282e6019fc743b7d7a6b59d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`get_kernel_syms` - recuperar símbolos exportados del kernel y de los módulos

## Sinopsis

```
#include <linux/module.h>
```

```
[[deprecated]] int get_kernel_syms(struct kernel_sym *table);
```

## Descripción

Nota: Esta llamada al sistema está presente sólo antes de Linux 2.6.

Si `table` es `NULL`, `get_kernel_syms()` devuelve el número de símbolos disponibles para la consulta. De lo contrario, rellena una tabla de estructuras:

```
struct kernel_sym {

    unsigned long value;

    char          name[60];
};
```

Los símbolos se intercalan con símbolos especiales de la forma `#nombre-del-módulo`; en el caso del kernel el nombre está vacío. El valor asociado con un símbolo de esta forma es la dirección a la que se carga el módulo.

Los símbolos exportados de cada módulo aparecen después de su etiqueta especial de módulo, y los módulos se devuelven en orden inverso al de su carga.

## Valor de retorno

En caso de éxito, devuelve el número de símbolos copiados a `table`. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

Sólo hay una posible devolución de error:

`ENOSYS`

: `get_kernel_syms()` no está admitida en esta versión del kernel.

## Estándares

Linux.

## Historia

Retirado en Linux 2.6.

glibc no admite esta llamada obsoleta al sistema. Sus cabeceras no proporcionan ninguna declaración, aunque por una peculiaridad histórica las versiones anteriores a glibc 2.23 exportaban una ABI para ella. Para utilizarla bastaba declarar manualmente la interfaz en el código; como alternativa, podía invocarse mediante `syscall(2)`.

## Fallos

No hay manera de indicar el tamaño del búfer asignado para `table`. Si se han añadido símbolos al kernel desde que el programa consultó el tamaño de la tabla de símbolos, se corromperá la memoria.

La longitud de los nombres de los símbolos exportados se limita a 59 caracteres.

Debido a estas limitaciones, esta llamada al sistema está obsoleta en favor de `query_module(2)` (que a su vez está hoy obsoleta en favor de otras interfaces descritas en su página de manual).

## Véase también

`create_module(2)`, `delete_module(2)`, `init_module(2)`, `query_module(2)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
