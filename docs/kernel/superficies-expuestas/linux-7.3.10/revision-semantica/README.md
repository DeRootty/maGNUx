# Revisión semántica diferencial: Linux 6.18.66 → 7.3.10

> [Diferencial general](../README.md) · [Inventario de rutas](../inventario.md) · [Manual diferencial](../man-pages.md)

Los lotes fijan evidencia de las dos revisiones exactas del kernel. Se mantienen independientes el inventario de archivos, la revisión por contrato y las pruebas de ejecución. Una modificación meramente editorial de una cabecera no demuestra que la implementación sea semánticamente idéntica.

| Lote | Contrato | Estado |
|---|---|---|
| 001 | [Landlock: ABI 7 → 11, derechos, auditoría y credenciales](landlock.md) | Revisión estática focalizada; cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 001 | [Cabecera UAPI de capacidades](capability.md) | Diferencia editorial comprobada; implementación pendiente |

[Manifiesto de evidencia del lote 001](lote-001.json).

Siguiente: clone/clone3, unshare, pidfd, prctl y permisos; después mount, fcntl, io_uring y resto del inventario. El orden podrá adaptarse a las dependencias entre operaciones. No se expresa un porcentaje de cierre semántico usando el número de rutas cambiadas como sustituto de la cobertura por contrato.
