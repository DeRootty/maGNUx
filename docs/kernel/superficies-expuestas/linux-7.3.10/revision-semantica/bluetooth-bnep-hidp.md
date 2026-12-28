# Bluetooth: BNEP e HIDP, control y retirada de sesión

> [Índice semántico](README.md) · [Manifiesto lote 031](lote-031.json) · [Cruce man-pages](man-pages-lote-031.md)

**Corte:** Linux 6.18.66 → 7.3.10. Contratos de los proveedores no analizados en L029. Reutilización de blobs de 029; identidad de cabecera no implica certificación de ABI. Sin ejecución; conservar revisión humana, compatibilidad y pruebas.

## L031-A — BNEP: disponibilidad y despacho de control

**Estado:** equivalencia-localizada.

En ambas revisiones bnep.h es idéntico; los hunks de core.c, netdev.c y sock.c sustituyen texto de licencia por SPDX, no lógica. Se registra BTPROTO_BNEP y se exige SOCK_RAW en el creador; las operaciones de socket ordinarias se rechazan por callbacks sock_no_*. La disponibilidad depende del proveedor y del despacho AF_BLUETOOTH. No revisar de nuevo retirada CMTP L029-A. Pendiente compilación con/sin BT_BNEP, permisos globales y registro de procfs.

Fuentes: `net/bluetooth/bnep/bnep.h`, `net/bluetooth/bnep/core.c`, `net/bluetooth/bnep/netdev.c`, `net/bluetooth/bnep/sock.c`, `net/bluetooth/af_bluetooth.c`, `net/bluetooth/Kconfig`.

## L031-B — BNEP: alta/baja, autoridad y resultado de copia

**Estado:** equivalencia-localizada.

BNEPCONNADD y BNEPCONNDEL conservan capable(CAP_NET_ADMIN) antes de copiar la solicitud; la alta comprueba el descriptor existente y BT_CONNECTED (EBADFD), termina el nombre de dispositivo y llama al proveedor. Si la alta tuvo éxito y falla la copia de retorno, se devuelve EFAULT sin deshacer la sesión en ese camino. Conserva distinción entre éxito de creación y éxito de entrega al usuario. Pendiente ensayo de errores de copia, responsabilidad del descriptor y autoridad efectiva por namespace; no inferir ausencia de otros controles.

Fuentes: `net/bluetooth/bnep/sock.c`, `net/bluetooth/bnep/core.c`, `net/bluetooth/bnep/bnep.h`.

## L031-C — BNEP: enumeración, diagnóstico y compat

**Estado:** equivalencia-localizada.

GETCONNLIST admite cnum positivo, copia elementos bajo rwsem y puede haber copias parciales antes de EFAULT; GETCONNINFO devuelve ENOENT si no existe la sesión y GETSUPPFEAT devuelve el bit BNEP_SETUP_RESPONSE. Los tres caminos no aplican una comprobación explícita de CAP_NET_ADMIN en este switch. Compat traduce contador y puntero de GETCONNLIST y copia de vuelta el contador si no hay error; las otras operaciones se delegan al despacho nativo con compat_ptr. El código de estas rutas no cambia; pendiente tamaños y representación real de punteros x86/compat, seguridad y fallos de páginas.

Fuentes: `net/bluetooth/bnep/bnep.h`, `net/bluetooth/bnep/sock.c`, `net/bluetooth/bnep/core.c`.

## L031-D — HIDP: creación, admisión y compat

**Estado:** equivalencia-localizada.

HIDP conserva SOCK_RAW, los identificadores y estructuras de su cabecera (solo licencia cambia). El ioctl de alta/baja verifica CAP_NET_ADMIN; la alta nativa obtiene ambos sockets, valida en el proveedor su familia L2CAP, direcciones compartidas, ambos BT_CONNECTED y sesión no preexistente, y rechaza bits ajenos a VIRTUAL_CABLE_UNPLUG/BOOT_PROTOCOL_MODE. El ioctl de alta de compat conserva conversión explícita de la solicitud y puntero a descriptor de informe. Las consultas de lista/info conservan el despacho, sin esa comprobación explícita local. Alta exitosa con copia final fallida puede informar EFAULT. No se afirma identidad binaria compilada, disponibilidad HID ni autoridad en todas las rutas.

Fuentes: `net/bluetooth/hidp/hidp.h`, `net/bluetooth/hidp/sock.c`, `net/bluetooth/hidp/core.c`, `net/bluetooth/l2cap_core.c`.

