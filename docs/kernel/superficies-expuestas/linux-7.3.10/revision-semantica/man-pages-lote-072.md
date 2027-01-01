# Cruce man-pages — lote 072

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 072](lote-072.json) · [Registro general](../man-pages.json).

Diez originales centrales de man-pages 6.20 → 6.21, identidad y cribado históricos reutilizados por su relación con atributos extendidos, sockets, descriptores, sincronización y montaje. No constituyen manual específico de NFS, NILFS2 o F2FS. No se descargan ni recalculan aquí los originales o firmas; contratos sustentados por el código y documentación kernel fijados.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/fsync.2 | `1fca7b666dfb1bc4b840a5d1b36f010602abd2ad644b450c96cbaabf2461f5fb` | `1fca7b666dfb1bc4b840a5d1b36f010602abd2ad644b450c96cbaabf2461f5fb` | identical |
| man/man2/getxattr.2 | `c9fb053a7d0712e9f24aa8d31efa88ccf2f7d6d08c74a86c9aeec3f440f1c4fd` | `17f39d3433ee4b276ba93a587c3d92672dd729b81c2ed303e575b476ba01012f` | changed / normalized-identical |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/ioprio_set.2 | `7447dced9420bc929892b6679218496272ff4525fbccc2dbb8d2381f74f85be2` | `61a7182d84cdea10d260725979f12dc8eba0381ed6d8f14b58849276c9a16359` | changed / requires-content-review |
| man/man2/listxattr.2 | `fe8250625581802af5968596bb933899d2daef9cdaf488915c40e051706a8c3c` | `fef79c535e8d8be5ffcdf91cf8498e2987877b9463642b0f262409c4449c0dba` | changed / normalized-identical |
| man/man2/mount.2 | `82dc601c7dbad7a6a7c242c9347ea955a72d49095eb6e89794ed0956aa61535f` | `2a4be22e424e63704097a68574ac076e94314c3f179199f8e1b9680613cbc63a` | changed / requires-content-review |
| man/man2/removexattr.2 | `3d16ffedbeaa0e677e8a17461d815592bad96f86d9370881407bbcef8e73dae9` | `3d16ffedbeaa0e677e8a17461d815592bad96f86d9370881407bbcef8e73dae9` | identical |
| man/man2/setxattr.2 | `dd73af65e94197c2acc00a8d22a5b1cefed85307fbffece3adae315680446774` | `b2916975b4030bc3f1586231d1010b781bb3cd8a9245e6e87678271492563d72` | changed / normalized-identical |
| man/man2/socket.2 | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | identical |

**L072-T:** Cotejo textual frase a frase, avisos/licencias, revisión humana y firma; originales no revalidados, pruebas de ABI/compat, autoridad, namespaces, concurrencia, recursos y kernel no ejecutadas; normalización no acredita equivalencia.
