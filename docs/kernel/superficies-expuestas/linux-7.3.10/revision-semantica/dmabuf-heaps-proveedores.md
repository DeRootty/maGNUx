# DMA-BUF heaps: asignación, identidad y proveedores condicionados

**Lote 057 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-057.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-057.md).

La modificación de la guía userspace se acredita contra el registro, dispatcher y proveedores de memoria. Una cabecera idéntica no excluye cambios en nombres, políticas ni mapeo. Las propiedades de la memoria no adjudican competencias ni prometen disponibilidad.

## L057-L — Admisión al heap, asignación y publicación del fd

**Clasificación:** continuidad focal de ioctl y orden de entrega.

El encabezado UAPI DMA_HEAP_IOCTL_ALLOC permanece idéntico. En ambos cortes el minor identifica heap (ENODEV si no existe); fd de entrada debe ser cero, fd_flags y heap_flags ajustarse a máscara y longitud alineada a página no nula. El proveedor asigna el objeto, reserva fd y el dispatcher copia la salida antes de publicar; si copia falla se ejecutan put_unused_fd y dma_buf_put con EFAULT. Se conserva dispatcher por nr y tamaños/direcciones, y compat si está configurado. No presentar esa secuencia como nuevo arreglo de destino, ni confundir reserva con descriptor ya instalado.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-heap.c:52–180](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-heap.c#L52-L180) · [7.3.10 drivers/dma-buf/dma-heap.c:59–200](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-heap.c#L59-L200) · [6.18.66 include/uapi/linux/dma-heap.h:18–53](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/dma-heap.h#L18-L53) · [7.3.10 include/uapi/linux/dma-heap.h:18–53](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/dma-heap.h#L18-L53) · [6.18.66 drivers/dma-buf/dma-buf.c:769–783](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L769-L783) · [7.3.10 drivers/dma-buf/dma-buf.c:807–824](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L807-L824).

**Pendiente L057-L:** Probar longitudes de borde/overflow, variantes ioctl y compat, flags, fd agotados, fallo de salida y permisos del nodo, recursos del proveedor.

## L057-M — Identidad de heap y retirada del alias CMA legado

**Clasificación:** cambio de selección por nombre con continuidad de CMA por defecto.

La base documenta default_cma_region y el selector DMABUF_HEAPS_CMA_LEGACY, que permite un segundo nombre (derivado de CMA) para la misma área. En destino ya no existe ese selector ni la rama explícita de alias; se conserva default_cma_region si hay área por defecto. El código genérico usa nombre de heap al crear nodo dma_heap/<nombre> y comprueba duplicados; la configuración de heaps pasa bool a tristate. La desaparición del alias automático no demuestra ausencia universal de un nombre antiguo: el nuevo recorrido de regiones DT puede registrar el mismo nombre si existe como región. La guía de destino usa default_cma_region en la lista pero default-cma-region en otra frase; el literal de código usa guiones bajos. No rebautizar nombres por conveniencia.

**Evidencia fijada:** [6.18.66 Documentation/userspace-api/dma-buf-heaps.rst:14–28](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/dma-buf-heaps.rst#L14-L28) · [7.3.10 Documentation/userspace-api/dma-buf-heaps.rst:26–54](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/dma-buf-heaps.rst#L26-L54) · [6.18.66 drivers/dma-buf/heaps/Kconfig:1–24](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/Kconfig#L1-L24) · [7.3.10 drivers/dma-buf/heaps/Kconfig:1–22](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/Kconfig#L1-L22) · [6.18.66 drivers/dma-buf/heaps/cma_heap.c:398–426](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/cma_heap.c#L398-L426) · [7.3.10 drivers/dma-buf/heaps/cma_heap.c:397–421](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/cma_heap.c#L397-L421) · [6.18.66 drivers/dma-buf/dma-heap.c:225–314](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-heap.c#L225-L314) · [7.3.10 drivers/dma-buf/dma-heap.c:232–321](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-heap.c#L232-L321).

**Pendiente L057-M:** Probar configuraciones built-in/módulo, área por defecto por parámetros y DT, nombres antiguos, duplicados y agotamiento de minor; comprobar compat usuarios existentes y discrepancia de guion.

## L057-N — Heaps para regiones CMA reutilizables de Device Tree

**Clasificación:** ampliación de proveedores condicionada por plataforma.

Destino obtiene áreas registradas vía dma_contiguous_get_area_by_idx, crea heap por cma_get_name además del default; los fallos por área se registran y continúa. rmem_cma valida reusable y ausencia de no-map, alineación y reserva; registra el CMA en lista de capacidad finita y la guía describe full node name. Base podía establecer región por defecto sin este recorrido de heaps. Posible default referenciado también en colección DT; los dos nodos no garantizan dos pools distintos. El nombre físicamente significativo no prueba autoridad ni contigüidad en IOVA; esa comprobación es del proveedor/dispositivo.

**Evidencia fijada:** [6.18.66 kernel/dma/contiguous.c:469–503](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/dma/contiguous.c#L469-L503) · [7.3.10 kernel/dma/contiguous.c:55–84](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/dma/contiguous.c#L55-L84) · [7.3.10 kernel/dma/contiguous.c:505–589](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/dma/contiguous.c#L505-L589) · [6.18.66 drivers/dma-buf/heaps/cma_heap.c:373–426](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/cma_heap.c#L373-L426) · [7.3.10 drivers/dma-buf/heaps/cma_heap.c:372–421](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/cma_heap.c#L372-L421) · [7.3.10 Documentation/userspace-api/dma-buf-heaps.rst:26–74](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/dma-buf-heaps.rst#L26-L74).

**Pendiente L057-N:** Probar nodos reutilizables/no-map, parámetros de arranque, duplicados, faltas de reserva, nombres completos y relación física de pools; no afirmar disponibilidad universal.

## L057-O — Contabilidad cgroup opcional del system heap

**Clasificación:** ampliación de política de asignación, no nueva estructura ioctl.

Destino introduce mem_accounting parámetro booleano de lectura 0444 con valor inicial false y exporta símbolo. El system heap agrega __GFP_ACCOUNT al asignar páginas cuando está activo; base llama alloc_pages sin esa condición. El allocator CMA sigue delegando en cma_alloc y no se observa esa condición en las rutas revisadas. No generalizar a todos los exporters ni prometer contabilidad de cada byte o de todo el buffer: es un cambio de flags de asignación de páginas del system heap. Mantiene el rechazo EINTR por señal fatal.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-heap.c:43–68](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-heap.c#L43-L68) · [7.3.10 drivers/dma-buf/dma-heap.c:47–74](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-heap.c#L47-L74) · [6.18.66 drivers/dma-buf/heaps/system_heap.c:303–367](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/system_heap.c#L303-L367) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:378–449](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L378-L449) · [7.3.10 include/linux/dma-heap.h:43–51](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/dma-heap.h#L43-L51) · [6.18.66 drivers/dma-buf/heaps/cma_heap.c:298–315](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/cma_heap.c#L298-L315) · [7.3.10 drivers/dma-buf/heaps/cma_heap.c:300–317](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/cma_heap.c#L300-L317).

**Pendiente L057-O:** Verificar módulo/boot param y configuración memcg, cargo/descargo, OOM y atribución con transferencia y lifetime; revisar CMA y exporters ajenos de forma separada.

## L057-P — system_cc_shared: memoria compartida de VM confidencial

**Clasificación:** nuevo proveedor condicionado de memoria con efectos de acceso y limpieza.

Se añade proveedor system_cc_shared sujeto a CONFIG_DMABUF_HEAPS_SYSTEM_CC_SHARED, soporte ARCH_HAS_MEM_ENCRYPT, system integrado, ausencia de CONFIG_HIGHMEM y CC_ATTR_MEM_ENCRYPT activo. Usa mismo allocator con priv cc_shared; descifra páginas, aplica DMA_ATTR_CC_SHARED en map y pgprot_decrypted en mmap/vmap. En release y error de exportación se reintenta cifrar; páginas que no pueden volver a cifrarse se dejan intencionadamente sin liberar para impedir reutilización. No es memoria privada del invitado ni prueba de seguridad CoCo/TDISP, y no toda plataforma crea el nodo. En unmap se pasa attrs=0: registrar para contraste de DMA API, no declarar error sin revisar implementación por arquitectura.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/heaps/system_heap.c:323–428](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/system_heap.c#L323-L428) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:51–94](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L51-L94) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:159–184](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L159-L184) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:228–296](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L228-L296) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:340–376](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L340-L376) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:401–542](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L401-L542) · [7.3.10 drivers/dma-buf/heaps/Kconfig:8–14](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/Kconfig#L8-L14) · [7.3.10 Documentation/userspace-api/dma-buf-heaps.rst:19–24](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/dma-buf-heaps.rst#L19-L24).

**Pendiente L057-P:** Probar VM con/sin memoria cifrada y HIGHMEM, asignación/descifrado/recifrado fallido, mapeos CPU/DMA, attrs de unmap y contabilidad; no inferir confidencialidad ni acceso de dispositivo sin hardware.

## L057-Q — Mapeo del system heap por segmentos

**Clasificación:** modificación de implementación con rango y protección observables.

Base itera páginas y llama remap_pfn_range una por página; destino recorre scatterlist para ubicar offset, mapea segmentos limitados por VMA y usa la protección seleccionada (descifrada si cc_shared). vmap conserva construcción de lista de páginas pero elige pgprot en destino. El despacho genérico verifica rango antes de callback; la nueva agrupación no prueba equivalencia ante fallos parciales ni nuevas garantías de atomicidad. Distinguir memoria virtualmente contigua de contigüidad física del CMA.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/heaps/system_heap.c:184–230](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/heaps/system_heap.c#L184-L230) · [7.3.10 drivers/dma-buf/heaps/system_heap.c:228–296](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/heaps/system_heap.c#L228-L296) · [6.18.66 drivers/dma-buf/dma-buf.c:205–224](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L205-L224) · [7.3.10 drivers/dma-buf/dma-buf.c:228–249](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L228-L249) · [6.18.66 Documentation/userspace-api/dma-buf-heaps.rst:14–28](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/dma-buf-heaps.rst#L14-L28) · [7.3.10 Documentation/userspace-api/dma-buf-heaps.rst:14–39](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/dma-buf-heaps.rst#L14-L39).

**Pendiente L057-Q:** Probar offset intermedio, segmentos y tamaños, mapeo parcial, fallos, page size/arquitectura, protecciones y llamadas de sincronización; conservar L057-P para ruta cifrada.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
