# move_pages(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/move_pages.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Silicon Graphics, Inc.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/move_pages.2`; SHA-256 `80c2101d1a84b6579c2d02950215e51d71171e409068259389f192179b10b577`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 0.

## Nombre

`move_pages` - mover páginas individuales de un proceso a otro nodo

## Biblioteca

`NUMA` (Non-Uniform Memory Access) biblioteca de políticas (`libnuma`, `-lnuma`)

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

`move_pages()` mueve el `pages` especificado del proceso `pid` a los nodos de memoria especificados por `nodes`. El resultado de la movida se refleja en `status`. El `flags` indica limitaciones en las páginas a mover.

`pid` es la identificación del proceso en el que se deben mover las páginas. Si `pid` es 0, entonces `move_pages()` mueve las páginas del proceso invocante.

Para mover páginas en otro proceso requiere los siguientes privilegios:

•

: Hasta e incluyendo Linux 4.12: el callador debe ser privilegiado (`CAP_SYS_NICE`) o el ID de usuario real o efectivo del proceso invocante debe coincidir con el ID de usuario real o conjunto guardado del proceso de destino.

•

: Las reglas más antiguas permitieron al callador descubrir varias opciones de dirección virtual hechas por el núcleo que podrían llevar a la derrota de la aleatorización de dirección-espacio-función para un proceso de propiedad de la misma `UID` como el caller, las reglas se cambiaron comenzando con Linux 4.13. Como Linux 4.13, el permiso se rige por un modo de acceso ptrace `PTRACE_MODE_READ_REALCREDS` check con respecto al proceso objetivo; ver `ptrace(2)`.

`count` es el número de páginas a mover. Define el tamaño de los tres arrays `pages`, `nodes`, y `status`.

`pages` es una variedad de punteros a las páginas que deben ser movidas. Estos son punteros que deben alinearse a los límites de página. Las direcciones se especifican como se ve en el proceso especificado por `pid`.

`nodes` es una matriz de enteros que especifican la ubicación deseada para cada página. Cada elemento en el array es un número de nodo. `nodes` también puede ser `NULL`, en cuyo caso `move_pages()` no mueve ninguna página, sino que devolverá el nodo donde cada página reside actualmente, en el array `status`. Obtener el estado de cada página puede ser necesario para determinar páginas que necesitan ser movidas.

`status` es una matriz de enteros que devuelven el estado de cada página. La matriz contiene valores válidos sólo si `move_pages()` no devolvió un error. Preinicialización de la matriz a un valor que no puede representar un nodo real numa o error válido de matriz de estado podría ayudar a identificar páginas que han sido migradas.

`flags` especificar qué tipos de páginas a mover. `MPOL_MF_MOVE` significa que sólo las páginas que están en uso exclusivo por el proceso son para ser movidas. `MPOL_MF_MOVE_ALL` significa que las páginas compartidas entre múltiples procesos también pueden ser movidas. El proceso debe ser privilegiado (`CAP_SYS_NICE`) para usar `MPOL_MF_MOVE_ALL`.

### Página establece en el array de estado

Los siguientes valores pueden ser devueltos en cada elemento de la matriz `status`.

`0..MAX_NUMNODES`

: Identifica el nodo en el que reside la página.

`-EACCES`

: La página es mapeada por múltiples procesos y sólo se puede mover si se especifica `MPOL_MF_MOVE_ALL`.

`-EBUSY`

: La página está actualmente ocupada y no puede ser movida. Inténtelo de nuevo más tarde. Esto ocurre si una página está pasando por I/O u otro subsistema del kernel está manteniendo una referencia a la página.

`-EFAULT`

: Esta es una página cero o el área de memoria no es mapeado por el proceso.

`-EIO`

: Incapaz de escribir una página. La página tiene que ser escrita de nuevo para moverla ya que la página está sucia y el sistema de archivos no proporciona una función de migración que permitiría el movimiento de páginas sucias.

`-EINVAL`

: Una página sucia no puede ser movida. El sistema de archivos no proporciona una función de migración y no tiene capacidad para escribir páginas de atrás.

`-ENOENT`

: La página no está presente.

`-ENOMEM`

: Incapaz de asignar la memoria en el nodo objetivo.

## Valor de retorno

En el éxito `move_pages()` devuelve cero. En caso de error, devuelve -1, y establece `errno` para indicar el error. Si el valor positivo es devuelto, es el número de páginas no migratorias.

## Errores

Valor positivo

: El número de páginas no migratorias si fueron el resultado de razones no mortales (desde Linux 4.17).

`E2BIG`

: Muchas páginas para mover. Desde Linux 2.6.29, el núcleo ya no genera este error.

`EACCES`

: Uno de los nodos objetivo no está permitido por el cpuset actual.

`EFAULT`

: No se podía acceder a la matriz de parámetros.

`EINVAL`

: Se especificó indicadores distintas de `MPOL_MF_MOVE` y `MPOL_MF_MOVE_ALL` o se intentó migrar páginas de un hilo de núcleo.

`ENODEV`

: Uno de los nodos objetivo no está en línea.

`EPERM`

: El callador especificó `MPOL_MF_MOVE_ALL` sin privilegios suficientes (`CAP_SYS_NICE`). O bien, el callador intentó mover páginas de un proceso pertenecientes a otro usuario pero no tenía privilegios de hacerlo (`CAP_SYS_NICE`).

`ESRCH`

: El proceso no existe.

## Estándares

Linux.

## Historia

Linux 2.6.18.

## Notas

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

Utilice `get_mempolicy(2)` con el indicador `MPOL_F_MEMS_ALLOWED` para obtener el conjunto de nodos que se permiten por el cpuset actual. Tenga en cuenta que esta información está sujeta a cambios en cualquier momento por reconfiguración manual o automática del cpuset.

El uso de esta función puede dar lugar a páginas cuyo lugar (nodo) viola la política de memoria establecida para las direcciones especificadas (ver `mbind(2)`) y/o el proceso especificado (ver `set_mempolicy(2)`). Es decir, la política de memoria no limita los nodos de destino utilizados por `move_pages()`.

El encabezado `<numaif.h>` no está incluido con glibc, pero requiere instalar `libnuma-devel` o un paquete similar.

## Véase también

`get_mempolicy(2)`, `mbind(2)`, `set_mempolicy(2)`, `numa(3)`, `numa_maps(5)`, `cpuset(7)`, `numa(7)`, `migratepages(8)`, `numastat(8)`
