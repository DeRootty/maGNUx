# Revisión semántica diferencial: Linux 6.18.66 → 7.3.10

> [Diferencial general](../README.md) · [Inventario de rutas](../inventario.md) · [Manual diferencial](../man-pages.md)

Los lotes fijan evidencia de las dos revisiones exactas del kernel. Se mantienen independientes el inventario de archivos, la revisión por contrato y las pruebas de ejecución. Una modificación meramente editorial de una cabecera no demuestra que la implementación sea semánticamente idéntica.

| Lote | Contrato | Estado |
|---|---|---|
| 001 | [Landlock: ABI 7 → 11, derechos, auditoría y credenciales](landlock.md) | Revisión estática focalizada; cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 001 | [Cabecera UAPI de capacidades](capability.md) | Diferencia editorial comprobada; implementación pendiente |
| 002 | [Creación de procesos, autoreap, NNP y unshare](procesos.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 002 | [pidfd: liberación e información](pidfd.md) | Cambios confirmados; pruebas pendientes |
| 002 | [prctl 79–81: RSEQ y CFI](prctl.md) | Contratos confirmados; disponibilidad y pruebas pendientes |
| 002 | [Cruce con man-pages](man-pages-lote-002.md) | Cribado contrastado con fuente kernel; revisión textual pendiente |

[Manifiesto de evidencia del lote 002](lote-002.json) · [Manifiesto de evidencia del lote 001](lote-001.json).

Siguiente: mount, fcntl, permisos y namespaces; después io_uring y resto del inventario. El orden podrá adaptarse a las dependencias entre operaciones. No se expresa un porcentaje de cierre semántico usando el número de rutas cambiadas como sustituto de la cobertura por contrato.
