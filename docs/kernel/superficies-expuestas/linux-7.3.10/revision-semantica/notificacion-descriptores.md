# Dependencias de notificación: eventfd, signalfd y timerfd

> [Índice semántico](README.md) · [Evidencia lote 016](lote-016.json) · [epoll: espera](epoll-espera.md)

## L016-L — Creación y registro

Los caminos de creación de eventfd, signalfd y timerfd pasan a los helpers FD_PREPARE/FD_ADD en el alcance revisado. Eventfd asigna el identificador tras preparar archivo/descriptor y antes de publicarlo; su callback de poll se conserva. La actualización de la máscara sobre un signalfd ya existente conserva su ruta. Son cambios de gestión de recursos y orden de publicación, no alta de syscalls. No extender la equivalencia a todos los contextos de consumo o fallo de asignación.

## L016-M — Vencimiento en arranque y rearme timerfd

En fs/timerfd.c, las rutas de arranque pasan a usar alarm_start_timer o hrtimer_start_range_ns_user: cuando el helper no encola el temporizador por vencimiento, se llama a __timerfd_triggered bajo el lock de la cola de espera antes de terminar el camino de arranque. Este actualiza expired, incrementa ticks y despierta EPOLLIN. En la lectura periódica se consume/limpia ticks y expired antes del rearme, no después; también gettime utiliza la ruta de rearme correspondiente. Esto permite conservar una expiración que se produzca en ese rearme. Es un cambio localizado de gestión de vencimientos, no una garantía de que cualquier plazo pasado se entregue sin latencia, ni una regla universal sobre el número exacto de ticks.

Los cambios se relacionan con el contrato observable del consumidor (lectura, disponibilidad EPOLLIN, temporización) aun sin modificación del número de syscall. Quedan por verificar los helpers de los distintos relojes, alarmas, cancelación por cambio de tiempo y efectos de configuraciones reales. No se atribuye el efecto al motor epoll propiamente dicho.

**Ensayos pendientes:** reloj monotónico y realtime, plazo absoluto vencido y periódico, vencimiento en rearme, timerfd_gettime sin lectura, observación directa mediante poll/epoll y contador devuelto por read, cancelación y capacidades de relojes de alarma. No se han ejecutado pruebas.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `fs/eventfd.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/eventfd.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/eventfd.c) |
| `fs/fcntl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/fcntl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/fcntl.c) |
| `fs/signalfd.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/signalfd.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/signalfd.c) |
| `fs/timerfd.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/timerfd.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/timerfd.c) |
| `include/linux/fdtable.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/fdtable.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/fdtable.h) |
| `include/linux/file.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/file.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/file.h) |
| `kernel/time/alarmtimer.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/time/alarmtimer.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/time/alarmtimer.c) |
| `kernel/time/hrtimer.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/time/hrtimer.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/time/hrtimer.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
