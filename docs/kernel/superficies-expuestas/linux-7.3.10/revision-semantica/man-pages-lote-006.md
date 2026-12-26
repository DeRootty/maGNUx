# Cruce con man-pages 6.20 → 6.21: familias específicas de filesystem

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Manifiesto de evidencia 006](lote-006.json)

Corte: 23-12-2026. Linux vanilla v6.18.66 → v7.3.10. Revisión estática focalizada de las dos revisiones exactas; errores no exhaustivos y tamaños UAPI deducidos del layout, pendientes de compilación y prueba nativa/compat. Ninguna operación ejecutada sobre un filesystem real.

Se seleccionan entradas relacionadas del corpus histórico (no catálogo completo de cada herramienta específica). Los hashes y el cribado previo constan en lote-006.json. No se reescriben los originales ni se declara equivalencia frase a frase de versiones modificadas.

| Entrada | Estado | Cribado |
|---|---|---|
| fcntl.2 | Modificada | requires-content-review |
| fsync.2 | Idéntica | Sin diferencia de blob |
| ioctl.2 | Idéntica | Sin diferencia de blob |
| link.2 | Idéntica | Sin diferencia de blob |
| mount.2 | Modificada | requires-content-review |
| open.2 | Modificada | normalized-identical |
| poll.2 | Modificada | normalized-identical |
| read.2 | Modificada | normalized-identical |
| readv.2 | Idéntica | Sin diferencia de blob |
| rename.2 | Modificada | requires-content-review |
| statfs.2 | Idéntica | Sin diferencia de blob |
| unlink.2 | Idéntica | Sin diferencia de blob |
| write.2 | Modificada | normalized-identical |

El manual genérico ioctl.2, idéntico, no cubre por ese hecho las nuevas operaciones privadas de FUSE/F2FS/XFS/Btrfs. link.2 y unlink.2 permanecen idénticas pero F2FS introduce denegaciones en sus métodos de alias; rename.2 se modificó, requiere análisis textual, no se presupone que recoja ese cambio. Las páginas de read/poll/write fueron cribadas como normalized-identical; el nuevo descriptor XFS y el protocolo FUSE requieren su propia ficha. mount.2 y fcntl.2 modificadas: no atribuir los deltas a los features específicos sin cotejar texto.

Pendiente: cotejo textual diferencial, fuentes y versiones concretas de libfuse, btrfs-progs, f2fs-tools y xfsprogs si se incorporan al corpus. No se debe equiparar el catálogo de llamadas genéricas con el de todos los protocolos y formatos persistentes.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
