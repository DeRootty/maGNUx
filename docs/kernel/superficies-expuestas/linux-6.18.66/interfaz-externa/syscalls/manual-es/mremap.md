# mremap(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/mremap.2) · [Fuentes](../fuentes-man-pages.md)

**Cotejo directo por el asistente el 21-12-2026.** Traducción automática inicial del 17-12-2026. [Informe del lote](auditoria-semantica/cotejo-directo-072.md). Quedan pendientes la revisión humana y la validación en Linux 6.18.66. Para decisiones de autorización o ABI deben consultarse el original y la interfaz del núcleo.

Autoría: Copyright 1996, Tom Bjorkholm <tomb@mydata.se>; Copyright, the authors of the Linux man-pages project. Licencia original: [GPL-2.0-or-later](licencias/GPL-2.0-or-later.txt)

Fuente exacta: `man/man2/mremap.2`; SHA-256 `92ba9596864920e47a3d6f50c64a3323e16230970cd2a72f8577729f462cbdda`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 11; segmentos con conservación literal por fragmentos: 2.

## Nombre

`mremap` - volver a mapear una dirección de memoria virtual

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

`mremap()` amplía o reduce un mapeo de memoria existente. Al mismo tiempo puede trasladarlo, según el argumento `flags` y el espacio de direcciones virtuales disponible.

Para trasladar un mapeo sin cambiar su tamaño, se especifican valores iguales para `old_size` y `new_size` y se utiliza `MREMAP_FIXED` (véase más adelante). Desde Linux 6.17, en un traslado de este tipo, `old_address` debe estar mapeada, pero el intervalo de longitud `old_size` puede abarcar varios mapeos e incluso los huecos sin mapear que haya entre ellos. También se puede especificar `MREMAP_DONTUNMAP`.

De forma análoga, en una reducción (`old_size > new_size`), el intervalo de longitud `old_size` puede abarcar varios mapeos que ni siquiera tienen que ser contiguos. Si la reducción se realiza en el mismo sitio, sin especificar `MREMAP_FIXED` ni `MREMAP_DONTUNMAP`, el intervalo de longitud `new_size` también puede abarcar varias áreas de memoria virtual (VMA). En cambio, si se traslada el intervalo al reducirlo, la parte de longitud `new_size` debe quedar dentro de un único mapeo.

Si la operación no es un traslado con `MREMAP_FIXED` ni una reducción, el intervalo de longitud `old_size` debe quedar dentro de un único mapeo.

`old_address` es la dirección original del primer bloque de memoria virtual que se desea ampliar, reducir o trasladar. Debe estar alineada con un límite de página. `old_size` es la longitud del intervalo que contiene los bloques de memoria virtual sobre los que se va a actuar. `new_size` es el tamaño solicitado para los bloques tras el cambio. Puede proporcionarse un quinto argumento opcional, `new_address`, que se explica más adelante al describir `MREMAP_FIXED`.

Si `old_size` vale cero y `old_address` se refiere a un mapeo que se puede compartir (véase `MAP_SHARED` en `mmap(2)`), `mremap()` crea un nuevo mapeo de las mismas páginas. Su tamaño será `new_size` y su ubicación se puede indicar mediante `new_address` (véase `MREMAP_FIXED`). Para solicitar un nuevo mapeo de esta forma también hay que especificar `MREMAP_MAYMOVE`.

La máscara de bits `flags` puede valer 0 o incluir los siguientes indicadores.

**`MREMAP_MAYMOVE`**

Por omisión, si no hay espacio suficiente para ampliar el mapeo en su ubicación actual, `mremap()` falla. Este indicador permite al núcleo trasladar el mapeo a otra dirección virtual si es necesario. Si lo traslada, dejan de ser válidos los punteros absolutos que apuntaban al interior del mapeo en su antigua ubicación. Conviene utilizar desplazamientos relativos a la dirección inicial del mapeo.

**`MREMAP_FIXED` (desde Linux 2.3.31)**

