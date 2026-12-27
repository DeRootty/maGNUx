# ioctl: despacho, ABI y autoridad

> [Índice semántico](README.md) · [Evidencia lote 016](lote-016.json) · [epoll: control](epoll-control.md)

**Alcance:** 6.18.66 → 7.3.10, x86-64/i386/x32, cotejo estático de los commits fijados en el manifiesto. No se certifica el conjunto de comandos de cada driver.

## L016-A — Entrada y selección de operaciones

- `fs/ioctl.c`, `include/uapi/asm-generic/ioctl.h`, `include/uapi/asm-generic/ioctls.h` e `include/linux/compat.h` son idénticos por blob. Las filas de ioctl conservan 16 (x86-64), 54 (i386) y 514 (entrada x32, con su bit ABI al invocar).
- En la ruta nativa: descriptor inválido → EBADF; autorización `security_file_ioctl`; `do_vfs_ioctl`; únicamente ENOIOCTLCMD activa el despacho residual a `vfs_ioctl`. Sin callback `unlocked_ioctl` o si este devuelve ENOIOCTLCMD, el retorno residual es ENOTTY.
- La ruta compat conserva su hook propio `security_file_ioctl_compat`, tratamiento escalar de FICLONE, estructuras de preasignación x86 de 32 bits, remapeo FS_IOC32 y conversión `compat_ptr` en la rama correspondiente. Su callback residual no se sustituye por una llamada nativa universal.
- Las funciones de entrada a los hooks LSM conservan el despacho de hooks; el archivo security/security.c no es idéntico. No se concluye identidad de las decisiones de los módulos LSM ni de los callbacks.

## L016-B — Alcance del cambio y efectos

FIOCLEX actúa sobre el descriptor, FIONBIO/FIOASYNC sobre el estado de archivo compartido, y FIONREAD posee ramas diferentes según el tipo de archivo. FIFREEZE/FITHAW conservan el control de capacidad en el user namespace del superbloque y FIBMAP exige CAP_SYS_RAWIO. No hay un permiso universal derivable del número de syscall. FICLONE/FIDEDUPERANGE pueden modificar estado antes de un fallo posterior de copia; ni un error implica rollback ni un éxito certifica todos los efectos físicos.

`include/uapi/linux/fs.h` cambia aunque el despachador sea idéntico: aparecen declaraciones/flags de atributos de FS, y se conservan los antecedentes de FS_IOC_SHUTDOWN, BLKTRACESETUP2 y PAGE_IS_ACCESSED (véanse [atributos y FS](atributos-y-fs.md), [almacenamiento de bloques](almacenamiento-bloques.md) y [memoria](memoria.md)). El comparativo también incluye `fs/file_attr.c`, `fs/super.c` y `fs/remap_range.c` (este último idéntico). Quedan por estudiar implementaciones, precondiciones y efectos de cada comando; no se extiende la equivalencia del despachador a sus consumidores.

## L016-C — EPIOCSPARAMS y EPIOCGPARAMS

La UAPI de epoll conserva el layout de `epoll_params` (u32 usecs, u16 budget, u8 prefer, u8 pad; 8 bytes) y los números de comando. La rama CONFIG_NET_RX_BUSY_POLL conserva EFAULT por copia, EINVAL por pad no cero, usecs mayor que S32_MAX o prefer mayor que 1 y EPERM por presupuesto superior a NAPI_POLL_WEIGHT sin CAP_NET_ADMIN. La lectura carga tres campos con READ_ONCE independiente: no garantiza una instantánea atómica del conjunto. Comando desconocido: EINVAL en el callback epoll; no confundir con ENOTTY del despacho genérico. Con CONFIG_NET_RX_BUSY_POLL deshabilitada, el stub de ambos cortes retorna EOPNOTSUPP para estos dos comandos.

**Ensayos pendientes:** nativo/compat con argumentos escalares y punteros, descriptores duplicados, prioridad de error y efectos previos a EFAULT; capacidades por namespace y LSM activo; parámetros epoll con configuración y capacidades diferentes. La clasificación contractual de maGNUx se mantiene como cuestión abierta: despacho, autoridad y efecto no son la misma competencia.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `arch/x86/entry/syscalls/syscall_32.tbl` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_32.tbl) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_32.tbl) |
| `arch/x86/entry/syscalls/syscall_64.tbl` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/arch/x86/entry/syscalls/syscall_64.tbl) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/arch/x86/entry/syscalls/syscall_64.tbl) |
| `fs/eventpoll.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/eventpoll.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/eventpoll.c) |
| `fs/file_attr.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/file_attr.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/file_attr.c) |
| `fs/ioctl.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/ioctl.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/ioctl.c) |
| `fs/remap_range.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/remap_range.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/remap_range.c) |
| `fs/super.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/fs/super.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/super.c) |
| `include/linux/compat.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/compat.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/compat.h) |
| `include/uapi/asm-generic/ioctl.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/ioctl.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/ioctl.h) |
| `include/uapi/asm-generic/ioctls.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/asm-generic/ioctls.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/asm-generic/ioctls.h) |
| `include/uapi/linux/eventpoll.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/eventpoll.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/eventpoll.h) |
| `include/uapi/linux/fs.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/fs.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/fs.h) |
| `security/security.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/security.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/security/security.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
