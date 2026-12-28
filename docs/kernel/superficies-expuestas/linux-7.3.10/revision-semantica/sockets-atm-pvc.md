# ATM PVC: registro, estado, QoS y opciones

> [Índice semántico](README.md) · [Manifiesto lote 036](lote-036.json) · [Cruce man-pages](man-pages-lote-036.md)

**Corte:** Linux 6.18.66 → 7.3.10. Núcleo PVC y fronteras de socket; los caminos comunes ya cotejados se usan como referencia. Cotejo estático focalizado; sin ejecución, certificación de compat ni validación de hardware.

## L036-A — Registro PVC y admisión de socket

**Estado:** equivalencia-estatica-localizada.

CONFIG_ATM y objeto atm permanecen; atmpvc_init registra PF_ATMPVC y salida lo desregistra en ambos cortes. pvc_create restringe a init_net (-EAFNOSUPPORT fuera); vcc_create rechaza SOCK_STREAM (-EINVAL), reserva sock o -ENOMEM; no hay comprobación explícita de protocol en esa función. PF_ATMPVC=8 y SOL_ATM=264 permanecen. La retirada de SVC no elimina PVC. Pendiente perfiles, módulos, LSM, tipos/protocolos efectivos y carga.

Fuentes: `net/atm/Kconfig`, `net/atm/Makefile`, `net/atm/pvc.c`, `net/atm/common.c`, `net/Kconfig`, `net/Makefile`, `net/socket.c`, `include/linux/socket.h`.

## L036-B — Bind/connect PVC y dirección devuelta

**Estado:** equivalencia-estatica-localizada-con-adaptacion-interna.

Callback bind/connect pasa a sockaddr_unsized; conserva tamaño exacto sockaddr_atmpvc, familia, requisito HASQOS y sustitución parcial VPI/VCI. Connect llama bind sin usar flags. vcc_connect conserva validaciones de estado, VPI/VCI cero, clase ANYCLASS y selección de interfaz; ausencia de dispositivo -ENODEV, estado conectado solo si READY. getname conserva ENOTCONN sin dev/ADDR y copia familia/interface/VPI/VCI; shutdown callback retorna 0 sin cambio local de estado. Sin prueba de efecto de despacho genérico o dispositivo. Pendiente compat, colisiones y ensayos.

Fuentes: `net/atm/pvc.c`, `net/atm/common.c`, `include/uapi/linux/atm.h`, `include/linux/net.h`.

## L036-C — Renegociación SO_ATMQOS y AAL3/4

**Estado:** cambio-de-contrato-confirmado-estaticamente.

Base valida QoS y en SS_CONNECTED podía invocar change_qos (PVC) o svc_change_qos, con rechazo EINVAL de cambio de AAL/clases, ajuste de parámetros y EOPNOTSUPP si no hay callback. Destino, después de copiar y validar QoS, devuelve EOPNOTSUPP en SS_CONNECTED; conserva EBADFD para otros estados distintos de UNCONNECTED y almacenamiento inicial. Retirada de caso AAL34 de __vcc_connect y atm_init_aal34; si alcanza switch devuelve EPROTOTYPE, aunque constante ATM_AAL34 sigue publicada. AAL0, AAL5 y ATM_NO_AAL (default AAL5) conservan rutas. No presuponer que base negociaba con cualquier dispositivo ni que todo AAL34 llegue al switch. Pendiente precedencia, HW, perfiles y ensayos.

Fuentes: `net/atm/common.c`, `net/atm/raw.c`, `net/atm/protocols.h`, `include/linux/atmdev.h`, `include/uapi/linux/atm.h`.

## L036-D — Getsockopt iterativo y tamaño de SO_SETCLP

**Estado:** cambio-de-representacion-y-copia-confirmado-estaticamente.

PVC cambia getsockopt a getsockopt_iter; vcc_getsockopt pasa de get_user(optlen), copy_to_user a opt->optlen y copy_to_iter, manteniendo chequeo de longitud codificada y EFAULT si entrega incompleta. SO_ATMQOS exige HASQOS; SO_ATMPVC exige dev/ADDR y construye dirección inicializada. Caso SO_SETCLP: UAPI codifica int en ambos cortes, base escribe unsigned long con put_user, destino int con copy_to_iter (diferencia local en anchura cuando long e int difieren). No identificar automáticamente bytes sobrescritos observados desde syscall; pendiente mediación general, optlen/copia parcial, arquitecturas x86-64/x32/i386, endianness y ensayos de buffers/errno.

Fuentes: `net/atm/common.c`, `net/atm/pvc.c`, `include/uapi/linux/atm.h`, `include/linux/net.h`, `net/socket.c`.

## L036-E — Envío, recepción, poll y eliminación de estado RELEASED

**Estado:** cambio-de-proveedor-con-equivalencias-localizadas.

Base comprobaba RELEASED o CLOSE o !READY; destino elimina RELEASED, conserva CLOSE/!READY (recv 0 en esa rama; send EPIPE y SIGPIPE; poll HUP si CLOSE). Poll elimina condición SS_CONNECTING y WAITING propia de SVC; conserva lectura por cola, ERR y disponibilidad de escritura. Envío conserva estado, destino explícito EISCONN, límite max_sdu, espera/EAGAIN, copia y alineación, pero desaparece pre_send de ops; AAL0/5 en raw.c eliminan send_bh, mantienen send y comprobación local CAP_NET_ADMIN/VPI/VCI en atm_send_aal0 (no inferir que vcc_sendmsg use ese callback). Bias de contador sk_wmem_alloc pasa a SK_WMEM_ALLOC_BIAS. Pendiente concurrencia, memoria, errores parciales y HW.

Fuentes: `net/atm/common.c`, `net/atm/raw.c`, `include/linux/atmdev.h`, `include/net/sock.h`, `net/atm/common.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/atmdev.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/linux/atmdev.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/linux/atmdev.h) |
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/linux/net.h) |
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/linux/socket.h) |
| `include/net/sock.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/net/sock.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/net/sock.h) |
| `include/uapi/linux/atm.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/include/uapi/linux/atm.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/include/uapi/linux/atm.h) |
| `net/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/Kconfig) |
| `net/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/Makefile) |
| `net/atm/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/Kconfig) |
| `net/atm/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/Makefile) |
| `net/atm/common.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/common.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/common.c) |
| `net/atm/common.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/common.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/common.h) |
| `net/atm/protocols.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/protocols.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/protocols.h) |
| `net/atm/pvc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/pvc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/pvc.c) |
| `net/atm/raw.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/atm/raw.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/atm/raw.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23236a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773360ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
