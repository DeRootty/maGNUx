# Cruce con Linux man-pages 6.20 → 6.21: lote 028

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 028](lote-028.json) · [Cruce lote 018](man-pages-lote-018.md)

**Fecha:** 28-12-2026. Se reutilizan las verificaciones de bytes de 6.20/6.21 y repositorio de nueve páginas comunes acreditadas en lote 018 (comprobada coincidencia de los SHA-256 registrados con el manifiesto general), sin repetir descarga ni contabilizarlas como nuevo trabajo. Se recalculó SHA-256 de los tres originales históricos sobre claves, coincidente con manifiesto. El conjunto de cruce es de 12 miembros, tres idénticos, cinco normalizados idénticos y cuatro residuos según cribado previo; son categorías del manifiesto, no hallazgos nuevos. No se han recuperado ni revalidado los tarballs exactos durante este lote ni verificado firma. No se modifica la selección de 501 ni originales/traducciones.

| Original | Ficha histórica | Evidencia y clasificación previa |
|---|---|---|
| man/man2/add_key.2 | [add_key.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/add_key.md) | original base revalidado; destino según manifiesto previo; residuo; revisión textual pendiente |
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | evidencia reutilizada de lote 018; residuo; revisión textual pendiente |
| man/man2/connect.2 | [connect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md) | evidencia reutilizada de lote 018; normalizado idéntico |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | evidencia reutilizada de lote 018; normalizado idéntico |
| man/man2/ioctl.2 | [ioctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md) | evidencia reutilizada de lote 018; idéntico |
| man/man2/keyctl.2 | [keyctl.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/keyctl.md) | original base revalidado; destino según manifiesto previo; residuo; revisión textual pendiente |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | evidencia reutilizada de lote 018; normalizado idéntico |
| man/man2/recv.2 | [recv.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md) | evidencia reutilizada de lote 018; normalizado idéntico |
| man/man2/request_key.2 | [request_key.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/request_key.md) | original base revalidado; destino según manifiesto previo; residuo; revisión textual pendiente |
| man/man2/send.2 | [send.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md) | evidencia reutilizada de lote 018; normalizado idéntico |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | evidencia reutilizada de lote 018; idéntico |
| man/man2/socketcall.2 | [socketcall.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md) | evidencia reutilizada de lote 018; idéntico |

## Contraste localizado

- **AF_RXRPC (L028-A–F):** la documentación específica rxrpc.rst y UAPI mantienen hash; el contrato de consulta, disponibilidad en FIPS y preparación de claves depende de los proveedores. Las páginas de claves son genéricas y su cribado registra tres residuos; sin contenido de destino recuperado no se atribuyen a RXKAD ni se modifican traducciones. Los cambios estáticos descritos se fundamentan en código, no en esos residuos.
- **LLC (L028-G–I):** el cambio a EINPROGRESS en una rama de connect y la precedencia de escritura de getsockopt se contrastan con los proveedores; igualdad/normalización previa de los originales genéricos no implica identidad del proveedor. El contrato común de iteradores está documentado en lote 018.
- **IEEE 802.15.4 (L028-J–R):** ieee802154.rst mantiene bytes, aunque cambian una puerta de autoridad de ioctl y el ámbito de resolución del filtro NL802154. Las páginas genéricas no acreditan esos efectos específicos.
- **L028-T:** recuperar tarballs del corte original y contrastarlos por SHA-256, distinguir alias (setsockopt respecto de getsockopt, sendmsg/recvmsg respecto de sus páginas genéricas), verificar cobertura de rxrpc.7, llc.7, ieee802154.7, keyrings.7, netdevice.7, socket.7, capabilities.7 y netlink.7 si existen en ediciones fijadas; no se presupone su existencia ni continuidad. Cotejar los cuatro residuos, avisos/licencias y traducción, especialmente claves, junto con los pendientes anteriores; no se declara resuelto el contraste textual ni certificada la traducción.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
