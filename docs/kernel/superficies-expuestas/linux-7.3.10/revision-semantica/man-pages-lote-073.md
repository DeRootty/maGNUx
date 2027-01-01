# Cruce man-pages — lote 073

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 073](lote-073.json) · [Registro general](../man-pages.json).

Diez originales centrales de man-pages 6.20 → 6.21, identidad y cribado históricos reutilizados por su relación con descriptores, I/O, ioctl, sincronización, modos y lectura vectorial. No constituyen manual específico de NVMe, BSG, PR, CCISS, UFS u OPAL. No se descargan ni recalculan aquí los originales o firmas; contratos sustentados por el código y documentación kernel fijados.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/fcntl.2 | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` | changed / requires-content-review |
| man/man2/fsync.2 | `1fca7b666dfb1bc4b840a5d1b36f010602abd2ad644b450c96cbaabf2461f5fb` | `1fca7b666dfb1bc4b840a5d1b36f010602abd2ad644b450c96cbaabf2461f5fb` | identical |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/open.2 | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` | changed / normalized-identical |
| man/man2/poll.2 | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` | changed / normalized-identical |
| man/man2/pread.2 | `cb2cb82d7d9841b58385a9f0f1e15055b74fe6561d6871a3bee701177c7a5352` | `f9a27c2c5460c2a378e83f0ba2d76db467dd05d384fcddd2224fe38e9a85e147` | changed / normalized-identical |
| man/man2/read.2 | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` | changed / normalized-identical |
| man/man2/readv.2 | `c993221abe0100b8bf5c8efb56f5653da60285999e2a1d9c0b89f28dfc9ca143` | `c993221abe0100b8bf5c8efb56f5653da60285999e2a1d9c0b89f28dfc9ca143` | identical |
| man/man2/write.2 | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` | changed / normalized-identical |

**L073-T:** Cotejo textual frase a frase, avisos/licencias, revisión humana y firma; originales no revalidados, pruebas de ABI/compat, autoridad, namespaces, concurrencia, recursos y kernel no ejecutadas; normalización no acredita equivalencia.
