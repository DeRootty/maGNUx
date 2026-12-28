# Bluetooth Management: configuración, identidad y colas de publicidad

> [Índice semántico](README.md) · [Manifiesto lote 030](lote-030.json) · [Cruce man-pages](man-pages-lote-030.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L030-F–J: configuración, flags de dispositivo, anuncios y ciclo de Mesh, no análisis íntegro de MGMT. Sin ejecución ni certificación de hardware.

## L030-F — Configuración por TLV: idle_timeout, page timeout y duración

**Estado:** cambio-de-parametros-y-validacion-confirmado.

READ_DEF_SYSTEM_CONFIG incorpora TLV 0x0020 idle_timeout como le32; SET_DEF_SYSTEM_CONFIG exige longitud u32 para ese tipo y guarda valor en hdev (en la ruta de conexión se usa msecs_to_jiffies), sin aplicar en ese handler el rango de debugfs (0 o 500–3600000). Es una diferencia de validación entre entradas, no prueba de efecto físico. Se rechaza duración de rotación publicitaria 0 (TLV 0x000c) en primera pasada, INVALID_PARAMS antes de aplicar. TLV 0x0007 además encola escritura page_timeout si HCI_UP, no comprueba resultado de esa cola. SET_DEF_RUNTIME_CONFIG corrige opcode de respuesta de error INVALID_PARAMS. Pendiente unidades/rangos y clientes TLV, cola/resultado real, atomicidad respecto a otros cambios y perfil hardware.

Fuentes: `net/bluetooth/mgmt_config.c`, `net/bluetooth/mgmt_config.h`, `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_conn.c`, `net/bluetooth/hci_debugfs.c`.

## L030-G — SET_DEVICE_FLAGS: materialización de parámetros LE ausentes

**Estado:** cambio-de-admision-y-efecto-confirmado.

Base falla INVALID_PARAMS si no encuentra parámetros del dispositivo no BR/EDR. Destino intenta crearlos con hci_conn_params_set(..., HCI_AUTO_CONN_DISABLED), y si reserva falla conserva rechazo. Mantiene comprobación previa y posterior de máscara de flags; con éxito escribe flags y emite DEVICE_FLAGS_CHANGED, y actualiza escaneo pasivo si DEVICE_PRIVACY. Para BR/EDR sigue requiriendo entrada accept_list. La creación no implica conexión automática ni derecho permanente sobre dispositivo; una segunda validación fallida puede seguir a creación. Pendiente tipos de dirección, carreras y side effects, memoria, vida útil y permisos.

Fuentes: `net/bluetooth/mgmt.c`, `net/bluetooth/hci_core.c`, `include/net/bluetooth/hci_core.h`.

## L030-H — ADD_ADVERTISING y ADD_EXT_ADV_DATA: identidad solicitada vs programada

**Estado:** cambio-de-identidad-y-programacion-confirmado.

Base ADD_ADVERTISING sobrescribe cp->instance con schedule_instance para la operación sincronizada, mientras completion usa cp->instance para respuesta y finalización. Destino guarda schedule_instance en cmd->user_data y preserva cp->instance; ADD_EXT_ADV_DATA también separa identidad programada en rotación software. Si ext_adv_capable programa la instancia solicitada en lugar de escoger siguiente por rotación. Resultado/retorno no prueba publicidad radio efectiva. Pendiente anuncios múltiples, reemplazo/borrado concurrente, selección de hardware/rotación, errores y eventos de respuesta.

Fuentes: `net/bluetooth/mgmt.c`, `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_core.c`, `include/net/bluetooth/mgmt.h`.

## L030-I — MESH_SEND: unicidad de handle y admisión al apagar

**Estado:** cambio-de-identidad-y-admision-confirmado.

Base incrementa mesh_send_ref evitando 0 pero no comprueba colisión con handles pendientes. Destino busca hasta 255 IDs no cero libres; si no hay devuelve NULL. MESH_SEND exige además hdev_is_powered bajo lock, responde NOT_POWERED si no; guarda ID antes de encolar y comprueba que transmisión sigue en lista, FAILED si la cola falla y es retirada. No afirmar capacidad efectiva 255 transmisiones (hay límite MESH_HANDLES_MAX por socket). Pendiente wrap, agotamiento, cupos, múltiples sockets y errores en cola.

Fuentes: `net/bluetooth/mgmt_util.c`, `net/bluetooth/mgmt.c`, `include/net/bluetooth/mgmt.h`, `net/bluetooth/hci_sync.c`.

## L030-J — Mesh: cancelación, vida útil de transmisión y apagado

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Los trabajos de cola pasan de puntero mesh_tx a handle, recuperan bajo lock y distinguen ECANCELED. MESH_SEND_CANCEL conserva restricción del socket propietario (0: sus transmisiones, otro ID: si suya), vuelve a consultar handle al cancelar, elimina trabajo done en curso cuando procede y notifica completion; NEXT se dispara después. mesh_flush cancela timer, quita entradas sync y retira transmisiones pendientes; invocado durante cierre mediante mgmt_mesh_flush y retirada de índice con silent=true. Cambios procuran evitar que un trabajo antiguo opere sobre una transmisión nueva después de reinicio; no se garantiza ausencia de carreras o duplicidad en todas las intercalaciones. Pendiente estrés de cancelación/close/power cycle, que un handle reutilizado no confunda trabajo en vuelo, eventos y radio.

Fuentes: `net/bluetooth/mgmt.c`, `net/bluetooth/mgmt_util.c`, `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_core.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/bluetooth/hci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_core.h) |
| `include/net/bluetooth/mgmt.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/mgmt.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/mgmt.h) |
| `net/bluetooth/hci_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_conn.c) |
| `net/bluetooth/hci_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_core.c) |
| `net/bluetooth/hci_debugfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_debugfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_debugfs.c) |
| `net/bluetooth/hci_sync.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_sync.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_sync.c) |
| `net/bluetooth/mgmt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/mgmt.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/mgmt.c) |
| `net/bluetooth/mgmt_config.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/mgmt_config.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/mgmt_config.c) |
| `net/bluetooth/mgmt_config.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/mgmt_config.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/mgmt_config.h) |
| `net/bluetooth/mgmt_util.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/mgmt_util.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/mgmt_util.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
