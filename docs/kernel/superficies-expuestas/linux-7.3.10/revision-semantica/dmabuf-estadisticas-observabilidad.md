# DMA-BUF: retirada de estadísticas sysfs y observabilidad persistente

**Lote 057 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-057.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-057.md).

La retirada de una ruta de ABI se acredita mediante su documentación, los listados de extremos y el proveedor eliminado. Las observaciones por descriptores, debug y eventos se distinguen de acceso al buffer y de identidad del objeto. Se conserva el contexto de L020, L046 y L050 sin repetir contratos de red/GPU/IIO.

## L057-A — Retirada efectiva de estadísticas sysfs globales

**Clasificación:** retirada de interfaz observacional, no del proveedor DMA-BUF.

La ABI base describe la colección /sys/kernel/dmabuf/buffers/<inode_number> con dos atributos de solo lectura (exporter_name y size en bytes); el Kconfig advertía de deprecación y coste. En destino ya no existe esa entrada de ABI en testing, ni los dos archivos del proveedor; los listados completos de testing y drivers/dma-buf y el inventario diferencial lo corroboran. No se encuentra una entrada homónima en stable/obsolete consultados. También desaparecen el selector DMABUF_SYSFS_STATS, su objeto del Makefile y el bloque de referencia en la guía del driver. El núcleo DMA_SHARED_BUFFER y proveedores de heaps, sync y udmabuf mantienen sus objetos. No es retirada de todos los DMA-BUF.

