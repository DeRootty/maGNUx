# madvise(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/madvise.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción automática íntegra, provisional, sin revisión semántica humana.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques literales del original renderizado. Los identificadores y cifras protegidos se cotejaron automáticamente; la traducción puede contener errores de sentido y terminología. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Copyright 2001, David Gómez <davidge@jazzfree.com>; Copyright, the authors of the Linux man-pages project. Licencia original: [Linux-man-pages-copyleft](licencias/Linux-man-pages-copyleft.txt)

Fuente exacta: `man/man2/madvise.2`; SHA-256 `bcdd1a7aace056ac91ca843d974b33c0354134aebee23123bbdc1a41bb276269`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 10; segmentos con conservación literal por fragmentos: 4.

## Nombre

`madvise` - dar consejos sobre el uso de la memoria

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <sys/mman.h>
```

```
int madvise(size_t size;
            void addr[size], size_t size, int advice);
```

Requisitos para el análisis de imágenes para el macro (ver `feature_test_macros(7)`):

`madvise()`:

```


    Since glibc 2.19:

        _DEFAULT_SOURCE

    Up to and including glibc 2.19:

        _BSD_SOURCE
```

## Descripción

La llamada al sistema `madvise()` se utiliza para dar consejos o direcciones al núcleo sobre el rango de dirección que comienza en la dirección `addr` y con el tamaño `size`. `madvise()` sólo funciona en páginas enteras, por lo tanto `addr` debe ser alineado por página. El valor de `size` se redondea hasta un múltiplo de tamaño de página. En la mayoría de los casos, el objetivo de este consejo es mejorar el sistema o el rendimiento de aplicación.

Inicialmente, la llamada al sistema apoyó un conjunto de valores "convencionales" `advice`, que también están disponibles en varias otras implementaciones. (Nota, sin embargo, que `madvise()` no se especifica en `POSIX`.) Posteriormente, se han añadido varios valores `advice` específicos para Linux.

### Valores de asesoramiento convencional

Los valores `advice` que se enumeran a continuación permiten una aplicación para indicar al núcleo cómo espera utilizar algunas áreas de memoria mapeadas o compartidas, de modo que el núcleo pueda elegir técnicas apropiadas de lectura y caché. Estos valores `advice` no influyen en la semántica de la aplicación (excepto en el caso de `MADV_DONTNEED`), pero pueden influir en su rendimiento. Todos los valores `advice` enumerados aquí tienen análogos en la función `POSIX` especificada `posix_madvise(3)`, y los valores tienen los mismos significados, con la excepción de `MADV_DONTNEED`.

El consejo se indica en el argumento `advice`, que es uno de los siguientes:

`MADV_NORMAL`

: No hay tratamiento especial, es el defecto.

`MADV_RANDOM`

: Espere referencias de página en orden aleatorio. (Por lo tanto, lea por delante puede ser menos útil que normalmente.)

`MADV_SEQUENTIAL`

: Espere referencias de página en orden secuencial. (Por lo tanto, las páginas en el rango dado pueden ser leídos agresivamente por delante, y puede ser liberado poco después de que se accede.)

`MADV_WILLNEED`

: Espera el acceso en un futuro cercano. (Por lo tanto, podría ser una buena idea leer algunas páginas por delante.)

`MADV_DONTNEED`

: No esperes acceso en un futuro próximo. (Por el momento, la aplicación se termina con el rango dado, por lo que el núcleo puede liberar recursos asociados con él.)

: Después de una operación exitosa `MADV_DONTNEED`, se cambian las semánticas del acceso a la memoria en la región especificada: accesos posteriores de páginas en el rango tendrán éxito, pero resultarán en repopular el contenido de la memoria de los contenidos actualizados del archivo mapeado subyacente (para mapas de archivos compartidos, mapas anónimos compartidos, y técnicas basadas en el shmem, como segmentos de memoria compartidos System V) o páginas de cero-on-demand anónimas.

: Tenga en cuenta que, cuando se aplica a las asignaciones compartidas, `MADV_DONTNEED` no podría llevar a la liberación inmediata de las páginas en el rango. El núcleo es libre de demoras en la liberación de las páginas hasta un momento apropiado. El tamaño de conjunto residente (`RSS`) del proceso invocante será reducido inmediatamente sin embargo.

: `MADV_DONTNEED` no se puede aplicar a páginas bloqueadas, o `VM_PFNMAP` páginas. (Los paquetes marcados con el indicador del kernel-internal `VM_PFNMAP` son áreas de memoria especiales que no son gestionadas por el subsistema de memoria virtual. Estas páginas son creadas típicamente por controladores de dispositivo que mapean las páginas en espacio de usuario.)

: El soporte para Huge `TLB` páginas se agregó en Linux 5.18. Las direcciones dentro de una asignación respaldada por Huge `TLB` páginas deben alinearse al tamaño de página Huge subyacente `TLB`, y el tamaño de la gama se completa hasta un múltiplo del tamaño de página subyacente Huge `TLB`.

### Valores de asesoramiento específicos para Linux

Los siguientes valores de Linux-specific `advice` no tienen contrapartes en la `POSIX` especificada `posix_madvise(3)`, y pueden o no tener contrapartes en la interfaz `madvise()` disponible en otras implementaciones. Tenga en cuenta que algunas de estas operaciones cambian la semántica de accesos a la memoria.

`MADV_REMOVE` (desde Linux 2.6.16)

: Libere un rango de páginas y su tienda de respaldo asociada. Esto equivale a perforar un agujero en el rango correspondiente de la tienda de respaldo (ver `fallocate(2)`). Los accesos posteriores en el rango de dirección especificado verán los datos con un valor de cero.

: El rango de dirección especificado debe ser mapeado compartido y receptible. Esta indicador no puede ser aplicada a páginas bloqueadas, o `VM_PFNMAP` páginas.

: En la implementación inicial, sólo `tmpfs(5)` apoyó `MADV_REMOVE`; pero desde Linux 3.5, cualquier sistema de archivos que soporta el modo `fallocate(2)` `FALLOC_FL_PUNCH_HOLE` también admite `MADV_REMOVE`. Los sistemas de archivos que no soportan `MADV_REMOVE` fallan con el error `EOPNOTSUPP`.

: El soporte para el sistema de archivos Huge `TLB` se agregó en Linux 4.3.

`MADV_DONTFORK` (desde Linux 2.6.16)

: No ponga las páginas en esta gama a disposición del niño después de `fork(2)`. Esto es útil para evitar que la semántica de copia-en-escritura cambie la ubicación física de una página si el padre le escribe después de `fork(2)`. (Estas reubicaciones de página causan problemas para el hardware que DMAs en la página.)

`MADV_DOFORK` (desde Linux 2.6.16)

: Deshacer el efecto de `MADV_DONTFORK`, restaurar el comportamiento predeterminado, por lo que una asignación es heredada a través de `fork(2)`.

`MADV_HWPOISON` (desde Linux 2.6.32)

: Envenenar las páginas en el rango especificado por `addr` y `size` y manejar referencias posteriores a aquellas páginas como una corrupción de memoria de hardware. Esta operación está disponible sólo para procesos privilegiados (`CAP_SYS_ADMIN`). Esta operación puede resultar en el proceso invocante recibiendo un `SIGBUS` y la página que está siendo desatendida.

: Esta función está destinada a probar el código de gestión de errores de memoria; está disponible sólo si el núcleo fue configurado con `CONFIG_MEMORY_FAILURE`.

`MADV_MERGEABLE` (desde Linux 2.6.32)

: Activar el kernel de la misma página Merging (`KSM`) para las páginas en el rango especificado por `addr` y `size`. El núcleo escanea regularmente las áreas de memoria de usuario que han sido marcadas como fusionables, buscando páginas con contenido idéntico. Estas son reemplazadas por una sola página protegida por escrito (que se copia automáticamente si un proceso más adelante quiere actualizar el contenido de la página). `KSM` fusiona sólo páginas anónimas privadas (ver `mmap(2)`).

: La función `KSM` está destinada a aplicaciones que generan muchos casos de los mismos datos (por ejemplo, sistemas de virtualización como `KVM`). Puede consumir mucha potencia de procesamiento; utilizar con cuidado. Vea el archivo fuente del kernel de Linux `Documentation/admin-guide/mm/ksm.rst` para más detalles.

: Las operaciones `MADV_MERGEABLE` y `MADV_UNMERGEABLE` están disponibles solamente si el núcleo fue configurado con `CONFIG_KSM`.

`MADV_UNMERGEABLE` (desde Linux 2.6.32)

: Deshacer el efecto de una operación anterior `MADV_MERGEABLE` en el rango de dirección especificado; `KSM` unmerges las páginas que se habían fusionado en el rango de dirección especificado por `addr` y `size`.

`MADV_SOFT_OFFLINE` (desde Linux 2.6.33)

: Soft offline las páginas en el rango especificado por `addr` y `size`. La memoria de cada página en el rango especificado se conserva (es decir, cuando se accede a continuación, el mismo contenido será visible, pero en un nuevo marco de página física), y la página original está fuera de línea (es decir, no se utiliza, y se toma fuera de la gestión normal de la memoria). El efecto de la operación `MADV_SOFT_OFFLINE` es invisible a (es semán, no semán

: Esta función está destinada a probar el código de gestión de errores de memoria; está disponible sólo si el núcleo fue configurado con `CONFIG_MEMORY_FAILURE`.

`MADV_HUGEPAGE` (desde Linux 2.6.38)

: Activar páginas de Huge Transparent (`THP`) para páginas en el rango especificado por `addr` y `size`. El kernel escaneará regularmente las áreas marcadas como candidatos de página enorme para reemplazarlas con páginas enormes. El kernel también asignará enormes páginas directamente cuando la región está naturalmente alineada al tamaño de página enorme (ver `posix_memalign(2)`).

: Esta característica está dirigida principalmente a aplicaciones que utilizan grandes mapas de datos y acceden a grandes regiones de esa memoria en un momento (por ejemplo, sistemas de virtualización como `QEMU`). Puede desperdiciar la memoria muy fácilmente (por ejemplo, un 2 Cartografía de MB que solo accede 1 byte resultará en 2 MB de memoria cableada en lugar de uno 4 Página KB). Vea el archivo fuente del kernel de Linux `Documentation/admin-guide/mm/transhuge.rst` para más detalles.

: La mayoría de las configuraciones de kernels comunes proporcionan comportamientos de `MADV_HUGEPAGE` por defecto, y por lo tanto `MADV_HUGEPAGE` no es normalmente necesario. Está principalmente destinado a sistemas integrados, donde el comportamiento de `MADV_HUGEPAGE` estilo puede no ser habilitado por defecto en el núcleo. En tales sistemas, esta indicador puede ser utilizada para habilitar selectivamente `THP`. Siempre que se utilice `MADV_HUGEPAGE`, siempre debe estar en regiones de memoria con un patrón de acceso que el desarrollador sabe por adelantado no se arriesgará a aumentar la huella de memoria de la aplicación cuando se activan enormes páginas transparentes.

: Desde Linux 5.4, el escaneo automático de las áreas elegibles y el reemplazo por páginas enormes funciona con páginas anónimas privadas (ver `mmap(2)`), páginas de shmem y páginas respaldadas por archivos. Para todos los tipos de memoria, la memoria sólo puede ser reemplazada por páginas enormes en límites alineados por páginas enormes. Para la memoria con archivos —incluyendo tmpfs (ver `tmpfs(2)`)— la asignación también debe ser naturalmente de granalignada página dentro del archivo. Además, para la memoria de archivos, no de tmpfs, el archivo no debe estar abierto para escribir y la asignación debe ser ejecutable.

: El `VMA` no debe ser marcado `VM_NOHUGEPAGE`, `VM_HUGETLB`, `VM_IO`, `VM_DONTEXPAND`, `VM_MIXEDMAP`, o `VM_PFNMAP`, ni puede ser memoria de pila o respaldado por un `DAX`- dispositivo habilitado (a menos que el `DAX` dispositivo está caliente-plugged como sistema `RAM`). El proceso puede tener `PR_SET_THP_DISABLE` sólo si `PR_THP_DISABLE_EXCEPT_ADVISED` se establece (véase `prctl(2)`).

: Las operaciones `MADV_HUGEPAGE`, `MADV_NOHUGEPAGE` y `MADV_COLLAPSE` solo están disponibles si el núcleo fue configurado con `CONFIG_TRANSPARENT_HUGEPAGE` y la memoria de archivo/shmem solo se admite si el núcleo fue configurado con `CONFIG_READ_ONLY_THP_FOR_FS`.

`MADV_NOHUGEPAGE` (desde Linux 2.6.38)

: Garantiza que la memoria en el rango de dirección especificado por `addr` y `size` no se respaldará por enormes páginas transparentes.

`MADV_COLLAPSE` (desde Linux 6.1)

: Realizar un colapso sincrónico de la mejor comodidad de las páginas nativas mapeadas por el rango de memoria en Páginas de Huge Transparente (THPs). `MADV_COLLAPSE` funciona en el estado actual de memoria del proceso invocante y no hace cambios o garantías persistentes en cómo las páginas serán mapeados, construidos o defectuados en el futuro.

: `MADV_COLLAPSE` admite páginas anónimas privadas (ver `mmap(2)`), páginas de shmem y páginas respaldadas por archivos. Ver `MADV_HUGEPAGE` para información general sobre requisitos de memoria para `THP`. Si el rango proporcionado abarca múltiples VMAs, la semántica del colapso sobre cada `VMA` es independiente de los otros. Si el colapso de una región de página grande / tamaño falla, la operación puede continuar intentando colapsar la página especificada `MADV_COLLAPSE` automáticamente se sujetará el rango proporcionado para ser alineado con una página enorme.

: Todas las páginas no residentes cubiertas por el rango serán primero intercambiadas/predeterminadas, antes de ser copiadas en una página enorme recién asignada. Si las páginas nativas componen la misma página `PTE`-mapped enorme, y están adecuadamente alineadas, la asignación de una nueva página enorme puede ser eliminada y el colapso puede ocurrir en el lugar. Las páginas no cubiertas tendrán sus datos directamente inicializados a 0 en la nueva página enorme. Sin embargo, para que cada región de tamaño y alineación de páginas enormes elegibles se derrumbe, al menos una página debe estar respaldada por la memoria física.

: `MADV_COLLAPSE` es independiente de cualquier sísfo (ver `sysfs(5)`) configuración `/sys/kernel/mm/transparent_hugepage`, ambos en términos de determinar `THP` Elegibilidad y asignación de semántica. Ver archivo fuente del kernel de Linux `Documentation/admin-guide/mm/transhuge.rst` para más información. `MADV_COLLAPSE` también ignora `huge=` montaje tmpfs cuando se opera en archivos tmpfs. Asignación para la nueva página enorme puede entrar en la recuperación directa y/o compactación, independientemente de `VMA` indicadores (aunque `VM_NOHUGEPAGE` es respetado todavía).

: Cuando el sistema tiene múltiples `NUMA` nodos, la página enorme se asignará desde el nodo que proporciona las páginas más nativas.

: Si todas las regiones del tamaño y alineación de páginas enormes comprendidas en el rango solicitado se han consolidado correctamente o ya eran THP mapeadas mediante PMD, la operación se considera exitosa. Esto no garantiza nada sobre otros posibles mapeos de la memoria. Si falla la consolidación de varias áreas alineadas y del tamaño de una página enorme, en `errno` solo se establece el código del fallo más reciente.

`MADV_DONTDUMP` (desde Linux 3.4)

: Excluir de un basurero esas páginas en el rango especificado por `addr` y `size`. Esto es útil en aplicaciones que tienen grandes áreas de memoria que se sabe que no son útiles en un basurero. El efecto de `MADV_DONTDUMP` tiene precedencia sobre la máscara de bits que se establece a través del archivo `/proc/`pid`/coredump_filter` (ver `core(5)`).

`MADV_DODUMP` (desde Linux 3.4)

: Deshacer el efecto de un anterior `MADV_DONTDUMP`.

`MADV_FREE` (desde Linux 4.5)

: La aplicación ya no requiere las páginas en el rango especificado por `addr` y `size`. El núcleo puede liberar estas páginas, pero el freeing podría retrasarse hasta que se produzca la presión de memoria. Para cada una de las páginas que se ha marcado para ser liberada pero no se ha liberado, la operación gratuita será cancelada si el callador escribe en la página. Después de una operación exitosa `MADV_FREE`, cualquier dato de estatura (es, p.e. Sin embargo, las siguientes escrituras a las páginas del rango tendrán éxito y luego el kernel no puede liberar esas páginas suciadas, de modo que el callador siempre pueda ver datos escritos. Si no hay escritura posterior, el kernel puede liberar las páginas en cualquier momento. Una vez que las páginas del rango hayan sido liberadas, el callador verá páginas de cero-fill-on-demand en referencias posteriores de página.

: La operación `MADV_FREE` se puede aplicar solamente a páginas anónimas privadas (ver `mmap(2)`). Antes de Linux 4.12, cuando se liberan páginas en un sistema de swapless, las páginas del rango dado se liberan instantáneamente, independientemente de la presión de memoria.

`MADV_WIPEONFORK` (desde Linux 4.14)

: Presentar el proceso infantil con memoria cero llena en esta gama después de `fork(2)`. Esto es útil en la búsqueda de servidores para asegurar que los datos sensibles por proceso (por ejemplo, `PRNG` semillas, secretos criptográficos, etc.) no se entreguen a los procesos infantiles.

: La operación `MADV_WIPEONFORK` se puede aplicar solamente a páginas anónimas privadas (ver `mmap(2)`).

: Dentro del niño creado por `fork(2)`, el ajuste `MADV_WIPEONFORK` permanece en el rango de dirección especificado. Esta configuración se aclara durante `execve(2)`.

`MADV_KEEPONFORK` (desde Linux 4.14)

: Deshacer el efecto de un anterior `MADV_WIPEONFORK`.

`MADV_COLD` (desde Linux 5.4)

: Desactivar un rango de páginas dado. Esto hará que las páginas sean un objetivo de recuperación más probable si hay una presión de memoria. Esto es una operación no destructiva. El consejo puede ser ignorado para algunas páginas en el rango cuando no es aplicable.

`MADV_PAGEOUT` (desde Linux 5.4)

: Reclame una determinada gama de páginas. Esto se hace para liberar la memoria ocupada por estas páginas. Si una página es anónima, se cambiará. Si una página es respaldada por archivos y sucia, se escribirá de nuevo al almacenamiento de respaldo. El consejo puede ser ignorado para algunas páginas en el rango cuando no sea aplicable.

`MADV_POPULATE_READ` (desde Linux 5.14)

: "Popular (prefault) tablas de página legibles, defectuando en todas las páginas del rango como si lean manualmente de cada página; sin embargo, evite el acceso real de memoria que se habría realizado después de manejar la falla.

: En contraste con `MAP_POPULATE`, `MADV_POPULATE_READ` no oculta errores, se puede aplicar a (partes de) cartografías existentes y siempre popular (prefault) tablas de página leg legibles. Un ejemplo de caso de uso es predeterminar un mapeo de archivos, leer todo contenido de archivo del disco; sin embargo, las páginas no se ensucian y por lo tanto no tendrá que ser escrito de nuevo al disco cuando desalojar las páginas de memoria.

: Dependiendo de la asignación subyacente, mapee la página cero compartida, prealloque la memoria o lea el archivo subyacente; los archivos con agujeros pueden o no preallocalizar bloques. Si el populación falla, una señal `SIGBUS` no se genera; en lugar de eso, se devuelve un error.

: Si `MADV_POPULATE_READ` tiene éxito, todas las tablas de página han sido pobladas (prefaulted) legibles una vez. Si `MADV_POPULATE_READ` falla, algunas tablas de página podrían haber sido pobladas.

: `MADV_POPULATE_READ` no se puede aplicar a asignaciones sin permisos de lectura y asignaciones especiales, por ejemplo, cartografías marcadas con indicadores internas del núcleo como `VM_PFNMAP` o `VM_IO`, o regiones de memoria secretas creadas utilizando `memfd_secret(2)`.

: Tenga en cuenta que con `MADV_POPULATE_READ`, el proceso puede ser asesinado en cualquier momento cuando el sistema se queda sin memoria.

`MADV_POPULATE_WRITE` (desde Linux 5.14)

: Prepara las tablas de páginas para escritura (prefault), provocando anticipadamente la carga de todas las páginas del rango como si se escribiera manualmente en cada una; evita, sin embargo, el acceso efectivo a memoria que se realizaría tras gestionar el fallo de página.

: En contraste con `MAP_POPULATE`, `MADV_POPULATE_WRITE` no oculta errores, se puede aplicar a (partes de) cartografías existentes y siempre popular (prefault) tablas de página writable. Un ejemplo de caso de uso es prealubiar la memoria, rompiendo cualquier CoW (Copy on Write).

: Dependiendo de la asignación subyacente, prealloque la memoria o lea el archivo subyacente; los archivos con agujeros preallocaten bloques. Si el populación falla, no se genera una señal `SIGBUS`; en lugar de ello, se devuelve un error.

: Si `MADV_POPULATE_WRITE` tiene éxito, todas las tablas de página han sido pobladas (prefaulted) de una vez. Si `MADV_POPULATE_WRITE` falla, algunas tablas de página podrían haber sido pobladas.

: `MADV_POPULATE_WRITE` no se puede aplicar a asignaciones sin permisos de escritura y asignaciones especiales, por ejemplo, asignaciones marcadas con indicadores internas del núcleo como `VM_PFNMAP` o `VM_IO`, o regiones de memoria secreta creadas utilizando `memfd_secret(2)`.

: Tenga en cuenta que con `MADV_POPULATE_WRITE`, el proceso puede ser asesinado en cualquier momento cuando el sistema se queda sin memoria.

`MADV_GUARD_INSTALL` (desde Linux 6.13)

: Instale una región de guarda ligero en el rango especificado por `addr` y `size`, causando que cualquier lectura o escritura en el rango resulte en una señal `SIGSEGV` que se está levantando.

: Si la región mapea páginas de memoria, esas asignaciones serán reemplazadas como parte de la operación, aunque si `MADV_GUARD_INSTALL` se aplica a regiones que contienen regiones de guardia ligera preexistentes, se quedan en su lugar.

: Antes de Linux 6.15, esta operación solo era compatible con mapeos privados anónimos en los que se podía escribir. Desde Linux 6.15 se admiten tanto mapeos anónimos como respaldados por archivos, incluidos los de solo lectura.

: La asignación no debe ser mlock'd, mapeo de enormes rangos de tlb, ni contener asignaciones especiales. Por ejemplo, mapas marcados con indicadores internas del núcleo como `VM_PFNMAP` o `VM_IO`, o regiones de memoria secreta creadas usando `memfd_secret(2)`.

: Se devuelve un error `EINVAL` si se intenta en cualquier otro tipo de asignación.

: Esta operación es más eficiente que la asignación de una nueva región de memoria `PROT_NONE`, ya que no requiere el establecimiento de nuevos mapas. En lugar de ello, las regiones de un mapeo existente simplemente tienen manipulados sus tablas de página para establecer el comportamiento deseado. No se utiliza memoria adicional.

: Las regiones de guardia ligero permanecen en tenedor (excepto por cualquier parte que haya tenido `MADV_WIPEONFORK` aplicada a ellos), y no son removidas por `MADV_DONTNEED`, `MADV_FREE`, `MADV_PAGEOUT`, o `MADV_COLD`.

: Intento de `mlock(2)` regiones de guardia ligera fallarán, como `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`.

: Si el mapeo ha cambiado sus atributos, o se divide o no se presenta parcialmente, las regiones de guardia existentes permanecen en su lugar (excepto si no están incluidas).

: Si se mueve una asignación utilizando `mremap(2)`, las regiones de guardia ligero se mueven con ella.

: Las regiones de guardia ligero se retiran cuando no se ven afectadas, en proceso de desgarro, o cuando se aplica la operación `MADV_GUARD_REMOVE` a ellas.

`MADV_GUARD_REMOVE` (desde Linux 6.13)

: Eliminar las regiones de guardia ligera que existen en el rango especificado por `addr` y `size`.

: Todas las asignaciones en el rango que no sean regiones de guardia ligera se quedan en su lugar. La operación se apoya en las asignaciones permitidas por `MADV_GUARD_INSTALL` además de las asignaciones `mlock()`'d, devolviendo un error `EINVAL` de otra manera.

: Cuando se eliminan las regiones de la guardia ligera, actúan como regiones vacías de la cartografía conteniendo. Por lo tanto, las cartografías privadas anónimas se convierten en páginas de cero a pedido y las cartografías respaldadas por archivos se repopulan con el contenido de memoria del contenido actualizado del archivo mapeado subyacente.

: Si se encuentran en la operación páginas enormes transparentes, se quedan en su lugar.

## Valor de retorno

En caso de éxito, `madvise()` devuelve cero. En caso de error, devuelve -1 y `errno` se establece para indicar el error.

## Errores

`EACCES`

: `advice` es `MADV_REMOVE`, pero el rango de dirección especificado no es un mapeo de escritura compartido.

`EAGAIN`

: Un recurso del núcleo no estaba disponible temporalmente.

`EBADF`

: El mapa existe, pero el área mapa algo que no es un archivo.

`EBUSY`

: (para `MADV_COLLAPSE`) No se puede cargar la página enorme a cgroup: límite de cgroup excedido.

`EBUSY`

: (para `MADV_SOFT_OFFLINE`) Cualquier página dentro del rango de dirección especificado no podría estar fuera de línea. Esto podría ocurrir si la página está actualmente en uso o bloqueada.

`EFAULT`

: `advice` es `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, y populando (prefaulting) las tablas de página fallaron porque una `SIGBUS` habría sido generada en el acceso real de la memoria y la razón no es una página envenenada HW (páginas envenenadas HW pueden, por ejemplo, ser creadas usando el indicador `MADV_HWPOISON` descrita en otra página).

