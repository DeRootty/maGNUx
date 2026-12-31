# Cruce documental del lote 049

> [Índice](README.md) · [Manifiesto 049](lote-049.json) · [Manifiesto general](../man-pages.json)

Cruzar open/close/dup/fcntl con vida del archivo y handles internos; ioctl con dispatcher y configuración; read/write con transporte raw LPVO, sin confundir con IBRD/IBWRT; poll como contexto de espera (IBWAIT no es una nueva syscall); capget con observabilidad de capacidades, no prueba de política efectiva. Se reutilizan originales y huellas ya registradas, sin revalidación de tarballs o firmas. La equivalencia frase a frase y las licencias siguen en L049-T. La promoción de una cabecera no añade por sí sola una syscall.

| Original | Estado previo | SHA-256 base | SHA-256 destino |
|---|---|---|---|
| man/man2/capget.2 | changed / requires-content-review | `e2bd9b1c43506c7c71bdbd38c62a6640f7e86a59191219d93c7b34380fa9b330` | `9e9cc8fde0bd58c19eb83fcc57481239290a54d9d693d97e068d14bfe6445538` |
| man/man2/close.2 | identical | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` |
| man/man2/dup.2 | identical | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` | `15c3141bc6d7bca96d0823d289e85df3b3cd9059ba8c46ddada890e87a77ade3` |
| man/man2/fcntl.2 | changed / requires-content-review | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` |
| man/man2/ioctl.2 | identical | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` |
| man/man2/open.2 | changed / normalized-identical | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` |
| man/man2/poll.2 | changed / normalized-identical | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` |
| man/man2/read.2 | changed / normalized-identical | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` |
| man/man2/write.2 | changed / normalized-identical | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
