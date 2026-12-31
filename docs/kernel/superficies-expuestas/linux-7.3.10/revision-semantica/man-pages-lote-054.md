# Cruce documental del lote 054

> [Índice](README.md) · [Manifiesto 054](lote-054.json) · [Manifiesto general](../man-pages.json)

Se reutilizan diez originales con huellas y cribado registrados en el manifiesto general 6.20 → 6.21, sin recuperar tarballs ni verificar firmas. open/close, ioctl y read/write contextualizan las vías CAPI, mISDNtimer y control privado; socket/bind y getsockopt las vías de red y mISDN; poll y fcntl la espera y gestión del descriptor. El manual general no prueba contratos de proveedor, representación de estructuras ni presencia efectiva. bind y fcntl requieren revisión de contenido según cribado previo; igualdad normalizada no equivale a equivalencia frase a frase. Las entradas sendmsg, recvmsg y setsockopt no figuran como rutas separadas en el manifiesto de 501 páginas consultado; no se atribuye contenido sin cotejo. Avisos/licencias, revisión textual y humana y ensayos siguen en L054-T.

| Original | Estado previo | SHA-256 base | SHA-256 destino |
|---|---|---|---|
| man/man2/bind.2 | changed / requires-content-review | `abeb928055d935a0913d14cd196f644cced1804482ccf5f703144754de4e7f01` | `35d197fc49544275cd496ff8e422acafea9bd943c9b188b6c5b3db6aa99e4e10` |
| man/man2/close.2 | identical | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` | `e0c8f89f4339b77600a4da4466332de612fb4b54b98ff6051c469d1b7d62667e` |
| man/man2/fcntl.2 | changed / requires-content-review | `b3e3b0d231a19c02c83a274287826e6c4f591df33ecf96ee0c2c64403e9c0be7` | `71cdcea55575846c987ad5af326a06842d622a63af4cb7722049c5e0a5839045` |
| man/man2/getsockopt.2 | changed / normalized-identical | `14a25b55a4b98e08908042ac026e2885d30c5ccc7a072dbf19fd1d154b217b77` | `f526940bdc76883822984cbe5cc14a0c2e3485419c6de0dfbf4b6e35284384ce` |
| man/man2/ioctl.2 | identical | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` | `5e075cbf96ab503407143463266a9d36d7e67797c79c0aff250b77beb662813d` |
| man/man2/open.2 | changed / normalized-identical | `145a6f784af3c7dbeb92dd3905e8f2bd202a456d3d0207b8705e5d4a6c7d591e` | `79370d9a92723f1ef29f4163e94ed35a49fb1db722a02e6e912347b830d66956` |
| man/man2/poll.2 | changed / normalized-identical | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` | `d6e65ced5ca8dbdb41b1ee0cb546b3821993913dcbc7213fc32bfe2c0040863f` |
| man/man2/read.2 | changed / normalized-identical | `338ffacab563d4ba3b5a13918a108bc564f8d285d7a06eca15e487447202d697` | `8b97a7009d27f23b331d7d46c15fffbcacd660ccb11f802b8ab1d89552e6d4dc` |
| man/man2/socket.2 | identical | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` |
| man/man2/write.2 | changed / normalized-identical | `4bec21b46f12e201aa448bd637bdd2301f3a9a687462c21c6647e5a3c138e4d0` | `ee1deb458d54a57ea5f0ad0b3e6ff734d05fc5030c340b374e89bb5aec2f496a` |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