Cumple una función parecida a la de `MAP_FIXED` en `mmap(2)`. Con este indicador, `mremap()` admite un quinto argumento, `void *new_address`, que especifica la dirección alineada a página a la que se debe trasladar el mapeo. Se elimina cualquier mapeo previo en el intervalo definido por `new_address` y `new_size`.

Si se especifica `MREMAP_FIXED`, también se debe especificar `MREMAP_MAYMOVE`.

Desde Linux 6.17, si `old_size` es igual a `new_size` y se especifica `MREMAP_FIXED`, el intervalo de longitud `old_size` puede rebasar el mapeo en el que se encuentra `old_address`. El intervalo de destino conserva los huecos entre los mapeos de origen. La operación se realiza de forma atómica salvo que se produzca un error. En tal caso, puede quedar a medias, con algunos mapeos trasladados y otros en su ubicación original.

No se permite trasladar varios mapeos a la vez si alguno de ellos está registrado con `userfaultfd(2)` o corresponde a un controlador que define su propia lógica de mapeo de direcciones.

**`MREMAP_DONTUNMAP` (desde Linux 5.7)**

Este indicador debe utilizarse junto con `MREMAP_MAYMOVE`. Vuelve a mapear los intervalos en otra dirección sin eliminar los mapeos de la dirección original.

Solo se puede utilizar `MREMAP_DONTUNMAP` con mapeos que no tengan activado ni `VM_DONTEXPAND` ni `VM_PFNMAP`. Antes de Linux 5.13 solo podía utilizarse con mapeos anónimos privados (véanse `MAP_PRIVATE` y `MAP_ANONYMOUS` en `mmap(2)`).

Una vez terminada la operación, cualquier acceso al intervalo definido por `old_address` y `old_size` provoca un fallo de página. Si la dirección está en un intervalo registrado previamente con `userfaultfd(2)`, un manejador de `userfaultfd(2)` atiende el fallo. En caso contrario, el núcleo asigna una página rellena de ceros para resolverlo.

`MREMAP_DONTUNMAP` permite trasladar atómicamente un mapeo y dejar mapeado el intervalo de origen. Véanse algunas aplicaciones en **Notas**.

Si los segmentos de memoria definidos por `old_address` y `old_size` están bloqueados en memoria mediante `mlock(2)` o una operación similar, el bloqueo se mantiene al cambiar su tamaño o su ubicación, o ambas cosas. En consecuencia, puede variar la cantidad de memoria que el proceso mantiene bloqueada.

## Valor de retorno

En caso de éxito, `mremap()` devuelve un puntero a la nueva área de memoria virtual. En caso de error, devuelve `MAP_FAILED` (es decir, `(void *) -1`) y establece `errno` para indicar el error.

## Errores

**`EAGAIN`**. El proceso llamante intentó ampliar un segmento bloqueado en memoria y no pudo hacerlo sin superar el límite de recursos `RLIMIT_MEMLOCK`.

**`EFAULT`**. Alguna dirección entre `old_address` y `old_address + old_size` no es una dirección de memoria virtual válida para el proceso. También puede producirse `EFAULT` aunque los mapeos cubran todo el espacio de direcciones solicitado, si son de tipos diferentes y la operación de `mremap()` no admite esa combinación.

**`EINVAL`**. Se pasó un argumento no válido. Entre las causas posibles figuran las siguientes.

- `old_address` no estaba alineada con un límite de página.
- Se indicaron en `flags` bits distintos de `MREMAP_MAYMOVE`, `MREMAP_FIXED` o `MREMAP_DONTUNMAP`.
- `new_size` era cero.
- `new_size` o `new_address` no era válido.
- El nuevo intervalo definido por `new_address` y `new_size` se solapaba con el anterior, definido por `old_address` y `old_size`.
- Se especificó `MREMAP_FIXED` o `MREMAP_DONTUNMAP` sin especificar también `MREMAP_MAYMOVE`.
- Se especificó `MREMAP_DONTUNMAP` y una o varias páginas del intervalo definido por `old_address` y `old_size` no eran anónimas privadas.
- Se especificó `MREMAP_DONTUNMAP` y `old_size` era distinto de `new_size`.
- `old_size` era cero y `old_address` no se refería a un mapeo que se pudiera compartir (véase **Fallos**).
- `old_size` era cero y se omitió `MREMAP_MAYMOVE`.

