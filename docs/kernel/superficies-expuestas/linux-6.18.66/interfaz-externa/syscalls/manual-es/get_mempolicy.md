# get_mempolicy(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/get_mempolicy.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003-2004, Andi Kleen <andi@firstfloor.org>; Copyright 2003-2004, SuSE Labs; Copyright 2007, Lee Schermerhorn <Lee.Schermerhorn@hp.com>; Copyright 2007, Hewlett Packard; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-var](licencias/Linux-man-pages-copyleft-var.txt)

Fuente exacta: `man/man2/get_mempolicy.2`; SHA-256 `dff370e0272acccb606101a13eb696a52d3f57a1f61f4cba13834316750157b8`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`get_mempolicy` - obtener la política de memoria NUMA de un hilo

## Biblioteca

Biblioteca de políticas NUMA (acceso a memoria no uniforme) (`libnuma`, `-lnuma`)

## Sinopsis

`#include <numaif.h>`

```
long get_mempolicy(unsigned long maxnode;
                   int *mode,
                   unsigned long nodemask[(maxnode + ULONG_WIDTH - 1)
                                          / ULONG_WIDTH],
                   unsigned long maxnode, void *addr,
                   unsigned long flags);
```

## Descripción

`get_mempolicy()` obtiene la política NUMA del hilo invocante o de una dirección de memoria, según `flags`.

Una máquina NUMA tiene controladores de memoria con diferentes distancias respecto a determinadas CPU. La política de memoria define de qué nodo se asigna memoria al hilo.

Si `flags` es 0, se devuelve información sobre la política predeterminada del hilo invocante (establecida mediante `set_mempolicy(2)`) en los búferes apuntados por `mode` y `nodemask`. Los valores devueltos pueden emplearse con `set_mempolicy(2)` para restablecer la política del hilo al estado que tenía al llamar a `get_mempolicy()`. Si `flags` es 0, `addr` debe ser `NULL`.

Si `flags` especifica `MPOL_F_MEMS_ALLOWED` (disponible desde Linux 2.6.24), se ignora `mode` y se devuelve en `nodemask` el conjunto de nodos (memorias) que el hilo puede especificar en llamadas posteriores a `mbind(2)` o `set_mempolicy(2)` (en ausencia de indicadores de modo). No se permite combinar `MPOL_F_MEMS_ALLOWED` con `MPOL_F_ADDR` ni con `MPOL_F_NODE`.

Si `flags` especifica `MPOL_F_ADDR`, se devuelve información sobre la política que gobierna la dirección de memoria indicada en `addr`. Puede diferir de la política predeterminada del hilo cuando se ha usado `mbind(2)` o alguna función auxiliar descrita en `numa(3)` para establecer la política del intervalo de memoria que contiene `addr`.

Si `mode` no es `NULL`, `get_mempolicy()` almacena el modo de la política NUMA solicitada y los posibles indicadores de modo opcionales en la ubicación apuntada por ese argumento. Si `nodemask` no es `NULL`, almacena en la ubicación a la que apunta la máscara de nodos asociada a la política. `maxnode` especifica el número de identificadores de nodo que caben en `nodemask` (el identificador de nodo máximo más uno). El valor de `maxnode` se redondea siempre a un múltiplo de `sizeof(unsigned long)*8`.

Si `flags` contiene tanto `MPOL_F_NODE` como `MPOL_F_ADDR`, `get_mempolicy()` devuelve en la ubicación apuntada por `mode` el identificador del nodo en el que está asignada la dirección `addr`. Si todavía no hay una página asignada a esa dirección, la función la asigna como si el hilo hubiera efectuado una lectura (carga) en esa dirección y devuelve el identificador del nodo en el que se asignó la página.

Si `flags` especifica `MPOL_F_NODE` pero no `MPOL_F_ADDR` y la política actual del hilo es `MPOL_INTERLEAVE` o `MPOL_WEIGHTED_INTERLEAVE`, `get_mempolicy()` devuelve en la ubicación apuntada por un argumento `mode` no nulo el identificador del próximo nodo que se utilizará para el intercalado de páginas internas del kernel asignadas por cuenta del hilo. Estas asignaciones incluyen páginas de archivos mapeados en memoria mediante `mmap(2)` con `MAP_PRIVATE` para accesos de lectura y con `MAP_SHARED` para todos los accesos.

Se reservan los demás valores de indicadores.

Para una visión general de las políticas posibles, véase `set_mempolicy(2)`.

## Valor de retorno

En caso de éxito, `get_mempolicy()` devuelve 0; en caso de error devuelve -1 y establece `errno`.

## Errores

`EFAULT`

: Parte o todo el intervalo de memoria especificado por `nodemask` y `maxnode` apunta fuera del espacio de direcciones accesible del invocante.

`EINVAL`

: El valor de `maxnode` es menor que el número de identificadores de nodo admitidos por el sistema; o `flags` especificó valores distintos de `MPOL_F_NODE` o `MPOL_F_ADDR`; o especificó `MPOL_F_ADDR` con `addr` igual a `NULL`, o no especificó `MPOL_F_ADDR` con `addr` distinto de `NULL`; o especificó `MPOL_F_NODE` sin `MPOL_F_ADDR` y la política actual del hilo no es `MPOL_INTERLEAVE` ni `MPOL_WEIGHTED_INTERLEAVE`; o especificó `MPOL_F_MEMS_ALLOWED` junto con `MPOL_F_ADDR` o `MPOL_F_NODE`. (Hay otros casos de `EINVAL`).

> Nota de cotejo: se conserva la enumeración del original roff, que también admite expresamente `MPOL_F_MEMS_ALLOWED` por sí solo en Descripción. La frase general sobre valores distintos de NODE/ADDR no debe leerse como prohibición de MEMS_ALLOWED.

## Estándares

Linux.

## Historia

Linux 2.6.7.

## Notas

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

## Véase también

`getcpu(2)`, `mbind(2)`, `mmap(2)`, `set_mempolicy(2)`, `numa(3)`, `numa(7)`, `numactl(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
