# UART y puerto serie: configuración, espera y observabilidad

> [Índice semántico](README.md) · [Evidencia lote 017](lote-017.json) · [TTY y consolas](tty-consolas.md)

## L017-D — TIOCSSERIAL, TIOCSERCONFIG y líneas sin servicio

En serial_core.c, uart_set_info y uart_do_autoconfig añaden la condición de puerto activo (tty_port_active) además de comprobar que exista uart_port. El rechazo en esa rama es EIO. El código distingue puerto colgado de uno que no pudo iniciarse (TTY_IO_ERROR también puede estar activo en este último). No equivale a denegar toda configuración por TTY_IO_ERROR. TIOCSERCONFIG conserva su ruta antes de la guarda genérica de error de I/O y de presencia efectiva de hardware, y la validación del usuario único (EBUSY) en autoconfiguración, así como controles de capacidad preexistentes. TIOCSSERIAL conserva sus restricciones sobre parámetros y capacidades; no se certifica el callback de cada UART.

En uart_break_ctl se comprueba ahora también tty_io_error bajo port->mutex antes de invocar el driver. En uart_ioctl se mantienen las familias TIOCSERGETLSR, TIOCGRS485/TIOCSRS485 y TIOCGISO7816/TIOCSISO7816 bajo control de puerto y fallos, con el bloqueo termios adicional de TIOCSRS485. El cambio de estructura de control a guardas no prueba identidad de los callbacks específicos del hardware.

## L017-E — TIOCMIWAIT, tcdrain y velocidad de transmisión

uart_wait_modem_status recibe ahora tty, y tras adquirir referencia del puerto comprueba tty_io_error bajo mutex antes de habilitar monitorización; además vuelve a comprobarlo en el bucle tras verificar el cambio de contador solicitado, antes de dormir. Retorno EIO en esas nuevas ramas, conservando el retorno por cambio solicitado y el tratamiento de señales. No supone prioridad incondicional del error frente a cualquier evento ni garantiza despertar inmediato al desconectar. uart_wait_until_sent añade comprobación de tty_io_error y serializa tx_empty con port.mutex; la espera puede finalizar por ese error en lugar de seguir sondeando. Su retorno interno void no constituye por sí solo un nuevo errno de tcdrain.

En uart_get_baud_rate, la rama B0 (solicitud de hangup) pasa a retornar directamente max(min,9600), sin reescribir termios en esa rama y sin la antigua comprobación de rango/fallback. No confundir la velocidad interna elegida con una orden de mantener activo el enlace. El camino de velocidad no nula conserva intento con termios previo y recorte a min+1 o max-1, reorganizado; se añade WARN_ON en el camino de agotamiento. El máximo no se vuelve a comprobar en la rama B0 antes de retornar; los valores admisibles concretos dependen del driver.

## L017-F — SERIAL_IO_BUS y representación de puertos

linux/serial.h incorpora SERIAL_IO_BUS=8; no es una syscall ni un nuevo ioctl. La clasificación uart_iotype_io reconoce PORT/HUB6, uart_iotype_mmio reconoce las familias de memoria (MEM, MEM32, AU, TSI, MEM32BE y MEM16). El destino distingue los demás tipos de forma explícita al producir la información de /proc/tty/driver/serial; no presupone MMIO por un ordinal mayor. El sufijo MMIO puede reflejar ancho de acceso; I/O HUB6 añade offset; para un tipo no encuadrado no se emite la dirección por esas ramas. La consulta de contadores/estado bajo CAP_SYS_ADMIN se mantiene; el formato de texto puede cambiar. La ruta de configuración deja de exigir una dirección de I/O/MMIO no nula para tipos fuera de esas familias. No afirmar soporte de cualquier bus ni inferir autoridad a partir de la constante. Los cambios internos del driver 8250 forman parte del alcance de dependencias, sin certificación de todas sus variantes.

**Ensayos pendientes:** ioctl de configuración para línea activa/no iniciada/colgada; señales, espera de módem y desconexión concurrente, drenaje y B0 con límites del driver; lectura/parsing de procfs con tipos I/O, MMIO y BUS, perfiles 8250 y otros. No medir ni garantizar velocidades de hardware sin ensayo.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/tty/serial/8250/8250_port.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/serial/8250/8250_port.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/serial/8250/8250_port.c) |
| `drivers/tty/serial/serial_core.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/serial/serial_core.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/serial/serial_core.c) |
| `include/linux/serial_core.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/serial_core.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/serial_core.h) |
| `include/uapi/asm-generic/termbits.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/termbits.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/termbits.h) |
| `include/uapi/linux/serial.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/serial.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/serial.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
