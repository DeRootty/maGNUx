# DMA-BUF: descriptores, sincronización y límites de revocación

**Lote 057 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-057.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-057.md).

La continuidad de UAPI idéntica no exime de comprobar callbacks implementados. Se delimita al despacho principal, export/import de fences, nombre, contrato genérico de invalidación y proveedor udmabuf; no se afirma cobertura exhaustiva de drivers consumidores.

## L057-F — Identidad del descriptor, mmap y consulta de tamaño

**Clasificación:** continuidad focal con traza añadida.

Se conserva el superblock pseudo DMA_BUF_MAGIC, la tabla fops, la identificación por f_op y la obtención de fd por fget (EBADF si ausente, EINVAL si tipo ajeno). mmap exige callback del exporter y rango dentro de tamaño en páginas; destino añade traza anterior al callback. llseek solo acepta SEEK_END/SEEK_SET con offset cero (SEEK_CUR se rechaza pese al comentario que lo menciona), no lectura ordinaria ni resize. No confundir descriptor reconocido con autorización a toda su memoria o capacidad DMA de cualquier dispositivo.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf.c:188–253](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L188-L253) · [7.3.10 drivers/dma-buf/dma-buf.c:211–276](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L211-L276) · [6.18.66 drivers/dma-buf/dma-buf.c:584–628](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L584-L628) · [7.3.10 drivers/dma-buf/dma-buf.c:609–653](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L609-L653) · [6.18.66 drivers/dma-buf/dma-buf.c:794–829](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L794-L829) · [7.3.10 drivers/dma-buf/dma-buf.c:834–875](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L834-L875) · [6.18.66 include/uapi/linux/magic.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/magic.h) · [7.3.10 include/uapi/linux/magic.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h).

**Pendiente L057-F:** Probar fstatfs, fd erróneo, lseek, mapeo inválido, proveedores sin mmap y credenciales/compat; aclarar comentario SEEK_CUR ya contradictorio en base.

## L057-G — Coherencia CPU y señalización poll

**Clasificación:** continuidad focal de despacho y semántica, no exclusión.

La cabecera UAPI es idéntica. DMA_BUF_IOCTL_SYNC copia estructura, rechaza flags ajenos o sin READ/WRITE, traduce dirección y llama begin/end. La cabecera distingue sincronización de caché de exclusión frente a procesos/dispositivos. poll conserva selección de EPOLLIN/EPOLLOUT, reserva y callbacks de fences con referencia al archivo; que se señale listo no constituye por sí solo exclusión o autoridad de acceso a la memoria. Permanecen callbacks de CPU dependientes del exporter.