`EINVAL`

: `addr` no es alineado a la página o `size` es negativo.

`EINVAL`

: `advice` no es válido.

`EINVAL`

: `advice` es `MADV_COLD` o `MADV_PAGEOUT` y el rango de dirección especificado incluye bloqueado, Huge `TLB` páginas, o `VM_PFNMAP` páginas.

`EINVAL`

: `advice` es `MADV_DONTNEED` o `MADV_REMOVE` y el rango de dirección especificado incluye bloqueado, Huge `TLB` páginas, o `VM_PFNMAP` páginas.

`EINVAL`

: `advice` es `MADV_MERGEABLE` o `MADV_UNMERGEABLE`, pero el núcleo no fue configurado con `CONFIG_KSM`.

`EINVAL`

: `advice` es `MADV_FREE` o `MADV_WIPEONFORK` pero el rango de dirección especificado incluye fichero, Huge `TLB`, `MAP_SHARED`, o `VM_PFNMAP` rangos.

`EINVAL`

: `advice` es `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, pero el rango de dirección especificado incluye rangos con permisos insuficientes o asignaciones especiales, por ejemplo, asignaciones marcadas con indicadores internas del núcleo tales a `VM_IO` o `VM_PFNMAP`, o regiones de memoria secreta creadas utilizando `memfd_secret(2)`.

`EINVAL`

: `advice` es `MADV_GUARD_INSTALL` o `MADV_GUARD_REMOVE`, pero el rango de dirección especificado contiene un mapeo sin soporte.

`EIO`

: (para `MADV_WILLNEED`) El pago en esta área excedería el tamaño máximo del conjunto de residentes del proceso.

`ENOMEM`

: (Para `MADV_WILLNEED`) Memoria insuficiente: falló la carga de páginas.

`ENOMEM`

: (para `MADV_COLLAPSE`) No suficiente memoria: no podía asignar una página enorme.

`ENOMEM`

: Las direcciones en el rango especificado no se mapean actualmente, o están fuera del espacio de dirección del proceso.

`ENOMEM`

: `advice` es `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, y las tablas de página popular (prefaulting) fallaron porque no había suficiente memoria.

