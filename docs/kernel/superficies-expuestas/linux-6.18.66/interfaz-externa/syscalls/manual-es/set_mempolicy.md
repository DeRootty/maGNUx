# set_mempolicy(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/set_mempolicy.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003-2004, Andi Kleen <andi@firstfloor.org>; Copyright 2003-2004, SuSE GmbH; Copyright 2007, Lee Schermerhorn <Lee.Schermerhorn@hp.com>; Copyright 2007, Hewlett-Packard Development Company, L.P.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-var](licencias/Linux-man-pages-copyleft-var.txt)

Fuente exacta: `man/man2/set_mempolicy.2`; SHA-256 `a39c4df2695a24c14325f073efc0157079a02e930569deea1d6a24a7a57cc044`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`set_mempolicy` - establecer por defecto `NUMA` política de memoria para un hilo y sus hijos

## Biblioteca

`NUMA` (Non-Uniform Memory Access) biblioteca de políticas (`libnuma`, `-lnuma`)

## Sinopsis

```
#include <numaif.h>
```

```
long set_mempolicy(int mode, const unsigned long *nodemask,
                   unsigned long maxnode);
```

## Descripción

`set_mempolicy()` establece la política de memoria `NUMA` del hilo invocante, que consiste en un modo de política y cero o más nodos, a los valores especificados por los argumentos `mode`, `nodemask` y `maxnode`.

Una máquina `NUMA` tiene diferentes controladores de memoria con diferentes distancias a CPUs específicas. La política de memoria define desde la que se asigna la memoria de nodo para el hilo.

Esta llamada al sistema define la política predeterminada para el hilo. La política de hilos rige la asignación de páginas en el espacio de dirección del proceso fuera de los rangos de memoria controlados por una política más específica establecida por `mbind(2)`. La política por defecto de hilo también controla la asignación de cualquier página para archivos con memoria mapeados usando el `mmap(2)` llamada con la `MAP_PRIVATE` indicador y que sólo se leen (cargado) por el hilo y de los archivos de memoria mapeados utilizando el `mmap(2)` llamada con la `MAP_SHARED` indicador, independientemente del tipo de acceso. La política se aplica sólo cuando una nueva página se asigna para el hilo. Para la memoria anónima es cuando la página es tocada por el hilo.

El argumento `mode` debe especificar uno de `MPOL_DEFAULT`, `MPOL_BIND`, `MPOL_INTERLEAVE`, `MPOL_WEIGHTED_INTERLEAVE`, `MPOL_PREFERRED`, `MPOL_PREFERRED_MANY`, o `MPOL_LOCAL` (que se describen en detalle a continuación). Todos los modos excepto `MPOL_DEFAULT` requieren que el callador especifique el nodo o nodos a los que se aplica el modo, a través del argumento `nodemask`.

El argumento `mode` también puede incluir un indicador de modo opcional. Las indicadores de modo compatible son:

`MPOL_F_NUMA_BALANCING` (desde Linux 5.12)

: Cuando `mode` es `MPOL_BIND`, active el kernel `NUMA` balanceo para la tarea si es compatible con el kernel. Si el indicador no es compatible con el kernel, o se utiliza con `mode`s que no sean `MPOL_BIND`, -1 es devuelto y `errno` se establece a `EINVAL`.

`MPOL_F_RELATIVE_NODES` (desde Linux 2.6.26)

: Un no vacío `nodemask` especifica IDs de nodo que son relativos al conjunto de IDs de nodo permitido por el cpuset actual del proceso.

`MPOL_F_STATIC_NODES` (desde Linux 2.6.26)

: Un no vacío `nodemask` especifica los IDs de nodo físico. Linux no remapará el `nodemask` cuando el proceso se mueve a un contexto diferente de cpuset, ni cuando el conjunto de nodos permitido por el contexto actual de cpuset del proceso cambia.

`nodemask` puntos a una máscara de bits de ID de nodo que contiene hasta `maxnode` bits. El tamaño de la máscara de bits se redondea al siguiente múltiplo de tamaño (duración no firmada), pero el núcleo utilizará bits sólo hasta `maxnode`A `NULL` valor de `nodemask` o a `maxnode` valor de cero especifica el conjunto vacío de nodos. Si el valor de `maxnode` es cero, el `nodemask` argumentación es ignorada.

Cuando se requiere un `nodemask`, debe contener al menos un nodo que esté en línea, permitido por el contexto actual de cpuset del proceso, (a menos que se especifique el indicador `MPOL_F_STATIC_NODES`) y contenga memoria. Si el `MPOL_F_STATIC_NODES` se establece en `mode` y un `nodemask` requerido contiene nodos que se permiten por el contexto actual de cpuset del proceso, la política de memoria se vuelve a la asignación local. Esto invalida efectivamente la política especificada hasta que el contexto de cpuset del proceso incluya uno o más de los nodos especificados por `nodemask`.

El argumento `mode` debe incluir uno de los siguientes valores:

`MPOL_DEFAULT`

