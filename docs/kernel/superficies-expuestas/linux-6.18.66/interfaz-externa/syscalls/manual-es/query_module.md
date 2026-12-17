# query_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/query_module.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/query_module.2`; SHA-256 `e85cc091095ee58be524c0bcdc6321a027add142c856d9c207699d5a5098bfd5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`query_module` - consulta el núcleo para varias bits relacionadas con módulos

## Sinopsis

```
#include <linux/module.h>
```

```
[[deprecated]] int query_module(size_t bufsize;
                                const char *name, int which,
                                void buf[bufsize], size_t bufsize,
                                size_t *ret);
```

## Descripción

`Note`: Esta llamada al sistema está presente sólo antes de Linux 2.6.

`query_module()` solicita información del kernel sobre módulos cargables. La información devuelta se coloca en el búfer apuntado por `buf`. El callador debe especificar el tamaño de `buf` en `bufsize`. La naturaleza y el formato precisos de la información devuelta dependen de la operación especificada por `which`. Algunas operaciones requieren `name` para identificar un módulo cargado actualmente, algunas permiten `name` ser `NULL` apropiado, indicando el kernel

Los siguientes valores se pueden especificar para `which`:

`0`

: Devuelve el éxito, si el kernel admite `query_module()`. Se utiliza para sonda para la disponibilidad de la llamada al sistema.

`QM_MODULES`

: Devuelve los nombres de todos los módulos cargados. El búfer devuelto consiste en una secuencia de cadenas delimitadas nula; `ret` se establece en el número de módulos.

`QM_DEPS`

: Devuelve los nombres de todos los módulos utilizados por el módulo indicado. El búfer devuelto consiste en una secuencia de cadenas de duración nula; `ret` se establece en el número de módulos.

`QM_REFS`

: Devuelve los nombres de todos los módulos usando el módulo indicado. Esto es el inverso de `QM_DEPS`. El búfer devuelto consiste en una secuencia de cadenas null-terminated; `ret` se establece en el número de módulos.

`QM_SYMBOLS`

: Devuelve los símbolos y valores exportados por el núcleo o el módulo indicado. El búfer devuelto es una serie de estructuras del siguiente formulario

:

```
struct module_symbol {

    unsigned long value;

    unsigned long name;
};
    
```

: seguido de cadenas de duración null. El valor de `name` es el offset de caracteres de la cadena relativa al inicio de `buf`; `ret` se establece en el número de símbolos.

`QM_INFO`

: Devuelve información diversa sobre el módulo indicado. El formato de búfer de salida es:

:

```
struct module_info {

    unsigned long address;

    unsigned long size;

    unsigned long flags;
};
    
```

: `address` es la dirección del kernel en la que reside el módulo, `size` es el tamaño del módulo en bytes, y `flags` es una máscara de `MOD_RUNNING`, `MOD_AUTOCLEAN`, y así sucesivamente, que indica el estado actual del módulo (ver el archivo fuente del kernel de Linux `include/linux/module.h`). `ret` se establece en el tamaño de la estructura `module_info`.

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Al menos uno de `name`, `buf`, o `ret` estaba fuera del espacio de dirección accesible del programa.

`EINVAL`

: Invalid `which`; o `name` es `NULL` (indicando "el núcleo"), pero esto no está permitido con el valor especificado de `which`.

`ENOENT`

: No hay módulo por ese `name` existe.

`ENOSPC`

: El tamaño de la búfer era demasiado pequeño. `ret` se fija al tamaño mínimo necesario.

`ENOSYS`

: `query_module()` no es compatible en esta versión del kernel (por ejemplo, Linux 2.6 o posterior).

## Estándares

Linux.

## Versiones

Retirado en Linux 2.6.

Algunas de las informaciones que anteriormente se disponía a través de `query_module()` pueden obtenerse de `/proc/modules`, `/proc/kallsyms`, y los archivos bajo el directorio `/sys/module`.

La llamada al sistema `query_module()` no es compatible con glibc. No se proporciona ninguna declaración en cabeceras glibc, pero, a través de un quirk de historia, glibc exporta un `ABI` para esta llamada al sistema. Por lo tanto, para utilizar esta llamada al sistema, es suficiente para declarar manualmente la interfaz en su código; alternativamente, puede invocar la llamada al sistema utilizando `syscall(2)`.

## Véase también

`create_module(2)`, `delete_module(2)`, `get_kernel_syms(2)`, `init_module(2)`, `lsmod(8)`, `modinfo(8)`
