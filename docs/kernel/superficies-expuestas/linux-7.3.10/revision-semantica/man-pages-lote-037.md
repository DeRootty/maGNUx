# Cruce con Linux man-pages 6.20 → 6.21: lote 037

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 037](lote-037.json) · [Cruce lote 036](man-pages-lote-036.md)

**Fecha:** 28-12-2026. Reutilización de diez originales antes acreditados en 018/019 y reutilizados en 036, mediante comparación de hashes y estados contra manifiesto general: tres idénticos, seis normalizados idénticos y un residuo. Se recupera referencia anterior open.2 (019) por /dev/ppp y atributos de dispositivo; sin nueva acreditación de bytes. Una complementaria socket.7 fuera de 501 reutilizada. El cruce netlink.7 anterior permanece en su propio lote; sch_atm no tiene proveedor en ambos cortes. Sin nueva lectura de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | normalizado idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | normalizado idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | idéntico |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | normalizado idéntico |

## Contraste localizado y familias KSE

- L037-A–D: socket/bind/connect y control de dispositivos ATM USB, disponibilidad, estado, memoria, ioctl y hardware (KSE-12/15).
- L037-E–J: atributos sysfs, control, desmontaje y cambio de selección de estado de UEagle; permisos, efectos y firmware (KSE-06/12/15).
- L037-K/L: retirada documental y ausencia bilateral sch_atm: no inferencia de nueva ABI ni cambio de netlink.
- L037-M–P: TTY, ioctl, /dev/ppp, poll, framing y estado, autoridad y compat (KSE-12/15).
- L037-Q–S: opciones CCP, proveedores, política FIPS y efectos de ioctl; no acreditación criptográfica.
- L037-T: recuperar originales del corte exacto y verificar hashes/firmas según disponibilidad; cotejar bind.2, socket.7 y presencia de originales específicos ATM USB, PPP/TTY/ldisc y TC sin presuponerla; texto fuente, avisos/licencias/traducción, revisión humana y ensayos. Conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
