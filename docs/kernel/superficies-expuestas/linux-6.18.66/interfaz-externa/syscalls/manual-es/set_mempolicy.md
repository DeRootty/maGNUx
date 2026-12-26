# set_mempolicy(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/set_mempolicy.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 18-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-034.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2003-2004, Andi Kleen <andi@firstfloor.org>; Copyright 2003-2004, SuSE GmbH; Copyright 2007, Lee Schermerhorn <Lee.Schermerhorn@hp.com>; Copyright 2007, Hewlett-Packard Development Company, L.P.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-var](licencias/Linux-man-pages-copyleft-var.txt)

Fuente exacta: `man/man2/set_mempolicy.2`; SHA-256 `a39c4df2695a24c14325f073efc0157079a02e930569deea1d6a24a7a57cc044`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`set_mempolicy` — establecer la política de memoria NUMA predeterminada de un hilo y sus hijos

## Biblioteca

Biblioteca de políticas de acceso no uniforme a memoria (NUMA) (`libnuma`, `-lnuma`)

## Sinopsis

```
#include <numaif.h>
```

```
long set_mempolicy(int mode, const unsigned long *nodemask,
                   unsigned long maxnode);
```

## Descripción

`set_mempolicy()` establece la política de memoria NUMA del hilo que llama mediante los argumentos `mode`, `nodemask` y `maxnode`. La política consta de un modo y de cero o más nodos.

En una máquina NUMA, los distintos controladores de memoria se encuentran a diferentes distancias de cada CPU. La política de memoria determina de qué nodo se obtiene memoria para el hilo.

Esta llamada define la política predeterminada del hilo. Rige la asignación de páginas en el espacio de direcciones del proceso fuera de las regiones sujetas a una política más específica establecida con `mbind(2)`. También rige la asignación de páginas de archivos mapeados mediante `mmap(2)` con `MAP_PRIVATE` que el hilo solo lee, así como las de archivos mapeados con `MAP_SHARED`, sea cual sea el tipo de acceso. La política se aplica únicamente al asignar una página nueva al hilo. En la memoria anónima esto sucede cuando el hilo accede a la página por primera vez.

`mode` debe indicar uno de los siete modos descritos más adelante. Como regla general, salvo con `MPOL_DEFAULT`, los nodos a los que se aplica el modo se especifican mediante `nodemask`. Véanse los casos de conjunto vacío en `MPOL_PREFERRED` y `MPOL_LOCAL`.

### Indicadores de modo

`mode` puede incluir un indicador opcional.

- `MPOL_F_NUMA_BALANCING` (desde Linux 5.12). Con `MPOL_BIND`, activa el equilibrado NUMA del núcleo para la tarea si el núcleo lo admite. Si no lo admite o si se utiliza con otro modo, se devuelve -1 y se establece `errno` en `EINVAL`.
- `MPOL_F_RELATIVE_NODES` (desde Linux 2.6.26). Una máscara `nodemask` no vacía indica identificadores de nodo relativos al conjunto de identificadores permitidos por el `cpuset` actual del proceso.
- `MPOL_F_STATIC_NODES` (desde Linux 2.6.26). Una máscara `nodemask` no vacía indica identificadores físicos de nodo. Linux conserva la correspondencia de los bits con los nodos cuando el proceso cambia de `cpuset` o cuando cambian los nodos permitidos por su `cpuset` actual.

`nodemask` apunta a una máscara de identificadores de nodo de hasta `maxnode` bits. Su tamaño en bytes se redondea hacia arriba a un múltiplo de `sizeof(unsigned long)`. El núcleo solo utiliza los primeros `maxnode` bits. Una máscara `NULL` o un valor de `maxnode` igual a cero indican un conjunto vacío. Cuando `maxnode` vale cero, se ignora `nodemask`.

Cuando se requiere una máscara, esta debe incluir al menos un nodo en línea que tenga memoria y que, salvo si se especifica `MPOL_F_STATIC_NODES`, esté permitido por el `cpuset` actual del proceso. Con `MPOL_F_STATIC_NODES`, si ninguno de los nodos de la máscara requerida está permitido, se aplica temporalmente la asignación local hasta que el `cpuset` permita al menos uno de ellos.

### Modos de asignación

**`MPOL_DEFAULT`**. Elimina la política específica del hilo y restablece la predeterminada del sistema, que es la asignación local. La memoria se asigna en el nodo de la CPU que originó la solicitud. `nodemask` debe ser `NULL`. Si el nodo local no tiene memoria libre, el sistema intenta obtenerla de un nodo cercano.