**Evidencia fijada:** [6.18.66 Documentation/ABI/testing/sysfs-kernel-dmabuf-buffers:1–24](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-kernel-dmabuf-buffers#L1-L24) · [6.18.66 drivers/dma-buf/Kconfig:69–95](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/Kconfig#L69-L95) · [7.3.10 drivers/dma-buf/Kconfig:60–71](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/Kconfig#L60-L71) · [6.18.66 drivers/dma-buf/Makefile:1–9](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/Makefile#L1-L9) · [7.3.10 drivers/dma-buf/Makefile:1–8](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/Makefile#L1-L8) · [6.18.66 Documentation/driver-api/dma-buf.rst:122–142](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/driver-api/dma-buf.rst#L122-L142) · [7.3.10 Documentation/driver-api/dma-buf.rst:122–137](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/driver-api/dma-buf.rst#L122-L137) · [6.18.66 drivers/dma-buf/dma-buf-sysfs-stats.c:19–51](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf-sysfs-stats.c#L19-L51).

**Pendiente L057-A:** Ensayar configuración base con/sin stats y destino, presencia de nodo y clientes de telemetría; no inferir ausencia de otros productores externos al árbol fijado.

## L057-B — Fin del acoplamiento obligatorio entre exportación y alta de estadísticas

**Clasificación:** retirada de efectos y puntos de fallo específicos.

En base con configuración activa, se crean ksets bajo kernel_kobj y un kobject nombrado por inode; setup exige exp_name, asigna memoria, puede fallar y se ejecuta antes de publicar datos del archivo/lista. Los errores abortan la exportación y release desmonta el objeto estadístico; con configuración inactiva los stubs no hacen nada. Destino elimina esos pasos, su campo sysfs_entry y la inicialización de sysfs: la vida del objeto sigue ligada a release, referencia de archivo, lista y recursos del exporter. No afirmar desaparición de todos los errores de asignación ni equivalencia de observaciones temporales.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf-sysfs-stats.c:60–105](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf-sysfs-stats.c#L60-L105) · [6.18.66 drivers/dma-buf/dma-buf-sysfs-stats.c:107–201](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf-sysfs-stats.c#L107-L201) · [6.18.66 drivers/dma-buf/dma-buf-sysfs-stats.h:11–34](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf-sysfs-stats.h#L11-L34) · [6.18.66 drivers/dma-buf/dma-buf.c:142–179](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L142-L179) · [7.3.10 drivers/dma-buf/dma-buf.c:166–202](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L166-L202) · [6.18.66 drivers/dma-buf/dma-buf.c:683–759](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L683-L759) · [7.3.10 drivers/dma-buf/dma-buf.c:708–778](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L708-L778) · [6.18.66 drivers/dma-buf/dma-buf.c:1719–1742](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L1719-L1742) · [7.3.10 drivers/dma-buf/dma-buf.c:1860–1876](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L1860-L1876) · [6.18.66 include/linux/dma-buf.h:433–441](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/dma-buf.h#L433-L441) · [7.3.10 include/linux/dma-buf.h:410–445](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/dma-buf.h#L410-L445).

**Pendiente L057-B:** Inyectar fallos de alta de kobject y allocación en base, comprobar ausencia de dependencia en destino, refs, carrera de cierre y efectos de observación.

## L057-C — Observación por descriptor en procfs

**Clasificación:** continuidad focal de formato y autoridad.

Los dos extremos publican size, count (descontando la referencia temporal de seq_show), exp_name y nombre opcional protegido por lock. El callback sigue en file_operations; seq_show mantiene referencia del fd y añade datos generales, y proc_fdinfo_permission exige PTRACE_MODE_READ_FSCREDS además de generic_permission. La guía proc conserva el apartado de DMA Buffer files. Esto observa descriptores alcanzables, no reconstruye de forma atómica el catálogo sysfs de todos los buffers ni concede acceso a su memoria. El conteo es de referencias de archivo, no de procesos ni de dispositivos.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf.c:570–592](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L570-L592) · [7.3.10 drivers/dma-buf/dma-buf.c:595–617](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L595-L617) · [6.18.66 fs/proc/fd.c:23–106](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/proc/fd.c#L23-L106) · [7.3.10 fs/proc/fd.c:23–106](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/proc/fd.c#L23-L106) · [6.18.66 Documentation/filesystems/proc.rst:2147–2161](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/filesystems/proc.rst#L2147-L2161) · [7.3.10 Documentation/filesystems/proc.rst:2173–2187](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/filesystems/proc.rst#L2173-L2187).

**Pendiente L057-C:** Probar fd duplicados, heredados, transferidos y cerrados, permisos entre UID/namespaces/LSM, descriptores inaccesibles y consistencia temporal.

## L057-D — Observación de ámbito global por debugfs

**Clasificación:** continuidad focal de proveedor de depuración.

Se mantiene debugfs dma_buf/bufinfo de modo 0444, bajo disponibilidad de DEBUG_FS, con lista de objetos, tamaños, flags, modo, count, exporter, inode, nombre, reservas y dispositivos. Se mantienen los locks e interrupción de adquisición; cambia la representación del inode de %lu a %llu. El callback y directorio persisten, pero montaje y acceso a debugfs condicionan su uso; la documentación base ya advertía que no se debía tratar como interfaz segura de producción. No sustituir automáticamente sysfs por debugfs.

**Evidencia fijada:** [6.18.66 drivers/dma-buf/dma-buf.c:1615–1717](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf.c#L1615-L1717) · [7.3.10 drivers/dma-buf/dma-buf.c:1756–1858](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L1756-L1858) · [6.18.66 drivers/dma-buf/dma-buf-sysfs-stats.c:19–37](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/dma-buf/dma-buf-sysfs-stats.c#L19-L37).

**Pendiente L057-D:** Comprobar DEBUG_FS activo/inactivo, montaje/autoridad efectiva, salida formatada en compat, cancelación de lectura y nuevos objetos concurrentes.

## L057-E — Nuevos tracepoints de vida y acceso del buffer

**Clasificación:** ampliación de observabilidad por eventos, no snapshot equivalente.

Destino añade include/trace/events/dma_buf.h (ausencia base corroborada por listado completo) con clases de evento para exportación, mmap, put, attach/detach y fd/get. Expone nombre de exporter, tamaño e inode, y según clase fd o dispositivo/attachment. La instrumentación invoca traza en export, mmap antes del callback, reserva/instalación fd y obtención/liberación; su habilitación queda condicionada. Una traza de intento o put no acredita que el mmap se haya completado ni que el objeto haya sido destruido. La función dma_buf_fd_install sustituye macro base incorporando traza antes de publicar. No afirmar pérdida cero ni equivalencia de eventos a catálogo global.

**Evidencia fijada:** [7.3.10 include/trace/events/dma_buf.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/trace/events/dma_buf.h) · [7.3.10 drivers/dma-buf/dma-buf.c:36–54](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L36-L54) · [7.3.10 drivers/dma-buf/dma-buf.c:228–249](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L228-L249) · [7.3.10 drivers/dma-buf/dma-buf.c:763–824](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L763-L824) · [7.3.10 drivers/dma-buf/dma-buf.c:826–875](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/dma-buf/dma-buf.c#L826-L875) · [6.18.66 include/linux/dma-buf.h:589–589](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/dma-buf.h#L589-L589) · [7.3.10 include/linux/dma-buf.h:569–571](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/dma-buf.h#L569-L571).

**Pendiente L057-E:** Verificar gates de tracing, permisos, formato en tracefs, pérdidas, eventos preexistentes/no observados y correlación con retornos y referencias; investigar consumidores efectivos sin declarar un sustituto de sysfs.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