> **Nota de cotejo.** El séptimo supuesto reproduce el original. En **Descripción**, el propio manual limita el requisito de mapeo anónimo privado a versiones anteriores a Linux 5.13. Véase el [contraste con Linux 6.18.66](auditoria-semantica/cotejo-directo-072.md#mremap_dontunmap-y-einval).

**`ENOMEM`**. No había memoria suficiente para completar la operación. Estas son algunas causas posibles.

- El área no se puede ampliar en su dirección virtual actual y `flags` no incluye `MREMAP_MAYMOVE`, o bien no hay suficiente memoria virtual disponible.
- El nuevo mapeo creado al utilizar `MREMAP_DONTUNMAP` excedería la memoria virtual disponible o el número máximo de mapeos permitidos.

## Estándares

Linux.

## Historia

Antes de glibc 2.4, glibc no exponía la definición de `MREMAP_FIXED` y el prototipo de `mremap()` no admitía el argumento `new_address`.

## Notas

`mremap()` cambia la correspondencia entre direcciones virtuales y páginas de memoria. Esto permite implementar `realloc(3)` de forma muy eficiente.

En Linux, la memoria se divide en páginas. Cada proceso tiene uno o varios segmentos lineales de memoria virtual. En la tabla de páginas, cada segmento se corresponde mediante uno o varios mapeos con páginas de memoria física. Cada segmento tiene su propia protección (derechos de acceso). Un acceso indebido, como escribir en un segmento de solo lectura, puede provocar una violación de segmento (`SIGSEGV`). Acceder a memoria virtual fuera de los segmentos también provoca una violación de segmento.

Al trasladar o ampliar un área bloqueada en memoria mediante `mlock(2)` o una operación equivalente, `mremap()` intenta dotar de páginas a la nueva área en la medida de lo posible. Si no lo consigue, la llamada no falla con `ENOMEM` por ese motivo.

### Casos de uso de MREMAP_DONTUNMAP

- **Uso no cooperativo de `userfaultfd(2)`.** Una aplicación puede retirar de un intervalo de direcciones virtuales las páginas que lo respaldan mediante `MREMAP_DONTUNMAP`. Después puede utilizar un manejador de `userfaultfd(2)` para atender los fallos de página que se produzcan cuando otros hilos del proceso accedan a páginas del intervalo original.
- **Recolección de basura.** `MREMAP_DONTUNMAP` y `userfaultfd(2)` permiten implementar algoritmos de recolección de basura, por ejemplo, en una máquina virtual Java. Esta implementación puede ser más sencilla y menos costosa que las técnicas convencionales que protegen las páginas con `PROT_NONE` y utilizan un manejador de `SIGSEGV` para detectar los accesos a ellas.

## Fallos

Antes de Linux 4.14, si `old_size` era cero y `old_address` hacía referencia a un mapeo privado (véase `MAP_PRIVATE` en `mmap(2)`), `mremap()` creaba un mapeo privado nuevo sin relación con el original. Este comportamiento era involuntario y probablemente sorprendía a las aplicaciones de espacio de usuario, ya que el propósito de `mremap()` es crear un nuevo mapeo a partir del original. Desde Linux 4.14, `mremap()` falla con `EINVAL` en este supuesto.

## Véase también

`brk(2)`, `getpagesize(2)`, `getrlimit(2)`, `mlock(2)`, `mmap(2)`, `sbrk(2)`, `malloc(3)`, `realloc(3)`

Para más información sobre la memoria paginada, consulte su manual de sistemas operativos preferido. Algunos ejemplos son *Modern Operating Systems*, de Andrew S. Tanenbaum, *Inside Linux*, de Randolph Bentson, y *The Design of the UNIX Operating System*, de Maurice J. Bach.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
