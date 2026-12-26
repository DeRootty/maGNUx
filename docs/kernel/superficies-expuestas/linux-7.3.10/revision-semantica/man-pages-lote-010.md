# Man-pages 6.20 → 6.21: cribado del lote 010

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto del lote 010](lote-010.json)

**6.18.66 → 7.3.10**, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` y `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados. Las estructuras internas se citan como evidencia de efectos observables, no como una API pública de C. No se ha compilado ni ejecutado el kernel.

Fuente: [manifestación de las 501 páginas originales](../man-pages.json) y [método de cribado](../man-pages.md). Selección de 24 páginas originales por relación nominal con los contratos (sin duplicar alias); no se reemplazan las fichas 6.20.

| Original seleccionado | Ficha base (6.20) | Cribado 6.21 |
|---|---|---|
| `man/man2/access.2` | [access.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/access.md) | Texto normalizado idéntico |
| `man/man2/bpf.2` | [bpf.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bpf.md) | Revisión textual pendiente |
| `man/man2/capget.2` | [capget.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/capget.md) | Revisión textual pendiente |
| `man/man2/chroot.2` | [chroot.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/chroot.md) | SHA-256 idéntico |
| `man/man2/clone.2` | [clone.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/clone.md) | Texto normalizado idéntico |
| `man/man2/execve.2` | [execve.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/execve.md) | Texto normalizado idéntico |
| `man/man2/execveat.2` | [execveat.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/execveat.md) | SHA-256 idéntico |
| `man/man2/fcntl.2` | [fcntl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md) | Revisión textual pendiente |
| `man/man2/getrlimit.2` | [getrlimit.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getrlimit.md) | Texto normalizado idéntico |
| `man/man2/mmap.2` | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Revisión textual pendiente |
| `man/man2/mount.2` | [mount.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mount.md) | Revisión textual pendiente |
| `man/man2/open.2` | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Texto normalizado idéntico |
| `man/man2/openat2.2` | [openat2.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/openat2.md) | SHA-256 idéntico |
| `man/man2/personality.2` | [personality.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/personality.md) | Revisión textual pendiente |
| `man/man2/pidfd_getfd.2` | [pidfd_getfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/pidfd_getfd.md) | SHA-256 idéntico |
| `man/man2/prctl.2` | [prctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/prctl.md) | SHA-256 idéntico |
| `man/man2/ptrace.2` | [ptrace.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ptrace.md) | Revisión textual pendiente |
| `man/man2/read.2` | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Texto normalizado idéntico |
| `man/man2/readlink.2` | [readlink.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/readlink.md) | Texto normalizado idéntico |
| `man/man2/setuid.2` | [setuid.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setuid.md) | SHA-256 idéntico |
| `man/man2/stat.2` | [stat.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/stat.md) | Texto normalizado idéntico |
| `man/man2/unlink.2` | [unlink.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/unlink.md) | SHA-256 idéntico |
| `man/man2/wait.2` | [wait.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/wait.md) | Texto normalizado idéntico |
| `man/man2/write.2` | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Texto normalizado idéntico |

**Resultado:** 7 idénticas, 10 modificadas pero normalizadas idénticas, 7 requieren revisión del contenido. Según el manifiesto sin cambios de licencia ni de atribución detectados en estas páginas modificadas. El cribado no es una traducción nueva frase a frase. Execve y execveat son ejemplos de que un manual idéntico o editorialmente distinto no acredita ausencia de cambios semánticos del kernel.

Se requiere revisión temática más allá de sección 2 (auxv, elf, proc, getauxval, binfmt_misc e interfaces de control, BPF, core y sysctl). La guía kernel de binfmt_misc se contrastó directamente en la ficha [registro](binfmt-misc.md), [BPF](binfmt-misc-bpf.md) e [identidad](exec-identidad.md). No se afirma que la selección nominal cubra todas las interfaces observables ni que todas las adendas del corpus 6.21 estén terminadas.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
