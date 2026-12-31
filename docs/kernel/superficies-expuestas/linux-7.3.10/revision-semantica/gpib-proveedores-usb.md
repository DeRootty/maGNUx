# GPIB: proveedores USB y frontera de enlace

**Lote 049 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-049.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-049.md).

El cambio de ruta de una implementación no acredita un nuevo contrato. Los contextos conservados no se contabilizan como deltas. Ensayo, clasificación de competencias y revisión humana pendientes.

## L049-I — Vida de dispositivos USB NI y Agilent

**Clasificación:** cambio-de-gestion-de-referencia.

Se retiran pares adicionales usb_get_dev/usb_put_dev del camino de sonda/desconexión y error; se mantiene manejo de interfaz USB en el proveedor. No implica por sí mismo prueba de equivalencia de vida, ni de corrección de fuga o seguridad.

**Evidencia:**
- `drivers/staging/gpib/ni_usb/ni_usb_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/ni_usb/ni_usb_gpib.c).
- `drivers/gpib/ni_usb/ni_usb_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/ni_usb/ni_usb_gpib.c).
- `drivers/staging/gpib/agilent_82357a/agilent_82357a.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/agilent_82357a/agilent_82357a.c).
- `drivers/gpib/agilent_82357a/agilent_82357a.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/agilent_82357a/agilent_82357a.c).

**Verificación pendiente:** Sonda fallida, desconexión durante trabajo, descarga/reconexión, refcounts y espera concurrente.

## L049-J — Agilent 82357a: coincidencia de identidad

**Clasificación:** cambio-de-seleccion.

La coincidencia exige rechazar si se pide un número de serie y usbdev->serial no existe, antes de strcmp. La selección por ruta es otra condición. No atribuir número de serie configurado a una operación UAPI que no se ha documentado ni deducir unicidad del dispositivo.

**Evidencia:**
- `drivers/staging/gpib/agilent_82357a/agilent_82357a.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/agilent_82357a/agilent_82357a.c).
- `drivers/gpib/agilent_82357a/agilent_82357a.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/agilent_82357a/agilent_82357a.c).

**Verificación pendiente:** Proveedor con/sin serial, duplicidad de identificación, ruta y admisión efectiva; revisar origen de config.

## L049-K — LPVO USB: retiro de coincidencia estática y ruta raw

**Clasificación:** cambio-de-enlace.

La tabla USB deja de declarar la pareja 0403:6001 (conflicto anotado con ftdi_sio), queda terminador. Persiste proveedor GPIB y clase lpvo_raw%d. No prueba desaparición del proveedor ni éxito garantizado de otro mecanismo de asociación. Se renombran funciones skel a lpvo y escritura pasa a memdup_user; conservar error/vida y semántica de transferencia como revisión.

**Evidencia:**
- `drivers/staging/gpib/lpvo_usb_gpib/lpvo_usb_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/lpvo_usb_gpib/lpvo_usb_gpib.c).
- `drivers/gpib/lpvo_usb_gpib/lpvo_usb_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/lpvo_usb_gpib/lpvo_usb_gpib.c).

**Verificación pendiente:** Comparar autoselección y enumeración en ambos perfiles, acceso de transporte raw, modo GPIB, fallos de copia/escritura y desconexión.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
