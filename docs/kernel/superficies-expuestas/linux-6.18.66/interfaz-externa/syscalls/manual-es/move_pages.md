# move_pages(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/move_pages.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 19-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-038.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Pueden persistir errores. Para decisiones de autorización o ABI debe consultarse el original.

Autoría: Copyright 2006, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/move_pages.2`; SHA-256 `80c2101d1a84b6579c2d02950215e51d71171e409068259389f192179b10b577`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`move_pages` - mover páginas individuales de un proceso a otro nodo

## Biblioteca

Biblioteca de políticas NUMA (acceso no uniforme a la memoria) (`libnuma`, `-lnuma`)

## Sinopsis

```
#include <numaif.h>
```

```
long move_pages(int pid, unsigned long count, void *pages[count],
                const int nodes[count], int status[count],
                int flags);
```

## Descripción

`move_pages()` traslada las páginas indicadas en `pages` del proceso `pid` a los nodos de memoria especificados en `nodes`. El resultado se refleja en `status`. Los indicadores de `flags` establecen restricciones sobre las páginas que se pueden mover.

`pid` identifica el proceso cuyas páginas se van a trasladar. Si vale 0, `move_pages()` traslada páginas del proceso invocante.

Los requisitos para mover páginas de otro proceso dependen de la versión de Linux.

- Hasta Linux 4.12 inclusive, el invocante debía tener la capacidad `CAP_SYS_NICE` o bien su ID de usuario real o efectivo debía coincidir con el ID de usuario real o el ID de usuario guardado (*saved-set UID*) del proceso de destino.
- Las reglas anteriores permitían al invocante averiguar diversas direcciones virtuales elegidas por el núcleo, lo que podía anular la aleatorización de la disposición del espacio de direcciones de un proceso con el mismo UID que el invocante. Por ello, desde Linux 4.13 el permiso se determina mediante una comprobación del modo de acceso de ptrace `PTRACE_MODE_READ_REALCREDS` respecto del proceso de destino. Véase `ptrace(2)`.

`count` es el número de páginas que se van a mover y determina la longitud de los tres vectores `pages`, `nodes` y `status`.

`pages` es un vector de punteros a las páginas que se desea mover. Los punteros deberían estar alineados con los límites de página. Las direcciones se especifican tal como las ve el proceso identificado por `pid`.

`nodes` es un vector de enteros que indica la ubicación deseada de cada página. Cada elemento es un número de nodo. Si `nodes` es `NULL`, `move_pages()` deja todas las páginas en su sitio y devuelve en `status` el nodo en el que reside actualmente cada una. Puede ser necesario consultar el estado de cada página para determinar cuáles deben trasladarse.

`status` es un vector de enteros que devuelve el estado de cada página. Solo contiene valores válidos si `move_pages()` no devolvió un error. Inicializar previamente el vector con un valor que no pueda representar ni un nodo NUMA real ni un error válido de `status` podría ayudar a identificar las páginas migradas.

`flags` especifica qué tipos de páginas se deben mover. Con `MPOL_MF_MOVE` solo se trasladan las páginas de uso exclusivo del proceso. Con `MPOL_MF_MOVE_ALL` también pueden trasladarse páginas compartidas por varios procesos. El proceso necesita la capacidad `CAP_SYS_NICE` para usar `MPOL_MF_MOVE_ALL`.

### Estados de las páginas en el vector `status`

Cada elemento de `status` puede devolver uno de los valores siguientes.

- `0..MAX_NUMNODES`. Identifica el nodo en el que reside la página.
- `-EACCES`. Varios procesos tienen mapeada la página y solo puede moverse si se especifica `MPOL_MF_MOVE_ALL`.
- `-EBUSY`. La página está ocupada y no puede moverse. Vuelva a intentarlo más tarde. Esto ocurre cuando hay una operación de E/S en curso sobre la página o cuando otro subsistema del núcleo mantiene una referencia a ella.
- `-EFAULT`. Se trata de una página de ceros o el proceso no tiene mapeada la región de memoria.
- `-EIO`. No se pudo volcar la página al almacenamiento de respaldo. Para moverla es necesario realizar ese volcado porque la página está modificada y el sistema de archivos carece de una función de migración que permita trasladar páginas modificadas.
- `-EINVAL`. No se puede mover una página modificada. El sistema de archivos carece de función de migración y tampoco puede volcar las páginas al almacenamiento de respaldo.
- `-ENOENT`. La página no está presente.
- `-ENOMEM`. No se pudo asignar memoria en el nodo de destino.

## Valor de retorno

En caso de éxito, `move_pages()` devuelve cero. En caso de error, devuelve -1 y establece `errno` para indicar el error. Si devuelve un valor positivo, este indica el número de páginas que quedaron sin migrar.

## Errores

- **Valor positivo**. Número de páginas que quedaron sin migrar por motivos no fatales (desde Linux 4.17).
- `E2BIG`. Se solicitó mover demasiadas páginas. Desde Linux 2.6.29 el núcleo ya no genera este error.
- `EACCES`. El cpuset actual no permite uno de los nodos de destino.
- `EFAULT`. No se pudo acceder al vector de parámetros.
- `EINVAL`. Se indicaron opciones distintas de `MPOL_MF_MOVE` y `MPOL_MF_MOVE_ALL` o se intentó migrar páginas de un hilo del núcleo.
- `ENODEV`. Uno de los nodos de destino no está en línea.
- `EPERM`. El invocante especificó `MPOL_MF_MOVE_ALL` sin los privilegios suficientes (`CAP_SYS_NICE`) o intentó mover páginas de un proceso de otro usuario sin tener el privilegio necesario (`CAP_SYS_NICE`).
- `ESRCH`. El proceso no existe.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Notas

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

Utilice `get_mempolicy(2)` con el indicador `MPOL_F_MEMS_ALLOWED` para obtener el conjunto de nodos que se permiten por el cpuset actual. Tenga en cuenta que esta información está sujeta a cambios en cualquier momento por reconfiguración manual o automática del cpuset.

El uso de esta función puede dar lugar a páginas cuyo lugar (nodo) viola la política de memoria establecida para las direcciones especificadas (ver `mbind(2)`) y/o el proceso especificado (ver `set_mempolicy(2)`). Es decir, la política de memoria no limita los nodos de destino utilizados por `move_pages()`.

La cabecera `<numaif.h>` no se incluye con glibc. Para obtenerla hay que instalar `libnuma-devel` o un paquete similar.

## Véase también

`get_mempolicy(2)`, `mbind(2)`, `set_mempolicy(2)`, `numa(3)`, `numa_maps(5)`, `cpuset(7)`, `numa(7)`, `migratepages(8)`, `numastat(8)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
