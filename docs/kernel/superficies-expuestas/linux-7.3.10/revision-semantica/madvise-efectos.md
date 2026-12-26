# MADVISE: guardas, descarte, swap y folios

> [Índice semántico](README.md) · [Evidencia lote 015](lote-015.json) · [Validación y autoridad](madvise-validacion.md) · [Memoria y UFFD](memoria.md)

**Corte:** 26-12-2026. Revisión estática focalizada. No se infiere que un consejo de memoria garantice reclamación, residencia, latencia o eliminación verificable de los datos.

## L015-E — Guardas por VMA

MADV_GUARD_INSTALL y MADV_GUARD_REMOVE pasan de MADVISE_MMAP_READ_LOCK a intentar MADVISE_VMA_READ_LOCK. try_vma_read_lock() usa una ruta por VMA solo si el intervalo cabe en una VMA, corresponde al mm propio y no hay userfaultfd armado; para INSTALL en VMA anónima requiere además anon_vma existente, evitando anon_vma_prepare() sin mmap lock. Si no es posible usa el bloqueo mmap de lectura. La instalación elige el recorrido de páginas acorde al bloqueo (walk_page_range_vma_unsafe o walk_page_range_mm_unsafe), la retirada usa walk_page_range_vma. Se mantiene la exclusión de VM_SPECIAL y HUGETLB; instalar rechaza VM_LOCKED, retirar permite bloqueado. Se conservan el intento de instalación, el descarte de entradas no guardas, el reintento acotado y restart_syscall() si se agotan los intentos.

**Resultado:** estrategia de concurrencia nueva, no se declara un nuevo derecho de guardas, promesa de atomicidad o latencia. El caso de THP que aparece concurrentemente y los fallos de página necesitan prueba; no interpretar la guarda como una reserva inmutable de memoria.

## L015-F — COLD/PAGEOUT y folios especiales

En madvise_cold_or_pageout_pte_range(), el caso de PMD enorme presente pasa de pmd_folio() después de excluir huge-zero a vm_normal_folio_pmd(), que puede no devolver folio, y excluye explícitamente folio_is_zone_device(). Las entradas PMD no presentes se omiten, con nueva aceptación diagnóstica de migración o device-private. Se mantiene la comprobación de folios posiblemente compartidos. Hay nuevo filtro explícito de elegibilidad; esto no acredita que un dispositivo concreto antes se reclamara ni que un retorno cero implique desactivación/escritura efectiva.

## L015-G — MADV_FREE en THP y entradas no presentes

En 6.18.66, madvise_free_huge_pmd() descartaba folios posiblemente compartidos y requería trylock incluso si el folio estaba limpio; para el folio PMD completo, limpiaba dirty antes de marcar lazyfree. En 7.3.10 sigue excluyendo huge-zero y ahora también zone-device; para un tramo parcial conserva el control compartido y el trylock antes de intentar dividir. Para PMD completo usa madvise_free_try_prepare_folio(folio, 1): si no está en swap cache ni dirty retorna true sin tomar el lock; en los demás casos exige mapcount igual a 1 antes y después de adquirir lock, no KSM y, si está en swap cache, puede liberar el swap; solo entonces limpia dirty. En PTE el mismo helper usa folio_nr_pages(folio), con una comprobación de mapcount adelantada además de la comprobación bajo lock que existía.

Cambio de elegibilidad y tratamiento del respaldo para el PMD completo: un folio limpio compartido puede alcanzar la marca lazyfree por esta ruta sin la exclusión anterior; **no** se deduce reclamación de datos todavía accesibles por otros procesos. El folio dirty/swapcache no supera el helper si no cumple exclusividad y liberación. La prueba requiere observar estado de folios, mapeos concurrentes, COW y swap real, no únicamente retval.

El manejo de entradas no presentes cambia de conversiones swp_entry y free_swap_and_cache_nr() a representación softleaf y swap_put_entries_direct() con limpieza de PTE; sigue distinguiendo swap de marcas de error/poison. Para WILLNEED la lectura asíncrona de swap y shmem pasa del plug a swap_io_ctx y swap_read_submit(). Estas son dependencias internas que pueden cambiar el coste y el momento de E/S; queda sin determinar la equivalencia completa de vida de referencias, errores y concurrencia.

## L015-H — DONTNEED y equivalencia acotada de COW

La ruta de descarte usa zap_vma_range_batched() con reclaim_pt activado. El campo even_cows=true antiguo desaparece, pero mm/memory.c invierte la representación: should_zap_cows(details) lee !skip_cows, y el inicializador deja skip_cows falso. Sigue admitiendo descarte de páginas privadas COW en ese punto; no es una nueva garantía de conservación de contenido ni una afirmación de igualdad en todo el recorrido de tablas. En MADV_FREE se elimina el recorte redundante del rango en el helper; madvise_walk_vmas() ya entrega el intervalo contenido en la VMA y se comprueba que es anónima. Se conservan restricciones de can_madvise_modify() para descarte en VMA anónima sellada sin autorización efectiva de escritura.

MADV_REMOVE sigue exigiendo archivo, mapping, VMA compartida con posible escritura, sin VM_LOCKED, y delega vfs_fallocate(PUNCH_HOLE|KEEP_SIZE). WILLNEED y REMOVE sustituyen vm_pgoff por vma_start_pgoff(). En destino dicho helper devuelve vm_pgoff; no se ha hallado cambio del offset en esos cálculos. El efecto final sigue dependiendo del FS y del backing store; no se ha verificado toda su cadena de callbacks.

## Matriz de verificación pendiente

| Caso | Evidencias |
|---|---|
| GUARD_INSTALL/REMOVE, VMA única y múltiple, anónima sin/con anon_vma, UFFD y mlock | resultado, marcadores, fallos de acceso, progreso concurrente |
| COLD/PAGEOUT, PMD normal/zero/device-private | estados antes/después, residencia, contadores y efectos |
| FREE en THP completa/parcial, limpia/dirty, compartida/COW, swap cache | elegibilidad, mapcount, datos de otras VMAs, reclamación bajo presión controlada |
| DONTNEED con COW privado, sello y huecos | contenido/permiso, retorno y páginas afectadas; no confundir ENOMEM con ausencia de efectos |
| WILLNEED/REMOVE con offset distinto de cero, shmem/FS | intervalo de archivo, cache, agujeros, error y tamaño |

No hay pruebas ejecutadas. El análisis de swap, fallos, reclaim y todos los drivers permanece abierto.

## Fuentes primarias

- include/linux/leafops.h: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/leafops.h) (ausente del árbol base).
- include/linux/mm.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/mm.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/mm.h).
- include/linux/swapops.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/swapops.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/swapops.h).
- mm/huge_memory.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/huge_memory.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/huge_memory.c).
- mm/internal.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/internal.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/internal.h).
- mm/madvise.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/madvise.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/madvise.c).
- mm/memory.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/memory.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memory.c).
- mm/pagewalk.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/pagewalk.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/pagewalk.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
