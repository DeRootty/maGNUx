# Bluetooth HCI: ejecución en controlador y administración debugfs

> [Índice semántico](README.md) · [Manifiesto lote 030](lote-030.json) · [Cruce man-pages](man-pages-lote-030.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L030-K–N. Complementa L029-D/I con rutas HCI antes pendientes, no vuelve a contar admisión de socket. Incluye rectificación L029-B no contabilizable. Sin ejecución ni certificación de hardware.

## L030-K — BT_PHY: rutas de comando HCI y confirmación de estado

**Estado:** cambio-de-entrega-y-observacion-confirmado.

Tras la admisión L029-D, hci_acl_change_pkt_type reserva parámetros handle y pkt_type y encola comando HCI_OP_CHANGE_CONN_PTYPE esperando HCI_EV_PKT_TYPE_CHANGE. LE prepara handle, tx_phys y rx_phys en estructura puesta a cero y encola HCI_OP_LE_SET_PHY esperando HCI_EV_LE_PHY_UPDATE_COMPLETE. Ambos callbacks liberan contexto y registran err; devuelven resultado de cola (-EEXIST normalizado a 0), no resultado final de radio. El evento LE actualiza le_tx_phy/le_rx_phy solo si status cero y handle localizado. Ambas nuevas rutas usan snapshot de handle; comprobar si puede quedar obsoleto y cómo correlacionar error. Pendiente matriz de máscaras, controladores/peer, pérdida de conexión y eventos; no recuenta setsockopt.

Fuentes: `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_event.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/hci.h`, `include/net/bluetooth/hci_sync.h`.

## L030-L — PAST: capacidad de emisor y trabajo diferido según rol

**Estado:** incorporacion-de-ruta-hci-confirmada.

Complemento L029-I. Nuevo hci_past_sync acepta BIS/PA, exige past_sender_capable o EOPNOTSUPP, reserva contexto con referencias a dos conexiones. MASTER encola hci_le_past_set_info_sync (resuelve adv_handle desde instancia de publicidad si la hay); otro rol hci_le_past_sync usa sync_handle. Revalidan ambas conexiones bajo lock (ECANCELED si ya no válidas) antes de omitir lock para comando bloqueante; destrucción y fallo de cola liberan refs. Retorno de cola -EEXIST se normaliza a 0, no prueba transferencia. Pendiente eventos PAST, capacidad del receptor, seguimiento de sesión, handles obsoletos y pruebas hardware; no recuenta bind.

Fuentes: `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/hci.h`, `include/net/bluetooth/hci_sync.h`.

## L030-M — Lectura de características LE extendidas y tiempo de vida durante consulta

**Estado:** cambio-de-capacidad-y-ruta-de-confirmacion-confirmado.

Nuevo hci_le_read_remote_features encola consulta con hold/get de conn para evitar cierre prematuro, si out o el controlador local permite intercambio iniciado por periférico; de otro modo EOPNOTSUPP. Worker revalida conexión y, si LL Extended Feature Set y command bit 47.3, solicita READ_ALL_REMOTE_FEATURES (cp.pages=10) esperando evento correspondiente; fallback READ_REMOTE_FEATURES espera evento clásico. Destino tiene almacenamiento y copia de 248 bytes de all features sobre éxito y poda PHY 2M/CODED no soportada; pasa BT_CONFIG a BT_CONNECTED con status de confirmación, mantiene excepción de unsupported remote feature para el caso periférico descrito. No equiparar tamaño de vector o estado interno con negociación íntegra; pendiente fallos de cola, controlador parcial, longitudes/eventos y efectos de timeout.

Fuentes: `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_event.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/hci.h`, `include/net/bluetooth/hci_core.h`.

## L030-N — debugfs HCI: petición de estado explícita y modo DUT

**Estado:** cambio-de-sincronizacion-y-estado-confirmado.

Escritura de quirks y force_static_addr pasa de toggle a asignación solicitada; fuerza de no MITM adopta kstrtobool_from_user y set/clear explícitos, conserva EALREADY para estado igual. dut_mode_write conserva ENETDOWN si HCI_UP no está activo, revalida estado dentro del req_sync_lock (EALREADY), mantiene lock hasta conclusión del comando y asignación del flag; propaga error del comando sin modificarlo. No atribuir a debugfs estabilidad ABI ni acceso por cualquier usuario; no recomendar alterar modos de seguridad. Pendiente configuración debugfs, autoridad efectiva, entradas, concurrencia/apagado y resultados de controlador.

Fuentes: `net/bluetooth/hci_debugfs.c`, `net/bluetooth/hci_debugfs.h`, `net/bluetooth/hci_sync.c`, `include/net/bluetooth/hci_core.h`.

## Rectificación no contabilizable de L029-B

En 6.18.66 las consultas HCI_DATA_DIR y HCI_TIME_STAMP llaman put_user(opt, optval), donde opt es int pero optval es char __user *. Para x86, do_put_user_call en arch/x86/include/asm/uaccess.h utiliza __typeof__(*(ptr)) y sizeof(*(ptr)); por ello se escribe un byte, no sizeof(int). En 7.3.10 copy_to_iter exige sizeof(int), cuatro bytes x86, y la longitud acota la escritura. Es un cambio de anchura además de validación/copia; el caso del filtro RAW se mantiene como estaba descrito. Se corrige la ficha [L029-B](sockets-bluetooth-control.md#l029-b--getsockopt-de-hci-escalares-y-filtro-raw) conservando su ID y crédito histórico. Fuentes: [uaccess.h base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/include/asm/uaccess.h), [uaccess.h destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/include/asm/uaccess.h), [hci_sock.c base](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_sock.c) y [destino](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_sock.c). Pendiente matriz por arquitectura, tamaño, contenido residual y optlen, error y compat. No se asigna un nuevo contrato.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/bluetooth/hci.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci.h) |
| `include/net/bluetooth/hci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_core.h) |
| `include/net/bluetooth/hci_sync.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_sync.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_sync.h) |
| `net/bluetooth/hci_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_conn.c) |
| `net/bluetooth/hci_debugfs.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_debugfs.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_debugfs.c) |
| `net/bluetooth/hci_debugfs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_debugfs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_debugfs.h) |
| `net/bluetooth/hci_event.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_event.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_event.c) |
| `net/bluetooth/hci_sync.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_sync.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_sync.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
