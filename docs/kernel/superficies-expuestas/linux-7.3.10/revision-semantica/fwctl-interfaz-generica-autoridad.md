# FWCTL: interfaz genérica, autoridad y ciclo de vida

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 069](lote-069.json) · [Cruce man-pages](man-pages-lote-069.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado y microensayo C de layout, sin ejecución de ioctl, firmware, kernel, Sphinx ni revisión textual integral. HSI completo y llamantes restantes no cotejados.

## L069-A — Identidad pública y descubrimiento de proveedor

**Clasificación:** ampliación de catálogo UAPI sin nuevos números ioctl.

Se cubren FWCTL_INFO y FWCTL_RPC: se añade el discriminante BNXT=3, se conservan ERROR=0, MLX5=1, CXL=2, PDS=4 y los cuatro scopes. La cabecera interna fwctl.h y el core C son idénticos por blob. Ensayo local GCC C11 x86-64: info 24/8 (tamaño/alineación), out_device_data offset 16; rpc 32/8, in/out offsets 16/24; ioctl 0x9a00 y 0x9a01, enums anteriores iguales. Tipos/ioctl de anfitrión; no acredita ABI universal o ejecución.

**Evidencia:** [fwctl.h · 6.18.66 · L37-L72](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/fwctl/fwctl.h#L37-L72) · [fwctl.h · 7.3.10 · L37-L72](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/fwctl/fwctl.h#L37-L72) · [fwctl.h · 6.18.66 · L79-L141](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/fwctl/fwctl.h#L79-L141) · [fwctl.h · 7.3.10 · L79-L141](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/fwctl/fwctl.h#L79-L141) · [fwctl.h · 6.18.66 · L1-L135](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fwctl.h#L1-L135) · [fwctl.h · 7.3.10 · L1-L135](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fwctl.h#L1-L135) · [main.c · 6.18.66 · L15-L20](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/fwctl/main.c#L15-L20) · [main.c · 7.3.10 · L15-L20](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/main.c#L15-L20).

**Verificación pendiente:** Contrastar compat x32/i386 y otras arquitecturas, tamaños/flags desconocidos, copyout y disponibilidad del dispositivo; no asumir soporte hardware.

## L069-B — Control de autoridad y error del núcleo

**Clasificación:** conservación de recorrido genérico.

El core conserva máximo 2 MiB por búfer RPC, rechazo de scope desconocido, CAP_SYS_RAWIO para DEBUG_WRITE_FULL y taint para DEBUG_WRITE y FULL al superar el control inicial; la habilitación del scope no autoriza todas las operaciones. Copia entrada, llama al proveedor y copia min(longitud solicitada, devuelta), comunica longitud devuelta. Los errores del proveedor ERR_PTR se propagan separadamente del contenido de una respuesta. INFO obtiene datos por proveedor y relleno con ceros. Licencia, permisos del nodo, posible lockdown, políticas específicas, acceso y hardware no se acreditan por identidad de core.

**Evidencia:** [main.c · 6.18.66 · L60-L143](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/fwctl/main.c#L60-L143) · [main.c · 7.3.10 · L60-L143](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/main.c#L60-L143) · [fwctl.h · 6.18.66 · L75-L140](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/fwctl/fwctl.h#L75-L140) · [fwctl.h · 7.3.10 · L75-L140](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/fwctl/fwctl.h#L75-L140) · [fwctl.rst · 6.18.66 · L1-L147](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/fwctl/fwctl.rst#L1-L147) · [fwctl.rst · 7.3.10 · L1-L147](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/fwctl/fwctl.rst#L1-L147).

**Verificación pendiente:** Ensayar permisos de fichero y credenciales, scopes inválidos, condiciones de taint y errores, bloqueo y revocación; no equiparar disponibilidad con autoridad.

## L069-C — Vida de contexto y retirada

**Clasificación:** identidad de core, contrato transversal.

Contexto por apertura y lista de usuarios, bloqueo de registro en ioctl y release; unregister toma bloqueo de escritura, cierra contextos y anula ops. Una apertura previa no garantiza acceso indefinido. No se demuestran carreras, retirada o uso tras liberar con proveedores. Ambos archivos core e interfaz interna no cambian.

**Evidencia:** [main.c · 6.18.66 · L165-L270](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/fwctl/main.c#L165-L270) · [main.c · 7.3.10 · L165-L270](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/main.c#L165-L270) · [main.c · 6.18.66 · L357-L392](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/fwctl/main.c#L357-L392) · [main.c · 7.3.10 · L357-L392](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/fwctl/main.c#L357-L392) · [fwctl.h · 6.18.66 · L1-L135](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fwctl.h#L1-L135) · [fwctl.h · 7.3.10 · L1-L135](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fwctl.h#L1-L135).

**Verificación pendiente:** Pruebas de open/close, ioctl y unregister concurrentes, teardown, refs y errores; no garantizar equivalencia de runtime.
