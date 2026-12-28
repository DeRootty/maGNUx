# Cruce con Linux man-pages 6.20 → 6.21: lote 036

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 036](lote-036.json) · [Cruce lote 035](man-pages-lote-035.md)

**Fecha:** 28-12-2026. Reutilización de 17 miembros acreditados en 018/019 y reutilizados en 029/035, mediante comparación de hashes y estados contra manifiesto general: 8 idénticos, 8 normalizados idénticos y 1 residuo. Se agregan accept/listen/getsockname/getpeername a la selección de 035 por relevancia para SVC, sin nueva acreditación de bytes. Dos complementarias socket.7 y netlink.7 fuera de 501 reutilizadas. Sin nueva lectura de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/accept.2 | [accept.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/accept.md) | normalizado idéntico |
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
| man/man2/getpeername.2 | [getpeername.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md) | idéntico |
| man/man2/getsockname.2 | [getsockname.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md) | idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/listen.2 | [listen.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/listen.md) | idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | normalizado idéntico |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | normalizado idéntico |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | normalizado idéntico |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | idéntico |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | idéntico |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | normalizado idéntico |

## Contraste localizado y familias KSE

- L036-A–E: socket/bind/connect/getname, opciones y QoS/AAL, poll y send/recv; admisión, estado y representación, autoridad y disponibilidad (KSE-15).
- L036-F–I: retirada AF_ATMSVC, connect/listen/accept, señalización y multipunto, ioctl y compat, KSE-12 y KSE-15.
- L036-J–M: retirada de proveedores, control y cabeceras públicas/identificadores, KSE-12/15; no prueba de ejecución.
- L036-N–P: PPPoATM y BR2684: ioctl, canal, perfiles, filtro y envío; referencia a proveedor PPP del 035 sin repetirlo.
- L036-Q–S: ioctl de dispositivo, orden de error y efectos, SONET, proc y sysfs (KSE-06/12/15).
- L036-T: recuperar originales del corte exacto y verificar hashes/firmas según disponibilidad; cotejar bind.2, complementarias, alias setsockopt (getsockopt.2 es el original seleccionado) y presencia de originales específicos ATM sin presuponerla; texto fuente, avisos/licencias/traducción, revisión humana y ensayos. Conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
