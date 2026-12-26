# mbind(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mbind.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 20-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote y observaciones sobre `maxnode`](auditoria-semantica/cotejo-directo-065.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003-2004, Andi Kleen <andi@firstfloor.org>; Copyright 2003-2004, SuSE GmbH; Copyright 2007, Lee Schermerhorn <Lee.Schermerhorn@hp.com>; Copyright 2007, Hewlett-Packard Development Company, L.P.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-var](licencias/Linux-man-pages-copyleft-var.txt)

Fuente exacta: `man/man2/mbind.2`; SHA-256 `9f4fd73e455c655d9f342a451961b5bca6f863fe1469e7b4262dbbfb3d64ed50`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 5.

## Nombre

`mbind` - establecer la política de memoria de un intervalo de direcciones

## Biblioteca

Biblioteca de políticas de acceso no uniforme a memoria (`NUMA`, Non-Uniform Memory Access) (`libnuma`, `-lnuma`)

## Sinopsis

```
#include <numaif.h>
```

```
long mbind(unsigned long size, unsigned long maxnode;
           void addr[size], unsigned long size, int mode,
           const unsigned long nodemask[(maxnode + ULONG_WIDTH - 1)
                                        / ULONG_WIDTH],
           unsigned long maxnode, unsigned int flags);
```

## Descripción

`mbind()` establece la política de memoria `NUMA` para el intervalo de `size` bytes que comienza en `addr`. La política consta de un modo y de cero o más nodos. Determina de qué nodo se obtiene la memoria.

Si el intervalo incluye una región anónima creada con `mmap(2)` y `MAP_ANONYMOUS`, o un archivo mapeado con `mmap(2)` y `MAP_PRIVATE`, la política indicada solo rige la asignación de páginas cuando la aplicación escribe en ellas. En las regiones anónimas, la primera lectura utiliza una página compartida del núcleo llena de ceros. En un archivo mapeado con `MAP_PRIVATE`, la primera lectura asigna páginas según la política del hilo que provoca la asignación. Este puede ser distinto del que llamó a `mbind()`.

En los mapeos `MAP_SHARED` del intervalo se ignora la política indicada. Las páginas se asignan según la política de memoria del hilo que provoca la asignación, que también puede ser distinto del que llamó a `mbind()`.

Si el intervalo incluye una región de memoria compartida creada con `shmget(2)` y adjuntada con `shmat(2)`, las páginas de la región anónima o compartida se asignan según la política indicada, con independencia de cuál de los procesos vinculados al segmento provoque la asignación. Si la región se creó con `SHM_HUGETLB`, la política indicada solo se aplica a las páginas enormes cuando el proceso que provoca la asignación es el que llamó a `mbind()` para esa región.

De forma predeterminada, `mbind()` solo afecta a las asignaciones nuevas. La política no afecta a las páginas a las que ya se había accedido antes de establecerla. Los indicadores `MPOL_MF_MOVE` y `MPOL_MF_MOVE_ALL`, descritos más adelante, permiten cambiar este comportamiento.

El argumento `mode` debe especificar uno de los modos `MPOL_DEFAULT`, `MPOL_BIND`, `MPOL_INTERLEAVE`, `MPOL_WEIGHTED_INTERLEAVE`, `MPOL_PREFERRED`, `MPOL_PREFERRED_MANY` o `MPOL_LOCAL`. Salvo para `MPOL_DEFAULT`, el programa debe indicar mediante `nodemask` el conjunto de nodos al que se aplica el modo. Más adelante se detalla cuándo corresponde un conjunto vacío.

El argumento `mode` también admite un indicador de modo opcional.

`MPOL_F_NUMA_BALANCING` (desde Linux 5.15)

: Con `MPOL_BIND`, activa el equilibrado de carga `NUMA` del núcleo para la tarea si el núcleo lo admite. Si el núcleo no admite el indicador o se utiliza con otro modo, la llamada devuelve -1 y establece `errno` en `EINVAL`.

`MPOL_F_STATIC_NODES` (desde Linux 2.6.26)

: Una máscara `nodemask` no vacía especifica identificadores físicos de nodo. Linux conserva la correspondencia de la máscara tanto si el hilo cambia de cpuset como si cambia el conjunto de nodos permitidos por su cpuset actual.

`MPOL_F_RELATIVE_NODES` (desde Linux 2.6.26)