**`MPOL_BIND`**. Restringe estrictamente la asignación a los nodos de `nodemask`. Según el manual, si hay varios, primero se asignan páginas en el nodo de menor identificador numérico hasta agotar su memoria libre. Se continúa con el siguiente identificador en orden creciente y así sucesivamente hasta agotar la memoria libre de todos los nodos indicados. Nunca se asignan páginas en nodos ajenos a la máscara.

**`MPOL_INTERLEAVE`**. Intercala las asignaciones de páginas entre los nodos de `nodemask` por orden numérico de identificador. Al repartir las páginas y los accesos entre varios nodos, se da prioridad al ancho de banda frente a la latencia. El acceso a una página concreta sigue limitado por el ancho de banda de memoria de un solo nodo.

**`MPOL_WEIGHTED_INTERLEAVE`** (desde Linux 6.9). Intercala las asignaciones entre los nodos de `nodemask` según los pesos de `/sys/kernel/mm/mempolicy/weighted_interleave`. Por ejemplo, si están activos los bits 0, 2 y 5 y los archivos `node0`, `node2` y `node5` de ese directorio contienen respectivamente 4, 7 y 9, las páginas de la región se distribuyen entre los nodos 0, 2 y 5 en proporción 4:7:9.

**`MPOL_PREFERRED`**. Establece un nodo preferente. El núcleo intenta asignar allí las páginas y recurre a nodos cercanos si queda poca memoria libre. Si `nodemask` incluye varios identificadores, se elige el primer nodo de la máscara. Si `nodemask` y `maxnode` indican el conjunto vacío, se utiliza la asignación local, como en la política predeterminada del sistema.

**`MPOL_PREFERRED_MANY`** (desde Linux 5.15). Permite indicar varios nodos preferentes para la asignación, mientras que `MPOL_PREFERRED` elige uno solo. Resulta útil cuando el tipo de memoria (no volátil, de gran ancho de banda o de un acelerador) importa más que la ubicación del nodo.

**`MPOL_LOCAL`** (desde Linux 3.8). Se utiliza la asignación local en el nodo de la CPU que originó la solicitud. `nodemask` y `maxnode` deben indicar el conjunto vacío. Si queda poca memoria libre en el nodo local, el núcleo intenta utilizar otros nodos y vuelve al local en cuanto dispone de memoria. Si el `cpuset` actual del proceso excluye el nodo local, el núcleo intenta utilizar otros nodos y vuelve al local en cuanto el `cpuset` lo permite.

La política de memoria del hilo se conserva al ejecutar `execve(2)` y la heredan los hilos hijos creados mediante `fork(2)` o `clone(2)`.

## Valor de retorno

En caso de éxito se devuelve 0. En caso de error se devuelve -1 y se establece `errno` para indicar el error.

## Errores

- `EFAULT`. Todo o parte del intervalo de memoria indicado por `nodemask` y `maxnode` queda fuera del espacio de direcciones accesible.
- `EINVAL`. Se cumple alguna de las condiciones siguientes.
  - `mode` no es válido.
  - Se utilizó `MPOL_DEFAULT` con una máscara no vacía, o `MPOL_BIND` o `MPOL_INTERLEAVE` con una máscara vacía.
  - `maxnode` supera el número de bits que caben en una página.
  - Algún identificador de `nodemask` supera el máximo admitido.
  - Ningún nodo indicado está a la vez en línea y permitido por el `cpuset` actual del proceso, o ninguno tiene memoria.
  - `mode` incluye simultáneamente `MPOL_F_STATIC_NODES` y `MPOL_F_RELATIVE_NODES`.
  - El núcleo no admite `MPOL_F_NUMA_BALANCING` o se utilizó con un modo distinto de `MPOL_BIND`.
- `ENOMEM`. No había suficiente memoria disponible en el núcleo.

## Estándares

Linux.

## Historia

Linux 2.6.7.

## Notas

Cuando una página pasa al área de intercambio, se pierde el recuerdo de su política de memoria. Al recuperarla, se aplica la política del hilo o de la región de memoria vigente en el momento de asignar la página.

Véase `numa(7)` para conocer el soporte de la biblioteca.

## Véase también

`get_mempolicy(2)`, `getcpu(2)`, `mbind(2)`, `mmap(2)`, `numa(3)`, `cpuset(7)`, `numa(7)`, `numactl(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
