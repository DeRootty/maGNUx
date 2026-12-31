# GPIB: apertura, autoridad y ciclo de vida

**Lote 049 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-049.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-049.md).

El cambio de ruta de una implementación no acredita un nuevo contrato. Los contextos conservados no se contabilizan como deltas. Ensayo, clasificación de competencias y revisión humana pendientes.

## L049-C — Apertura sin solicitud automática gpibN

**Clasificación:** cambio-de-admision.

ibopen ya no solicita request_module("gpib%i", minor) al primer uso. Se conserva la admisión del descriptor cuando no hay interfaz, la referencia al proveedor que ya está seleccionado y la adquisición diferida de módulo en ibioctl. No se afirma que toda autocarga desaparezca: el alias de major y otros mecanismos pueden intervenir. Abrir la ruta no prueba que exista un proveedor operativo.

**Evidencia:**
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).

**Verificación pendiente:** Abrir nodo sin/con proveedor, módulos built-in/cargables, transición concurrente open/ioctl/close y descarga.

## L049-D — Registro de clase y nodos

**Clasificación:** cambio-de-ciclo-vida.

La clase pasa de creación dinámica a struct class estática, class_register/unregister; device_create/destroy sigue iterando las placas y el major. Se propaga el error de registro de clase. No se observa validación individual de cada retorno device_create en el bucle: la mera carga del módulo no certifica que los nodos sean visibles ni que tengan proveedor.

**Evidencia:**
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).

**Verificación pendiente:** Inyectar fallos de registro y de device_create, comprobar devtmpfs/udev, liberación y reintento.

## L049-E — Separación de autoridad de configuración y control de placa

**Clasificación:** contexto-conservado.

CFCBOARDTYPE/IBONL tienen rama previa a la exigencia de interfaz y requieren CAP_SYS_ADMIN. CFCBASE/IRQ/DMA y selección PCI o de ruta también se someten a capacidad. El dispatcher diferencia fase online, operaciones previas al filtro PID y operaciones con locking_pid igual al PID actual; IBMUTEX gestiona exclusión y PID. No equivale por ello a autorización completa del dispositivo ni a ROOT, COMM, ADMIN o Trilobytes; permisos de nodo, LSM y credenciales siguen fuera de esta prueba.

**Evidencia:**
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).
- `drivers/staging/gpib/uapi/gpib.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/uapi/gpib.h).
- `drivers/staging/gpib/uapi/gpib_ioctl.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/uapi/gpib_ioctl.h).
- `include/uapi/linux/gpib.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpib.h).
- `include/uapi/linux/gpib_ioctl.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/gpib_ioctl.h).

**Verificación pendiente:** Matriz credenciales, node ACL/LSM, configurado/online, PID distinto, fd heredado/compartido, mutex y errores de estado.

## L049-F — Identidad de descriptor, referencias y restitución

**Clasificación:** contexto-conservado.

Cada archivo conserva tabla de descriptores y handle inicial; IBOPENDEV asigna entrada y referencia de cola por dirección y devuelve handle, con posibilidad de fallo de copia posterior a asignación; IBCLOSEDEV comprueba descriptor_busy, elimina y libera. Las transferencias/esperas mantienen ocupación según ruta. Valor numérico entregado, identidad de recurso y efecto de cierre no equivalen. No certificar ausencia de carreras o fugas.

**Evidencia:**
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).
- `drivers/staging/gpib/common/iblib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/iblib.c).
- `drivers/gpib/common/iblib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/iblib.c).
- `drivers/staging/gpib/common/ibsys.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/ibsys.h).
- `drivers/gpib/common/ibsys.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/ibsys.h).

**Verificación pendiente:** Agotar tabla, handles inválidos, copyout fallido, dup/fork/close y operaciones concurrentes; contrastar recuperación.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
