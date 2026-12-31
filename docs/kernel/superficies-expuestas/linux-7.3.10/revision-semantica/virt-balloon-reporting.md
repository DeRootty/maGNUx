# Virtio balloon: capacidad, contabilidad y observación

> [Índice semántico](README.md) · [Manifiesto lote 045](lote-045.json) · [Cruce man-pages](man-pages-lote-045.md)

**Corte:** Linux 6.18.66 → 7.3.10; análisis estático focalizado. No acredita ejecución, compatibilidad o seguridad y no duplica mérito previo.

## L045-A — Capacidad de reportar páginas negociada por proveedor

**Estado:** cambio-de-admision-y-recurso-confirmado.

En 6.18.66 el driver rechaza reporting_vq con capacidad inferior a PAGE_REPORTING_CAPACITY (32), -ENOSPC. En destino pasa el tamaño de ring a pr_dev_info.capacity; page_reporting_register normaliza cero o >32 a 32 y conserva 1..32. Presupuesto, watermark y scatterlist se calculan con capacidad de proveedor; report() recibe el lote real. No prueba de capacidad efectiva ni de que el valor cero sea alcanzable en un transporte válido. Contrastar rings pequeños, límite, memoria y fallos de registro.

Fuentes: `drivers/virtio/virtio_balloon.c`, `include/linux/page_reporting.h`, `mm/page_reporting.c`.

## L045-B — Orden y demora de page reporting

**Estado:** cambio-de-configuracion-confirmado.

El parámetro nuevo page_reporting_delay_ms es uint 0644, por defecto 2000 ms; las solicitudes y replanificación convierten ms a jiffies en vez de 2*HZ fijo. El sentinel explícito PAGE_REPORTING_ORDER_UNSPECIFIED distingue orden no especificado de cero: registro ahora admite 0 si no hay override global y <=MAX_PAGE_ORDER. No garantizar latencia, ni aceptar que escritura a parámetro reprograma trabajos ya encolados. Ensayar permisos, cero, máximo, concurrencia y perfiles.

Fuentes: `include/linux/page_reporting.h`, `mm/page_reporting.c`, `drivers/virtio/virtio_balloon.c`.

## L045-C — Contabilidad balloon y migración delegadas

**Estado:** cambio-de-delegacion-confirmado.

El driver sustituye ajuste explícito de managed pages en fill/release por vb_dev_info.adjust_managed_page_count cuando no se negocia DEFLATE_ON_OOM; mueve detalles de migración (referencias, zonas, lista y eventos) fuera del callback, condicionado ahora por BALLOON_MIGRATION. Las operaciones de inflate nuevo PFN y deflate anterior permanecen en el callback. Kconfig selecciona BALLOON (ya registrado 044-S); no se computa de nuevo ese cambio ni se afirma equivalencia del nuevo subsistema balloon sin revisar sus proveedores. Contrastar migración, NUMA, OOM y contabilidad.

Fuentes: `drivers/virtio/virtio_balloon.c`, `drivers/virtio/Kconfig`.

## L045-D — Estadísticas del host y fallo de publicación

**Estado:** cambio-de-observacion-confirmado.

Los tags ASYNC_SCAN, DIRECT_SCAN, ASYNC_RECLAIM y DIRECT_RECLAIM mantienen números y formato de virtio_balloon.h; su origen pasa de eventos a global_node_page_state(PGSCAN/PGSTEAL), con conversión pages_to_bytes. Si add_outbuf de stats falla, warn y retorno antes de kick; no implica que todo dato host sea reciente ni prueba equivalencia de magnitudes entre contadores. Contrastar contadores por nodo, carga, rechazo y recuperación.

Fuentes: `drivers/virtio/virtio_balloon.c`, `include/uapi/linux/virtio_balloon.h`.

## L045-E — Fallo de configuración y retirada de actividad

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Ante fallo de alta de stats_vq y en out_del_vqs, se detienen nuevas actualizaciones, cancelan sincronizadamente trabajos de tamaño/estadísticas, resetea dispositivo y elimina colas; remove comparte stop_updates. Se añade WQ_PERCPU a workqueue de hint. No garantiza ausencia de eventos concurrentes ni tiempo de finalización. Contrastar hot-unplug, fallo de reserva, callbacks y suspend.

Fuentes: `drivers/virtio/virtio_balloon.c`, `drivers/virtio/Makefile`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/virtio/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/Kconfig) |
| `drivers/virtio/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/Makefile) |
| `drivers/virtio/virtio_balloon.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/virtio/virtio_balloon.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/virtio/virtio_balloon.c) |
| `include/linux/page_reporting.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/page_reporting.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/page_reporting.h) |
| `include/uapi/linux/virtio_balloon.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/virtio_balloon.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/virtio_balloon.h) |
| `mm/page_reporting.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/mm/page_reporting.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/page_reporting.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
