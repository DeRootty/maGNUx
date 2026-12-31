# Memfd: conservación selectiva y restitución

**Lote 051 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-051.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-051.md).

El cambio de kernel y la conservación de estado seleccionada no acreditan persistencia general, operación física ni equivalencia de autoridad. No se ha ejecutado un kexec de prueba.

## L051-N — Admisión concreta de memfd y delimitación del proveedor

**Clasificación:** nuevo-proveedor-condicionado.

CONFIG_LIVEUPDATE_MEMFD depende de LIVEUPDATE, MEMFD_CREATE y SHMEM y se integra como memfd_luo.o. El handler se registra con cadena `memfd-v2`. `can_preserve` acepta `shmem_file(file) && !inode->i_nlink`; la implementación no toma el nombre o la etiqueta memfd como prueba de identidad, sino que get_id usa inode. Hugetlb no es soportado según documentación; no se infiere que toda tmpfs anónima satisfaga resto de requisitos. `memfd_get_seals` debe devolver un conjunto reconocido por MEMFD_LUO_ALL_SEALS (SEAL, SHRINK, GROW, WRITE, FUTURE_WRITE, EXEC); otro da -EOPNOTSUPP. Se rechaza tamaño que supere UINT_MAX páginas (-EFBIG). No se crea syscall adicional a memfd_create ni se prueba preservación de todos los FD anónimos.

**Evidencia:**
- `kernel/liveupdate/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/Kconfig)
- `mm/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/Makefile)
- `mm/memfd_luo.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd_luo.c)
- `include/linux/kho/abi/memfd.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/memfd.h)
- `mm/memfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/memfd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd.c)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)

**Verificación pendiente:** Probar memfd vacío, shmem no enlazada y enlazada, hugetlb, sellos, recurso duplicado por inode, perfiles, límite de tamaño y disponibilidad; verificar otros handlers aparte.

## L051-O — Congelación del mapeo, fijación de folios y coste del recurso

**Clasificación:** nuevo-contrato-de-preservacion-material.

El preserve callback toma inode lock, marca SHMEM_F_MAPPING_FROZEN, asigna serialización en KHO, guarda posición/tamaño/sellos y fija folios; pin fuerza páginas no residentes y llena huecos, evita CMA, conserva PFN e índice, marca dirty y uptodate y pone a cero folios no inicializados. Para tamaño cero no hay folios. Los fallos liberan folios KHO/pins, buffer y estructura, y desmarcan mapping freeze. En `shmem.c` se rechaza cambio de tamaño, escritura que lo amplía y fallocate/punch cuando congelado (-EPERM); una escritura dentro de tamaño puede seguir según restricciones de seals y no equivale a snapshot inmutable. El callback freeze de memfd actualiza f_pos al momento de serialización; no vuelve a copiar todo el contenido. Unpreserve restaura admisión de mapeo y libera pins/metadata, pero no se presupone restitución de agujeros o estado dirty anterior: se materializaron durante preserve.

**Evidencia:**
- `mm/memfd_luo.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd_luo.c)
- `mm/shmem.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/shmem.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/shmem.c)
- `include/linux/shmem_fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/shmem_fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/shmem_fs.h)
- `mm/memfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/memfd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd.c)
- `include/linux/kho/abi/memfd.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/memfd.h)

**Verificación pendiente:** Probar archivo disperso, swap, folios grandes y cero, costes RAM/CMA/memcg, error a mitad de lista, escrituras dentro/fuera y fallocate, carrera de mmap/DMA, cierre/rollback y cambios materiales residuales. No equiparar freeze del mapping al cese de actividad.

## L051-P — Reconstrucción del recurso y liberación tras restitución parcial

**Clasificación:** nuevo-contrato-de-restitucion-material.

El ABI packed `memfd_luo_ser` conserva pos,size,seals, flags, número y descriptor de folios; cada entrada serializa PFN 52 bits, flags 12 e índice. En retrieve comprueba sellos, crea nuevo file `memfd_alloc_file("", MFD_ALLOW_SEALING)`, añade sellos, llama vfs_setpos y fija i_size; recupera metadata vmalloc y cada folio desde KHO, lo carga al memcg y lo incorpora a page cache, contabilidad/LRU. Deshace folio fallido y libera los siguientes recuperables; los ya incorporados son responsabilidad del fput del fichero parcial. No se garantiza recuperar todo ante memoria/contabilidad insuficiente; un fallo queda registrado por LUO como retrieve_status negativo. `finish` de memfd si nunca se recuperó descarta folios conservados y metadata; si ya hubo intento no lo repite. No equivale al reemplazo transparente del proceso ni de su descriptor original.

**Evidencia:**
- `mm/memfd_luo.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd_luo.c)
- `mm/memfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/memfd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd.c)
- `include/linux/kho/abi/memfd.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/memfd.h)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)

**Verificación pendiente:** Probar igualdad de bytes, tamaño, offset y sellos; carga memcg y errores parciales/recuperación KHO, OOM, recurso no recuperado frente a intento fallido, limpieza y pérdida de datos; verificar cierre de referencias.

## L051-Q — Propiedades no preservadas y discrepancias de autoridad y estado

**Clasificación:** incertidumbre-y-delimitacion-documentada.

La documentación del proveedor declara preservación selectiva de contenido, tamaño, posición, O_RDWR/O_LARGEFILE y sellos, y reinicio por defecto de otros atributos. No conserva número de FD previo, nombre, proceso, mapeos ni estado completo de usuario como parte de este contrato. El comentario sobre FD_CLOEXEC dice que no se conserva y debe reponerse con fcntl; el wrapper LUO reserva el nuevo FD con O_CLOEXEC siempre: no se conserva el valor previo, pero el descriptor entregado por esa ruta se crea con CLOEXEC. Además, el callback preserve guarda sellos antes de los folios y freeze solo refresca posición; en `memfd_add_seals` inspeccionado no aparece comprobación directa de SHMEM_F_MAPPING_FROZEN, y los sellos admiten altas bajo condiciones. Se conserva hipótesis de que un cambio permitido de sellos posterior a preserve no se refleje en la serialización; no declarar vulnerabilidad, defecto o eliminación de sello sin prueba. El modo/autoridad efectivos del fichero reconstruido y el efecto de F_SEAL_EXEC merecen contraste independiente. `accurate`, nombre/token, liveupdate_num y metadatos KHO son testigos parciales y ámbitos distintos; no reemplazan verificación humana ni ID-Action-Reaction.

**Evidencia:**
- `mm/memfd_luo.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd_luo.c)
- `mm/memfd.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/memfd.c) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd.c)
- `include/linux/shmem_fs.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/shmem_fs.h) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/shmem_fs.h)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)
- `include/linux/kho/abi/memfd.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/memfd.h)
- `include/linux/kho/abi/luo.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/kho/abi/luo.h)

**Verificación pendiente:** Probar F_GETFD/F_SETFD y CLOEXEC anterior/nuevo, nombre, modo, credenciales, mapeos, cambios de F_ADD_SEALS tras preserve y antes de freeze, F_SEAL_EXEC, reintento, portabilidad ABI y revisión textual. No asumir continuidad de autoridad.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
