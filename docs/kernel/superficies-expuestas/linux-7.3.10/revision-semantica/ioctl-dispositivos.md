# Dispositivos USB, HID y entrada: operaciones ioctl

> [Índice semántico](README.md) · [Evidencia lote 017](lote-017.json) · [Despacho genérico](ioctl-despacho.md)

## L017-G — USBDEVFS_IOCTL: precedencia de errores

linux/usbdevice_fs.h conserva su blob; el cambio localizado está en proc_ioctl de drivers/usb/core/devio.c. Se conservan las guardas iniciales de privilegios del descriptor reducidos (EACCES) y conexión (ENODEV). En destino se comprueba **antes** de reservar/copiar el buffer interno del comando secundario que el dispositivo se encuentre USB_STATE_CONFIGURED (EHOSTUNREACH) y que ifno identifique interfaz (EINVAL). En base esas guardas estaban después de la reserva y copia. Con cabecera externa accesible, descriptor admitido y dispositivo conectado pero no configurado, un error en la copia de un argumento secundario de escritura podía preceder antes a EHOSTUNREACH; ahora no se alcanza esa copia. No se elimina EFAULT de la copia de la estructura ioctl exterior, ni se cambian todos los comandos USBDEVFS. Se conserva la lógica del callback de driver y el fallback ENOTTY si no existe o devuelve ENOIOCTLCMD.

USBDEVFS_DISCONNECT y CONNECT siguen dependiendo de la interfaz y del driver vinculado; la rama de despacho secundario sigue comprobando dirección/tamaño codificados y efectúa copia de salida solo para retorno no negativo, dirección READ y tamaño mayor que cero. Una copia de salida fallida puede seguir a efecto del driver, no equivale a revertir dicho efecto. El alcance es ese mecanismo, no la autorización universal de los dispositivos USB.

## L017-H — evdev/hidraw: delimitación de equivalencia

linux/input.h y linux/hidraw.h son idénticos por blob. En drivers/input/evdev.c, el diferencial sustituye dos asignaciones (cliente con buffer flexible y objeto evdev); en drivers/hid/hidraw.c, sustituye asignaciones de objetos list y dev. Se mantienen los caminos de ENOMEM y los puntos de entrada ioctl sin modificación textual localizada. En devio.c las restantes modificaciones, aparte de L017-G, son sustituciones de asignación. Los helpers nuevos de slab conservan el tipo, tamaño o array/flexible y flags explícitos en los sitios examinados; kvzalloc_flex también establece el contador anotado __counted_by del flexible evdev (bufsize) y su contrato de asignación incluye la representabilidad de COUNT. Esta evidencia no certifica el asignador bajo presión ni los protocolos del driver. No hay altas de comando en estas tres cabeceras; no inferir que el descriptor de HID/input autorice cada operación específica, ni que permanezcan idénticos HID core, drivers USB o los event producers.

**Ensayos pendientes:** dispositivo USB virtual/descartable configurado y no configurado, interfaz inexistente, fallo de copia de argumentos secundarios, estado de privilegios reducidos, ioctl compat y driver simulado; pruebas de evdev/hidraw con descriptores de solo lectura y escritura, desconexión y fallos de asignación. No desasociar dispositivos de la sesión de trabajo.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/hid/hidraw.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/hid/hidraw.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/hid/hidraw.c) |
| `drivers/input/evdev.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/input/evdev.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/input/evdev.c) |
| `drivers/usb/core/devio.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/usb/core/devio.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/usb/core/devio.c) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/uapi/linux/hidraw.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/hidraw.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/hidraw.h) |
| `include/uapi/linux/input.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/input.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/input.h) |
| `include/uapi/linux/usbdevice_fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/usbdevice_fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/usbdevice_fs.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
