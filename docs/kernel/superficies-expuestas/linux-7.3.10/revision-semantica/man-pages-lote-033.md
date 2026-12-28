# Cruce con Linux man-pages 6.20 → 6.21: lote 033

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 033](lote-033.json) · [Cruce lote 032](man-pages-lote-032.md)

**Fecha:** 28-12-2026. Reutilización de 13 miembros acreditados en 018/019 y reutilizados en 032, verificando hashes y estados contra manifiesto general: 5 idénticos, 7 normalizados idénticos y 1 residuo de contenido. Dos complementarias socket.7 y netlink.7 fuera de 501 reutilizadas. Sin nueva acreditación de bytes de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

| Original | Ficha histórica | Clasificación previa |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | residuo; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | idéntico |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | normalizado idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | idéntico |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | normalizado idéntico |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | normalizado idéntico |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | normalizado idéntico |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | normalizado idéntico |
| man/man2/shutdown.2 | [shutdown.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md) | idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | idéntico |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | idéntico |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | normalizado idéntico |

## Contraste localizado

- L033-A–F: KCM mantiene forma pública, pero modifica admisión de transporte, exclusión ULP/TLS, estado y cleanup de clonado; getsockopt se somete al nuevo despacho. El ciclo de vida y la entrega no se acreditan con coincidencia de nombres del manual.
- L033-G–M: proveedor AF_X25 permanece; EINPROGRESS conserva conexión en curso pero libera la referencia de ruta; nuevo hook LSM, longitud/copias de opción, proc inode u64 y asignaciones tipadas. Distinguir error, recursos/liberación y seguridad efectiva.
- L033-N–S: la coincidencia de nombres de socket, números AF/SOL/ldisc o cabeceras UAPI no acredita registro de proveedor. AX25/ROSE/NETROM y drivers hamradio se retiran del árbol seleccionado, sin afirmar error universal ni situación de módulos externos. AF_X25 no es ROSE. Verificar programas y toolchains frente a las cabeceras exportadas.
- L033-T: recuperar originales del corte exacto y verificar hashes/firmas según evidencia disponible, revisar bind.2 y complementarias, determinar presencia de originales específicos sin presuponerla, cotejar texto fuente/documentación y avisos/licencias/traducción; contraste humano y pruebas. Conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
