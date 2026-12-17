# mbind(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mbind.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2003-2004, Andi Kleen <andi@firstfloor.org>; Copyright 2003-2004, SuSE GmbH; Copyright 2007, Lee Schermerhorn <Lee.Schermerhorn@hp.com>; Copyright 2007, Hewlett-Packard Development Company, L.P.; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft-var](licencias/Linux-man-pages-copyleft-var.txt)

Fuente exacta: `man/man2/mbind.2`; SHA-256 `9f4fd73e455c655d9f342a451961b5bca6f863fe1469e7b4262dbbfb3d64ed50`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 5.

## Nombre

`mbind` - establecer la política de memoria para un rango de memoria

## Biblioteca

`NUMA` (Non-Uniform Memory Access) biblioteca de políticas (`libnuma`, `-lnuma`)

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

`mbind()` establece la política de memoria `NUMA`, que consiste en un modo de política y cero o más nodos, para el rango de memoria comenzando con `addr` y continuando para `size` bytes. La política de memoria define desde el cual se asigna la memoria de nodo.

Si el rango de memoria especificado por los argumentos `addr` y `size` incluye una región de memoria "anónimo" —es decir, una región de memoria creada usando la llamada al sistema `mmap(2)` con el `MAP_ANONYMOUS`— o un archivo de memoria, mapeado utilizando la llamada al sistema `mmap(2)` con el indicador `MAP_PRIVATE`, las páginas se asignarán sólo de acuerdo con la política especificada cuando el kernel de la aplicación escribe (tienda) a la página. Para un archivo mapeado con `MAP_PRIVATE`, un acceso inicial de lectura asignará páginas según la política de memoria del hilo que hace que la página sea asignada. Esto puede no ser el hilo que se llama `mbind()`.

La política especificada será ignorada para cualquier asignación `MAP_SHARED` en el rango de memoria especificado. Más bien las páginas serán asignadas de acuerdo con la política de memoria del hilo que causó que la página se asignara. De nuevo, este puede no ser el hilo que se llama `mbind()`.

Si el rango de memoria especificado incluye una región de memoria compartida creada usando el `shmget(2)` llamada y apego del sistema `shmat(2)` llamada al sistema, páginas asignadas para la región de memoria anónima o compartida se asignarán según la política especificada, independientemente de qué proceso vinculado al segmento de memoria compartido causa la asignación. Si, sin embargo, la región de memoria compartida fue creada con la `SHM_HUGETLB` indicador, las páginas enormes se asignarán según la política especificada sólo si la asignación de la página es causada por el proceso que llama `mbind()` para esa región.

Por defecto, `mbind()` tiene un efecto sólo para nuevas asignaciones; si las páginas dentro del rango ya han sido tocadas antes de establecer la política, entonces la política no tiene efecto. Este comportamiento predeterminado puede ser sobreimulado por los indicadores `MPOL_MF_MOVE` y `MPOL_MF_MOVE_ALL` descritas a continuación.

El argumento `mode` debe especificar uno de `MPOL_DEFAULT`, `MPOL_BIND`, `MPOL_INTERLEAVE`, `MPOL_WEIGHTED_INTERLEAVE`, `MPOL_PREFERRED`, `MPOL_PREFERRED_MANY`, o `MPOL_LOCAL` (que se describen en detalle a continuación). Todos los modos de política excepto `MPOL_DEFAULT` requieren que el callador especifique el nodo o nodos a los que se aplica el modo, a través del argumento `nodemask`.

El argumento `mode` también puede incluir un indicador de modo opcional. Las indicadores de modo compatible son:

`MPOL_F_NUMA_BALANCING` (desde Linux 5.15)

: Cuando `mode` es `MPOL_BIND`, active el kernel `NUMA` balanceo para la tarea si es compatible con el kernel. Si el indicador no es compatible con el kernel, o se utiliza con `mode`s que no sean `MPOL_BIND`, -1 es devuelto y `errno` se establece a `EINVAL`.

`MPOL_F_STATIC_NODES` (desde Linux-2.6.26)

: Un no vacío `nodemask` especifica los IDs de nodo físico. Linux no remapa el `nodemask` cuando el hilo se mueve a un contexto diferente de cpuset, ni cuando el conjunto de nodos permitido por el contexto actual del cpuset del hilo cambia.

`MPOL_F_RELATIVE_NODES` (desde Linux-2.6.26)

: Un novato `nodemask` especifica los IDs de nodo que son relativos al conjunto de ID de nodo permitido por el cpuset actual del hilo.

