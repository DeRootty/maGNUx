# vDPA: asignación de espacio de direcciones y vida del proveedor

> [Índice semántico](README.md) · [Manifiesto lote 043](lote-043.json) · [Cruce man-pages](man-pages-lote-043.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L043-M — VHOST_VDPA_SET_GROUP_ASID: admisión por estado

**Estado:** cambio-de-admision-y-errno-confirmado.

En vhost_vdpa_vring_ioctl, VHOST_VDPA_SET_GROUP_ASID conserva copy_from_user (-EFAULT), rangos idx/ngroups y s.num/nas (-EINVAL); añade rechazo -EBUSY si get_status incluye VIRTIO_CONFIG_S_DRIVER_OK antes de comprobar callback set_group_asid (-EOPNOTSUPP). UAPI vhost.h/vdpa.h idénticos: cambia contrato del ioctl pese a constantes estables. El estado de registro no equivale por sí mismo a permiso del llamante, ni garantiza aislamiento del ASID. Contrastar estado antes/después, errores y prioridad de errores, perfiles, rollback, concurrencia, proveedor real y compat.

Fuentes: `drivers/vhost/vdpa.c`, `include/uapi/linux/vhost.h`, `include/uapi/linux/vdpa.h`, `include/linux/vdpa.h`, `include/uapi/linux/virtio_config.h`.

## L043-N — Reset del simulador y parent de gestión vDPA

**Estado:** cambio-de-ciclo-de-vida-confirmado.

vdpasim_do_reset limpia pending_kick junto a running=false bajo iommu_lock, antes de features=0. Inicializa IOTLB y añade rango de cada ASID en una misma iteración frente a dos bucles; cambia orden de inicialización y error parcial, no implica política nueva de mapeo. vdpasim_net reemplaza device estático por root_device_register, asigna mgmt_dev.device al éxito, usa root_device_unregister en error y exit después de vDPA mgmt unregister. vdpa.c cambia include; no atribuir nueva GENL/registro de proveedor ni nueva política sysfs. Conservar ensayos de reset, kick concurrente, error de registro, cleanup parcial y todas las implementaciones físicas, VDUSE y virtio-pci pendientes.

Fuentes: `drivers/vdpa/vdpa.c`, `drivers/vdpa/vdpa_sim/vdpa_sim.c`, `drivers/vdpa/vdpa_sim/vdpa_sim_net.c`, `drivers/vdpa/vdpa_sim/vdpa_sim.h`, `Documentation/ABI/testing/sysfs-bus-vdpa`, `include/uapi/linux/vdpa.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `Documentation/ABI/testing/sysfs-bus-vdpa` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/testing/sysfs-bus-vdpa) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/ABI/testing/sysfs-bus-vdpa) |
| `drivers/vdpa/vdpa.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa.c) |
| `drivers/vdpa/vdpa_sim/vdpa_sim.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_sim/vdpa_sim.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_sim/vdpa_sim.c) |
| `drivers/vdpa/vdpa_sim/vdpa_sim.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_sim/vdpa_sim.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_sim/vdpa_sim.h) |
| `drivers/vdpa/vdpa_sim/vdpa_sim_net.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vdpa/vdpa_sim/vdpa_sim_net.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vdpa/vdpa_sim/vdpa_sim_net.c) |
| `drivers/vhost/vdpa.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/vhost/vdpa.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/vhost/vdpa.c) |
| `include/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/vdpa.h) |
| `include/uapi/linux/vdpa.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vdpa.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vdpa.h) |
| `include/uapi/linux/vhost.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vhost.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vhost.h) |
| `include/uapi/linux/virtio_config.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_config.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_config.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
