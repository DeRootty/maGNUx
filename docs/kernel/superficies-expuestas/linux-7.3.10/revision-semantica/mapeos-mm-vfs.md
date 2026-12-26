# Mapeos MM/VFS: mremap, mincore y dependencias de protección

> [Índice semántico](README.md) · [Evidencia lote 015](lote-015.json) · [Memoria y UFFD](memoria.md) · [ELF/coredump](elf-coredump.md)

**Corte:** 26-12-2026. Cotejo estático focalizado. Se separan las diferencias de admisión, los efectos y las convenciones internas; los códigos de errno se expresan positivos en prosa y negativos en código kernel. No se cubren todos los drivers de mmap ni todas las arquitecturas.

## L015-K — mremap: margen de VMA antes de efectos

Base: check_mremap_params() exigía, para MREMAP_FIXED o DONTUNMAP, map_count+2 < sysctl_max_map_count-3 (en enteros ordinarios, map_count ≤ límite-6). La preparación del movimiento exigía map_count < límite-3 (≤ límite-4). En destino se elimina el chequeo inicial específico de esas opciones y se introduce check_map_count_against_split_early() después de tomar mmap_write_lock y antes de cualquier mremap efectivo: margen de 4 VMA, más 1 para DONTUNMAP, con comparación ≤ límite. Se aplica a todos los tipos de remap, no solo a vrm_implies_new_addr. check_map_count_against_split() posterior exige margen de 2, más 1 si DONTUNMAP de VMA bloqueada requiere predivisión.

Consecuencia localizada con límite estable: un movimiento FIXED sin DONTUNMAP puede superar ahora la prueba temprana con map_count=límite-4, rechazada antes; una reducción/operación in-place sin FIXED ni DONTUNMAP a map_count=límite-3 no estaba sujeta a ese antiguo chequeo temprano y ahora recibe ENOMEM antes de la modificación. Las demás condiciones siguen siendo necesarias y no se garantiza éxito en el primer caso. La nueva comprobación temprana evita efectos de **ese** fallo concreto, no garantiza restauración ante otros fallos ni atomicidad de mremap multirrango.

## L015-L — UFFD, protección y movimiento de PTE

En move_ptes(), cuando se debe limpiar la protección userfaultfd al mover una entrada, la ruta nueva para PTE presente normaliza una PTE RWP marcada mediante pte_modify(pte, vma->vm_page_prot) antes de eliminar la marca UFFD; el comentario explica el fin de evitar un fallo de tipo NUMA-hinting inicial por esa protección. Se adapta así el movimiento a RWP (documentado en lote 005). Entradas de marca WP y swap pasan a los nuevos helpers PTE/softleaf. No implica que toda protección RWP desaparezca al mover una VMA: la condición need_clear_uffd_wp y la negociación de eventos/importación del contexto deben observarse. En mprotect, change_protection() añade lógica RWP y selecciona PAGE_NONE cuando corresponde al perfil ARCH_HAS_PTE_PROTNONE. No atribuir esa protección interna directamente a un nuevo flag PROT de mmap o mprotect.

mprotect_fixup() conserva rechazo EPERM por sello antes de igualdad de flags; la comprobación arquitectónica PFN/MIXEDMAP con PROT_NONE pasa de recorrido mm a recorrido de la VMA ya seleccionada. Cambian representación, helpers de contabilidad y recorrido; no se acredita equivalencia global para todos los tipos de PTE, pkeys ni LSM. Los controles de mmap respecto a permisos de fd, noexec y flags de acceso se mantienen en las ramas cotejadas con la nueva representación vma_flags_t; no se declara identidad de los callbacks suministrados por los FS. Para mseal, se confirma el contraste localizado previo de validación de flags/alineamiento, prevalidación de huecos y página cero; véanse lotes 005 y 010. Los sellos de VMA no son sellos de archivo ni inmutabilidad del contenido.

## L015-M — mincore: PUD enorme y residencia