**Evidencia fijada:** [6.18.66 include/uapi/linux/dma-buf.h:22–85](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/dma-buf.h#L22-L85) · [7.3.10 include/uapi/linux/dma-buf.h:22–85](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/dma-buf.h#L22-L85) · [6.18.66 drivers/dma-buf/dma-buf.c:278–380](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L278-L380) · [7.3.10 drivers/dma-buf/dma-buf.c:303–405](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L303-L405) · [6.18.66 drivers/dma-buf/dma-buf.c:515–552](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L515-L552) · [7.3.10 drivers/dma-buf/dma-buf.c:540–577](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L540-L577) · [6.18.66 drivers/dma-buf/dma-buf.c:1401–1451](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L1401-L1451) · [7.3.10 drivers/dma-buf/dma-buf.c:1540–1590](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L1540-L1590).

**Pendiente L057-G:** Probar flags, señales/reintentos, poll/epoll con fences y escritura/lectura; controlar coherencia y carreras por proveedor/hardware.

## L057-H — Exportar e importar sync_file asociado a reservas

**Clasificación:** continuidad focal de UAPI y secuencia de publicación.

Con CONFIG_SYNC_FILE se conservan ambos ioctls; el export valida READ/WRITE, crea fd CLOEXEC, obtiene fence (stub si ninguna), crea sync_file, copia número antes de instalar fd y libera referencia/reserva ante EFAULT. Import valida flags y fd de fence; reserva sus entradas y las añade bajo lock con uso READ o WRITE. El export es una instantánea de fences pertinentes, no bloqueo de toda actividad futura ni operación atómica con posteriores envíos. No adjudicar nuevas garantías de atomicidad por cabecera idéntica.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf.c:410–514](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L410-L514) · [7.3.10 drivers/dma-buf/dma-buf.c:435–538](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L435-L538) · [6.18.66 include/uapi/linux/dma-buf.h:87–181](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/dma-buf.h#L87-L181) · [7.3.10 include/uapi/linux/dma-buf.h:87–181](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/dma-buf.h#L87-L181) · [6.18.66 drivers/dma-buf/sync_file.c](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/sync_file.c) · [7.3.10 drivers/dma-buf/sync_file.c](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/sync_file.c).

**Pendiente L057-H:** Ensayar falta de CONFIG_SYNC_FILE, flags, fd ajeno, copia de salida errónea y recursos, fences compuestas, compat, carreras con nuevos trabajos y operaciones sync_file restantes.

## L057-I — Nombre mutable e incertidumbre documental sobre EBUSY

**Clasificación:** continuidad con discrepancia heredada entre comentario y código.

DMA_BUF_SET_NAME_A/B sigue llegando a dma_buf_set_name. En ambos extremos copia nombre con límite DMA_BUF_NAME_LEN, devuelve error de copia/asignación o sustituye nombre bajo spinlock. El comentario afirma EBUSY si ya hay attachments, pero el cuerpo inspeccionado no comprueba attachments. Se registra discrepancia en ambos extremos, no nueva regresión. El nombre es rótulo mutable para observabilidad, no identidad inmutable ni autorización.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf.c:382–408](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L382-L408) · [7.3.10 drivers/dma-buf/dma-buf.c:407–433](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L407-L433) · [6.18.66 drivers/dma-buf/dma-buf.c:554–567](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L554-L567) · [7.3.10 drivers/dma-buf/dma-buf.c:579–592](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L579-L592) · [6.18.66 include/uapi/linux/dma-buf.h:172–181](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/dma-buf.h#L172-L181) · [7.3.10 include/uapi/linux/dma-buf.h:172–181](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/dma-buf.h#L172-L181).

**Pendiente L057-I:** Probar cambio de nombre con/sin attachments, longitudes, fallos y observación concurrente; resolver documentación upstream sin afirmar que todo caller externo carece de controles.

## L057-J — Invalidación de mapeos y revocabilidad del importador

**Clasificación:** modificación de implementación con efectos dependientes del proveedor.

Base move_notify recorre importers bajo reserva; destino invalidate_mappings llama solo si hay callback e incorpora attach_revocable. La guía del código distingue espera de fences y espera de unmap: retorno del aviso no implica cesación de DMA; importadores pinned sin callback pueden demorar indefinidamente. El nuevo helper dma-buf-mapping construye scatterlist DMA sin lista CPU para vectores físicos/MMIO; es interno, no una syscall ni concesión general de acceso. Se elimina el selector experimental DMABUF_MOVE_NOTIFY. El consumidor Virtio-GPU ya documentado en [L046](virt-gpu-restauracion.md) y casos [L020](red-netdev-genl.md)/[L050](iio-buffer-vida.md) no se recontabilizan; este corte añade el proveedor genérico.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf.c:1258–1275](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L1258-L1275) · [7.3.10 drivers/dma-buf/dma-buf.c:1350–1414](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L1350-L1414) · [6.18.66 drivers/dma-buf/Kconfig:43–53](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/Kconfig#L43-L53) · [7.3.10 drivers/dma-buf/Kconfig:33–58](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/Kconfig#L33-L58) · [6.18.66 include/linux/dma-buf.h:460–477](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/dma-buf.h#L460-L477) · [7.3.10 include/linux/dma-buf.h:449–462](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/dma-buf.h#L449-L462) · [7.3.10 drivers/dma-buf/dma-buf-mapping.c:13–94](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf-mapping.c#L13-L94).

**Pendiente L057-J:** Contrastar llamadas de cada importer/exporter, revocación acotada, fences, unmap, IOMMU y MMIO; no elevar contrato de callback a garantía de hardware. Mantener pruebas previas L020/L046/L050.

## L057-K — UDMABUF: creación desde memfd y mapeo de páginas

**Clasificación:** continuidad focal con refactor de representación interna.

La cabecera UAPI es idéntica. CREATE/LIST copia argumentos y limita lista; ambos comprueban alineación, límites de páginas, fd memfd shmem/hugepages, F_SEAL_SHRINK exigido y F_SEAL_WRITE/F_SEAL_FUTURE_WRITE prohibidos bajo inode_lock_shared antes de pin. CLOEXEC es condicionado por flag; se delega liberación al dma_buf al fallar instalación. El destino registra punteros de página en lugar del par folio/offset por página, conserva pin de folios y usa page_to_pfn en fault, con SIGBUS fuera de rango y mmap solo si VMA compartible. No extender a memfd de cualquier clase ni equiparar pin con revocación segura.

**Evidencia fijada:** [6.18.66 include/uapi/linux/udmabuf.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/udmabuf.h) · [7.3.10 include/uapi/linux/udmabuf.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/udmabuf.h) · [6.18.66 drivers/dma-buf/udmabuf.c:48–143](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/udmabuf.c#L48-L143) · [7.3.10 drivers/dma-buf/udmabuf.c:47–129](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/udmabuf.c#L47-L129) · [6.18.66 drivers/dma-buf/udmabuf.c:294–349](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/udmabuf.c#L294-L349) · [7.3.10 drivers/dma-buf/udmabuf.c:269–348](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/udmabuf.c#L269-L348) · [6.18.66 drivers/dma-buf/udmabuf.c:375–472](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/udmabuf.c#L375-L472) · [7.3.10 drivers/dma-buf/udmabuf.c:350–446](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/udmabuf.c#L350-L446) · [6.18.66 drivers/dma-buf/udmabuf.c:474–545](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/udmabuf.c#L474-L545) · [7.3.10 drivers/dma-buf/udmabuf.c:449–520](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/udmabuf.c#L449-L520).

**Pendiente L057-K:** Probar límites/overflow, fd rechazados, sellos y carreras, múltiples folios/hugepages, mapeo y limpieza, credenciales/LSM, compat y proveedor DMA.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
