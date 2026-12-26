# Memoria: userfaultfd, PAGEMAP_SCAN, NUMA y sellado

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 005](lote-005.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10, commits fijados en el índice. Revisión estática focalizada, sin pruebas compiladas ni ejecución. Los tamaños deducidos a partir de tipos UAPI se deben comprobar con sizeof/offsetof nativo y compat; errores no exhaustivos.

## 1. userfaultfd: extensión del protocolo

La syscall ya existía en ambas revisiones. El código de gestión del descriptor que estaba en fs/userfaultfd.c en base se encuentra en mm/userfaultfd.c en destino; el desplazamiento del código no es retirada de la ABI. La negociación UFFDIO_API conserva su código y permite distinguir capacidades disponibles y solicitadas.

| Nueva declaración UAPI | Significado |
|---|---|
| UFFD_FEATURE_RWP, bit 17 | Protección de lectura y escritura para seguimiento de accesos |
| UFFD_FEATURE_RWP_ASYNC, bit 18 | Resolución automática en el kernel al acceder a páginas protegidas |
| UFFDIO_REGISTER_MODE_RWP, bit 3 | Registro de VMA en modo RWP |
| UFFD_PAGEFAULT_FLAG_RWP, bit 3 | Razón del evento de fallo |
| UFFDIO_RWPROTECT, ordinal 0x09 | Aplicación/retirada de protección RWP |
| UFFDIO_SET_MODE, ordinal 0x0a | Cambiar RWP_ASYNC durante la vida del contexto |

RWP observa accesos de lectura y escritura; no es la protección exclusivamente contra escritura WP precedente. Comparten la marca de PTE usada por userfaultfd, por lo que no pueden coexistir WP y RWP en la misma VMA. El registro RWP requiere haber negociado UFFD_FEATURE_RWP; RWP_ASYNC sin RWP se rechaza durante UFFDIO_API. Se rechazan VMAs no compatibles e inicialmente inaccesibles (PROT_NONE), además de controles de permiso y alineación de las antiguas rutas. No confundir la máscara global de ioctls de UFFDIO_API con la máscara específica de rango que devuelve REGISTER. CONFIG_USERFAULTFD_RWP depende de 64BIT, ARCH_HAS_PTE_PROTNONE y HAVE_ARCH_USERFAULTFD_WP; la disponibilidad real comprueba también VM_UFFD_RWP y pgtable_supports_uffd(). UFFDIO_API informa los features efectivos y solo habilita los solicitados.

### UFFDIO_RWPROTECT

Argumento uffdio_rwprotect de 24 bytes (rango start/len y mode, de 64 bits). El bit RWP aplica protección frente a acceso; al faltar ese bit, se retira. DONTWAKE (bit 1) solo es válido al retirar protección; en ausencia de DONTWAKE se despiertan las tareas que corresponden al rango tras liberar. Se exige rango válido y con VMAs RWP, con comprobación previa de las VMAs recorridas y alineación de hugepage cuando corresponda. EAGAIN si el mapeo cambia, EFAULT por copia, EINVAL por modos/rango inválidos, ENOENT si no hay una VMA RWP elegible o la recorrida no está registrada RWP, ESRCH si se extingue el mm. No se certifica atomicidad completa más allá de la prevalidación observada.

### UFFDIO_SET_MODE

Argumento de 16 bytes enable/disable (dos máscaras de 64 bits). No se permite solapamiento, flags distintos de RWP_ASYNC o funciones no admitidas; activarlo exige RWP negociado. El handler bloquea escrituras de mmap y espera fallos en curso sobre las VMAs del contexto antes de cambiar el estado; al pasar a resolución asíncrona despierta los fallos pendientes para que reintenten. No promete generación de un evento por cada acceso cuando está activo el modo asíncrono. El estado se altera en el contexto asociado al fd, no globalmente en el sistema.

La autoridad para crear userfaultfd vía syscall conserva UFFD_USER_MODE_ONLY o, para fallos de kernel, CAP_SYS_PTRACE o el sysctl unprivileged_userfaultfd. La creación alternativa mediante /dev/userfaultfd usa los permisos del dispositivo y su ioctl específico; no equiparar ambas vías de acceso. UFFD_FEATURE_EVENT_FORK exige CAP_SYS_PTRACE en la negociación. No se declara autorización ilimitada para observar memoria de otros procesos.

## 2. PAGEMAP_SCAN: cambio semántico de una categoría existente

PAGE_IS_ACCESSED (bit 9) se incorpora en linux/fs.h como categoría de PAGEMAP_SCAN. No equivale al bit de acceso de hardware ni a un registro global de toda lectura. En el recorrido de PTE presente/swap y sus variantes hugepage consultadas, el destino distingue la VMA registrada como RWP y la ausencia de marca UFFD. Una PTE no poblada en RWP no se contabiliza como parte del working set.

**Diferencial del contrato anterior:** en v6.18.66 la categoría PAGE_IS_WRITTEN de la rutina pagemap_page_category se aplicaba cuando la PTE no tenía la marca write-protect de userfaultfd (incluso PTE no poblada, sin exigir VM_UFFD_WP). En v7.3.10 la misma categoría se condiciona a que la VMA esté efectivamente registrada WP.

| Situación en las rutas PTE cotejadas | Base PAGE_IS_WRITTEN | Destino PAGE_IS_WRITTEN |
|---|---|---|
| PTE sin marca UFFD y VMA registrada WP | Sí | Sí |
| PTE sin marca UFFD y VMA no registrada WP | Sí | No |
| PTE no poblada y VMA no registrada WP | Sí | No |

En destino, PAGE_IS_ACCESSED se declara en rutas RWP cuando no está puesta la marca de protección, y no reemplaza a PAGE_IS_WRITTEN. El camino rápido se ajusta a la misma distinción por VMA. La interpretación de resultados de binarios antiguos que no registraban WP necesita revisión; no se asume que su contador siga midiendo lo mismo. La opción PM_SCAN_WP_MATCHING continúa siendo WP, no un sustituto de UFFDIO_RWPROTECT; invertir una categoría no demuestra por sí solo que todo el rango haya sido previamente protegido o pertenezca a RWP. Distinguir acceso observado, registro de VMA, estado presente y huecos.

## 3. NUMA: get_mempolicy y reconfiguración de nodos

La cabecera nombra el enum mempolicy_mode, sin alterar los valores observados, y define MPOL_USER_NODEMASK_FLAGS = STATIC_NODES | RELATIVE_NODES. MPOL_MODE_FLAGS conserva también NUMA_BALANCING como flag legal.

Cambio interno con efecto visible: mpol_store_user_nodemask usaba MPOL_MODE_FLAGS en base, pero en destino usa la nueva intersección. Así, una política con NUMA_BALANCING sin STATIC/RELATIVE deja de almacenar su máscara como user_nodemask y conserva el conjunto permitido por cpuset como referencia. En do_get_mempolicy, cuando se pide nmask por la vía ordinaria, pasa de devolver el user_nodemask guardado a devolver get_policy_nodemask (la máscara efectiva de la política). La ruta de rebind usa la referencia de cpuset para remapear cuando no está fijada una máscara estática o relativa. Esto corrige la distinción entre balancear NUMA y considerar la máscara absoluta/relativa; no implica que la ubicación de toda página cambie inmediatamente.

Prueba necesaria: set_mempolicy/mbind con MPOL_BIND y NUMA_BALANCING, comparar máscara consultada antes/después de modificación de cpuset, incluyendo variantes estática/relativa y la consulta explícita MPOL_F_MEMS_ALLOWED que sigue su rama propia. Se deben fijar NUMA, cpusets y soporte de migración.

## 4. mseal: corrección documental frente a cambio efectivo

Documentation/userspace-api/mseal.rst cambia EPERM por ENOSYS para kernel sin implementación y aclara que se construye solo en kernels de 64 bits. mm/Makefile ya condicionaba mseal.o a CONFIG_64BIT y MMU en ambos extremos; kernel/sys_ni.c conserva el fallback. Es una corrección de documentación para la configuración sin implementación, no una nueva syscall o un cambio demostrado de ese errno. Distinguir kernel de 32 bits de proceso compat ejecutado por kernel de 64 bits.

El código se reorganiza: en ambos extremos flags debe ser cero, start alineado, página final redondeada sin overflow, rango vacío devuelve cero, huecos producen ENOMEM y se aplica sello VMA a un intervalo mapeado; el bloqueo es interrumpible. En el cargador ELF, para la personalidad MMAP_PAGE_ZERO, base intenta do_mseal(0, PAGE_SIZE, 0) incluso tras el intento de mmap; destino invoca mseal_mmap_page_zero únicamente cuando vm_mmap devuelve cero (la dirección solicitada y señal de éxito aquí). El helper registra fallo de sellado, pero no se afirma que aborte la ejecución. Es un cambio de tratamiento del fallo del mapeo de página cero, cuya verificación queda pendiente. El sello de VMA no se equipara a inmutabilidad del contenido ni a un sello de archivo. No se ha certificado todo el conjunto de operaciones prohibidas ni atomicidad en fallos de división de VMAs.

## 5. Pruebas pendientes

Probar negociación UFFD, rechazo WP/RWP, modos síncrono y asíncrono, cambio durante fallos pendientes, PTE normal y huge, regiones no pobladas, read-only y permisos; consultar PAGEMAP_SCAN antes/después de activar WP/RWP; NUMA/cpuset; mseal con configuración, compat, huecos, alineación y fallos. La identidad de syscall y cabecera no basta para validar el contrato. No se han ejecutado estas pruebas.

## Fuentes primarias

- `fs/binfmt_elf.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/binfmt_elf.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/binfmt_elf.c).
- `include/uapi/linux/userfaultfd.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/userfaultfd.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/userfaultfd.h).
- `fs/userfaultfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/userfaultfd.c) · sin blob obtenido en destino.
- `mm/userfaultfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/userfaultfd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/userfaultfd.c).
- `include/linux/userfaultfd_k.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/userfaultfd_k.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/userfaultfd_k.h).
- `mm/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/Kconfig).
- `include/uapi/linux/fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fs.h).
- `fs/proc/task_mmu.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/task_mmu.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/task_mmu.c).
- `include/uapi/linux/mempolicy.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/mempolicy.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/mempolicy.h).
- `mm/mempolicy.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mempolicy.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mempolicy.c).
- `Documentation/userspace-api/mseal.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/mseal.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/mseal.rst).
- `mm/mseal.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/mseal.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/mseal.c).
- `mm/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/Makefile).
- `kernel/sys_ni.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/sys_ni.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/sys_ni.c).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
