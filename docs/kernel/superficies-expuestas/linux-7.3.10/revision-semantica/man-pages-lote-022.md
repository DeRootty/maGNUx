# Cruce con Linux man-pages 6.20 → 6.21: lote 022

> [Índice semántico](README.md) · [Diferencial general del manual](../man-pages.md) · [Manifiesto SHA-256](../man-pages.json) · [Evidencia lote 022](lote-022.json)

**Fecha:** 27-12-2026. SHA-256 de los tarballs conservados revalidado. **18 originales de la selección de 501: 5 idénticos, 9 normalizados idénticos, 4 con residuo de contenido según cribado anterior.** Cada original histórico y ambas revisiones se verificaron por hash; no se suman los solapamientos con lotes anteriores como páginas nuevas. No se acredita firma de los tarballs ni equivalencia bilingüe integral.

| Original | Ficha histórica | Estado |
|---|---|---|
| man/man2/bind.2 | [bind.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/bpf.2 | [bpf.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/bpf.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/close.2 | [close.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md) | Idéntico por SHA-256 |
| man/man2/fsconfig.2 | [fsconfig.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsconfig.md) | Idéntico por SHA-256 |
| man/man2/fsopen.2 | [fsopen.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/fsopen.md) | Idéntico por SHA-256 |
| man/man2/getsockopt.2 | [getsockopt.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md) | Normalizado idéntico según cribado previo |
| man/man2/getxattr.2 | [getxattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/getxattr.md) | Normalizado idéntico según cribado previo |
| man/man2/listxattr.2 | [listxattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/listxattr.md) | Normalizado idéntico según cribado previo |
| man/man2/mmap.2 | [mmap.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/mount.2 | [mount.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mount.md) | Residuo de contenido; revisión textual pendiente |
| man/man2/mprotect.2 | [mprotect.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/mprotect.md) | Normalizado idéntico según cribado previo |
| man/man2/open.2 | [open.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md) | Normalizado idéntico según cribado previo |
| man/man2/poll.2 | [poll.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md) | Normalizado idéntico según cribado previo |
| man/man2/read.2 | [read.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md) | Normalizado idéntico según cribado previo |
| man/man2/removexattr.2 | [removexattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/removexattr.md) | Idéntico por SHA-256 |
| man/man2/setxattr.2 | [setxattr.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/setxattr.md) | Normalizado idéntico según cribado previo |
| man/man2/socket.2 | [socket.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md) | Idéntico por SHA-256 |
| man/man2/write.2 | [write.md](../../linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md) | Normalizado idéntico según cribado previo |

## Cotejos localizados

- **bpf.2:** el diff directo cambia fecha, un separador roff del ejemplo y la referencia al árbol Linux. Ambas ediciones conservan sinopsis de tres argumentos; no contienen BPF_COMMON_ATTRS, BPF_PROG_ASSOC_STRUCT_OPS, BPF_MAP_TYPE_ARENA, BPF_MAP_TYPE_RHASH ni BPF_TOKEN_CREATE. La llamada de tres argumentos sigue siendo aceptada en el destino sin bit de atributos comunes (lote 007): la falta de cobertura de formas y comandos nuevos no convierte esa sinopsis en falsa. Se conserva la clasificación original de residuo y no se modifica ni el texto inglés ni su versión histórica española.
- **mmap.2, mount.2 y bind.2:** siguen marcadas con residuos de cribado. No se reclasifican ni se atribuye error de traducción; las descripciones genéricas no acreditan contratos particulares de arena, bpffs o XSK.
- El alcance textual complementario no cubre toda la BPF UAPI, libbpf o documentación de drivers; no inferir ausencia de interfaz porque el manual general no la detalle.

## Fuentes complementarias (fuera de selección)

| Fuente | Comparación de bytes |
|---|---|
| man/man7/bpf-helpers.7 | Idénticos |
| man/man7/capabilities.7 | Modificados; revisión integral pendiente |
| man/man7/packet.7 | Modificados; revisión integral pendiente |
| man/man7/socket.7 | Modificados; revisión integral pendiente |

Los SHA-256 de cada miembro y de los tarballs constan en el manifiesto. El cotejo localizado no sustituye examen editorial y bilingüe completo.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