: Una máscara `nodemask` no vacía especifica identificadores de nodo relativos al conjunto de identificadores permitidos por el cpuset actual del hilo.

`nodemask` apunta a una máscara de nodos de hasta `maxnode` bits. El tamaño de la máscara se redondea hacia arriba a un múltiplo de `sizeof(unsigned long)`, aunque el núcleo solo utiliza hasta `maxnode` bits. Tanto `nodemask` igual a `NULL` como `maxnode` igual a cero indican el conjunto vacío de nodos. Si `maxnode` vale cero, se ignora `nodemask`. Cuando se exige una máscara, esta debe incluir al menos un nodo en línea que tenga memoria y que el cpuset actual del hilo permita. El requisito relativo al cpuset se exceptúa si se especifica `MPOL_F_STATIC_NODES`.

El argumento `mode` debe incluir uno de los valores siguientes.

`MPOL_DEFAULT`

: Elimina cualquier política distinta de la predeterminada y restablece el comportamiento por omisión. En un intervalo al que se aplica `mbind()`, vuelve a regir la política de memoria del hilo, que se puede haber establecido con `set_mempolicy(2)`. Si esa política también es `MPOL_DEFAULT`, se aplica la predeterminada del sistema, que asigna las páginas en el nodo de la CPU que provoca la asignación. Para `MPOL_DEFAULT`, `nodemask` y `maxnode` deben indicar el conjunto vacío de nodos.

`MPOL_BIND`

: Restringe estrictamente la asignación a los nodos de `nodemask`. Si se indican varios, se elige, entre los que tienen suficiente memoria libre, el más cercano al nodo donde se origina la asignación. Nunca se asignan páginas en nodos ajenos a la máscara.

: Antes de Linux 2.6.26 se empezaba por el nodo de la máscara con el identificador numérico más bajo. Cuando se agotaba su memoria libre, se pasaba al siguiente en orden ascendente y así sucesivamente hasta agotar la memoria libre de todos los nodos indicados.

`MPOL_INTERLEAVE`

: Intercala las asignaciones de páginas entre los nodos de `nodemask`. Al repartir las páginas y los accesos entre varios nodos, se da prioridad al ancho de banda sobre la latencia. Para que resulte eficaz, el área debe ser de al menos 1 MB y el patrón de acceso bastante uniforme. Los accesos a una sola página siguen limitados al ancho de banda de memoria de un único nodo.

`MPOL_WEIGHTED_INTERLEAVE` (desde Linux 6.9)

: Intercala las asignaciones entre los nodos de `nodemask` según los pesos de `/sys/kernel/mm/mempolicy/weighted_interleave`. Por ejemplo, si están activos los bits 0, 2 y 5 y los archivos `/sys/kernel/mm/mempolicy/weighted_interleave/node0`, `/sys/.../node2` y `/sys/.../node5` contienen respectivamente 4, 7 y 9, las páginas se distribuyen entre los nodos 0, 2 y 5 en proporción 4:7:9.

`MPOL_PREFERRED`

: Establece un nodo preferente. El núcleo intenta asignar las páginas primero en él y recurre a otros si le queda poca memoria libre. Si `nodemask` contiene varios identificadores, se elige el primer nodo de la máscara. Si `nodemask` y `maxnode` indican el conjunto vacío, la memoria se asigna en el nodo de la CPU que provoca la asignación.

`MPOL_PREFERRED_MANY` (desde Linux 5.15)

: Especifica un conjunto de nodos para la asignación. Véase `set_mempolicy(2)`.

`MPOL_LOCAL` (desde Linux 3.8)

: Solicita asignación local, es decir, en el nodo de la CPU que provoca la asignación. `nodemask` y `maxnode` deben indicar el conjunto vacío. Si al nodo local le queda poca memoria libre, el núcleo intenta utilizar otros nodos y vuelve a utilizar el local en cuanto dispone de memoria. Si el cpuset actual del hilo excluye el nodo local, el núcleo prueba con otros nodos y vuelve al local en cuanto el cpuset lo permite. Con `MPOL_DEFAULT` se recupera la política del hilo, configurable con `set_mempolicy(2)`, que puede ser distinta de la asignación local.

Si `flags` incluye `MPOL_MF_STRICT` y `mode` es distinto de `MPOL_DEFAULT`, la llamada falla con `EIO` cuando las páginas existentes en el intervalo incumplen la política.

