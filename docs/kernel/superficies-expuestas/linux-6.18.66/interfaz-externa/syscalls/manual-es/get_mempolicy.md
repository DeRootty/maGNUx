# get_mempolicy(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/get_mempolicy.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003-2004, Andi Kleen <andi@firstfloor.org>; Copyright 2003-2004, SuSE Labs; Copyright 2007, Lee Schermerhorn <Lee.Schermerhorn@hp.com>; Copyright 2007, Hewlett Packard; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-var](licencias/Linux-man-pages-copyleft-var.txt)

Fuente exacta: `man/man2/get_mempolicy.2`; SHA-256 `dff370e0272acccb606101a13eb696a52d3f57a1f61f4cba13834316750157b8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`get_mempolicy` - recuperar `NUMA` política de memoria para un hilo

## Biblioteca

`NUMA` (Non-Uniform Memory Access) biblioteca de políticas (`libnuma`, `-lnuma`)

## Sinopsis

#include Гаumaif.h

```
long get_mempolicy(unsigned long maxnode;
                   int *mode,
                   unsigned long nodemask[(maxnode + ULONG_WIDTH - 1)
                                          / ULONG_WIDTH],
                   unsigned long maxnode, void *addr,
                   unsigned long flags);
```

## Descripción

`get_mempolicy()` recupera la política `NUMA` del hilo invocante o de una dirección de memoria, dependiendo del ajuste de `flags`.

Una máquina `NUMA` tiene diferentes controladores de memoria con diferentes distancias a CPUs específicas. La política de memoria define desde la que se asigna la memoria de nodo para el hilo.

Si `flags` se especifica como 0, luego información sobre la política predeterminada del hilo invocante (como se establece por `set_mempolicy(2)`) es devuelto, en los búferes señalados por `mode` y `nodemask`. El valor de retorno en estos argumentos puede ser utilizado para restaurar la política del hilo a su estado en el momento de la llamada a `get_mempolicy()` utilizando `set_mempolicy(2)`. Cuando `flags` es 0, `addr` debe especificarse como `NULL`.

Si `flags` especifica `MPOL_F_MEMS_ALLOWED` (disponible desde Linux 2.6.24), se ignora el argumento `mode` y se devuelve el conjunto de nodos (memorias) que se permite especificar el hilo en llamadas posteriores a `mbind(2)` o `set_mempolicy(2)` (en ausencia de indicadores de modo) en `nodemask`. No se permite combinar `MPOL_F_MEMS_ALLOWED` con `MPOL_F_ADDR` o `MPOL_F_NODE`.

Si `flags` especifica `MPOL_F_ADDR`, entonces se devuelve información sobre la política que rige la dirección de memoria dada en `addr`. Esta política puede ser diferente de la política predeterminada del hilo si `mbind(2)` o una de las funciones de ayuda descritas en `numa(3)` se ha utilizado para establecer una política para el rango de memoria que contiene `addr`.

Si `mode` argumentación no `NULL`Entonces `get_mempolicy()` almacenará el modo de política y cualquier indicador de modo opcional de la `NUMA` política en el lugar señalado por este argumento. Si `nodemask` no `NULL`, entonces la nodemasca asociada a la política se almacenará en el lugar señalado por este argumento. `maxnode` especifica el número de ID de nodos que pueden almacenarse en `nodemask`- es decir, el máximo nodo ID más uno. El valor especificado por `maxnode` siempre se redondea a un múltiplo de `sizeof(unsigned long)`8*.

Si `flags` especifica tanto `MPOL_F_NODE` como `MPOL_F_ADDR`, `get_mempolicy()` devolverá el nodo ID del nodo en el que se asigna la dirección `addr` a la ubicación señalada por `mode`. Si no se ha asignado ninguna página a la dirección especificada, `get_mempolicy()` asignará una página como si el hilo hubiera realizado un acceso (carga) a esa dirección, y devolverá el ID del nodo donde se haya asignado esa página.

Si `flags` especifica `MPOL_F_NODE`, pero no `MPOL_F_ADDR`, y la política actual del hilo es `MPOL_INTERLEAVE` o `MPOL_WEIGHTED_INTERLEAVE`Entonces `get_mempolicy()` regresará en el lugar señalado por un no-`NULL` `mode` argumentación, el ID de nodo del próximo nodo que se utilizará para la interleación de páginas internas del núcleo asignadas en nombre del hilo. Estas asignaciones incluyen páginas para archivos con memoria en los rangos de memoria de proceso mapeados usando la llamada `mmap(2)` con el indicador `MAP_PRIVATE` para accesos leídos, y en los rangos de memoria mapeados con el indicador `MAP_SHARED` para todos los accesos.

Se reservan otros valores de indicador.

Para una visión general de las posibles políticas ver `set_mempolicy(2)`.

## Valor de retorno

En caso de éxito, `get_mempolicy()` devuelve 0; en error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Parte de todo el rango de memoria especificado por `nodemask` y `maxnode` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: El valor especificado por `maxnode` es menos que el número de ID de nodos apoyados por el sistema. O `flags` valores especificados distintos de los `MPOL_F_NODE` o `MPOL_F_ADDR`; o `flags` especificada `MPOL_F_ADDR` y `addr` es `NULL`, o `flags` no especifica `MPOL_F_ADDR` y `addr` no `NULL`O, `flags` especificada `MPOL_F_NODE` pero no `MPOL_F_ADDR` y la política actual de hilos no es `MPOL_INTERLEAVE` ni `MPOL_WEIGHTED_INTERLEAVE`. O, `flags` especificó `MPOL_F_MEMS_ALLOWED` con `MPOL_F_ADDR` o `MPOL_F_NODE`. (Y hay otros `EINVAL` casos).

## Estándares

Linux.

## Historia

Linux 2.6.7.

## Notas

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

## Véase también

`getcpu(2)`, `mbind(2)`, `mmap(2)`, `set_mempolicy(2)`, `numa(3)`, `numa(7)`, `numactl(8)`