: Este modo especifica que cualquier política de memoria de hilo nodefault sea eliminada, de modo que la política de memoria "cae" a la política predeterminada del sistema. La política predeterminada del sistema es "asignación local" — es decir, asigne la memoria en el nodo de la `CPU` que activa la asignación. `nodemask` debe ser especificado como `NULL`. Si el "nodo local" no contiene memoria libre, el sistema intentará asignar la memoria de un "near".

`MPOL_BIND`

: Este modo define una política estricta que restringe la asignación de memoria a los nodos especificados en `nodemask`Si `nodemask` especifica más de un nodo, las asignaciones de página vendrán del nodo con el menor numérico de identificación de nodo primero, hasta que ese nodo no contenga memoria libre. A continuación, las asignaciones vendrán del nodo con el siguiente nodo más alto especificado en `nodemask` y así sucesivamente, hasta que ninguno de los nodos especificados contenga memoria libre. Las páginas no serán asignadas a ningún nodo especificado en el `nodemask`.

`MPOL_INTERLEAVE`

: Este modo interlee asignaciones de página a través de los nodos especificados en `nodemask` en el orden numérico de ID de nodo. Esto optimiza para ancho de banda en lugar de latencia mediante la difusión de páginas y accesos de memoria a esas páginas a través de múltiples nodos. Sin embargo, los accesos a una sola página todavía se limitarán al ancho de banda de memoria de un solo nodo.

`MPOL_WEIGHTED_INTERLEAVE` (desde Linux 6.9)

: Este modo interlee asignaciones de página a través de los nodos especificados en `nodemask` según los pesos en `/sys/kernel/mm/mempolicy/weighted_interleave`. Por ejemplo, si los bits 0, 2, y 5 se establecen `nodemask`, y el contenido de `/sys/kernel/mm/mempolicy/weighted_interleave/node0`, `/sys/`...`/node2`, y `/sys/`...`/node5` son 4, 7, y 9, respectivamente, entonces las páginas de esta región serán asignadas en nodos 0, 2, y 5 en un 4:7:9 ratio.

`MPOL_PREFERRED`

: Este modo establece el nodo preferido para la asignación. El núcleo tratará de asignar páginas de este nodo primero y caer de nuevo a los nodos "cerca de" si el nodo preferido es bajo en memoria libre. Si `nodemask` especifica más de un nodo ID, el primer nodo en la máscara será seleccionado como el nodo preferido. Si los argumentos `nodemask` y `maxnode` especifican el conjunto vacío, entonces la política especifica "la asignación local por defecto"

`MPOL_PREFERRED_MANY` (desde Linux 5.15)

: Este modo especifica una preferencia por los nodos de los que el núcleo tratará de asignar. Esto difiere de `MPOL_PREFERRED` en que acepta un conjunto de nodos contra un solo nodo. Esta política tiene como objetivo beneficiar las asignaciones de páginas donde los tipos de memoria específicos (es decir, no volátiles, de ancho de banda alto o de memoria aceleradora) son de mayor importancia que la ubicación de nodos.

`MPOL_LOCAL` (desde Linux 3.8)

: Este modo especifica "asignación local"; la memoria se asigna en el nodo del `CPU` que activa la asignación (el "nodo local"). Los argumentos `nodemask` y `maxnode` deben especificar el conjunto vacío. Si el "nodo local" es bajo en memoria libre, el núcleo tratará de asignar la memoria de otros nodos. El núcleo asignará la memoria del "nodo local" siempre que la memoria esté disponible. Si el "nodo local" no está permitido por el contexto actual del proceso de cpuset, el núcleo tratará de asignar la memoria de otros nodos. El núcleo asignará la memoria del "nodo local" cuando se permita por el contexto actual del cpuset del proceso.

La política de memoria de hilo se conserva a través de un `execve(2)`, y es heredada por hilos infantiles creados utilizando `fork(2)` o `clone(2)`.

## Valor de retorno

En caso de éxito, `set_mempolicy()` devuelve 0; en error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Parte de todo el rango de memoria especificado por `nodemask` y `maxnode` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: `mode` es inválido. O, `mode` es `MPOL_DEFAULT` y `nodemask` no está vacío, o `mode` es `MPOL_BIND` o `MPOL_INTERLEAVE` y `nodemask` está vacío. O, `maxnode` especifica más que una página vale de bits. O, `nodemask` especifica uno o más nodos ID que son mayores que el máximo admitido ID de nodo. O, ninguno de los IDs de nodo especificados por `nodemask` están en línea y permitidos por el contexto actual de cpuset del proceso, o ninguno de los nodos especificados contiene memoria. O, el argumento `mode` especificado tanto `MPOL_F_STATIC_NODES` como `MPOL_F_RELATIVE_NODES`. O, el `MPOL_F_NUMA_BALANCING` no es compatible por el kernel, o se utiliza con `mode` a diferencia de `MPOL_BIND`.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

## Estándares

Linux.

## Historia

Linux 2.6.7.

## Notas

La política de memoria no se recuerda si la página se cambia. Cuando tal página se encuentra en página, utilizará la política del hilo o rango de memoria que está en vigor en el momento en que se asigna la página.

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

## Véase también

`get_mempolicy(2)`, `getcpu(2)`, `mbind(2)`, `mmap(2)`, `numa(3)`, `cpuset(7)`, `numa(7)`, `numactl(8)`
