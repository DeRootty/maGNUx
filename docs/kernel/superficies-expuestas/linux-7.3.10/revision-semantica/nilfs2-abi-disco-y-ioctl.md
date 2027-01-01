# NILFS2: ABI, formato y ioctl

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 072](lote-072.json) · [Cruce man-pages](man-pages-lote-072.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecutar kernel, NFS, ioctl, sysfs, discos o diagnósticos. Acreditaciones previas sólo contextuales.

## L072-G — Comentarios UAPI y formato de disco

**Clasificación:** rectificación documental; prueba focal de layout.

Las dos cabeceras NILFS2 son iguales tras retirar comentarios y normalizar espacios; se corrigen nombres de estructuras y se reorganiza descripción del superbloque, sin modificar declaraciones. Microensayo x86-64: suinfo 16/8, suinfo_update 32/8, superbloque 1024/8, direct_node 8/1, s_sum 16, s_uuid 152, s_volume_name 168, s_reserved 280, NILFS_SB_BYTES 280, pad 1; GET_SUINFO, SET_SUINFO, GET_CPINFO y RESIZE idénticos. No implica identidad de todas las arquitecturas, ni capacidad de montar imágenes entre versiones.

**Evidencia:** [nilfs2_api.h · 6.18.66 · L1-L293](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nilfs2_api.h#L1-L293) · [nilfs2_api.h · 7.3.10 · L1-L293](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nilfs2_api.h#L1-L293) · [nilfs2_ondisk.h · 6.18.66 · L133-L206](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nilfs2_ondisk.h#L133-L206) · [nilfs2_ondisk.h · 7.3.10 · L133-L239](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nilfs2_ondisk.h#L133-L239) · [nilfs2_ondisk.h · 7.3.10 · L264-L265](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nilfs2_ondisk.h#L264-L265) · [nilfs2_ondisk.h · 7.3.10 · L480-L489](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/nilfs2_ondisk.h#L480-L489) · [nilfs2_ondisk.h · 6.18.66 · L449-L458](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/nilfs2_ondisk.h#L449-L458).

**Verificación pendiente:** Revisar endianness, layouts de otras ABI, herramientas y compatibilidad efectiva del formato, CRC y pruebas de imagen.

## L072-H — Gestión de vectores e ioctl NILFS2

**Clasificación:** cambio de implementación y ABI focal preservada.

Los mismos comandos permanecen despachados, incluida compat. Los vectores usan u64_to_user_ptr, kzalloc(PAGE_SIZE)/kfree donde antes get_zeroed_page/free_pages; limpieza de segmentos y SET_SUINFO sustituyen vmalloc/copy por vmemdup_user/kvfree. Tipo local de inode pasa a u64. SET_SUINFO conserva CAP_SYS_ADMIN, escritura en montaje, comprobación de tamaño/cantidad y transacción; no se asume equivalencia de recursos, fallo o efecto durable. 4 números de ioctl medidos iguales.

**Evidencia:** [ioctl.c · 6.18.66 · L49-L111](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nilfs2/ioctl.c#L49-L111) · [ioctl.c · 7.3.10 · L49-L109](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nilfs2/ioctl.c#L49-L109) · [ioctl.c · 6.18.66 · L612-L619](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nilfs2/ioctl.c#L612-L619) · [ioctl.c · 7.3.10 · L612-L619](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nilfs2/ioctl.c#L612-L619) · [ioctl.c · 7.3.10 · L858-L950](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nilfs2/ioctl.c#L858-L950) · [ioctl.c · 7.3.10 · L1196-L1247](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nilfs2/ioctl.c#L1196-L1247) · [ioctl.c · 6.18.66 · L1350-L1430](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/nilfs2/ioctl.c#L1350-L1430) · [ioctl.c · 7.3.10 · L1335-L1415](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/nilfs2/ioctl.c#L1335-L1415).

**Verificación pendiente:** Probar copia, error y recursos, delegación de helpers, arquitectura, compat, transacciones y permisos; no montar ni modificar discos reales en esta revisión.