`EPERM`

: `advice` es `MADV_HWPOISON`, pero el callador no tiene la capacidad `CAP_SYS_ADMIN`.

`EHWPOISON`

: `advice` es `MADV_POPULATE_READ` o `MADV_POPULATE_WRITE`, y las tablas de página populadas (prefaulting) fallaron porque se encontró una página envenenada por HW (páginas envenenadas por HW pueden, por ejemplo, ser creadas usando el indicador `MADV_HWPOISON` descrita en otra parte de esta página).

## Versiones

Existen versiones de esta llamada al sistema, aplicando una amplia variedad de valores `advice`s en muchas otras implementaciones. Otras implementaciones suelen implementar al menos los indicadores enumeradas anteriormente bajo los indicadores de asesoramiento convencional, aunque con alguna variación en la semántica.

`POSIX.1`-2001 describe `posix_madvise(3)` con constantes `POSIX_MADV_NORMAL`, `POSIX_MADV_RANDOM`, `POSIX_MADV_SEQUENTIAL`, `POSIX_MADV_WILLNEED`, y `POSIX_MADV_DONTNEED`, etc., con comportamiento cercano a los indicadores de nombre similar arriba.

### Linux

La implementación de Linux requiere que la dirección `addr` sea alineada con la página, y permite que `size` sea cero. Si hay algunas partes del rango de direcciones especificados que no se mapean, la versión Linux de `madvise()` las ignora y aplica la llamada al resto (pero devuelve `ENOMEM` de la llamada al sistema, como debe).

`madvise(0, 0, advice)` devolverá cero iff `advice` es compatible con el núcleo y puede ser confiado en la sonda para el soporte.

## Estándares

Ninguno.

## Historia

Primero apareció en 4.4BSD.

Desde Linux 3.18, el soporte para esta llamada al sistema es opcional, dependiendo de la configuración de la opción de configuración `CONFIG_ADVISE_SYSCALLS`.

## Véase también

`getrlimit(2)`, `memfd_secret(2)`, `mincore(2)`, `mmap(2)`, `mprotect(2)`, `msync(2)`, `munmap(2)`, `prctl(2)`, `process_madvise(2)`, `posix_madvise(3)`, `core(5)`
