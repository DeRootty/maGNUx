# Cruce con Linux man-pages 6.20 → 6.21: lote 032

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 032](lote-032.json) · [Cruce lote 031](man-pages-lote-031.md)

**Fecha:** 28-12-2026. Reutilización de 13 miembros acreditados en 018/019 y reutilizados en 031, verificando hashes y estados contra manifiesto general: 5 idénticos, 7 normalizados idénticos y 1 residuo de contenido. Dos complementarias socket.7 y netlink.7 fuera de 501 reutilizadas. Sin nueva acreditación de bytes de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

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

- L032-A–G: el resultado de un perfil BPF puede vetar la opción que anunciará TCP; el éxito de setsockopt o de una política de handshake no acredita establecimiento SMC. Separar conservación de sk_err, notificación y observación posterior; limit_smc_hs se documenta ahora, pero existía en base.
- L032-H–L: distinguir tamaño configurado, petición al HCA y memoria efectiva. La descripción de reintento por ENOMEM y talla de arrays se debe contrastar con petición QP fija en el grupo y talla de buffer V2. La visibilidad de proveedor no implica autorización para conectar.
- L032-M–S: bind/connect y formatos MCTP conservan validaciones localizadas; el get de ADDR_EXT queda sujeto al nuevo despacho y writeback de longitud incluso ante error. El resultado de send/recv no equivale a entrega/reconocimiento remoto; cambio de origen nulo, referencia viva, entrada nula y fragmentación precisan pruebas específicas.
- L032-T: recuperar originales del corte exacto y verificar hashes y firmas según evidencia disponible, revisar bind.2 y complementarias, contraste textual fuente/documento de SMC y MCTP, determinar presencia de originales específicos sin presuponerla, avisos/licencias/traducción y revisión humana; conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