`nodemask` apunta a una máscara de nudos que contiene hasta `maxnode` bits. El tamaño de la máscara de bits se redondea al siguiente múltiplo de tamaño(dura de envío), pero el núcleo utilizará bits sólo hasta `maxnode`. A `NULL` valor de `nodemask` o a `maxnode` valor de cero especifica el conjunto vacío de nodos. Si el valor de `maxnode` es cero, el `nodemask` Cuando se requiere un `nodemask`, debe contener al menos un nodo que esté en línea, permitido por el contexto actual del cpuset del hilo (a menos que se especifique el indicador `MPOL_F_STATIC_NODES` modo), y contiene memoria.

El argumento `mode` debe incluir uno de los siguientes valores:

`MPOL_DEFAULT`

: Este modo solicita que se retire cualquier política por defecto, restaurando el comportamiento predeterminado. Cuando se aplica a una gama de memoria a través de `mbind()`, esto significa utilizar la política de memoria de hilo, que puede haber sido configurada `set_mempolicy(2)`. Si el modo de la política de memoria de hilo es también `MPOL_DEFAULT`, se utilizará la política de incumplimiento a nivel de todo el sistema. La política por defecto a nivel de todo el sistema asigna páginas en el nodo del `CPU` que activa la asignación. Para `MPOL_DEFAULT`, los argumentos `nodemask` y `maxnode` deben especificar el conjunto vacío de nodos.

`MPOL_BIND`

: Este modo especifica una política estricta que restringe la asignación de memoria a los nodos especificados en `nodemask`. Si `nodemask` especifica más de un nodo, las asignaciones de página vendrán del nodo con suficiente memoria libre que está más cerca del nodo donde se realiza la asignación. Las páginas no serán asignadas desde ningún nodo especificado en el nodo IR. (Antes de Linux 2.6.26, las asignaciones de página se presentaron desde el nodo de memoria gratuito. A continuación, las asignaciones procedían del nodo con el siguiente nodo más alto identificado en `nodemask` y así sucesivamente, hasta que ninguno de los nodos especificados contenía memoria gratuita.)

`MPOL_INTERLEAVE`

: Este modo especifica que las asignaciones de páginas se entrelazan a través del conjunto de nodos especificados en `nodemask`. Esto optimiza para ancho de banda en lugar de latencia mediante la difusión de páginas y accesos de memoria a esas páginas a través de múltiples nodos. Para ser eficaz el área de memoria debe ser bastante grande, por lo menos 1 MB o más grande con un patrón de acceso bastante uniforme.

`MPOL_WEIGHTED_INTERLEAVE` (desde Linux 6.9)

: Este modo interlee asignaciones de página a través de los nodos especificados en `nodemask` según los pesos en `/sys/kernel/mm/mempolicy/weighted_interleave`. Por ejemplo, si los bits 0, 2, y 5 se establecen `nodemask`, y el contenido de `/sys/kernel/mm/mempolicy/weighted_interleave/node0`, `/sys/`...`/node2`, y `/sys/`...`/node5` son 4, 7, y 9, respectivamente, entonces las páginas de esta región serán asignadas en nodos 0, 2, y 5 en un 4:7:9 ratio.

`MPOL_PREFERRED`

: Este modo establece el nodo preferido para la asignación. El núcleo tratará de asignar páginas de este nodo primero y caer de nuevo a otros nodos si los nodos preferidos es bajo en memoria libre. `nodemask` especifica más de un nodo ID, el primer nodo en la máscara será seleccionado como el nodo preferido. Si el `nodemask` y `maxnode` los argumentos especifican el conjunto vacío, entonces la memoria se asigna en el nodo del `CPU` que provocó la asignación.

`MPOL_PREFERRED_MANY` (desde Linux 5.15)

: Especifica un conjunto de nodos para la asignación; véase `set_mempolicy(2)`.

`MPOL_LOCAL` (desde Linux 3.8)

: Este modo especifica "asignación local"; la memoria se asigna en el nodo de la `CPU` que activa la asignación (el "nodo local"). Los argumentos `nodemask` y `maxnode` deben especificar el conjunto vacío. Si el "nodo local" es bajo en memoria libre, el núcleo tratará de asignar la memoria de otros nodos. El núcleo asignará la memoria del "nodo local" siempre que la memoria esté disponible. Si el "nodo local" no está permitido por el contexto actual de cpuset del hilo, el núcleo tratará de asignar la memoria de otros nodos. El núcleo asignará la memoria del "nodo local" cuando se permita por el contexto actual de cpuset del hilo. Por contraste, `MPOL_DEFAULT` revierte a la política de memoria del hilo (que puede ser establecida a través de `set_mempolicy(2)`); esa política puede ser algo distinto de "local".

Si `MPOL_MF_STRICT` se pasa en `flags` y `mode` no es `MPOL_DEFAULT`, entonces la llamada falla con el error `EIO` si las páginas existentes en el rango de memoria no siguen la política.

