# GPIB: selección de variante Ines y otros proveedores

**Lote 049 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-049.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-049.md).

El cambio de ruta de una implementación no acredita un nuevo contrato. Los contextos conservados no se contabilizan como deltas. Ensayo, clasificación de competencias y revisión humana pendientes.

## L049-L — Ines PCI XL: nuevo proveedor seleccionable

**Clasificación:** incorporacion-de-variante.

Aparece interfaz ines_pci_xl: registro explícito junto a las otras variantes, attach común seguido de PCI_CHIP_INES_72130 y nec7210_board_online; line_status consulta BUS_STATUS_REG y mapea ocho líneas a BUS_* con VALID_ALL. T1 devuelve tras camino nec7210 sin extensiones para este chip e IRQ evita ISR3/ISR4 después de nec7210_interrupt. No hay un ioctl nuevo por ello ni prueba material de soporte de todas las placas.

**Evidencia:**
- `drivers/staging/gpib/ines/ines_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/ines/ines_gpib.c).
- `drivers/gpib/ines/ines_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/ines/ines_gpib.c).
- `drivers/staging/gpib/ines/ines.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/ines/ines.h).
- `drivers/gpib/ines/ines.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/ines/ines.h).
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).

**Verificación pendiente:** Ensayar identificación/selección, status por cada señal, IRQ, T1, attach/detach y placa real; comprobar local_parallel_poll_mode NULL.

## L049-M — Ines: restitución de registros fallida

**Clasificación:** incertidumbre-de-restitucion.

Al añadir registro XL la secuencia de etiquetas de error visible queda asimétrica: fallo en su registro salta err_pci_xl y llama unregister XL, aunque el registro previo unaccel tuvo éxito; fallo del registro accel salta err_pci_accel, quita unaccel y XL. gpib_unregister_driver recorre placas/lista, y gpib_register_driver puede fallar en la reserva. Se deja hipótesis de registro residual unaccel en el primer camino, sin afirmar manifestación en ejecución ni diagnóstico definitivo.

**Evidencia:**
- `drivers/staging/gpib/ines/ines_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/ines/ines_gpib.c).
- `drivers/gpib/ines/ines_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/ines/ines_gpib.c).
- `drivers/staging/gpib/ines/ines.h`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/ines/ines.h).
- `drivers/gpib/ines/ines.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/ines/ines.h).
- `drivers/staging/gpib/common/gpib_os.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/common/gpib_os.c).
- `drivers/gpib/common/gpib_os.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/common/gpib_os.c).

**Verificación pendiente:** Inyectar -ENOMEM en cada alta, comprobar lista y referencias tras fallo, reprobar carga; revisión humana de etiquetas y concurrencia.

## L049-N — Reservas de recursos y propagación de error en proveedores

**Clasificación:** cambio-interno-acotado.

Se observan sustituciones por asignadores tipados/zeroed y ajustes en comprobación/propagación. En varios helpers el -1 se vuelve -ENOMEM donde el attach ya traducía antes a -ENOMEM; no contar como cambio de errno público por esa sola transformación. En varios PCI las inicializaciones pasan a macros de dispositivo; sin expansión/compilación no acreditar equivalencia de alias. En CB7210 se retiran comentarios de suspend/resume, no se añade restitución funcional por ese hecho.

**Evidencia:**
- `drivers/staging/gpib/agilent_82350b/agilent_82350b.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/agilent_82350b/agilent_82350b.c).
- `drivers/gpib/agilent_82350b/agilent_82350b.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/agilent_82350b/agilent_82350b.c).
- `drivers/staging/gpib/cec/cec_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/cec/cec_gpib.c).
- `drivers/gpib/cec/cec_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/cec/cec_gpib.c).
- `drivers/staging/gpib/fmh_gpib/fmh_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/fmh_gpib/fmh_gpib.c).
- `drivers/gpib/fmh_gpib/fmh_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/fmh_gpib/fmh_gpib.c).
- `drivers/staging/gpib/gpio/gpib_bitbang.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/gpio/gpib_bitbang.c).
- `drivers/gpib/gpio/gpib_bitbang.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/gpio/gpib_bitbang.c).
- `drivers/staging/gpib/tnt4882/tnt4882_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/tnt4882/tnt4882_gpib.c).
- `drivers/gpib/tnt4882/tnt4882_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/tnt4882/tnt4882_gpib.c).
- `drivers/staging/gpib/tnt4882/mite.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/tnt4882/mite.c).
- `drivers/gpib/tnt4882/mite.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/tnt4882/mite.c).
- `drivers/staging/gpib/eastwood/fluke_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/eastwood/fluke_gpib.c).
- `drivers/gpib/eastwood/fluke_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/eastwood/fluke_gpib.c).
- `drivers/staging/gpib/hp_82335/hp82335.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/hp_82335/hp82335.c).
- `drivers/gpib/hp_82335/hp82335.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/hp_82335/hp82335.c).
- `drivers/staging/gpib/hp_82341/hp_82341.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/hp_82341/hp_82341.c).
- `drivers/gpib/hp_82341/hp_82341.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/hp_82341/hp_82341.c).
- `drivers/staging/gpib/pc2/pc2_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/pc2/pc2_gpib.c).
- `drivers/gpib/pc2/pc2_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/pc2/pc2_gpib.c).
- `drivers/staging/gpib/cb7210/cb7210.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/cb7210/cb7210.c).
- `drivers/gpib/cb7210/cb7210.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/cb7210/cb7210.c).
- `drivers/staging/gpib/ines/ines_gpib.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/ines/ines_gpib.c).
- `drivers/gpib/ines/ines_gpib.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/ines/ines_gpib.c).

**Verificación pendiente:** Comparar macros, fallos de reserva, validación de retorno, ids de módulo, release y PM por proveedor.

## L049-O — Bibliotecas 7210/9914 y continuidad de compilación

**Clasificación:** cambio-interno-acotado.

Se eliminan callbacks de inicialización/salida vacíos de bibliotecas NEC7210 y TMS9914; sin cambio localizado a contrato público de operación. Los 16 Makefiles de subdirectorios consultados son idénticos entre rutas; no certificar carga, dependencias o funcionamiento. Otras cabeceras auxiliares quedan pendientes.

**Evidencia:**
- `drivers/staging/gpib/nec7210/nec7210.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/nec7210/nec7210.c).
- `drivers/gpib/nec7210/nec7210.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/nec7210/nec7210.c).
- `drivers/staging/gpib/tms9914/tms9914.c`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/tms9914/tms9914.c).
- `drivers/gpib/tms9914/tms9914.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/tms9914/tms9914.c).
- `drivers/staging/gpib/nec7210/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/nec7210/Makefile).
- `drivers/gpib/nec7210/Makefile`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/nec7210/Makefile).
- `drivers/staging/gpib/tms9914/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/staging/gpib/tms9914/Makefile).
- `drivers/gpib/tms9914/Makefile`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/gpib/tms9914/Makefile).

**Verificación pendiente:** Compilar y probar carga/descarga en perfiles y providers, símbolos y dependencias; revisar cabeceras no cotejadas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
