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
| 003 | [Montajes y namespaces](montajes.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 003 | [Raíz VFS: nullfs, failfs, pivot_root](raiz-vfs.md) | Cambios confirmados; validación en arranque pendiente |
| 003 | [fcntl y delegaciones](delegaciones.md) | Cambios confirmados; matriz por FS y pruebas pendientes |
| 003 | [Apertura: O_EMPTYPATH y OPENAT2_REGULAR](apertura.md) | Cambios confirmados; pruebas pendientes |
| 003 | [Cruce con man-pages](man-pages-lote-003.md) | Cribado contrastado con fuente kernel; revisión textual pendiente |
| 004 | [io_uring: formatos SQE, rewind, timeout, socket y bucle BPF](io-uring.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 004 | [io_uring: restricciones de anillo/tarea y filtros BPF](io-uring-restricciones.md) | Cambio semántico de lista clásica confirmado; pruebas pendientes |
| 004 | [ZCRX: cabecera, registro, control, eventos y consultas](io-uring-zcrx.md) | Cambios confirmados; pruebas por hardware y ABI pendientes |

[Manifiesto de evidencia del lote 004](lote-004.json) · [Manifiesto de evidencia del lote 003](lote-003.json) · [Manifiesto de evidencia del lote 002](lote-002.json) · [Manifiesto de evidencia del lote 001](lote-001.json).

Siguiente: UAPI de almacenamiento y memoria; retomar BPF y los contratos de io_uring aún pendientes; continuar después con el resto del inventario y los contratos de namespaces pendientes. El orden podrá adaptarse a las dependencias entre operaciones. No se expresa un porcentaje de cierre semántico usando el número de rutas cambiadas como sustituto de la cobertura por contrato.
