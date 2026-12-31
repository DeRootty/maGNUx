# Cruce documental del lote 050

> [Índice](README.md) · [Manifiesto 050](lote-050.json) · [Manifiesto general](../man-pages.json)

open/close/dup/fcntl: vida de nodo GPIO y fds de línea; ioctl: IIO buffer/evento y GPIO v1/v2; read/write: lectura bloqueante y parcial, atributos sysfs, dato de muestra; poll/epoll_wait: despertar, disponibilidad y retirada; mmap como contexto de importación DMA-BUF, sin atribuir un nuevo contrato mmap al cambio del helper de detach. Reutilización de huellas y cribado de diez originales ya registrados, sin descargar ni revalidar tarballs o firmas. fcntl y mmap requieren contraste de contenido; L050-T conserva licencias, equivalencia frase a frase y revisión humana. No confundir syscalls generales con contrato específico del proveedor.

| Original | Estado previo | SHA-256 base | SHA-256 destino |
|---|---|---|---|
| man/man2/close.2 | identical | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` |
| man/man2/dup.2 | identical | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` |
| man/man2/epoll_wait.2 | changed / normalized-identical | `60f3ef8c85a711c54667f0ed21acfc5e00c1595588db966ce7b279aef4ccb95e` | `7a7ddefe33ae5076f4d333b7928c04f17e04169275aebddbf962547a7eb5ad08` |
| man/man2/fcntl.2 | changed / requires-content-review | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` |
| man/man2/ioctl.2 | identical | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` |
| man/man2/mmap.2 | changed / requires-content-review | `8446f9f8951047c799c484662a38bcac83b57a2b25524ae308046502856969c5` | `7bce2d74f79812712a5aa3b727215eb7339ff9681f92661ef294a1ed98855ce6` |
| man/man2/open.2 | changed / normalized-identical | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` |
| man/man2/poll.2 | changed / normalized-identical | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` |
| man/man2/read.2 | changed / normalized-identical | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` |
| man/man2/write.2 | changed / normalized-identical | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
