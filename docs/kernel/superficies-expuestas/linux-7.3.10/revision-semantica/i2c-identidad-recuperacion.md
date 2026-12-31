# I2C: cambio editorial de UAPI, identidad del adaptador y recuperación

**Lote 053 — Linux 6.18.66 → 7.3.10.** Contraste estático de extremos fijados; [manifiesto](lote-053.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-053.md). Alcance adyacente al transporte de los proveedores UART sobre bus; no confundir el nodo I2C de usuario con el puerto UART del controlador.

## L053-G — I2C UAPI: cambio editorial y asignación del puente compat

**Clasificación:** delta UAPI editorial; ajuste interno focalizado.

Los dos contenidos de `include/uapi/linux/i2c.h` tienen el mismo número de líneas y solo difieren en línea 39: una línea vacía se convierte en línea de comentario con asterisco. La declaración de estructura, flags y números no cambia en ese archivo; `i2c-dev.h` y la documentación de interfaz de dispositivo consultada son idénticos por blob. Esto no certifica el resto de la implementación. En `i2c-dev.c` se reemplazan dos asignaciones kzalloc por kzalloc_obj y kmalloc_array por kmalloc_objs en el camino I2C_RDWR compat; los macrohelpers de destino calculan tamaño mediante size_mul, tipo y flags por defecto documentados GFP_KERNEL, seguidos de kmalloc o kzalloc. La comparación textual de i2c-dev identifica únicamente esos reemplazos; conservan comprobaciones observadas, no se afirma equivalencia del asignador completo. El ioctl RDWR nativo exige puntero y cuenta no nulos, máximo de mensajes, memdup_array_user; compat transforma cada i2c_msg32 (incluidos punteros por compat_ptr), asigna vector y conserva -ENOMEM/-EFAULT y liberación al fallo. I2C_FUNCS expone la funcionalidad del adaptador con unsigned long nativo o compat_ulong_t; I2C_SLAVE/SLAVE_FORCE validan anchura de dirección y difieren en comprobación de ocupación. No hay un nuevo número de syscall por estos cambios.