## L031-E — HIDP: apropiación única de la referencia L2CAP al retirar

**Estado:** cambio-de-ciclo-de-vida-confirmado.

Base comprueba session->conn y llama a l2cap_unregister_user al finalizar el hilo; la baja ordinaria llama directamente con session->conn. Destino introduce hidp_session_unregister_conn: obtiene la referencia y pone el miembro a NULL bajo hidp_session_sem, libera el semáforo antes de l2cap_unregister_user y de l2cap_conn_put. Solo un llamante puede consumir esa referencia; si el callback remove ya la retiró, no actúa. l2cap_unregister_user bloquea conn->lock y no repite remove si la lista ya quedó vacía. La referencia es la adquirida por hidp_session_new. El callback conserva cancelación de dev_init, retirada de lista y notificación de término sin esperar sincrónicamente el hilo. Cambio material de coordinación, no prueba de ausencia universal de carrera o doble liberación: pendiente concurrencia entre baja ioctl, hilo, desconexión y dev_init, lockdep y referencias.

Fuentes: `net/bluetooth/hidp/core.c`, `net/bluetooth/hidp/hidp.h`, `net/bluetooth/l2cap_core.c`, `include/net/bluetooth/l2cap.h`.

## L031-F — HIDP: desconexión lógica frente a orden al par

**Estado:** cambio-de-delegacion-confirmado.

HIDPCONNDEL sigue rechazando flags desconocidos (EINVAL) y sesión no encontrada (ENOENT). Con VIRTUAL_CABLE_UNPLUG se pide envío de mensaje HID_CONTROL al par; el retorno cero de la función no atestigua recepción por el dispositivo. Sin ese bit destino utiliza la retirada coordinada L031-E, mantiene el retorno cero después de soltar la referencia de sesión. Distinguir aceptación de ioctl, cambio de referencia y efecto físico. Pendiente coincidencia de estado de sesión/consulta y entrega, hardware HID y prueba de carreras.

Fuentes: `net/bluetooth/hidp/core.c`, `net/bluetooth/hidp/sock.c`, `net/bluetooth/l2cap_core.c`.

## L031-G — BNEP/HIDP: compilación y asignación del objeto

**Estado:** diferencia-localizada-de-compilacion-y-asignacion.

Los Makefile conservan objetos y CONFIG_BT_BNEP/BT_HIDP pero añaden CONTEXT_ANALYSIS := y en destino. No se deduce modificación de comandos ni disponibilidad efectiva por esta variable. HIDP cambia la asignación de session de kzalloc(sizeof(*session), GFP_KERNEL) a kzalloc_obj(*session); la macro comprobada en slab.h usa kzalloc, typeof, size_mul(sizeof,1) y GFP por defecto documentado GFP_KERNEL. Se conserva retorno ENOMEM de la ruta; no se acredita equivalencia de código generado o análisis activo/toolchain. Pendiente perfil de compilación y fallos de memoria.

Fuentes: `net/bluetooth/bnep/Makefile`, `net/bluetooth/hidp/Makefile`, `net/bluetooth/hidp/core.c`, `include/linux/slab.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/net/bluetooth/l2cap.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/bluetooth/l2cap.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/bluetooth/l2cap.h) |
| `net/bluetooth/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/Kconfig) |
| `net/bluetooth/af_bluetooth.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/af_bluetooth.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/af_bluetooth.c) |
| `net/bluetooth/bnep/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/bnep/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/bnep/Makefile) |
| `net/bluetooth/bnep/bnep.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/bnep/bnep.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/bnep/bnep.h) |
| `net/bluetooth/bnep/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/bnep/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/bnep/core.c) |
| `net/bluetooth/bnep/netdev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/bnep/netdev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/bnep/netdev.c) |
| `net/bluetooth/bnep/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/bnep/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/bnep/sock.c) |
| `net/bluetooth/hidp/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hidp/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hidp/Makefile) |
| `net/bluetooth/hidp/core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hidp/core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hidp/core.c) |
| `net/bluetooth/hidp/hidp.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hidp/hidp.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hidp/hidp.h) |
| `net/bluetooth/hidp/sock.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/hidp/sock.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/hidp/sock.c) |
| `net/bluetooth/l2cap_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/bluetooth/l2cap_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/bluetooth/l2cap_core.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
