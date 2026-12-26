# query_module(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/query_module.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-024.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 1996, Free Software Foundation, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-1.0-or-later](licencias/GPL-1.0-or-later.txt)

Fuente exacta: `man/man2/query_module.2`; SHA-256 `e85cc091095ee58be524c0bcdc6321a027add142c856d9c207699d5a5098bfd5`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`query_module` — consultar al núcleo información diversa sobre los módulos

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

**Nota.** Esta llamada al sistema solo existe en versiones anteriores a Linux 2.6.

`query_module()` solicita al núcleo información sobre los módulos cargables. La información se deposita en el búfer al que apunta `buf`. El invocante debe indicar su tamaño en `bufsize`. La naturaleza y el formato exactos de la información dependen de la operación seleccionada mediante `which`. Algunas operaciones exigen que `name` identifique un módulo cargado en ese momento. Otras admiten `NULL` en `name` para indicar el propio núcleo.

El argumento `which` admite los siguientes valores.

### 0

La operación tiene éxito si el núcleo admite `query_module()`. Sirve para comprobar si la llamada al sistema está disponible.

### QM_MODULES

Devuelve los nombres de todos los módulos cargados. El búfer contiene una secuencia de cadenas terminadas en un byte nulo y `ret` recibe el número de módulos.

### QM_DEPS

Devuelve los nombres de todos los módulos que utiliza el módulo indicado. El búfer contiene una secuencia de cadenas terminadas en un byte nulo y `ret` recibe el número de módulos.

### QM_REFS

Devuelve los nombres de todos los módulos que utilizan el módulo indicado. Es la relación inversa a `QM_DEPS`. El búfer contiene una secuencia de cadenas terminadas en un byte nulo y `ret` recibe el número de módulos.

### QM_SYMBOLS

Devuelve los símbolos y valores exportados por el núcleo o por el módulo indicado. El búfer contiene un vector de estructuras con la siguiente forma.

```
struct module_symbol {

    unsigned long value;

    unsigned long name;
};
    
```

A continuación del vector se encuentran las cadenas terminadas en un byte nulo. El campo `name` indica el desplazamiento de la cadena en caracteres desde el comienzo de `buf`. En `ret` se devuelve el número de símbolos.

### QM_INFO

Devuelve información diversa sobre el módulo indicado. El búfer de salida tiene el siguiente formato.

```
struct module_info {

    unsigned long address;

    unsigned long size;

    unsigned long flags;
};
    
```

El campo `address` indica la dirección del núcleo en la que reside el módulo, `size` representa su tamaño en bytes y `flags` es una máscara de indicadores como `MOD_RUNNING` y `MOD_AUTOCLEAN` que describe el estado actual del módulo (véase `include/linux/module.h` en las fuentes de Linux). En `ret` se devuelve el tamaño de la estructura `module_info`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. Al menos uno de los punteros `name`, `buf` o `ret` se encontraba fuera del espacio de direcciones accesible para el programa.
- `EINVAL`. El valor de `which` no es válido, o `name` es `NULL` (indica el núcleo) y el valor especificado de `which` no lo permite.
- `ENOENT`. No existe ningún módulo con el nombre indicado en `name`.
- `ENOSPC`. El búfer proporcionado era demasiado pequeño. En `ret` se devuelve el tamaño mínimo necesario.
- `ENOSYS`. Esta versión del núcleo no admite `query_module()`, como ocurre en Linux 2.6 y posteriores.

## Estándares

Linux.

## Versiones

La llamada se retiró en Linux 2.6.

Parte de la información que antes proporcionaba `query_module()` se puede obtener en `/proc/modules`, `/proc/kallsyms` y los archivos del directorio `/sys/module`.

glibc no ofrece soporte para la llamada al sistema `query_module()`. Sus cabeceras no incluyen ninguna declaración, aunque por razones históricas glibc sí exporta una ABI para esta llamada. Por ello, en sistemas que disponen de la llamada, basta con declarar manualmente la interfaz en el código para utilizarla. También se puede invocar mediante `syscall(2)`.

## Véase también

`create_module(2)`, `delete_module(2)`, `get_kernel_syms(2)`, `init_module(2)`, `lsmod(8)`, `modinfo(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
