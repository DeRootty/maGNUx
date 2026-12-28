# Bluetooth ISO, SCO y RFCOMM: identidad, consulta y ciclo de vida

> [Índice semántico](README.md) · [Manifiesto lote 029](lote-029.json) · [Cruce man-pages](man-pages-lote-029.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L029-I–P; alcance focalizado en las rutas de socket, consulta y dispositivo TTY, no se acredita todo HCI, Management, controlador ni interoperabilidad. No se han ejecutado kernel, pruebas ni hardware.

## L029-I — ISO: rebind de broadcast y transferencia de sincronización periódica (PAST)

**Estado:** incorporacion-de-ruta-y-validacion-confirmada.

Base permite bind sobre BT_CONNECT2/BT_CONNECTED para socket con BT_SK_PA_SYNC y modificar número de BIS. Destino admite rebind con dirección broadcast extendida en esos estados, exige SOCK_SEQPACKET, conexión y longitud exacta. Si dirección igual o ANY usa iso_sock_rebind_bis (EBADFD sin PA_SYNC); para otra dirección exige tipo LE, obtiene referencia de hdev y revalida conexión al ordenar hci_dev_lock antes de lock_sock (ENOTCONN si cambió). hci_past_bis busca una conexión LE existente al destino, devuelve EINVAL si no existe, delega en hci_past_sync. La admisión no implica transferencia efectiva. **Pendiente:** tamaños y tipos, estados, peer y controladores PAST, eventos/respuesta y autoridad.

Fuentes: `net/bluetooth/iso.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/iso.h`.

## L029-J — ISO: resolución de identidad de dirección y selección de socket de escucha

**Estado:** cambio-de-seleccion-de-identidad-confirmado.

Base compara destino directo salvo ANY. Destino iso_get_sock recibe hdev; para destino no ANY distinto al del socket busca IRK por RPA, permite coincidencia con dirección de identidad o bien otra RPA que resuelva al mismo IRK. Sin resolución continúa búsqueda. El fallback de iso_conn_ready a ANY ahora exige iso_match_dst(ANY) y no cualquier escucha. No se afirma que la identidad autenticada quede garantizada por esta comparación ni se verifica gestión completa de claves. **Pendiente:** RPA rotatorias, claves desconocidas/duplicadas, filtros BIG/SID, sockets específicos y wildcard, concurrencia de alta/baja de claves, ensayos reales.

Fuentes: `net/bluetooth/iso.c`, `net/bluetooth/hci_core.c`, `include/net/bluetooth/hci_core.h`.

## L029-K — ISO: vida útil de la conexión enlazada al socket

**Estado:** cambio-de-propiedad-y-sincronizacion-confirmado.

iso_conn_add, iso_conn_del y iso_conn_free acceden a hcon->iso_data con proto_lock; free solo limpia si el puntero aún corresponde a esa conexión. iso_conn_put mantiene sección RCU alrededor de kref_put, con comentario explícito de carrera frente a del; la asignación en add usa GFP_ATOMIC bajo lock. Cambia la protección de la asociación y la liberación, no la firma de socket. **Pendiente:** conexión y cierre concurrentes, tiempo de callback, reclamación RCU y pruebas de fallos de asignación, desconexión de dispositivo; sin garantía global de ausencia de UAF.

Fuentes: `net/bluetooth/iso.c`, `include/net/bluetooth/hci_core.h`, `net/bluetooth/hci_conn.c`.

## L029-L — ISO: representación de QoS y tamaño devuelto en BT_ISO_BASE

**Estado:** equivalencia-localizada-y-ruta-de-copia-confirmada.

El miembro __u8 phy de bt_iso_io_qos se renombra phys con mismo tipo y posición textual. check_io_qos mantiene el rechazo de SDU no cero con PHY cero y el límite BT_ISO_PHY_ANY; ello no prueba layout compilado, compatibilidad de fuente de consumidores de esa cabecera ni semántica downstream. BT_ISO_QOS conserva min(len,sizeof(*qos)). BT_ISO_BASE conserva min(len,base_len) pero pasa de copiar y escribir len directamente a asignar opt->optlen antes de copy_to_iter; el núcleo común escribe longitud al retorno, incluso para errores del proveedor. **Pendiente:** ABI x86-64/x32/i386, consumidor de cabecera, combinaciones PHY/QoS, truncamiento y fallo de copia de BASE, longitud en error, eventos de controlador.

Fuentes: `include/net/bluetooth/bluetooth.h`, `net/bluetooth/iso.c`, `net/socket.c`, `include/linux/net.h`.

## L029-M — SCO: secuencia de copia de catálogo BT_CODEC

**Estado:** cambio-de-copia-acotada-confirmado.

La consulta calcula el espacio requerido y conserva ENOBUFS si len es insuficiente. Base usa puntero de usuario avanzado a mano: escribe número de codecs, descriptor y capacidades. Destino usa el iterador para misma secuencia y prueba tamaño de cada copia, con EFAULT al no completarse; puede quedar prefijo. No se acredita identidad de todas las capacidades ni orden entre fallos/adquisición HW. **Pendiente:** catálogo variable, cero codecs, longitudes exactas/menores, memoria parcialmente accesible, compat, errores y controladores.

Fuentes: `net/bluetooth/sco.c`, `include/net/bluetooth/bluetooth.h`, `include/net/bluetooth/sco.h`, `net/socket.c`, `include/linux/net.h`.

## L029-N — RFCOMM_CONNINFO: snapshot bajo bloqueo de sesión

**Estado:** cambio-de-vida-util-y-retorno-confirmado.

Se conserva puerta de estado BT_CONNECTED o BT_CONNECT2 con defer_setup. Base obtiene sesión y conexión bajo bloqueo de socket. Destino mantiene referencia DLC, suelta lock de socket y llama rfcomm_dlc_get_conninfo, que con rfcomm_lock comprueba sesión (ENOTCONN si falta), lee handle HCI y dev_class, y libera el bloqueo; después se retoma el socket y copia min(len,sizeof(cinfo)). La comprobación nueva es de sesión, no se le atribuye una comprobación separada de HCI inexistente en la función. **Pendiente:** escena de desconexión/TTY reutilizado, error y snapshot concurrente, compat y copia parcial.

Fuentes: `net/bluetooth/rfcomm/sock.c`, `net/bluetooth/rfcomm/core.c`, `include/net/bluetooth/rfcomm.h`.

## L029-O — RFCOMM: listener durante retirada de hijo

**Estado:** cambio-de-vida-util-confirmado.

rfcomm_sk_state_change conserva referencia al listener antes de bt_accept_unlink al pasar a BT_CLOSED, para poder notificar sk_data_ready. Libera esa referencia y ejecuta rfcomm_sock_kill, cuando procede, fuera del bloqueo de DLC, antes de retomarlo (el comentario indica que destrucción de socket toma DLC lock). Efecto esperado: preservar el listener durante notificación y evitar esa inversión; no se afirma ausencia universal de carrera. **Pendiente:** accept/close simultáneos, señales, poll, teardowns y lockdep.

Fuentes: `net/bluetooth/rfcomm/sock.c`, `net/bluetooth/af_bluetooth.c`, `include/net/bluetooth/rfcomm.h`.

## L029-P — RFCOMM: transición de socket a dispositivo TTY

**Estado:** cambio-de-transicion-y-referencias-confirmado.

Al reutilizar DLC, destino marca socket BT_CLOSED bajo lock antes de sustituir callbacks (base lo hacía después), con comentario sobre serialización de RFCOMM_CONNINFO. Retiene referencia tty_port durante registro, cambia gestión de errores de registro y guarda/consulta tty_dev mediante WRITE_ONCE/READ_ONCE; reparent retorna si aún no existe dispositivo TTY. Esto afecta a la transición y ventana de observación de sysfs/TTY; no es prueba de cambio de número de dispositivo. **Pendiente:** RFCOMMCREATEDEV/reuse, liberación concurrente, apertura y registro fallido, políticas de permisos, visibilidad sysfs y pruebas con dispositivo.

Fuentes: `net/bluetooth/rfcomm/tty.c`, `net/bluetooth/rfcomm/sock.c`, `net/bluetooth/rfcomm/core.c`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/net/bluetooth/bluetooth.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/bluetooth.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/bluetooth.h) |
| `include/net/bluetooth/hci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_core.h) |
| `include/net/bluetooth/iso.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/iso.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/iso.h) |
| `include/net/bluetooth/rfcomm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/rfcomm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/rfcomm.h) |
| `include/net/bluetooth/sco.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/sco.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/sco.h) |
| `net/bluetooth/af_bluetooth.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/af_bluetooth.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/af_bluetooth.c) |
| `net/bluetooth/hci_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_conn.c) |
| `net/bluetooth/hci_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_core.c) |
| `net/bluetooth/iso.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/iso.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/iso.c) |
| `net/bluetooth/rfcomm/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/rfcomm/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/rfcomm/core.c) |
| `net/bluetooth/rfcomm/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/rfcomm/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/rfcomm/sock.c) |
| `net/bluetooth/rfcomm/tty.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/rfcomm/tty.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/rfcomm/tty.c) |
| `net/bluetooth/sco.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/sco.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/sco.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
