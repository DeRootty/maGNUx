# vDPA mlx5: configuración, restitución y memoria

> [Índice semántico](README.md) · [Manifiesto lote 044](lote-044.json) · [Cruce man-pages](man-pages-lote-044.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L044-I — Cambio MAC management condicionado por estado y efectos parciales

**Estado:** cambio-de-admision-y-actuacion-confirmado.

mlx5_vdpa_set_attr bajo reslock exige no DRIVER_OK para VDPA_ATTR_DEV_NET_CFG_MACADDR, si activo -EBUSY; en estado permitido añade VIRTIO_NET_F_MAC a mlx_features y llama mlx5_vdpa_change_mac con MAC solicitado. Antes agregaba config->mac a MPFS y luego copiaba el nuevo valor, sin esa restricción. Helper reutiliza lógica previo handle_ctrl_mac para borrar MAC antigua, agregar nueva, actualizar config y reglas de flujo; si agregar falla tras borrar vieja retorna -EIO; si regla falla intenta restaurar MAC/reglas, registra fallos; no rollback universal ni restauración del bit feature. Control virtio (VIRTIO_NET_OK/ERR) y gestión vDPA (errno) son trayectos distintos; identificadores UAPI estables. Contrastar estado, autoridad PF/VF, zero MAC, conflictos y efectos materiales de firmware/tablas, fallo parcial, concurrencia, test NEG.

Fuentes: `drivers/vdpa/mlx5/net/mlx5_vnet.c`, `drivers/vdpa/mlx5/net/mlx5_vnet.h`, `include/uapi/linux/vdpa.h`, `include/uapi/linux/virtio_net.h`.

## L044-J — MTT: representación de reserva y alineación de memoria

**Estado:** cambio-de-recursos-localizado.

En creación de claves directas mlx5 mr.c calcula mttcount = ALIGN(nsg, MTT_ALIGN / sizeof(mtt[0])) y reserva estructura flexible con kvzalloc_flex, en lugar de redondear bytes MLX5_ST_SZ_BYTES(mtt)*nsg y dividir por tamaño elemento. Resto de cambios en reserva de cmds/directs/ndev vqs/event_cbs alocadores tipados. Mantiene rutas explícitas de -ENOMEM; no afirmar equivalente para todas las compilaciones ni nueva ABI. Contrastar dimensiones, alineación, overflow, recursos IOMMU/MTT, liberación parcial, perfil hardware y fallos.

Fuentes: `drivers/vdpa/mlx5/core/mr.c`, `drivers/vdpa/mlx5/core/mlx5_vdpa.h`, `drivers/vdpa/mlx5/net/mlx5_vnet.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/vdpa/mlx5/core/mlx5_vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/mlx5/core/mlx5_vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/mlx5/core/mlx5_vdpa.h) |
| `drivers/vdpa/mlx5/core/mr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/mlx5/core/mr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/mlx5/core/mr.c) |
| `drivers/vdpa/mlx5/net/mlx5_vnet.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/mlx5/net/mlx5_vnet.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/mlx5/net/mlx5_vnet.c) |
| `drivers/vdpa/mlx5/net/mlx5_vnet.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/mlx5/net/mlx5_vnet.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/mlx5/net/mlx5_vnet.h) |
| `include/uapi/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vdpa.h) |
| `include/uapi/linux/virtio_net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_net.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
