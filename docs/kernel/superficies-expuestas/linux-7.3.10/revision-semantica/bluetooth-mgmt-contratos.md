# Bluetooth Management: admisión, SCI y observación de seguridad

> [Índice semántico](README.md) · [Manifiesto lote 030](lote-030.json) · [Cruce man-pages](man-pages-lote-030.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L030-A–E: operaciones/eventos de gestión, no certificación del controlador ni de autorización efectiva del sistema. Sin ejecución ni certificación de hardware.

## L030-A — LOAD_CONN_SUBRATE: incorporación, despacho y autoridad

**Estado:** incorporacion-de-operacion-y-admision-confirmada.

Destino incorpora MGMT_OP_LOAD_CONN_SUBRATE=0x005c, encabezado param_count le16 y vector packed de dirección/tipo más siete le16. El handler nuevo admite longitud variable con mínimo 2; el despacho común valida header/longitud, socket TRUSTED si no hay HCI_MGMT_UNTRUSTED, índice existente/configurado y presencia de hdev. Luego load_conn_subrate exige capacidad LE y SCI (NOT_SUPPORTED), acota count para tamaño u16 y exige longitud exacta (INVALID_PARAMS). Base no tiene dicho handler. Diferenciar estado MGMT de errno del syscall: hci_mgmt_cmd devuelve bytes enviados si handler entrega respuesta sin error. Pendiente matriz de longitudes y permisos, namespaces/LSM, compat y controlador.

Fuentes: `include/net/bluetooth/mgmt.h`, `net/bluetooth/mgmt.c`, `net/bluetooth/hci_sock.c`, `include/net/bluetooth/hci_core.h`.

## L030-B — SCI: descubrimiento de capacidad y discrepancia de enumeración

**Estado:** discrepancia-de-descubrimiento-confirmada.

MGMT_SETTING_SCI (bit 25) se incorpora al supported_settings si le_sci_capable y current_settings según le_sci_enabled (LE habilitado y capacidad). Sin embargo MGMT_VERSION=1 y MGMT_REVISION=23 permanecen; mgmt_commands y mgmt_events no enumeran LOAD_CONN_SUBRATE ni CONN_SUBRATE, aunque handler y emisor existen; SECURITY_LEVEL_CHANGED sí se añade a mgmt_events. read_commands devuelve tablas explícitas según TRUSTED. Distinguir declaración, descubrimiento y operación: puede haber funcionalidad no anunciada por READ_COMMANDS; no afirmar que toda biblioteca la usará. Pendiente contrastar clientes y perfil de controlador, consultas trusted/untrusted, actualización de versión.

Fuentes: `include/net/bluetooth/mgmt.h`, `include/net/bluetooth/hci_core.h`, `include/net/bluetooth/hci.h`, `net/bluetooth/mgmt.c`, `net/bluetooth/hci_sock.c`.

## L030-C — Carga de subrate, actualización asíncrona y notificación de resultado

**Estado:** incorporacion-de-parametros-y-evento-confirmada.

Por elemento de LOAD_CONN_SUBRATE, destino admite tipo LE público/aleatorio, ignora otros, rechaza min>max, subrate_min>subrate_max, subrate_min<1 y supv_timeout<1 por omisión de ese elemento; si no reserva parámetros también continúa. Respuesta final SUCCESS no cuenta aceptados: no es transacción ni confirma negociación. Solo petición de un elemento con conexión BT_CONNECTED y valores distintos/fuera de rango activa hci_le_conn_rate_request; su retorno no se usa en la respuesta. El worker mantiene referencia, revalida conexión, handle y parámetros bajo lock (ECANCELED si faltan), toma snapshot y envía HCI_OP_LE_CONN_RATE. Evento HCI_EVT_LE_CONN_RATE_CHANGE actualiza parámetros almacenados solo con status cero y emite MGMT_EV_CONN_SUBRATE=0x0033 si encuentra handle, incluso al fallar (valores previamente almacenados, estado convertido). Pendiente pruebas de mezcla de parámetros, orden, colas, handles y controlador; no confundir rechazo de campo con error global.

Fuentes: `net/bluetooth/mgmt.c`, `net/bluetooth/hci_sync.c`, `net/bluetooth/hci_event.c`, `include/net/bluetooth/hci.h`, `include/net/bluetooth/mgmt.h`.

## L030-D — SECURITY_LEVEL_CHANGED: representación y destinatarios

**Estado:** incorporacion-de-evento-confirmada.

MGMT_EV_SECURITY_LEVEL_CHANGED=0x0034 consta de dirección, longitud u8 de TLV, nivel de seguridad y tipo de cifrado NONE/E0/AES_CCM (dos TLV de un byte). mgmt_security_level_changed filtra HCI_CONN_MGMT_CONNECTED y ACL, LE, BIS; otros transportes con dirección del padre no notifican. mgmt_event envía por HCI_CHANNEL_CONTROL filtrando HCI_SOCK_TRUSTED; fallo de reserva del evento retorna sin emitir. mgmt_device_connected emite después de DEVICE_CONNECTED el estado si ya está cifrado. No es atestación criptográfica, ni garantía de entrega de cada transición. Pendiente suscripción, autoridad real, fallos de memoria, duplicidad y orden de eventos con controladores.

Fuentes: `include/net/bluetooth/mgmt.h`, `net/bluetooth/mgmt.c`, `net/bluetooth/mgmt_util.c`, `net/bluetooth/hci_event.c`, `include/net/bluetooth/hci_core.h`.

## L030-E — Seguridad y desconexión: downgrade, razón y reset

**Estado:** cambio-de-estado-y-observacion-confirmado.

Al excluir cifrado por tamaño de clave insuficiente, destino limpia ENCRYPT/AES_CCM y baja nivel elevado a LOW; en encrypt_change con cifrado desactivado se hace downgrade análogo y se notifica. En ACL la notificación de cifrado espera lectura de tamaño de clave cuando se pudo emitir, o se notifica si no se pudo iniciar esta lectura; no garantiza validación de tamaño en esa ruta de fallo. mgmt_connect_failed sobre conexión anunciada usa hci_to_mgmt_reason y consulta sin consumir MGMT_CONNECTED, que se limpia en unlink tras reset a SDP y sin cifrado. En unlink de conexión raíz con controlador HCI_UP se reporta reset; si apagado, se omite para no emitir evento sin desconexión previa. Pendiente correlación ordenada de conexión, fallo, desconexión y reset, tamaño de clave/compat y hardware; no afirmar ausencia universal de estado transitorio.

Fuentes: `net/bluetooth/hci_event.c`, `net/bluetooth/mgmt.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/hci_core.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/net/bluetooth/hci.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci.h) |
| `include/net/bluetooth/hci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_core.h) |
| `include/net/bluetooth/mgmt.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/mgmt.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/mgmt.h) |
| `net/bluetooth/hci_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_conn.c) |
| `net/bluetooth/hci_event.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_event.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_event.c) |
| `net/bluetooth/hci_sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_sock.c) |
| `net/bluetooth/hci_sync.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_sync.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_sync.c) |
| `net/bluetooth/mgmt.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/mgmt.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/mgmt.c) |
| `net/bluetooth/mgmt_util.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/mgmt_util.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/mgmt_util.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
