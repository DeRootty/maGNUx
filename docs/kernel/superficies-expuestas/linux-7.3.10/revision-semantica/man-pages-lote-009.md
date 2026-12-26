# Man-pages 6.20 → 6.21: cribado del lote 009

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 009](lote-009.json)

**6.18.66 → 7.3.10**, revisiones `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos en las interfaces públicas, no constituyen una API pública por sí mismas. No se ha compilado ni ejecutado el kernel.

Fuente: [manifestación de las 501 páginas originales](../man-pages.json) y [método de cribado](../man-pages.md). Se seleccionan 25 páginas originales por su relación nominal con los contratos revisados. Los alias no se cuentan dos veces. El corpus 6.20 traducido no se sobrescribe.

| Original seleccionado | Ficha base (6.20) | Cribado 6.21 |
|---|---|---|
| `man/man2/capget.2` | [capget.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/capget.md) | Revisión textual pendiente |
| `man/man2/chroot.2` | [chroot.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/chroot.md) | Blob idéntico |
| `man/man2/clone.2` | [clone.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/clone.md) | Texto normalizado idéntico |
| `man/man2/execve.2` | [execve.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/execve.md) | Texto normalizado idéntico |
| `man/man2/fsconfig.2` | [fsconfig.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsconfig.md) | Blob idéntico |
| `man/man2/fsmount.2` | [fsmount.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsmount.md) | Blob idéntico |
| `man/man2/fsopen.2` | [fsopen.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsopen.md) | Blob idéntico |
| `man/man2/getdents.2` | [getdents.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getdents.md) | Texto normalizado idéntico |
| `man/man2/ioctl.2` | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | Blob idéntico |
| `man/man2/kcmp.2` | [kcmp.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/kcmp.md) | Texto normalizado idéntico |
| `man/man2/mount.2` | [mount.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mount.md) | Revisión textual pendiente |
| `man/man2/open_by_handle_at.2` | [open_by_handle_at.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open_by_handle_at.md) | Texto normalizado idéntico |
| `man/man2/pidfd_getfd.2` | [pidfd_getfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/pidfd_getfd.md) | Blob idéntico |
| `man/man2/prctl.2` | [prctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/prctl.md) | Blob idéntico |
| `man/man2/process_vm_readv.2` | [process_vm_readv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/process_vm_readv.md) | Blob idéntico |
| `man/man2/ptrace.2` | [ptrace.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ptrace.md) | Revisión textual pendiente |
| `man/man2/readlink.2` | [readlink.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/readlink.md) | Texto normalizado idéntico |
| `man/man2/setfsgid.2` | [setfsgid.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setfsgid.md) | Blob idéntico |
| `man/man2/setfsuid.2` | [setfsuid.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setfsuid.md) | Blob idéntico |
| `man/man2/setgid.2` | [setgid.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setgid.md) | Blob idéntico |
| `man/man2/setns.2` | [setns.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setns.md) | Texto normalizado idéntico |
| `man/man2/setresuid.2` | [setresuid.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setresuid.md) | Blob idéntico |
| `man/man2/setuid.2` | [setuid.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setuid.md) | Blob idéntico |
| `man/man2/stat.2` | [stat.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/stat.md) | Texto normalizado idéntico |
| `man/man2/unshare.2` | [unshare.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/unshare.md) | Revisión textual pendiente |

**Resultado:** 13 idénticas por SHA-256, 8 modificadas pero idénticas según la normalización del primer corte, 4 pendientes de revisión textual (capget, mount, ptrace y unshare). Según el manifiesto previo ninguna página modificada de esta selección registra cambio de licencia ni de atribución. No se ha repetido la descarga ni la traducción frase a frase de los manuales 6.21; no se certifican por ello las adendas. Que setns u open_by_handle_at no difieran tras normalización no elimina los deltas semánticos detectados en el código kernel.

Sin ficha nominal listns.2 ni fchroot.2 en el corpus de destino según el [primer corte](../man-pages.md). Los contratos de ioctl nsfs, procfs y coredump exigen además revisar las entradas temáticas, incluidas las secciones distintas de 2; no se declaran cubiertas por el cribado seleccionado.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
