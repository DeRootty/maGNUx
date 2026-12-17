# get_kernel_syms(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/get_kernel_syms.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/get_kernel_syms.2`; SHA-256 `4e10f9a3857d04268d32176484f495de783b610df282e6019fc743b7d7a6b59d`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 9; segmentos con conservación literal por fragmentos: 0.

## Nombre

`get_kernel_syms` - recuperar símbolos de kernel y módulo exportados

## Sinopsis

```
#include <linux/module.h>
```

```
[[deprecated]] int get_kernel_syms(struct kernel_sym *table);
```

## Descripción

Nota: Esta llamada al sistema está presente sólo antes de Linux 2.6.

Si `table` es `NULL`, `get_kernel_syms()` devuelve el número de símbolos disponibles para la consulta. De lo contrario, se llena en una tabla de estructuras:

```
struct kernel_sym {

    unsigned long value;

    char          name[60];
};
```

Los símbolos se intercalan con símbolos mágicos de la forma `#`*module-name* con el núcleo que tiene un nombre vacío. El valor asociado con un símbolo de esta forma es la dirección a la que se carga el módulo.

Los símbolos exportados de cada módulo siguen su etiqueta de módulo mágico y los módulos se devuelven en el reverso del orden en el que se cargaron.

## Valor de retorno

En caso de éxito, devuelve el número de símbolos copiados a `table`. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

Sólo hay una posible devolución de error:

`ENOSYS`

: `get_kernel_syms()` no es compatible en esta versión del kernel.

## Estándares

Linux.

## Historia

Retirado en Linux 2.6.

Esta llamada obsoleta del sistema no es compatible con glibc. No se proporciona ninguna declaración en cabeceras glibc, pero, a través de un quirk de historia, versiones glibc antes glibc 2.23 exportó un `ABI` para esta llamada al sistema. Por lo tanto, para utilizar esta llamada al sistema, fue suficiente para declarar manualmente la interfaz en su código; alternativamente, usted podría invocar la llamada al sistema utilizando `syscall(2)`.

## Fallos

No hay manera de indicar el tamaño del búfer asignado para `table`. Si los símbolos se han añadido al núcleo desde que el programa se preguntó para el tamaño de la tabla de símbolos, la memoria será corrompida.

La longitud de los nombres de los símbolos exportados se limita a 59 caracteres.

Debido a estas limitaciones, esta llamada al sistema se desprecata a favor de `query_module(2)` (que es en sí mismo hoy deprecated a favor de otras interfaces descritas en su página manual).

## Véase también

`create_module(2)`, `delete_module(2)`, `init_module(2)`, `query_module(2)`
