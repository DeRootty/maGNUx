# mremap(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mremap.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/mremap.2`; SHA-256 `92ba9596864920e47a3d6f50c64a3323e16230970cd2a72f8577729f462cbdda`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`mremap` - remap a virtual Memory address

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include <sys/mman.h>
```

```
void *mremap(size_t old_size;
             void old_address[old_size], size_t old_size,
             size_t new_size, int flags, ...  /* void *new_address */);
```

## Descripción

`mremap()` expande (o encoge) una asignación de memoria existente, potencialmente moviéndola al mismo tiempo (controlada por el argumento `flags` y el espacio de dirección virtual disponible).

Los mappings también pueden ser simplemente movidos (sin ningún tamaño) especificando igual `old_size` y `new_size` y utilizando el indicador `MREMAP_FIXED` (ver abajo). Desde Linux 6.17, mientras que `old_address` debe ser mapeado, `old_size` puede abarcar múltiples mapas incluyendo áreas no cubiertas entre ellos al realizar un simple movimiento. La indicador `MREMAP_DONTUNMAP` también puede ser especificada.

De manera similar, si la operación realiza un loquero, es decir, si `old_size` es mayor que `new_size`, entonces `old_size` también puede abarcar múltiples asignaciones, que no tienen que estar adyacentes entre sí. Si este loquero se realiza en el lugar, es decir, no `MREMAP_FIXED`, ni `MREMAP_DONTUNMAP` se especifican, `new_size` también puede abarcar múltiples VMAs. Sin embargo, si el rango se mueve, entonces sólo `new_size`

Si la operación no es ni un movimiento `MREMAP_FIXED` ni un psiquiatra, entonces `old_size` debe abarcar sólo una asignación única.

`old_address` es la antigua dirección del primer bloque de memoria virtual que desea expandir, encoger y/o mover. Tenga en cuenta que `old_address` tiene que estar alineado página. `old_size` es el tamaño de la gama que contiene bloques de memoria virtuales para ser manipulados. `new_size` es el tamaño solicitado de los bloques de memoria virtual después del tamaño. Un quinto argumento opcional, `new_address`, puede ser proporcionado; vea la descripción de `MREMAP_FIXED` abajo.

Si el valor de `old_size` es cero, y `old_address` se refiere a una asignación de datos (ver la descripción de `MAP_SHARED` in in ingles `mmap(2)`Entonces... `mremap()` creará una nueva asignación de las mismas páginas. `new_size` será el tamaño de la nueva asignación y la ubicación de la nueva asignación puede ser especificada con `new_address`; ver la descripción de `MREMAP_FIXED` abajo. Si se solicita un nuevo mapeo a través de este método, entonces el `MREMAP_MAYMOVE` También debe especificarse el indicador.

El argumento `flags` bit-mask puede ser 0, o incluir las siguientes indicadores:

`MREMAP_MAYMOVE`

: Por defecto, si no hay espacio suficiente para ampliar un mapeo en su ubicación actual, entonces `mremap()` falla. Si esta indicador es especificada, entonces se permite al núcleo reubicar la asignación a una nueva dirección virtual, si es necesario. Si la asignación se reubica, entonces los punteros absolutos en la antigua ubicación de la cartografía se vuelven inválidos (los ajustes relativos a la dirección de inicio de la asignación deben ser empleados).

`MREMAP_FIXED` (desde Linux 2.3.31)

: Esta indicador sirve un propósito similar a el indicador `MAP_FIXED` de `mmap(2)`. Si esta indicador es especificada, entonces `mremap()` acepta un quinto argumento, `void `new_address, que especifica una dirección alineada a la página a la que se debe mover la asignación. Cualquier asignación anterior en el rango de dirección especificado por `new_address` y `new_size`* está sin etiquetar.

: Si se especifica `MREMAP_FIXED`, entonces `MREMAP_MAYMOVE` también debe ser especificado.

: Puesto que Linux 6.17, si `old_size` es igual a `new_size` y `MREMAP_FIXED` es especificado, entonces `old_size` puede ir más allá de la asignación en la que reside `old_address`. En este caso, se mantienen las lagunas entre las asignaciones en el rango original en el nuevo rango. Toda la operación se realiza atópicamente a menos que se produzca un error, en cuyo caso la operación puede ser parcialmente completada, es decir, algunas asignaciones pueden ser movidas y otras no.

: No se permite mover múltiples mapas si alguno de esos mapas se ha registrado con `userfaultfd(2)`, o los controladores de mapa que especifican su propia lógica de mapeo de direcciones personalizadas.

`MREMAP_DONTUNMAP` (desde Linux 5.7)

: Esta indicador, que debe ser utilizada en conjunto con `MREMAP_MAYMOVE`, remaps mapeos a una nueva dirección pero no los desmapacha de su dirección original.

: La indicador `MREMAP_DONTUNMAP` se puede utilizar sólo con asignaciones que no son `VM_DONTEXPAND` o `VM_PFNMAP`. Antes de Linux 5.13, el indicador `MREMAP_DONTUNMAP` se puede utilizar sólo con asignaciones anónimas privadas (ver la descripción de `MAP_PRIVATE` y `MAP_ANONYMOUS` en `mmap(2)`).

: Después de la terminación, cualquier acceso a la gama especificada por `old_address` y `old_size` resultará en una falla de página. La falla de la página será manejada por un manipulador `userfaultfd(2)` si la dirección está en un rango previamente registrado con `userfaultfd(2)`. De lo contrario, el kernel asigna una página de cero llenado para manejar la falla.

: La indicador `MREMAP_DONTUNMAP` puede utilizarse para mover atópicamente una asignación mientras deja la fuente mapeada. Vea `NOTES` para algunas posibles aplicaciones de `MREMAP_DONTUNMAP`.

Si los segmentos de memoria especificados por `old_address` y `old_size` están bloqueados (utilizando `mlock(2)` o similar), entonces esta bloqueo se mantiene cuando los segmentos son redimensionados y/o reubicados. Como consecuencia, la cantidad de memoria bloqueada por el proceso puede cambiar.

## Valor de retorno

En el éxito `mremap()` devuelve un puntero a la nueva zona de memoria virtual. En caso de error, se devuelve el valor `MAP_FAILED` (es decir, `(void `) -1) y se establece el error errno* para indicar el error.

## Errores

`EAGAIN`

: El callador trató de ampliar un segmento de memoria que está bloqueado, pero esto no fue posible sin exceder el límite de recursos `RLIMIT_MEMLOCK`.

`EFAULT`

: Algunas direcciones en el rango `old_address` a `old_address`+`old_size` es una dirección de memoria virtual inválida para este proceso. También puede obtener `EFAULT` incluso si existen asignaciones que cubren todo el espacio de dirección solicitado, pero esas asignaciones son de diferentes tipos, y la operación `mremap()` que se realiza no soporta esto.

`EINVAL`

: Se dio un argumento inválido. Posibles causas son:

•

: `old_address` no se alineaba la página;

•

: a value other than `MREMAP_MAYMOVE` or `MREMAP_FIXED` or `MREMAP_DONTUNMAP` was specified in `flags`;

•

: `new_size` era cero;

•

: `new_size` o `new_address` era inválido;

•

: el nuevo rango de dirección especificado por `new_address` y `new_size` superó el rango de dirección antiguo especificado por `old_address` y `old_size`;

•

: `MREMAP_FIXED` o `MREMAP_DONTUNMAP` se especificó sin especificar `MREMAP_MAYMOVE`;

•

: `MREMAP_DONTUNMAP` fue especificado, pero una o más páginas en el rango especificado por `old_address` y `old_size` no eran anónimas privadas;

•

: `MREMAP_DONTUNMAP` fue especificado y `old_size` no era igual a `new_size`;

•

: `old_size` era cero y `old_address` no se refiere a una asignación de acciones (pero véase `BUGS`);

•

: `old_size` era cero y el indicador `MREMAP_MAYMOVE` no se especificó.

`ENOMEM`

: No había suficiente memoria disponible para completar la operación. Posibles causas son:

•

: La zona de memoria no puede ampliarse en la dirección virtual actual, y el indicador `MREMAP_MAYMOVE` no está establecida en `flags`. O, no hay suficiente memoria (virtual) disponible.

•

: `MREMAP_DONTUNMAP` se utilizó causando la creación de una nueva asignación que superaría la memoria (virtual) disponible. O, superaría el número máximo de asignaciones permitidas.

## Estándares

Linux.

## Historia

Antes de glibc 2.4, glibc no exponía la definición de `MREMAP_FIXED`, y el prototipo de `mremap()` no permitía el argumento `new_address`.

## Notas

`mremap()` cambia el mapeo entre direcciones virtuales y páginas de memoria. Esto se puede utilizar para implementar una `realloc(3)` muy eficiente.

En Linux, la memoria se divide en páginas. Un proceso tiene uno o varios segmentos lineales de memoria virtual. Cada segmento tiene uno o varios mapeos a páginas de memoria real (en la tabla de páginas). Cada segmento tiene su propia protección (derechos de acceso), que puede provocar una violación de segmentación (`SIGSEGV`) si se accede incorrectamente a la memoria (por ejemplo, escribiendo en un segmento de solo lectura). Acceder a memoria virtual fuera de los segmentos también provocará una violación de segmentación.

Si `mremap()` se utiliza para mover o ampliar un área bloqueada con `mlock(2)` o equivalente, la llamada `mremap()` hará un mejor esfuerzo para poblar la nueva área pero no fallará con `ENOMEM` si la zona no puede ser poblada.

### `MREMAP_DONTUNMAP` casos de uso

Las posibles aplicaciones para `MREMAP_DONTUNMAP` incluyen:

•

: No cooperativo `userfaultfd(2)`: una aplicación puede hacer un recorrido virtual utilizando `MREMAP_DONTUNMAP` y luego emplear un manipulador `userfaultfd(2)` para manejar las fallas de página que posteriormente ocurren como otros hilos en las páginas táctiles de proceso en el rango de yanked.

•

: Colección de basura: `MREMAP_DONTUNMAP` se puede utilizar en conjunto con `userfaultfd(2)` para implementar algoritmos de recogida de basura (por ejemplo, en una máquina virtual Java). Tal implementación puede ser más barato (y más simple) que las técnicas convencionales de recolección de basura que implican las páginas de marcado con protección `PROT_NONE` en conjunto con el uso de un manipulador `SIGSEGV` para capturar accesos a esas páginas.

## Fallos

Antes de Linux 4.14, si `old_size` era cero y la asignación a que se refiere `old_address` era un mapeo privado (ver la descripción de `MAP_PRIVATE` in in ingles `mmap(2)`), `mremap()` creó una nueva asignación privada no relacionada con la asignación original. Este comportamiento no fue intencionado y probablemente inesperado en aplicaciones de espacio-usuario (ya que la intención de `mremap()` es crear una nueva asignación basada en la asignación original). 4.14, `mremap()` falla con el error `EINVAL` en este escenario.

## Véase también

`brk(2)`, `getpagesize(2)`, `getrlimit(2)`, `mlock(2)`, `mmap(2)`, `sbrk(2)`, `malloc(3)`, `realloc(3)`

Su libro de texto favorito sobre sistemas operativos para más información sobre la memoria de página (por ejemplo, Modern Operating Systems by Andrew S. Tanenbaum, Inside Linux by Randolph Bentson, The Design of the `UNIX` Operating System by Maurice J. Bach)
