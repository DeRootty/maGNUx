# VDUSE: negociación de versión, capacidades y admisión de colas

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-A — Negociación de versión explícita y compatibilidad por omisión

**Estado:** cambio-de-contrato-y-estado-confirmado.

VDUSE_API_VERSION conserva 0 y se incorpora VDUSE_API_VERSION_1=1. Al abrir control, api_version=U64_MAX (interno NOT_ASKED); GET_API_VERSION convierte ese estado a 1 antes de put_user, SET admite <=1 y CREATE, si no se negoció, convierte a 0. Por tanto consultar la versión y crear sin consultarla no son secuencias equivalentes: la primera selección de GET afecta el estado incluso antes de copiar a usuario. CREATE valida ngroups/nas cero para v0 y valores 1..0xffff para v1, sin declarar que todo número implique memoria disponible; reserva grupos/as, v0 sigue con uno y uno. No declarar nueva syscall ni compat binaria certificada. Contrastar secuencias válidas, erróneas, read de versión fallido, apertura simultánea y perfiles.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`, `Documentation/userspace-api/vduse.rst`, `include/linux/vdpa.h`.

## L044-B — GET/SET_FEATURES: capacidades y modalidades optativas del proveedor

**Estado:** incorporacion-uapi-confirmada.

Se incorporan VDUSE_GET_FEATURES/_IOR 0x04 y VDUSE_SET_FEATURES/_IOW 0x05 (u64), diferentes de VDUSE_DEV_GET_FEATURES referido a virtio. Control inicia selección en cero, GET informa máscara de soporte QUEUE_READY y SUSPEND, SET rechaza bits fuera de soporte (-EINVAL) y conserva selección para CREATE. vduse_dev_init_vdpa elige tabla ops con suspend solo si se seleccionó esa feature. El soporte declarado no indica selección ni ejecución; no deducir activación por versión sola. Contrastar autoridad sobre control, negociación, reuso de FD, compat y aplicación por instancia.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`.

## L044-C — Configuración de grupos de cola y traslado de ASID confirmado por userspace

**Estado:** cambio-de-admision-y-protocolo-confirmado.

VDUSE_VQ_SETUP sustituye parte de reservado por group, no ASID; valida índice, reservados y, para v0, group=0; para v1 exige group<ngroups y no DRIVER_OK (-EINVAL). get_vq_group y get_vq_map eligen grupo; grupos inicialmente asignados a as[0]. set_group_asid rechaza v0, emite VDUSE_SET_VQ_GROUP_ASID (group, asid) y solo publica puntero al ASID tras respuesta exitosa con lock de grupo; el wrapper VHOST_VDPA_SET_GROUP_ASID y su admisión ya fueron acreditados en L043-M, aquí solo proveedor distinto. Correlacionar rangos, autoridad, rechazo/respuesta negativa, pérdida de conexión, orden de mapeos y ciclo de vida; no afirmar aislamiento efectivo.

Fuentes: `drivers/vdpa/vdpa_user/vduse_dev.c`, `include/uapi/linux/vduse.h`, `include/linux/vdpa.h`, `include/uapi/linux/vdpa.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/userspace-api/vduse.rst` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/vduse.rst) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/vduse.rst) |
| `drivers/vdpa/vdpa_user/vduse_dev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_user/vduse_dev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_user/vduse_dev.c) |
| `include/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/vdpa.h) |
| `include/uapi/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vdpa.h) |
| `include/uapi/linux/vduse.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vduse.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vduse.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
