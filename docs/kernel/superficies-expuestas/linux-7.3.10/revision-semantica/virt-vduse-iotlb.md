# VDUSE: espacios de direcciones, memoria registrada y descriptores de fichero

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-D — IOTLB_GET_FD2 y distinción entre rango, espacio y descriptor transferido

**Estado:** incorporacion-y-validacion-uapi-confirmada.

Nuevo VDUSE_IOTLB_GET_FD2 (_IOWR 0x1b, entrada v2 plana con offset/start/last/perm/padding/asid/reserved). Dispatcher comparte v1/v2 con entrada puesta a cero y _IOC_SIZE(cmd); v0 no admite FD2 (ret interno -ENOIOCTLCMD, traducible a errno por VFS), reservado no cero, start>last, ASID fuera de nas o mapa ausente rechazan; v1 antiguo consulta ASID cero por inicialización. Lookup bajo domain_lock e iotlb_lock retorna rango encontrado y ref del archivo; se copia argumento antes de receive_fd con flags derivados de perm y fput, no afirmar atomicidad universal. GET_INFO selecciona asid y capability UMEM; en destino, reserved/ASID inválido sale con ret previamente -EFAULT, frente a -EINVAL en base para reservado, mientras helper usa -EINVAL en rango/mapeo. Contrastar ABI/errno expuesto, transferencia efectiva, permisos, cierre FD/mmap y revocación; no equiparar permiso mapa con identidad o autoridad general.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`, `drivers/vdpa/vdpa_user/iova_domain.c`, `drivers/vdpa/vdpa_user/iova_domain.h`, `Documentation/userspace-api/vduse.rst`.

## L044-E — Dominios y UMEM por ASID: recursos, referencias y liberación

**Estado:** cambio-de-recursos-y-vida-confirmado.

REG_UMEM/DEREG_UMEM reutilizan campos reservados para asid, validan reservados y ASID (v0 exige cero). Cada vduse_as tiene domain, umem y mem_lock, GET_INFO y set_map operan dominio seleccionado. REG exige bounce_map, longitud exacta, iova cero, alineación; inhibe doble UMEM por ASID (-EEXIST); conserva pin de páginas y cuenta mm. DEREG devuelve -ENOENT sin umem y valida iova/tamaño, retira bounce pages, unpin, resta pinned_vm, mmdrop y libera. Al crear vDPA reparte bounce_size/nas y crea dominios; error parcial destruye los creados; release recorre los dominios. UPDATE_IOTLB incluye asid en API v1, clear_map al fallar notificación. Map/sync usa grupo->as bajo locks; no afirmar restauración completa, aislamiento DMA material o gratuidad de múltiples ASID. Contrastar contabilidad, mapeos vigentes y cambio de grupo, teardown y compat.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `drivers/vdpa/vdpa_user/iova_domain.c`, `drivers/vdpa/vdpa_user/iova_domain.h`, `include/uapi/linux/vduse.h`, `include/linux/vdpa.h`.

## L044-F — Compat de estructuras y discrepancia de documentación técnica

**Estado:** cambio-de-compat-y-discrepancia-documental-confirmados.

CONFIG_COMPAT_FOR_U64_ALIGNMENT incorpora casos COMPAT_VDUSE_IOTLB_GET_FD y COMPAT_VDUSE_VQ_GET_INFO con padding de 3 bytes (i386) frente a 7 de estructura nativa; usa copy de tamaño compat, lookup y receive_fd; vuelve a ioctl por compat_ptr para otros comandos. No declarar compat total ni probar layout/offset o valores ioctl. La documentación nueva vduse.rst afirma que VQ_SETUP lleva miembro asid, pero header y código usan group; ejemplo GET_FD2 usa entry.v1.start/last/perm/offset y comentario del header @v1, mientras la estructura v2 tiene esos campos planos. Contradicciones textuales localizadas: preservar original upstream y no presentar ejemplo como compilable; preparar corrección informativa bilingüe y verificaciones de compilar para x86-64/i386, tamaños, códigos y padding. No adjudicar causa ni arreglar upstream.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`, `Documentation/userspace-api/vduse.rst`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/userspace-api/vduse.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/vduse.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/vduse.rst) |
| `drivers/vdpa/vdpa_user/iova_domain.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_user/iova_domain.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_user/iova_domain.c) |
| `drivers/vdpa/vdpa_user/iova_domain.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_user/iova_domain.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_user/iova_domain.h) |
| `drivers/vdpa/vdpa_user/vduse_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_user/vduse_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_user/vduse_dev.c) |
| `include/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/vdpa.h) |
| `include/uapi/linux/vduse.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vduse.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vduse.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
