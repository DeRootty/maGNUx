# Cruce con man-pages 6.20 → 6.21: BPF y seccomp

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 007](lote-007.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución ni certificación de seguridad. Las API internas son evidencia, no superficie pública.

El cribado procede de [man-pages.json](../man-pages.json) y del [inventario del corpus](../man-pages.md), no de una nueva lectura integral de las ocho páginas inglesas. No se modifican las traducciones base de 6.20. Las fichas de kernel constituyen adendas técnicas, no sustituyen la revisión lingüística del manual 6.21.

| Página | Comparación de bytes / cribado normalizado | Estado de integración |
|---|---|---|
| bpf.2 | Modificada; revisión de contenido necesaria | Firma y comandos: contrastar el texto con la fuente real |
| mmap.2 | Modificada; revisión de contenido necesaria | Relacionada; no prueba de cobertura de mapas ni ringbuffer |
| perf_event_open.2 | Modificada; revisión de contenido necesaria | Cotejo de contrato pendiente (siguiente lote) |
| poll.2 | Cambios de bytes; idéntica normalizada | Relacionada; no prueba de cobertura de mapas ni ringbuffer |
| prctl.2 | Idéntica | Relacionada; no prueba de cobertura de mapas ni ringbuffer |
| ptrace.2 | Modificada; revisión de contenido necesaria | Cotejo de contrato pendiente (siguiente lote) |
| read.2 | Cambios de bytes; idéntica normalizada | Relacionada; no prueba de cobertura de mapas ni ringbuffer |
| seccomp.2 | Modificada; revisión de contenido necesaria | UAPI idéntica; contrastar explicación de filtros y nueva firma |

No se registraron diferencias de avisos SPDX ni de atribución en esas ocho entradas según el cribado. Los SHA-256 completos están en el manifiesto (y en el registro lote 007). No se declara discrepancia texto-código hasta leer el texto pertinente del manual 6.21: se registra necesidad de cotejar explícitamente la firma de cinco argumentos, semántica per-CPU y sobrescritura. Una página con bytes idénticos tampoco demuestra que todo el contrato asociado permanezca igual.

Continuar con revisión textual, incorporación de adendas y posterior revisión humana frase a frase.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
