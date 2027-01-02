# USB UAPI: capítulo 9, CDC y FunctionFS

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 076](lote-076.json) · [Cruce man-pages](man-pages-lote-076.md)

**02-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayos C de cabeceras públicas y modelo de longitud; sin ejecutar kernel, netlink, ioctl, sysfs, firmware ni hardware.

## L076-E — USB capítulo 9: declaraciones de protocolo

**Clasificación:** nuevos identificadores y estructura pública, alcance de proveedor indeterminado.

Añade AUTH_IN/AUTH_OUT, feature BULK_MAX_PACKET_UPDATE y descriptor de capacidad de autenticación empaquetado (muestra C 5/1). Los valores previos de features conservan número (reetiquetado de espacios); ctrlrequest 8/1, descriptor device 18/1 y endpoint 9/1 sin cambio muestreado. Búsqueda literal de nuevas denominaciones en core hub/config/message/usb, gadget composite y common no encuentra consumidores directos; parser BOS focal enumera otros tipos y omite desconocidos. La vía genérica de control forma peticiones, no acredita implementación/auth, validación criptográfica, actualización efectiva de tamaño o soporte por UDC; no inferir ausencia en el árbol entero. Cotejo de declaración, no nueva syscall.

**Evidencia:** [ch9.h · 6.18.66 · L99-L139](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/usb/ch9.h#L99-L139) · [ch9.h · 7.3.10 · L99-L139](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/usb/ch9.h#L99-L139) · [ch9.h · 7.3.10 · L1151-L1164](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/usb/ch9.h#L1151-L1164) · [config.c · 7.3.10 · L1105-L1153](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/config.c#L1105-L1153) · [message.c · 7.3.10 · L150-L177](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/message.c#L150-L177) · [hub.c · 7.3.10 · L415-L472](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/hub.c#L415-L472) · [composite.c · 7.3.10 · L2004-L2045](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/composite.c#L2004-L2045).

**Verificación pendiente:** Rastrear proveedores restantes, especificación/certificación de autenticación, host y gadget, compatibilidad e integridad; no transmitir peticiones.

## L076-F — CDC: descriptores flexibles y compatibilidad de fuente

**Clasificación:** layout muestreado preservado, ruptura nominal reproducida.

Union descriptor conserva bSlaveInterface0 y agrega bSlaveInterfaces en unión flexible; layout 5/1, offset 4 en ambos. Country descriptor conserva layout 6/1, offset 4, pero corrige nombre wCountyCode0 a wCountryCode0 y agrega wCountryCodes. Microensayo compila offsetof antiguo con base y falla con destino por miembro ausente. El parser verifica bLength mínimo y contención en buffer; ACM usa el nuevo array para copiar bytes posteriores a cabecera. Esto es incompatibilidad de fuente para consumidores del identificador antiguo, no prueba de cambio de protocolo binario ni seguridad universal de longitud. No aplicar parche.

**Evidencia:** [cdc.h · 6.18.66 · L100-L124](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/usb/cdc.h#L100-L124) · [cdc.h · 7.3.10 · L100-L128](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/usb/cdc.h#L100-L128) · [message.c · 7.3.10 · L2411-L2439](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/message.c#L2411-L2439) · [cdc-acm.c · 7.3.10 · L1506-L1524](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/class/cdc-acm.c#L1506-L1524).

**Verificación pendiente:** Revisar todos los consumidores libc/kernel, C++, longitudes impares, descriptores malformados y headers_install; sin conectar dispositivos.

## L076-G — stddef UAPI: anotación __counted_by_ptr

**Clasificación:** fallback de compilación, no garantía de bounds checking.

Aparece macro vacía __counted_by_ptr si no existe; prueba de preprocesado/compilación constata ausencia en base y presencia en destino. __DECLARE_FLEX_ARRAY existente distingue C y C++ y se usa en CDC. Macro vacía no comprueba tamaño ni acredita instrumentación del compilador; distinguir fuente, código máquina y contrato de ejecución. No modificar cabeceras.

**Evidencia:** [stddef.h · 6.18.66 · L41-L79](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/stddef.h#L41-L79) · [stddef.h · 7.3.10 · L41-L83](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/stddef.h#L41-L83).

**Verificación pendiente:** Contrastar toolchains, headers_install, C/C++ y usos de anotación; evaluar instrumentación separadamente.

## L076-H — FunctionFS: endpoints proxy lectura/escritura

**Clasificación:** nuevo flag de descriptores v2 y archivos VFS.

FUNCTIONFS_RW_PROXY_EPS=256 en flags admitidos v2; desconocidos generan ENOSYS. Valida cantidad par de endpoints y direcciones opuestas en cada par según eps_addrmap. Al crear archivos conserva los originales y suma uno proxy por par, nombre basado en primero con sufijo _rw, con delegación read al OUT y write al IN. Proxy no es endpoint USB adicional ni nuevo canal hardware; cuenta VFS difiere de eps_count. ioctl en proxy devuelve ENOTTY si instancia activa; no inferir que operaciones DMA-buf puedan gestionarse desde proxy. Muestra C conserva head_v2 y tres ioctl DMA-buf previos.

**Evidencia:** [functionfs.h · 6.18.66 · L16-L30](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/usb/functionfs.h#L16-L30) · [functionfs.h · 7.3.10 · L16-L31](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/usb/functionfs.h#L16-L31) · [f_fs.c · 7.3.10 · L1024-L1054](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L1024-L1054) · [f_fs.c · 7.3.10 · L1794-L1807](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L1794-L1807) · [f_fs.c · 7.3.10 · L2421-L2480](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L2421-L2480) · [f_fs.c · 7.3.10 · L3040-L3069](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L3040-L3069) · [f_fs.c · 7.3.10 · L3143-L3169](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L3143-L3169) · [u_fs.h · 7.3.10 · L254-L263](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/u_fs.h#L254-L263).

**Verificación pendiente:** Verificar semántica grupos/velocidades, nombres y posibles colisiones, lectura/escritura concurrentes y O_NONBLOCK, lifecycle y retorno de errores; no montar gadget.

## L076-I — FunctionFS: apéndice ZLP configurable

**Clasificación:** nuevo ioctl con estado por endpoint.

Nuevo ioctl _IOW con u32 (4 bytes en x86-64) permite fijar zlp_enabled sólo en IN, incluso antes de habilitación física, pero exige instancia ACTIVE y no proxy. Cualquier no cero se interpreta verdadero; EFAULT por copia, EINVAL si OUT. El estado se protege con eps_lock; req->zero se aplica a escrituras sync/async y camino DMA-buf. Gadget documenta zero como paquete corto mediante ZLP si precisa; no garantiza entrega al host ni éxito de petición, y no acredita todos UDC o tipos endpoint. Mantiene IDs DMA-buf previos.

**Evidencia:** [functionfs.h · 7.3.10 · L415-L440](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/usb/functionfs.h#L415-L440) · [f_fs.c · 7.3.10 · L1794-L1859](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L1794-L1859) · [f_fs.c · 7.3.10 · L1134-L1150](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L1134-L1150) · [f_fs.c · 7.3.10 · L1186-L1205](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L1186-L1205) · [f_fs.c · 7.3.10 · L1750-L1760](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/gadget/function/f_fs.c#L1750-L1760) · [gadget.h · 7.3.10 · L40-L60](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/usb/gadget.h#L40-L60).

**Verificación pendiente:** Contrastar direcciones, estado previo a habilitación, reset del flag, DMA-buf y todos UDC, exactitud de paquetes y compat32; no emitir ioctl ni I/O.