Si `MPOL_MF_MOVE` se especifica en `flags`, entonces el núcleo intentará mover todas las páginas existentes en el rango de memoria para que sigan la política. Las páginas que se comparten con otros procesos no serán movidas. Si `MPOL_MF_STRICT` también se especifica, entonces la llamada falla con el error `EIO` si algunas páginas no se pueden mover. Si se especifica la política `MPOL_INTERLEAVE`, las páginas que ya residen en los nodos especificados no se interconmovieron tal.

Si `MPOL_MF_MOVE_ALL` se pasa en `flags`, entonces el núcleo intentará mover todas las páginas existentes en el rango de memoria independientemente de si otros procesos utilizan las páginas. El hilo invocante debe ser privilegiado (`CAP_SYS_NICE`) para usar esta indicador. Si `MPOL_MF_STRICT` también se especifica, entonces la llamada falla con el error `EIO` si algunas páginas no se pueden mover. Si se especifica la política `MPOL_INTERLEAVE`, las páginas ya están en los nodos especificados.

## Valor de retorno

En caso de éxito, `mbind()` devuelve 0; en error, -1 es devuelto y `errno` se establece para indicar el error.

## Errores

`EFAULT`

: Parte o todo el rango de memoria especificado por `nodemask` y `maxnode` puntos fuera de su espacio de dirección accesible. O, hubo un agujero sin igual en el rango de memoria especificado por `addr` y `size`.

`EINVAL`

: Se especificó un valor inválido para `flags` o `mode`; o adivino + tamaño era menor que `addr`; o `addr` no es un múltiplo del tamaño de la página del sistema. O, `mode` es `MPOL_DEFAULT` y `nodemask` especificó un conjunto no vacío; o `mode` es `MPOL_BIND` o `MPOL_INTERLEAVE` y `nodemask` está vacío. `maxnode` supera un límite de la proposición del núcleo. O, `nodemask` especifica una o más IDs de nodo que son mayores que el ID de nodo máximo soportado. O, ninguno de los IDs de nodo especificados por `nodemask` son on-line y permitidos por el contexto de cpuset actual del hilo, o ninguno de los nodos especificados contiene memoria. O, el argumento `mode` especificado tanto `MPOL_F_STATIC_NODES` como `MPOL_F_RELATIVE_NODES`.

`EIO`

: `MPOL_MF_STRICT` fue especificado y una página existente ya estaba en un nodo que no sigue la política; o `MPOL_MF_MOVE` o `MPOL_MF_MOVE_ALL` fue especificado y el kernel no pudo mover todas las páginas existentes en el rango.

`ENOMEM`

: La memoria del núcleo insuficiente estaba disponible.

`EPERM`

: El argumento `flags` incluía el indicador `MPOL_MF_MOVE_ALL` y el callador no tiene el privilegio `CAP_SYS_NICE`.

## Estándares

Linux.

## Historia

Linux 2.6.7.

El soporte para una política de página enorme se agregó con Linux 2.6.16. Para que la política de interleave sea eficaz en las grandes asignaciones de páginas, la memoria policitada debe ser decenas de megabytes o más grande.

Antes de Linux 5.7. `MPOL_MF_STRICT` fue ignorado en enormes asignaciones de páginas.

`MPOL_MF_MOVE` y `MPOL_MF_MOVE_ALL` están disponibles sólo en Linux 2.6.16 y más tarde.

## Notas

Para obtener información sobre soporte de biblioteca, consulte `numa(7)`.

`NUMA` policy no es compatible con un rango de archivos de memoria que fue mapeado con el indicador `MAP_SHARED`.

El modo `MPOL_DEFAULT` puede tener diferentes efectos para `mbind()` y `set_mempolicy(2)`. Cuando `MPOL_DEFAULT` se especifica para `set_mempolicy(2)`, la política de memoria del hilo se revierte a la política predeterminada del sistema o asignación local. Cuando `MPOL_DEFAULT` se especifica para una gama de memoria utilizando `mbind()`, cualquier página posteriormente asignada para ese rango utilizará la política de memoria del hilo, según establece `set_mempolicy(2)`. Para seleccionar la "asignación local" explícita para un rango de memoria, especifique un `mode` de `MPOL_LOCAL` o `MPOL_PREFERRED` con un conjunto vacío de nodos. Este método funcionará también para `set_mempolicy(2)`.

## Véase también

`get_mempolicy(2)`, `getcpu(2)`, `mmap(2)`, `set_mempolicy(2)`, `shmat(2)`, `shmget(2)`, `numa(3)`, `cpuset(7)`, `numa(7)`, `numactl(8)`
