# Cruce con man-pages 6.20 → 6.21: tracing, perf, audit y ptrace

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 008](lote-008.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución, certificación de seguridad ni revisión exhaustiva de todas las arquitecturas. Las API internas se citan como evidencia y no se catalogan como API pública por sí solas.

Cribado del [manifiesto de 501 originales](../man-pages.json), sin traducción nueva ni revisión textual íntegra. Las adendas se derivan de las fuentes del kernel. Páginas elegidas por asociación a los contratos del lote; se mantiene intacta la base 6.20.

| Página | Resultado del cribado | Seguimiento |
|---|---|---|
| bpf.2 | Modificada; revisión de contenido necesaria | Tracing, helpers y flags |
| clone.2 | Diferencia de bytes, idéntica normalizada | Interfaz relacionada; revisión de cambios del kernel |
| execve.2 | Diferencia de bytes, idéntica normalizada | Interfaz relacionada; revisión de cambios del kernel |
| getsockopt.2 | Diferencia de bytes, idéntica normalizada | Cruce de API de red; no equiparar helper BPF con syscall |
| mmap.2 | Modificada; revisión de contenido necesaria | Interfaz relacionada; revisión de cambios del kernel |
| perf_event_open.2 | Modificada; revisión de contenido necesaria | Flags, nuevo registro, fdinfo y data_src |
| poll.2 | Diferencia de bytes, idéntica normalizada | Interfaz relacionada; revisión de cambios del kernel |
| prctl.2 | Idéntica | Dumpability, autorización y autoreap |
| ptrace.2 | Modificada; revisión de contenido necesaria | Dumpability, autorización y autoreap |
| read.2 | Diferencia de bytes, idéntica normalizada | Interfaz relacionada; revisión de cambios del kernel |
| socket.2 | Idéntica | Cruce de API de red; no equiparar helper BPF con syscall |
| wait4.2 | Idéntica | Interfaz relacionada; revisión de cambios del kernel |

No aparecen variaciones de avisos SPDX ni de atribución en esas entradas según el cribado. No se infiere de hash igual que no haya diferencias en el kernel. El corpus seleccionado no tiene entradas literales sendmsg.2, recvmsg.2, setsockopt.2 o waitid.2 con esas rutas; revisar alias y cobertura en los originales, no catalogarlos como funciones ausentes. El protocolo AUDIT_SET y el formato AUDIT_NETFILTER_PKT no quedan descritos por una simple ficha de socket(2); cotejar documentación especializada de audit y netlink. No se afirma aún discrepancia manual-código de 6.21 sin lectura específica de texto.

Se preservan SHA-256 en lote-008.json y el manifiesto general. Revisión humana y equivalencia lingüística, pendientes.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