**Evidencia:** [6.18.66 · L39](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/i2c.h#L39) / [7.3.10 · L39](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/i2c.h#L39); [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/i2c-dev.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/i2c-dev.h); [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/i2c/dev-interface.rst) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/i2c/dev-interface.rst); [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-dev.c) / [7.3.10 · L407-L480](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-dev.c#L407-L480), [7.3.10 · L531-L577](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-dev.c#L531-L577), [7.3.10 · L601-L625](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-dev.c#L601-L625); [7.3.10 · L1077-L1091](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h#L1077-L1091), [7.3.10 · L1116-L1158](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h#L1116-L1158).

**Verificación pendiente:** No certifica equivalencia funcional integral de i2c-dev, ABI de 32 bits ni todos los errores; ensayar límites RDWR, copia, flags de dirección, asignación y transferencias reales.

## L053-H — Reserva, publicación y retirada del número de adaptador

**Clasificación:** cambio de ciclo de vida con repercusión sobre disponibilidad.

En la base, i2c_add_adapter/función auxiliar de número fijo reservan IDR antes de llamar a i2c_register_adapter. En destino la asignación se centraliza en i2c_allocate_adapter_id, después de comprobar modelo, nombre y algoritmo e inicializar el dominio Host Notify. Distingue nro -1 dinámico (a partir del primer número dinámico) de nro solicitado; -ENOSPC para fijo se traduce a -EBUSY. El número queda reservado en IDR con NULL y se publica el adaptador mediante idr_replace antes de device_add, no como prueba de disponibilidad total; fallos posteriores desregistran clientes/dispositivo según fase, reemplazan por NULL, liberan referencias/ID y deshacen IRQ. En retiro la comprobación de identidad y sustitución por NULL antes del desmontaje permanece: se elimina el atributo new_device drenando escrituras, se desregistran clientes, esperan referencias y se libera ID al final. `i2c_get_adapter` consulta IDR y adquiere referencia módulo/dispositivo; `i2cdev_open` falla -ENODEV si no lo obtiene y crea un cliente privado no registrado, cuya dirección puede seleccionarse después. El número de bus es identificador de registro, no identidad permanente, prueba de autorización o garantía de acceso en todas las fases.

**Evidencia:** [6.18.66 · L1520-L1547](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-core-base.c#L1520-L1547), [6.18.66 · L1642-L1690](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-core-base.c#L1642-L1690) / [7.3.10 · L1520-L1662](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-base.c#L1520-L1662), [7.3.10 · L1680-L1725](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-base.c#L1680-L1725); retiro [6.18.66 · L1802-L1855](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-core-base.c#L1802-L1855) / [7.3.10 · L1804-L1857](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-base.c#L1804-L1857); [7.3.10 · L2635-L2653](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-base.c#L2635-L2653); [7.3.10 · L601-L625](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-dev.c#L601-L625); [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/i2c/dev-interface.rst) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/i2c/dev-interface.rst).

**Verificación pendiente:** Pruebas de competencia por ID, fallos de Host Notify, registro y reapertura durante retirada, orden de referencias y nodos de dispositivo; sin garantía de atomicidad global ni identidad persistente.

## L053-I — Búsqueda de adaptador por nodo de firmware

**Clasificación:** ajuste interno de admisión/localización con repercusión indirecta.

La función de coincidencia del adaptador o su dispositivo padre cambia la comparación directa de dev_fwnode(dev) == data al helper device_match_fwnode para ambos; i2c_find_adapter_by_fwnode pasa de rechazo de NULL a IS_ERR_OR_NULL. La búsqueda mediante bus_find_device, comprobación del tipo adaptador y liberación de referencia si no coincide se conservan; el llamador debe soltar la referencia al final. El cambio puede afectar localización del proveedor interno según semántica del helper y del firmware, no convierte un fwnode en credencial ni añade un ioctl público. No se ha certificado semántica exhaustiva de ese helper.

**Evidencia:** [6.18.66 · L1884-L1918](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-core-base.c#L1884-L1918) / [7.3.10 · L1886-L1925](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-base.c#L1886-L1925).

**Verificación pendiente:** Comparar alcance de device_match_fwnode y dev_fwnode, proveedores firmware, referencias y adaptación de clientes; no inferir que el cambio añade una nueva ruta UAPI ni que coincide universalmente con el comportamiento previo.

## L053-J — Recuperación eléctrica del bus y líneas SDA

**Clasificación:** cambio de reacción en proveedor de recuperación GPIO.

En la inicialización de recuperación I2C, la base configura set_sda para GPIO SDA cuya dirección devuelve 0; el destino usa GPIO_LINE_DIRECTION_OUT explícito o gpiod_is_single_ended. La condición se aplica cuando existe GPIO SCL y el método es recuperación SCL genérica, y SDA está presente. Son cambios de instalación del callback de reacción ante una situación de bus, no modificación de los flags UAPI de I2C_M_* ni garantía de recuperar cualquier bus. La ruta de inicialización puede devolver -EPROBE_DEFER por preparación GPIO; no fijar ese valor interno como errno público universal ni inferir posibilidad de recuperación por una simple capacidad nominal.

**Evidencia:** [6.18.66 · L430-L459](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-core-base.c#L430-L459) / [7.3.10 · L430-L459](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-base.c#L430-L459).

**Verificación pendiente:** GPIO single-ended, hardware, concurrencia, fallos y reintentos, arbitraje y retorno a estado operativo; el cambio de condición de instalación de callback no prueba recuperación exitosa.

## L053-K — SMBus emulado: inicialización de estado de recepción

**Clasificación:** cambio interno acotado de inicialización.

El cotejo textual de i2c-core-smbus.c muestra la inserción `msgbuf1[0] = 0` al preparar los mensajes de la transferencia emulada, junto a la inicialización de msgbuf0[0] con comando. La estructura de dos mensajes tiene longitud y dirección configuradas por clase de operación; el segundo buffer recibe datos en las lecturas que lo utilizan. No se ha demostrado una lectura no inicializada explotable ni equivalencia/corrección en todos los casos; se observa un estado inicial más explícito en una posición del buffer, no una inicialización íntegra de datos ni una garantía de que la transferencia ocurrió. Sigue siendo necesario distinguir retorno de transferencia, validación de cantidad y dato entregado, así como PEC y bloques de longitud dinámica.

**Evidencia:** [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/i2c/i2c-core-smbus.c) / [7.3.10 · L328-L378](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-smbus.c#L328-L378), [7.3.10 · L471-L497](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-core-smbus.c#L471-L497); contexto [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/i2c.h), [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/i2c/i2c-dev.c).

**Verificación pendiente:** Sin reproducir lectura malformada, transferencia parcial, PEC, bloques dinámicos o efecto de un adaptador concreto; no declarar vulnerabilidad, fallo de datos ni corrección confirmados.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