Si `flags` incluye `MPOL_MF_MOVE`, el núcleo intenta trasladar las páginas existentes del intervalo para que cumplan la política. Se excluyen las páginas compartidas con otros procesos. Si también se indica `MPOL_MF_STRICT` y alguna página no se puede trasladar, la llamada falla con `EIO`. Con `MPOL_INTERLEAVE`, las páginas que ya residen en los nodos indicados no se trasladan para intercalarlas.

Si `flags` incluye `MPOL_MF_MOVE_ALL`, el núcleo intenta trasladar todas las páginas existentes del intervalo, aunque otros procesos las utilicen. El hilo que llama necesita la capacidad `CAP_SYS_NICE`. Si también se indica `MPOL_MF_STRICT` y alguna página no se puede trasladar, la llamada falla con `EIO`. Con `MPOL_INTERLEAVE`, las páginas que ya residen en los nodos indicados no se trasladan para intercalarlas.

## Valor de retorno

En caso de éxito, `mbind()` devuelve 0. En caso de error, devuelve -1 y establece `errno` para indicar la causa.

## Errores

`EFAULT`

: El intervalo de memoria indicado por `nodemask` y `maxnode` queda total o parcialmente fuera del espacio de direcciones accesible, o hay un hueco sin mapear en el intervalo indicado por `addr` y `size`.

`EINVAL`

: El valor de `flags` o `mode` es inválido, `addr + size` es menor que `addr` o `addr` no es múltiplo del tamaño de página del sistema.

: También se produce si `MPOL_DEFAULT` recibe una máscara no vacía o si `MPOL_BIND` o `MPOL_INTERLEAVE` reciben una máscara vacía.

: Otras causas son que `maxnode` supere el límite impuesto por el núcleo, que algún identificador de `nodemask` supere el máximo admitido, que ninguno de los nodos indicados esté a la vez en línea y permitido por el cpuset actual del hilo, o que ninguno disponga de memoria.

: También es inválido combinar `MPOL_F_STATIC_NODES` y `MPOL_F_RELATIVE_NODES` en `mode`.

`EIO`

: Se indicó `MPOL_MF_STRICT` y alguna página ya estaba en un nodo que incumplía la política, o se indicó `MPOL_MF_MOVE` o `MPOL_MF_MOVE_ALL` y el núcleo no pudo trasladar todas las páginas existentes del intervalo.

`ENOMEM`

: No había suficiente memoria disponible en el núcleo.

`EPERM`

: `flags` incluía `MPOL_MF_MOVE_ALL` y el proceso que llamó carecía de la capacidad `CAP_SYS_NICE`.

## Estándares

Linux.

## Historia

Linux 2.6.7.

Linux 2.6.16 incorporó las políticas para páginas enormes. Para que el intercalado sea eficaz en mapeos de páginas enormes, la política debe abarcar al menos varias decenas de megabytes.

Antes de Linux 5.7 se ignoraba `MPOL_MF_STRICT` en los mapeos de páginas enormes.

`MPOL_MF_MOVE` y `MPOL_MF_MOVE_ALL` están disponibles desde Linux 2.6.16.

## Notas

Para conocer la compatibilidad de las bibliotecas, véase `numa(7)`.

No se admiten políticas `NUMA` para un intervalo de archivo mapeado en memoria con `MAP_SHARED`.

`MPOL_DEFAULT` puede tener efectos distintos en `mbind()` y `set_mempolicy(2)`. En `set_mempolicy(2)` restablece para el hilo la política predeterminada del sistema, es decir, la asignación local. En `mbind()` elimina la política explícita del intervalo. Las páginas que se asignen después en ese intervalo seguirán la política del hilo establecida con `set_mempolicy(2)`, que puede diferir de la predeterminada del sistema.

Para solicitar expresamente la asignación local en un intervalo, utilice `MPOL_LOCAL` o `MPOL_PREFERRED` con un conjunto vacío de nodos. Este método también funciona con `set_mempolicy(2)`.

## Véase también

`get_mempolicy(2)`, `getcpu(2)`, `mmap(2)`, `set_mempolicy(2)`, `shmat(2)`, `shmget(2)`, `numa(3)`, `cpuset(7)`, `numa(7)`, `numactl(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
