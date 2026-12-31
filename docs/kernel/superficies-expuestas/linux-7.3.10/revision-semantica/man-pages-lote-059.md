# Cruce man-pages — lote 059

[Índice](README.md) · [Manifiesto 059](lote-059.json) · [Registro general](../man-pages.json).

Cruce de 14 entradas seleccionadas del manifiesto de 501 originales. Hashes, estado y cribado reutilizados de man-pages 6.20 → 6.21; no nueva descarga, firma ni cotejo textual. Apertura, cierre, lectura, escritura, ioctl, mapeo, eventos, identidad y metadatos de descriptores son contexto de interfaces audio; `CARD_BYTES` es ioctl específico, los tokens QAIF no son syscalls y la memoria DSP no se presume accesible al usuario por mmap genérico. El corpus agrupa alias en páginas como mmap y stat.

| Original | SHA-256 6.20 | SHA-256 6.21 | Estado/cribado registrado |
|---|---|---|---|
| man/man2/close.2 | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | identical |
| man/man2/epoll_create.2 | `255c560eafa071106b8b1bf7e867beb9a29225b4a6fa1f20b4f69b87c5413b66` | `255c560eafa071106b8b1bf7e867beb9a29225b4a6fa1f20b4f69b87c5413b66` | identical |
| man/man2/epoll_ctl.2 | `70ded9e2303bc1df155f881c5cea1178816d320b32f0de3189bb4a3f7fc1bd06` | `ea2c98a1617950549a4bfcee70f4443226f570772a10c33b94e787a698de6396` | changed / normalized-identical |
| man/man2/epoll_wait.2 | `60f3ef8c85a711c54667f0ed21acfc5e00c1595588db966ce7b279aef4ccb95e` | `7a7ddefe33ae5076f4d333b7928c04f17e04169275aebddbf962547a7eb5ad08` | changed / normalized-identical |
| man/man2/fcntl.2 | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` | changed / requires-content-review |
| man/man2/ioctl.2 | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | identical |
| man/man2/mmap.2 | `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5` | `7bce2d74f79812712a5aa3b727215eb7339ff9681f92661ef294a1ed98855ce6` | changed / requires-content-review |
| man/man2/open.2 | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` | changed / normalized-identical |
| man/man2/poll.2 | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` | changed / normalized-identical |
| man/man2/read.2 | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` | changed / normalized-identical |
| man/man2/readlink.2 | `40bb8eab2c01b841f08dd7fbeabd21676f964f8ec11bfa3d9f08e8c404373098` | `ae0aec6f8dab76c23ff5e2f09f5bcbc672d6fdd7386a6baff0a6dbb768d7ac4c` | changed / normalized-identical |
| man/man2/select.2 | `df79b108d6d8d02b36a2eea013f73f1488f5c7efb20ed2d682c687ea91041673` | `be77b13ed9901e5cb30318bb44df2ca913105fd0610ddee6028047bf315131d4` | changed / normalized-identical |
| man/man2/stat.2 | `59683cf949320f4f1c72d878ed5a0fc7b2dbb94cf208701afa02abe8ee068ecb` | `66129a5d4ab0bd66e92060bb6fbf05f6f70265e5794635c4938f1f3e23efbf07` | changed / normalized-identical |
| man/man2/write.2 | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` | changed / normalized-identical |

**L059-T:** conservar cotejo textual frase a frase, avisos/licencias, revisión humana y firma; originales no revalidados, pruebas de ABI/compat, autoridad, concurrencia, hardware, firmware y otras rutas no ejecutadas; `fcntl` y `mmap` requieren revisión de contenido; las diferencias normalizadas no certifican equivalencia. Revisar además L059-H retorno de mapeo y L058-K 211/212 antes de interpretar el contrato.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
