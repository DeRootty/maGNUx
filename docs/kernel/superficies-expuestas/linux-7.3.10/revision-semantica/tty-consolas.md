# TTY, PTY y consolas virtuales

> [Índice semántico](README.md) · [Evidencia lote 017](lote-017.json) · [Puertos serie](tty-serie.md) · [ioctl genérico del lote 016](ioctl-despacho.md)

**Corte:** 27-12-2026. Cotejo estático de 6.18.66 → 7.3.10, con las revisiones fijadas en el manifiesto. No hay certificación de un teclado/terminal físico ni de todas las disciplinas de línea.

## L017-A — VT_SETACTIVATE: admisión del modo

Las cabeceras públicas linux/vt.h, linux/kd.h, linux/tty.h, asm-generic/ioctls.h y termbits.h son idénticas. En vt_ioctl.c, la ruta VT_SETACTIVATE conserva el requisito de TTY de control del proceso o CAP_SYS_TTY_CONFIG (EPERM si no cumple), EFAULT al copiar la estructura y ENXIO si el número de consola es cero o supera MAX_NR_CONSOLES. **En destino añade EINVAL si mode.mode no es VT_AUTO ni VT_PROCESS**, antes de reservar consola y cambiar sus campos de modo y PID. Antes no existía esta guarda en vt_setactivate. No equiparar estas dos modalidades con la activación simple VT_ACTIVATE ni extrapolar la precedencia de error a otros comandos. En la base un modo distinto podía alcanzar la asignación y llamada a set_console si las comprobaciones anteriores y la reserva tenían éxito. No se afirma que la transición física se completara.

## L017-B — Disciplina de línea y agrupación de procesos

tty_ioctl.c es idéntico por blob. tty_io.c contiene la misma entrada de ioctl en el cotejo, pero tty_reopen cambia cómo reconstruye una disciplina ausente: tty_ldisc_reinit recibe N_TTY en lugar de tty->termios.c_line. Es un cambio condicional de recuperación al reaperturar, no una eliminación general de TIOCSETD. Las operaciones de registro de ldisc se califican const en la tabla interna; no es una ABI nueva de userland.

En tty_jobctrl.c, TIOCSPGRP mantiene la comprobación previa de copia, rechazo de grupo negativo, TTY de control y sesión (ENOTTY), existencia del identificador (ESRCH) y pertenencia a sesión (EPERM en ese camino). El cambio a guardas scope/RCU conserva el orden examinado. TIOCGSID conserva la obtención protegida del PID de sesión y la copia posterior. En n_tty.c, PTY y disciplina N_TTY se transforman numerosas parejas de bloqueos en guardas; pty_set_packet mantiene el tratamiento de activar/desactivar y puesta a cero de estado al habilitar por primera vez; se conservan notificaciones de TIOCPKT con los despertares en las rutas revisadas. No se demuestra equivalencia de secuencias concurrentes de señales, bytes o notificaciones.

## L017-C — TIOCGPTPEER y colas de entrada

TIOCGPTPEER sigue exigiendo master Unix98 (EIO en otro driver). La búsqueda de ruta de su slave sigue usando devpts_mntget y dentry_open con current_cred; en destino FD_ADD engloba reserva, apertura y publicación del nuevo descriptor, liberando la referencia de montaje después de abrir. No sustituir esta operación por una apertura de path universal que ignore contexto devpts/credenciales. Sin alta de número TIOC en estas cabeceras.

El tratamiento de flip buffers pasa de system_unbound_wq a tty_buffer_queue_work: usa la cola específica flip_wq si está enlazada o system_dfl_wq si no lo está. En registro de drivers con driver_name y sin TTY_DRIVER_NO_WORKQUEUE se crea cola WQ_UNBOUND|WQ_SYSFS y puede surgir ENOMEM por esta reserva. PTY legacy y Unix98 añaden la opción NO_WORKQUEUE. Se mantiene la entrega mediante ldisc, pero cambian recursos y planificación; no se garantiza una latencia ni orden total entre dispositivos. tty_port.c enlaza/desenlaza las colas; la capacidad futura de controlar notificaciones no se deduce de la presencia de sysfs.

**Ensayos pendientes:** VT_SETACTIVATE con modos válidos/no válidos y control de autoridad, TIOCSPGRP/TIOCGSID en sesiones distintas, reapertura con disciplina ausente, TIOCGPTPEER bajo devpts/namespace y flags, concurrente TIOCPKT, presión de memoria y tiempo de entrega. No probar cambios de consola en terminal de trabajo sin una sesión recuperable.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `drivers/tty/n_tty.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/n_tty.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/n_tty.c) |
| `drivers/tty/pty.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/pty.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/pty.c) |
| `drivers/tty/tty_buffer.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_buffer.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_buffer.c) |
| `drivers/tty/tty_io.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_io.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_io.c) |
| `drivers/tty/tty_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_ioctl.c) |
| `drivers/tty/tty_jobctrl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_jobctrl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_jobctrl.c) |
| `drivers/tty/tty_ldisc.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_ldisc.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_ldisc.c) |
| `drivers/tty/tty_port.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/tty_port.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/tty_port.c) |
| `drivers/tty/vt/vt_ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/tty/vt/vt_ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/drivers/tty/vt/vt_ioctl.c) |
| `include/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tty.h) |
| `include/linux/tty_driver.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tty_driver.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tty_driver.h) |
| `include/linux/tty_flip.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/tty_flip.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/tty_flip.h) |
| `include/uapi/asm-generic/ioctls.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/ioctls.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/ioctls.h) |
| `include/uapi/asm-generic/termbits.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/termbits.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/termbits.h) |
| `include/uapi/linux/kd.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/kd.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/kd.h) |
| `include/uapi/linux/tty.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/tty.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/tty.h) |
| `include/uapi/linux/vt.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/vt.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/vt.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
