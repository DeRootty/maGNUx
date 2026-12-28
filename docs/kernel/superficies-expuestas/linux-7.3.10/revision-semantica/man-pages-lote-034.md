# Cruce con Linux man-pages 6.20 → 6.21: lote 034

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 034](lote-034.json) · [Cruce lote 033](man-pages-lote-033.md)

**Fecha:** 28-12-2026. Reutilización de 13 miembros acreditados en 018/019 y reutilizados en 033, verificando hashes y estados contra manifiesto general: 5 idénticos, 7 normalizados idénticos y 1 residuo de contenido. Dos complementarias socket.7 y netlink.7 fuera de 501 reutilizadas. Sin nueva acreditación de bytes de tarballs, firma ni revisión textual; no se modifica biblioteca histórica.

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

- L034-A–G: AppleTalk pierde proveedor DDP/AARP y sus entradas de configuración, proc y sysctl; sobreviven números, cabecera pública y soporte Ethernet/SNAP independiente. Revisar autoridad de compat frente a nativa en el corte base, sin inferir vulnerabilidad ni disponibilidad de módulos externos.
- L034-H–M: retirada del proveedor CAIF, apilado, control de conexión/flujo, opciones, tipo rtnl de enlace y dos cabeceras públicas. No equiparar identificador AF a proveedor registrado ni inferir respuesta exacta sin configuración y prueba.
- L034-N–O: las constantes N_CAIF y VIRTIO_ID_CAIF permanecen pese a pérdida de transportes serial, virtio y USB CAIF; las infraestructuras TTY/virtio/USB no desaparecen globalmente. Contrastarlas con el registro y con dispositivos concretos.
- L034-P–S: HIPPI es tipo de enlace/dispositivo, no familia AF: retirada de RoadRunner y auxiliares; posibles estructuras, constantes de enlace y números ioctl genéricos sobreviven, sin acreditar operaciones privadas del firmware.
- L034-T: recuperar originales del corte exacto y verificar hashes/firmas según evidencia disponible, revisar bind.2 y complementarias, determinar presencia de originales específicos sin presuponerla, cotejar texto fuente/documentación y avisos/licencias/traducción; contraste humano y pruebas. Conservar anteriores.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