En destino se incorpora mincore_pud_entry(): cuando pud_is_huge() es verdadero, rellena el tramo con bytes de valor 1 y evita descender (ACTION_CONTINUE). Base no tenía esa callback, aunque sí manejaba PMD enorme y hugetlb; no atribuir un valor incorrecto universal a base sin reproducir el recorrido de tablas de cada perfil. Para hugetlb destino rellena según PTE no vacía y no marcador; para PTE base la nueva distinción de entradas vacías/marcadores y softleaf mantiene la separación entre cache, swap y presente. Se conserva el control can_do_mincore() que en caso de no poder divulgar la residencia devuelve un vector de unos. Un 1 no certifica por sí solo observación autorizada y positiva de residencia; separar caso de enmascaramiento, página grande y página normal. El buffer temporal cambia de página GFP_USER a kmalloc(PAGE_SIZE, GFP_KERNEL); se mantiene EAGAIN si falla.

## L015-N — Mapeos sin MMU y coordenadas de archivo

En mm/nommu.c, do_mmap() incorpora rechazo ENOMEM cuando current->mm->map_count >= get_sysctl_max_map_count(), tras la validación previa y antes de la creación. Base no tenía esa comprobación en ese punto. También reorganiza la publicación en el árbol de regiones tras preasignar el iterador, y la liberación de referencias/memoria en error, con ENOMEM explícito al fallar preasignación. Se registra por separado: no es la ruta de un x86-64 MMU de Zalackware y no implica el mismo umbral de mmap MMU, que usa >. No declarar resueltas todas las fugas o fallos de memoria.

msync() cambia el cálculo de inicio de archivo a linear_page_index(vma,start) << PAGE_SHIFT. Dentro de un rango alineado a página, con pgoff representable sin desbordamiento, el helper equivale al cálculo anterior (delta entre start y vm_start más vm_pgoff en bytes); se conserva llamada a vfs_fsync_range para MS_SYNC con archivo compartido. Se requiere comprobación de tamaños extremos/arquitectura y de fsync por FS; la refactorización no significa mejor durabilidad. mlock/mlockall y brk trasladan flags a vma_flags_t (incluido el control CAP_IPC_LOCK/RLIMIT_MEMLOCK en mlock_future_ok) y permanecen pendientes de un contraste exhaustivo de rutas y fallos, no se afirma equivalencia global.

## Matriz de verificación pendiente

| Caso | Evidencias |
|---|---|
| mremap fijo, no fijo, reducción, DONTUNMAP bloqueado/no bloqueado, cerca del límite estable | retorno y mapa antes/después; límites por tramo y fallo parcial |
| mremap con UFFD WP/RWP, eventos remap activados y desactivados | PTE accesible, evento, estado de protección y primer acceso bajo perfil |
| mincore en PUD/PMD enorme, hugetlb, marcadores y fd sin derecho de divulgación | vector por página, respaldo y autorización, no solo retorno |
| mprotect y mseal; VMA PFNMAP, COW y pkey | error, permisos reales y efectos sin equiparar permiso a decisión |
| mapeo NOMMU a límite y fallo de asignación de iterador | ENOMEM, vida de regiones y referencias, prueba en plataforma separada |
| msync a offset de archivo no cero, mlock y límites | intervalo sincronizado, error, RSS/memlock observado |

Las fuentes internas de MM no se añaden al catálogo de syscalls. Se usan exclusivamente como evidencia del contrato que alcanza user space.

## Fuentes primarias

- include/linux/mm.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/mm.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/mm.h).
- include/linux/mm_types.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/mm_types.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/mm_types.h).
- include/linux/pagemap.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/pagemap.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/pagemap.h).
- include/uapi/asm-generic/mman.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/mman.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/mman.h).
- include/uapi/linux/mman.h: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/mman.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mman.h).
- mm/mincore.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mincore.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mincore.c).
- mm/mlock.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mlock.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mlock.c).
- mm/mmap.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mmap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mmap.c).
- mm/mprotect.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mprotect.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mprotect.c).
- mm/mremap.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mremap.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mremap.c).
- mm/mseal.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mseal.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mseal.c).
- mm/msync.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/msync.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/msync.c).
- mm/nommu.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/nommu.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/nommu.c).
- mm/pagewalk.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/pagewalk.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/pagewalk.c).
- mm/vma.c: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/vma.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/vma.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
