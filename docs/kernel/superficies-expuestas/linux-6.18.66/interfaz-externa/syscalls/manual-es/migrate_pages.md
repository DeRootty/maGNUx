# migrate_pages(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/migrate_pages.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2006, Silicon Graphics, Inc.; Copyright 2009, Intel Corp.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-2-para](licencias/Linux-man-pages-copyleft-2-para.txt)

Fuente exacta: `man/man2/migrate_pages.2`; SHA-256 `8b74767dbd7dc5a587eadc4a3fe32c99e53965381deac976120804043e37a36e`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 1.

## Nombre

`migrate_pages` - mover todas las páginas en un proceso a otro conjunto de nodos

## Biblioteca

`NUMA` (Non-Uniform Memory Access) biblioteca de políticas (`libnuma`, `-lnuma`)

## Sinopsis

```
#include <numaif.h>
```

```
long migrate_pages(int pid, unsigned long maxnode,
                   const unsigned long *old_nodes,
                   const unsigned long *new_nodes);
```

## Descripción

`migrate_pages()` intenta mover todas las páginas del proceso `pid` que están en nodos de memoria `old_nodes` a los nodos de memoria en `new_nodes`. No se migrarán las páginas no ubicadas en ningún nodo en `old_nodes`. En lo posible, el núcleo mantiene la relación relativa topología dentro de `old_nodes` durante la migración a `new_nodes`.

El `old_nodes` y `new_nodes` argumentos son punteros para morder máscaras de números de nodo, con hasta `maxnode` bits en cada máscara. Estas máscaras se mantienen como arrays de sin firma `long` enteros (en los últimos `long` entero, los bits más allá de los especificados por `maxnode` son ignorados). `maxnode` argumento es el número máximo de nodo en la máscara de bits más uno (esto es el mismo que en `mbind(2)`, pero diferente de `select(2)`).

El argumento `pid` es el ID del proceso cuyas páginas deben ser movidas. Para mover páginas en otro proceso, el callador debe ser privilegiado (`CAP_SYS_NICE`) o el ID de usuario real o efectivo del proceso invocante debe coincidir con el ID de usuario real o guardado del proceso de destino. Si `pid` es 0, entonces `migrate_pages()` mueve páginas del proceso invocante.

Las páginas compartidas con otro proceso se moverán sólo si el proceso iniciado tiene el privilegio `CAP_SYS_NICE`.

## Valor de retorno

En el éxito `migrate_pages()` devuelve el número de páginas que no se podían mover (es decir, un retorno de cero significa que todas las páginas fueron con éxito movidas). En caso de error, devuelve -1, y establece `errno` para indicar el error.

## Errores

`EFAULT`

: Parte o todo el rango de memoria especificado por `old_nodes``new_nodes` y `maxnode` puntos fuera de su espacio de dirección accesible.

`EINVAL`

: El valor especificado por `maxnode` supera un límite de obtención de núcleo. O, `old_nodes` o `new_nodes` especifica uno o más IDs de nodo que son mayores que el ID máximo de nodo soportado. O, ninguno de los IDs de nodo especificados por `new_nodes` están en línea y permitidos por el contexto actual de cpuset del proceso, o ninguno de los nodos especificados contiene memoria.

`EPERM`

: Insuficiente privilegio (`CAP_SYS_NICE`) para mover las páginas del proceso especificado por `pid`, o insuficiente privilegio (`CAP_SYS_NICE`) para acceder a los nodos de destino especificados.

`ESRCH`

: No se puede encontrar ningún proceso que coincida con `pid`.

## Estándares

Linux.

## Historia

Linux 2.6.16.

## Notas

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

Utilice `get_mempolicy(2)` con el indicador `MPOL_F_MEMS_ALLOWED` para obtener el conjunto de nodos que se permiten por el cpuset del proceso invocante. Tenga en cuenta que esta información está sujeta a cambios en cualquier momento por la reconfiguración manual o automática del cpuset.

El uso de `migrate_pages()` puede resultar en páginas cuya ubicación (nodo) viola la política de memoria establecida para las direcciones especificadas (ver `mbind(2)`) y/o el proceso especificado (ver `set_mempolicy(2)`). Es decir, la política de memoria no limita los nodos de destino utilizados por `migrate_pages()`.

El encabezado `<numaif.h>` no está incluido con glibc, pero requiere instalar `libnuma-devel` o un paquete similar.

## Véase también

`get_mempolicy(2)`, `mbind(2)`, `set_mempolicy(2)`, `numa(3)`, `numa_maps(5)`, `cpuset(7)`, `numa(7)`, `migratepages(8)`, `numastat(8)`

`Documentation/vm/page_migration.rst` en el árbol fuente del núcleo Linux
