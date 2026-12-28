# AF_BLUETOOTH: disponibilidad, opciones y PHY

> [Índice semántico](README.md) · [Manifiesto lote 029](lote-029.json) · [Cruce man-pages](man-pages-lote-029.md)

**Corte:** Linux 6.18.66 → 7.3.10, cotejo estático focalizado. L029-A–D. Familia y opciones seleccionadas; no se acredita la totalidad del protocolo HCI ni de Management. No se han ejecutado kernel, pruebas ni hardware.

## L029-A — Retirada del proveedor CMTP y conservación del número 5

**Estado:** retirada-de-proveedor-confirmada.

En base, BT_CMTP habilita el proveedor, cuyo socket registra BTPROTO_CMTP. En destino, desaparecen la opción, la referencia de compilación y las seis entradas del directorio CMTP (ausencia confirmada por inventario de net/bluetooth y consulta de directorio). BTPROTO_CMTP sigue valiendo 5 en bluetooth.h; también subsisten nombres de clases de bloqueo. No confundir número reservado con implementación disponible. bt_sock_create solicita módulo si falta el proveedor y, si no se registra ninguno, devuelve EPROTONOSUPPORT; fuera de init_net devuelve EAFNOSUPPORT antes. No afirma inexistencia de módulos externos ni resultado para cualquier configuración. **Prueba pendiente:** socket(AF_BLUETOOTH, tipo compatible, 5), con y sin configuración CMTP en base, módulo externo excluido; verificar retorno, ioctls históricos y mecanismo de migración, sin reasignar número.

Fuentes: `net/bluetooth/Kconfig`, `net/bluetooth/Makefile`, `net/bluetooth/af_bluetooth.c`, `include/net/bluetooth/bluetooth.h`, `net/bluetooth/cmtp/sock.c`, `net/bluetooth/cmtp/Kconfig`, `net/bluetooth/cmtp/Makefile`.

## L029-B — Getsockopt de HCI: escalares y filtro RAW

**Estado:** cambio-de-validacion-y-copia-confirmado.

**Rectificación de anchura x86 (lote 030, no nuevo contrato):** en base HCI_DATA_DIR y HCI_TIME_STAMP llaman put_user(opt, optval), donde opt es int pero optval es char __user *; en x86 put_user utiliza sizeof(*optval), por tanto escribe un byte sin usar len para esa escritura. En destino getsockopt_iter usa copy_to_iter de sizeof(int) (cuatro bytes x86) y exige copia completa, devolviendo EFAULT si no se completa. Véase [evidencia de rectificación L030](bluetooth-hci-operaciones.md#rectificación-no-contabilizable-de-l029-b). HCI_FILTER conserva copia de min(len,sizeof(uf)); ambos caminos exigen canal RAW (EBADFD). La capacidad del iterador proviene de la longitud pasada por el núcleo común: el nuevo contrato puede limitar escritura y dejar prefijo copiado con longitud insuficiente, y rechaza longitud negativa antes del proveedor; no es una nueva syscall. No inferir longitud notificada igual a bytes copiados para todas las opciones. **Pendiente:** tamaños 0, 1, sizeof(int), mayores, punteros parciales, optlen no escribible, compat, BPF/LSM, canales y valores. Se reutiliza el núcleo común acreditado en L028-H/M y lote 018.

Fuentes: `net/bluetooth/hci_sock.c`, `include/net/bluetooth/hci_sock.h`, `include/net/bluetooth/bluetooth.h`, `net/socket.c`, `include/linux/net.h`.

## L029-C — Getsockopt de L2CAP, SCO, ISO y RFCOMM

**Estado:** cambio-de-ruta-de-copia-confirmado.

Los cuatro proveedores migran su operación a getsockopt_iter; las copias escalares de opciones Bluetooth y las de estructuras limitadas por longitud pasan de put_user/copy_to_user a copy_to_iter. Por ejemplo, BT_PHY en L2CAP copia el entero completo y exige conexión, mientras BT_MODE copia el valor de modo con su tamaño propio. La nueva ruta permite detectar copia incompleta con EFAULT, incluida una longitud menor que el escalar; para estructuras cuyo proveedor elige min(len,sizeof), no se exige tamaño completo. Las validaciones de estado, nivel y opción siguen siendo específicas. **Pendiente:** matriz por opción, tamaños y fallos, actualización de optlen y compat; no asumir homogeneidad entre todos los proveedores ni equivalencia de ABI binaria.

Fuentes: `net/bluetooth/l2cap_sock.c`, `net/bluetooth/sco.c`, `net/bluetooth/iso.c`, `net/bluetooth/rfcomm/sock.c`, `include/net/bluetooth/bluetooth.h`, `net/socket.c`, `include/linux/net.h`.

## L029-D — L2CAP: escritura de BT_PHY y máscaras por enlace

**Estado:** incorporacion-de-operacion-confirmada.

En base BT_PHY (14) se consulta; no figura como caso de escritura en l2cap_sock_setsockopt. Destino incorpora setsockopt SOL_BLUETOOTH/BT_PHY: estado BT_CONNECTED y conexión (si faltan, ENOTCONN); copia segura de u32; hci_conn_set_phy distingue ACL BR/EDR y LE, rechaza bits ajenos y tipos SCO/ESCO u otros con EINVAL. En ACL convierte a tipos de paquete y delega en hci_acl_change_pkt_type; en LE calcula máscaras TX/RX y delega en hci_le_set_phy. La máscara y el éxito de la petición no certifican el cambio físico negociado. **Pendiente:** tamaños/valores y máscaras mixtas/cero, autoridad efectiva, controladores/peer y eventos/asíncronía; cotejar implementación downstream HCI y compat.

Fuentes: `net/bluetooth/l2cap_sock.c`, `net/bluetooth/hci_conn.c`, `include/net/bluetooth/bluetooth.h`, `include/net/bluetooth/hci_core.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/net/bluetooth/bluetooth.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/bluetooth.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/bluetooth.h) |
| `include/net/bluetooth/hci_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_core.h) |
| `include/net/bluetooth/hci_sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/hci_sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/hci_sock.h) |
| `net/bluetooth/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/Kconfig) |
| `net/bluetooth/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/Makefile) |
| `net/bluetooth/af_bluetooth.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/af_bluetooth.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/af_bluetooth.c) |
| `net/bluetooth/cmtp/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/cmtp/Kconfig) | Ausente según inventario |
| `net/bluetooth/cmtp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/cmtp/Makefile) | Ausente según inventario |
| `net/bluetooth/cmtp/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/cmtp/sock.c) | Ausente según inventario |
| `net/bluetooth/hci_conn.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_conn.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_conn.c) |
| `net/bluetooth/hci_sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hci_sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hci_sock.c) |
| `net/bluetooth/iso.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/iso.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/iso.c) |
| `net/bluetooth/l2cap_sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/l2cap_sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/l2cap_sock.c) |
| `net/bluetooth/rfcomm/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/rfcomm/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/rfcomm/sock.c) |
| `net/bluetooth/sco.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/sco.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/sco.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
