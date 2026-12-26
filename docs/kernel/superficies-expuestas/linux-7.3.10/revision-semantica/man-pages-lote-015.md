# Cruce con Linux man-pages 6.20 → 6.21: lote 015

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 015](lote-015.json)

**Fecha:** 26-12-2026. Se seleccionan 17 originales del manifiesto previo de tarballs, verificando los destinos del manual español histórico. **6 idénticos por hash, 7 normalizados idénticos y 4 requieren revisión textual.** El cribado se reutiliza; no se ha descargado ni cotejado de nuevo la prosa completa de 6.21. No son 17 traducciones nuevas y los cruces pueden solaparse con lotes anteriores.

| Original | Ficha 6.20 | Estado |
|---|---|---|
| man/man2/brk.2 | [brk.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/brk.md) | Normalizado idéntico |
| man/man2/fallocate.2 | [fallocate.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fallocate.md) | Idéntico por hash |
| man/man2/madvise.2 | [madvise.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/madvise.md) | Revisión textual pendiente |
| man/man2/memfd_create.2 | [memfd_create.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/memfd_create.md) | Revisión textual pendiente |
| man/man2/mincore.2 | [mincore.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mincore.md) | Normalizado idéntico |
| man/man2/mlock.2 | [mlock.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mlock.md) | Normalizado idéntico |
| man/man2/mmap.2 | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Revisión textual pendiente |
| man/man2/mmap2.2 | [mmap2.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap2.md) | Idéntico por hash |
| man/man2/mprotect.2 | [mprotect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mprotect.md) | Normalizado idéntico |
| man/man2/mremap.2 | [mremap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mremap.md) | Normalizado idéntico |
| man/man2/msync.2 | [msync.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/msync.md) | Normalizado idéntico |
| man/man2/pkey_alloc.2 | [pkey_alloc.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/pkey_alloc.md) | Idéntico por hash |
| man/man2/posix_fadvise.2 | [posix_fadvise.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/posix_fadvise.md) | Idéntico por hash |
| man/man2/process_madvise.2 | [process_madvise.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/process_madvise.md) | Idéntico por hash |
| man/man2/readahead.2 | [readahead.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/readahead.md) | Idéntico por hash |
| man/man2/remap_file_pages.2 | [remap_file_pages.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/remap_file_pages.md) | Normalizado idéntico |
| man/man2/userfaultfd.2 | [userfaultfd.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/userfaultfd.md) | Revisión textual pendiente |

## Cruces relevantes y límites

- process_madvise.2 y posix_fadvise.2 conservan hash: ello no documenta por sí solo el nuevo rechazo de consejo inválido con vector vacío ni de offset negativo en la implementación genérica. Consultar [validación](madvise-validacion.md) y [FADVISE](fadvise-vfs.md).
- madvise.2 requiere revisión textual: distinguir contrato de consejo, nuevo dominio DOFORK y [dependencias de guardas, folios y swap](madvise-efectos.md), evitando prometer un estado de página por el retorno.
- mremap.2 y mincore.2 son normalizados idénticos, aunque la fuente kernel cambia comprobaciones o recorrido; [contraste de mapeos](mapeos-mm-vfs.md). mmap.2, memfd_create.2 y userfaultfd.2 tienen residuos pendientes; no se traducen nuevos pasajes sin revisar su original.
- No se ha localizado mseal.2 en las 501 páginas seleccionadas. La documentación de los lotes 005, 010 y 015 sigue apoyándose en el código; esto no acredita ausencia de referencias a mseal fuera de esa selección.
- Las 11 rutas modificadas de esta selección conservan avisos SPDX y atribución según notice_review del manifiesto; brk cambia comentario y cabecera, el resto tiene cambios de cabecera/fecha o residuo textual. Conservar licencias y comentarios completos al incorporar originales. No equiparar cribado con equivalencia bilingüe frase a frase.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
